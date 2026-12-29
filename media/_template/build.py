#!/usr/bin/env python3
"""nito media ビルドスクリプト

media/posts/*.md を読み込み、記事HTML（media/<slug>/index.html）と
一覧ページ（media/index.html）を生成する。

使い方:
    python3 media/_template/build.py

必要パッケージ: markdown  (pip install markdown)

mdファイルの形式:
    ---
    title: 記事タイトル
    date: 2026-07-06
    category: AI検索対策
    description: メタディスクリプション（120字目安）
    image: /media/images/xxx.png   ← 任意（アイキャッチ）
    author: 岡村 希一               ← 任意（省略時デフォルト）
    ---

    導入文（最初のh2より前がリード文になる）

    ## 見出し
    本文 **強調はマーカー表示になる**

    :::point
    ポイント枠の中身
    :::
"""

import hashlib
import html
import json
import math
import re
import sys
from datetime import date
from pathlib import Path

import markdown

sys.path.insert(0, str(Path(__file__).resolve().parent))
import article_cta  # 記事の主題で切り替える CTA（2026-10-17）

ROOT = Path(__file__).resolve().parent.parent  # media/
TEMPLATE_DIR = ROOT / "_template"
POSTS_DIR = ROOT / "posts"

DEFAULT_AUTHOR = "岡村 希一"
DEFAULT_AUTHOR_ROLE = "nito代表"
DEFAULT_AUTHOR_BIO = (
    "サイバーエージェントで広告の新規事業開発、株式会社刀の選抜型マーケティングプログラムを経て nito を設立。"
    "累計300本以上のWeb記事の企画・執筆・効果測定を担当し、AI検索対策では、AI経由のコンバージョンを5ヶ月で約6.7倍にした実績を持つ。"
    "自社の運営にAIエージェントを組み込んでおり、その仕組みを他社に移植するAIエージェント構築支援も行う。"
)
DEFAULT_AUTHOR_IMAGE = "/profile_okamura.jpg"

AUTHORS = {
    "岡村 希一": {"role": DEFAULT_AUTHOR_ROLE, "bio": DEFAULT_AUTHOR_BIO, "image": "/profile_okamura.jpg"},
    # 著者を増やす場合はここに追記
}


def parse_front_matter(text: str):
    """front matter (--- ... ---) と本文を分離する"""
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not m:
        raise ValueError("front matter (--- で囲むメタ情報) がありません")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, _, val = line.partition(":")
            meta[key.strip()] = val.strip().strip('"').strip("'")
    body = text[m.end():]
    required = ["title", "date", "category", "description"]
    missing = [k for k in required if not meta.get(k)]
    if missing:
        raise ValueError(f"front matter に {missing} がありません")
    return meta, body


def convert_point_blocks(md_text: str) -> str:
    """:::point 〜 ::: をPOINT枠HTMLに変換する"""
    def repl(m):
        inner = markdown.markdown(m.group(1).strip(), extensions=["tables", "sane_lists"])
        return (
            '<div class="box-point">'
            '<span class="box-point__ttl">POINT</span>'
            f'<div class="box-point__body">{inner}</div>'
            "</div>"
        )

    return re.sub(r"^:::point\s*\n(.*?)\n:::\s*$", repl, md_text, flags=re.DOTALL | re.MULTILINE)


def convert_takeaways_blocks(md_text: str) -> str:
    """:::takeaways 〜 ::: を「この記事のポイント」ボックスに変換する（Key Takeaways用）"""
    def repl(m):
        inner = markdown.markdown(m.group(1).strip(), extensions=["sane_lists"])
        return (
            '<div class="takeaways">'
            '<div class="takeaways__ttl">この記事のポイント</div>'
            f'<div class="takeaways__body">{inner}</div>'
            "</div>"
        )

    return re.sub(r"^:::takeaways\s*\n(.*?)\n:::\s*$", repl, md_text, flags=re.DOTALL | re.MULTILINE)


def convert_linkcard_blocks(md_text: str) -> str:
    """:::linkcard 〜 ::: を内部リンクの案内カードHTMLに変換する（テキストのみ、画像は使わない）。
    中身は url: / title: / desc: のkey:value形式（descは省略可）。"""
    def repl(m):
        fields = {}
        for line in m.group(1).strip().splitlines():
            if ":" in line:
                key, _, val = line.partition(":")
                fields[key.strip()] = val.strip()
        url = html.escape(fields.get("url", "#"))
        title = html.escape(fields.get("title", ""))
        desc = html.escape(fields.get("desc", ""))
        desc_html = f'<div class="in-link-card__desc">{desc}</div>' if desc else ""
        return (
            '<div class="in-link-card">'
            f'<a href="{url}">'
            '<div class="in-link-card__body">'
            '<div class="in-link-card__eyebrow">✓ あわせて読みたい</div>'
            f'<div class="in-link-card__ttl">{title}</div>'
            f'{desc_html}'
            "</div></a></div>"
        )

    return re.sub(r"^:::linkcard\s*\n(.*?)\n:::\s*$", repl, md_text, flags=re.DOTALL | re.MULTILINE)


DATA_DIR = ROOT / "data"


def load_post_data(slug: str):
    """データつき記事の値（media/data/<slug>.json）。無ければ None。2026-10-06 比較ページ（ai-compare）"""
    import json as _json
    f = DATA_DIR / f"{slug}.json"
    return _json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


def _jp_date(iso: str) -> str:
    y, m, d = iso.split("-")
    return f"{int(y)}年{int(m)}月{int(d)}日"


def render_data_blocks(md_text: str, data) -> str:
    """media/data/<slug>.json の値を本文に差し込む。値は JSON が正本で、md には書かない。
    <!-- data:table ID --> 表／<!-- data:checked --> 確認日の帯／<!-- data:changelog --> 変更履歴／
    <!-- data:sources --> 出典／{{data:表ID.行ID.AI}} セルの値（文中・FAQ 用）"""
    ais = data["ais"]
    ai_name = {a["id"]: a["name"] for a in ais}
    src_no = {s["id"]: i + 1 for i, s in enumerate(data["sources"])}
    tables = {t["id"]: t for t in data["tables"]}
    esc = html.escape

    def refs(ids):
        return "".join(f'<sup class="cmp-ref"><a href="#src-{esc(i)}">[{src_no[i]}]</a></sup>' for i in ids or [] if i in src_no)

    def table(tid):
        t = tables[tid]
        head = '<th scope="col">項目</th>' + "".join(f'<th scope="col">{esc(a["name"])}</th>' for a in ais)
        rows = []
        for r in t["rows"]:
            cells = "".join(
                f'<td data-ai="{esc(a["name"])}"><span>{esc(r["cells"][a["id"]]["text"])}{refs(r["cells"][a["id"]].get("src"))}</span></td>'
                for a in ais)
            rows.append(f'<tr><th scope="row">{esc(r["label"])}</th>{cells}</tr>')
        return f'<div class="cmp-wrap"><table class="cmp"><thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'

    def checked():
        days = " ／ ".join(f'{esc(ai_name[k])} {_jp_date(v)}' for k, v in data["checked"].items())
        return ('<div class="cmp-checked">'
                f'<p><span class="cmp-checked__ttl">公式ページを確認した日</span>{days}</p>'
                '</div>')

    def changelog():
        items = "".join(
            f'<li><time datetime="{c["date"]}">{_jp_date(c["date"])}</time><span class="cmp-log__ai">{esc(ai_name.get(c["ai"], c["ai"]))}</span>{esc(c["text"])}{refs(c.get("src"))}</li>'
            for c in data["changelog"])
        return f'<ul class="cmp-log">{items}</ul>'

    def sources():
        items = "".join(
            f'<li id="src-{esc(s["id"])}"><a href="{esc(s["url"])}" target="_blank" rel="noopener">{esc(s["title"])}</a>'
            f'<span class="cmp-sources__meta">{esc(ai_name.get(s["ai"], s["ai"]))}・{_jp_date(s["checked"])}確認</span></li>'
            for s in data["sources"])
        return f'<ol class="cmp-sources">{items}</ol>'

    def inline(m):
        tid, rid, aid = m.group(1).split(".")
        row = next(r for r in tables[tid]["rows"] if r["id"] == rid)
        return row["cells"][aid]["text"]

    md_text = re.sub(r"\{\{data:([\w.]+)\}\}", inline, md_text)
    md_text = re.sub(r"^<!-- data:table (\w+) -->$", lambda m: table(m.group(1)), md_text, flags=re.M)
    md_text = re.sub(r"^<!-- data:checked -->$", lambda m: checked(), md_text, flags=re.M)
    md_text = re.sub(r"^<!-- data:changelog -->$", lambda m: changelog(), md_text, flags=re.M)
    md_text = re.sub(r"^<!-- data:sources -->$", lambda m: sources(), md_text, flags=re.M)
    return md_text


def expand_blogparts(body_html: str) -> str:
    """[blogparts:NAME] を _template/blogparts/NAME.html の中身に置換する。
    共通PRパートを1ファイルで管理し、更新すれば全記事に反映される。
    markdownが <p>[blogparts:NAME]</p> と段落化するので、その形も受ける。"""
    def repl(m):
        name = m.group(1).strip()
        part = TEMPLATE_DIR / "blogparts" / f"{name}.html"
        if not part.exists():
            raise ValueError(f"ブログパーツ blogparts/{name}.html が見つかりません")
        return part.read_text(encoding="utf-8").strip()

    # 1パスで置換する（re.subは挿入した内容を再スキャンしないので、
    # パーツ内に別トークンがあっても二重展開されない）。任意で <p> ラッパを飲み込む。
    pattern = r"(?:<p>\s*)?\[blogparts:([a-z0-9\-_]+)\](?:\s*</p>)?"
    return re.sub(pattern, repl, body_html)


def company_cards(body_html: str, slug: str) -> str:
    """比較記事の各社の節をカードにする（2026-11-27 希一さん「各社の画面は入れてみる」）。
    h3「1. 会社名」の直後が「**向いている会社**: …」の段落と小さな表のときだけ組む。md の書き方は変えない。
    公式サイトの画面は media/images/<slug>/companies.json（n・name・url）と co_NN.jpg がそろう社だけ載せる。
    文字は画像にせず HTML のまま残すので、検索や AI の読み取りは今までと同じ"""
    shots = {}
    meta_path = ROOT / "images" / slug / "companies.json"
    if meta_path.exists():
        for c in json.loads(meta_path.read_text(encoding="utf-8")):
            if (ROOT / "images" / slug / f"co_{int(c['n']):02d}.jpg").exists():
                shots[int(c["n"])] = c
    pat = re.compile(
        r'(<h3[^>]*>(\d+)\. (?:(?!</h3>).)*?</h3>)\s*'
        r'<p><strong>向いている会社</strong>[:：]\s*((?:(?!</p>).)*?)</p>\s*'
        # 2026-12-19: 列が4つの表は 12/4 から横スクロールの形（tbl-hint＋tbl--wide）で出る。前は「<div class="tbl">」だけを探していて、
        # 向いている会社の段落から先の別の表まで1枚のカードにつながっていた（東京の記事で10社が1枚に）。どちらの形も受け、段落・表をまたがない
        r'(?:<p class="tbl-hint">[^<]*</p>)?<div class="tbl(?: tbl--wide)?"><table class="stack(?: wide)?(?: even)?">((?:(?!</table>).)*?)</table></div>'
        r'(.*?)(?=<h[23][ >]|$)', re.S)

    def repl(m):
        h3, n, fit, tbl, rest = m.groups()
        heads = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", tbl, re.S)]
        cells = re.findall(r"<td[^>]*>(.*?)</td>", tbl, re.S)
        spec = "".join(f"<dt>{h}</dt><dd>{c}</dd>" for h, c in zip(heads, cells))
        shot = ""
        c = shots.get(int(n))
        if c:
            name = html.escape(c["name"], quote=True)
            shot = (f'<figure class="post-figure co-shot"><img src="/media/images/{slug}/co_{int(n):02d}.jpg" '
                    f'alt="{name}の公式サイトのサービスページ" width="800" height="500" loading="lazy">'
                    f'<figcaption>出典: <a href="{html.escape(c["url"], quote=True)}" target="_blank" rel="{'noopener' if 'nito-0210.com' in c['url'] else 'nofollow noopener'}">{name}の公式サイト</a></figcaption></figure>')  # 比較している他社の公式は nofollow、自社は外す（2026-12-01 希一さん）
        cls = "co-top" if shot else "co-top co-top--noshot"
        return (f'<section class="co-card">{h3}<div class="{cls}"><div class="co-info">'
                f'<div class="co-fit"><b>向いている会社</b>{fit}</div><dl class="co-spec">{spec}</dl></div>{shot}</div>'
                f'{rest.strip()}</section>\n')

    return pat.sub(repl, body_html)


def stack_tables(body_html: str) -> str:
    """Markdown の表に列名（data-label）を付け、スマホでは行ごとのまとまりに組み替えられるようにする。
    2026-10-17 希一さん: 表が画面幅を超えてページ全体が右にずれる・1列目が1行3文字で折れる。横スクロールにしない。
    2026-12-04 希一さん: 列が4つ以上の表だけはスマホで横スクロールに変えた（大手の比較メディア7本は全部横スクロール）。
    クラス付きの表（比較表 .cmp など）は触らない。"""
    def repl(m):
        tbl = m.group(0)
        heads = [re.sub(r"<[^>]+>", "", h).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", tbl.split("</thead>")[0], re.S)] if "<thead>" in tbl else []
        if not heads:
            return tbl
        def row(rm):
            cells = iter(range(len(heads)))
            def cell(cm):
                i = next(cells, None)
                if i is None:
                    return cm.group(0)
                return f'<td data-label="{html.escape(heads[i], quote=True)}"{cm.group(1)}>'
            return re.sub(r"<td([^>]*)>", cell, rm.group(0))
        tbl = re.sub(r"<tr>.*?</tr>", row, tbl, flags=re.S)
        if len(heads) >= 4:
            # 2026-12-04 希一さん: 列が4つ以上の比較表は、スマホで横スクロール（1列目を固定）。会社どうしを縦に比べられるように。3列以下は行ごとのまとまりのまま
            tbl = tbl.replace("<table>", '<table class="stack wide">', 1)
            return '<p class="tbl-hint">表は横にスクロールできます →</p><div class="tbl tbl--wide">' + tbl + "</div>"
        tbl = tbl.replace("<table>", '<table class="stack">', 1)
        return '<div class="tbl">' + tbl + "</div>"
    return re.sub(r"<table>.*?</table>", repl, body_html, flags=re.S)


def even_tables(body_html: str) -> str:
    """md で表の直前に <!-- table:even --> を置いた表だけ、PC で列を等幅にする。
    2026-12-01 希一さん: 比較表の右端の列だけ細く、1行6文字で折れて読みにくい。
    自動の幅は中身の長い列に寄るので、会社の比較表のように列の重みが同じ表に使う。スマホの組み替えは変えない"""
    return re.sub(r'<!-- table:even -->\s*((?:<p class="tbl-hint">[^<]*</p>)?<div class="tbl(?: tbl--wide)?"><table class="stack(?: wide)?)">',
                  r'\1 even">', body_html)


def add_heading_ids_and_toc(body_html: str):
    """h2/h3にid付与し、目次HTMLを生成する"""
    toc_items = []
    counters = {"h2": 0}
    state = {"in_faq": False}  # FAQ配下のH3は目次に載せない

    def repl(m):
        tag, inner = m.group(1), m.group(2)
        text = re.sub(r"<[^>]+>", "", inner)
        if tag == "h2":
            counters["h2"] += 1
            hid = f"s{counters['h2']}"
            state["in_faq"] = "よくある質問" in text
            toc_items.append((2, hid, text))
        else:
            h3n = sum(1 for t in toc_items if t[0] == 3 and t[1].startswith(f"s{counters['h2']}-")) + 1
            hid = f"s{counters['h2']}-{h3n}"
            # FAQの質問は目次に出さない（見出しidは付与して本文アンカーは残す）
            toc_items.append((3, hid, text, state["in_faq"]))
        return f'<{tag} id="{hid}">{inner}</{tag}>'

    body_html = re.sub(r"<(h[23])>(.*?)</\1>", repl, body_html, flags=re.DOTALL)

    if not toc_items:
        return body_html, ""

    lis = []
    for item in toc_items:
        level, hid, text = item[0], item[1], item[2]
        in_faq = item[3] if len(item) > 3 else False
        if in_faq:
            continue  # FAQの質問は目次から除外
        # 番号は id から作る（s3 → 3、s3-2 → 3-2）。上位記事の目次と同じ「1｜」「1-1｜」の形
        num = hid[1:]
        cls = "toc-h3" if level == 3 else "toc-h2"
        lis.append(f'                    <li class="{cls}"><a href="#{hid}"><span class="toc__n">{num}</span>{text}</a></li>')
    # 長い目次は畳んで「もっと見る」。12行を超えたら畳む（実測: 上位記事は目次を10行前後で折り畳む）
    long_cls = " toc--long" if len(lis) > 12 else ""
    more_btn = ('\n                <button type="button" class="toc__more" aria-expanded="false">もっと見る</button>'
                if long_cls else "")
    toc_html = (
        f'            <nav class="toc{long_cls}">\n'
        '                <div class="toc__ttl">目次</div>\n'
        "                <ol>\n" + "\n".join(lis) + "\n                </ol>" + more_btn + "\n"
        "            </nav>"
    )
    return body_html, toc_html


def split_lead(body_html: str):
    """最初のh2より前をリード文として分離する"""
    idx = body_html.find("<h2")
    if idx == -1:
        return "", body_html
    return body_html[:idx].strip(), body_html[idx:].strip()


def cover_texts(meta):
    """アイキャッチ用の文言。front matterで指定、無ければタイトルにフォールバック。
    cover_headline: 目立たせる短いフレーズ（タイトルそのままにしない）
    cover_sub:      補足の一行（任意）
    cover_tag:      吹き出しタグ（任意・既定はカテゴリ）"""
    headline = meta.get("cover_headline") or meta["title"]
    sub = meta.get("cover_sub", "")
    tag = meta.get("cover_tag") or meta["category"]
    return headline, sub, tag


# ===== アイキャッチSVG生成 =====
# 画像を用意しなくても、記事タイトル等から 1200x628(1.91:1) のSVGを自動生成する。
# viewBox固定なので <img>/inline どちらでも比率は絶対に崩れない。
# 文字はSVG座標系に焼くため、端末幅・文字数に依らず一様に拡大縮小される。

def _ec_char_w(ch, fs):
    """SVGユーザー単位での概算文字幅。ASCII等の半角は0.6em、全角(CJK/全角記号)は1.0em。"""
    return fs * (0.6 if ord(ch) < 0x3000 else 1.0)


def _ec_text_w(s, fs):
    return sum(_ec_char_w(ch, fs) for ch in s)


# 行頭に置きたくない文字（句読点・閉じ括弧・小書き・長音など）
_KINSOKU_START = set("、。，．・）」』】〉》〕｝）】！？!?：；ーぁぃぅぇぉっゃゅょゎァィゥェォッャュョヮヵヶ…")


# 英数字の並び（GPT-6・LLMO・3.5 など）は1語として扱い、途中で改行しない
_EC_TOKEN = re.compile(r"[A-Za-z0-9][A-Za-z0-9\-\.\+_/']*|.", re.S)


def _ec_split(s, fs, n):
    """s を n 行を目安に、各行の幅が均等になるよう語単位で割る。"""
    total = _ec_text_w(s, fs)
    target = total / n
    lines, cur, cur_w = [], "", 0.0
    for tok in _EC_TOKEN.findall(s):
        tw = _ec_text_w(tok, fs)
        # 英数字の語を足すと目標を大きく越えるなら、語の前で改行する
        if (len(lines) < n - 1 and cur and len(tok) > 1
                and cur_w + tw > target and (cur_w + tw - target) > (target - cur_w)):
            lines.append(cur)
            cur, cur_w = "", 0.0
        cur += tok
        cur_w += tw
        # 目標幅に達し、かつ残り文字数が残り行数以上あるうちに改行
        if len(lines) < n - 1 and cur_w >= target:
            lines.append(cur)
            cur, cur_w = "", 0.0
    if cur:
        lines.append(cur)
    # 禁則：行頭に来てはいけない文字を前行末へ送る
    for i in range(1, len(lines)):
        while lines[i] and lines[i][0] in _KINSOKU_START:
            lines[i - 1] += lines[i][0]
            lines[i] = lines[i][1:]
    # 行頭・行末の空白は落とす
    return [ln.strip() for ln in lines if ln.strip()]


def _ec_wrap(s, fs, max_w):
    """max_w以内でバランス折り返し。まず必要な行数nを決め、各行の幅が均等に
    なるように分割する（最後の1文字だけ孤立するのを防ぐ）。英数字の並びは
    途中で切らない。禁則処理で句読点・閉じ括弧が行頭に来ないよう前行へ送る。
    語単位で割った結果 max_w を越える行が出たら、行数を1つ増やして割り直す。"""
    total = _ec_text_w(s, fs)
    if total <= max_w or len(s) <= 1:
        return [s]
    n = max(2, math.ceil(total / max_w))
    for k in range(n, n + 3):
        lines = _ec_split(s, fs, k)
        if all(_ec_text_w(ln, fs) <= max_w for ln in lines):
            return lines
    return lines


# 記事のアイキャッチ（2026-12-02 希一さん「単色はみづらい。Speee のように、単色でない背景やフリーのイラストに文字を重ねる形に」）。
# 淡いグラデーションの背景にぼかしの円・点の網・曲線を重ね、右に記事の種類ごとのイラスト、左に題を置く。
# イラストは unDraw（商用可・加工可・クレジット不要）を nito のオレンジに塗り替えたもの（media/images/eyecatch/<種類>.svg）。
# 種類は eyecatch_kind が題から決める。数の多い種類は背景の色を記事ごとに2つで交互にする。
EYECATCH_KINDS = ["basics", "strategy", "platform", "howto", "measure", "cost", "industry", "compare", "trouble", "tool", "biz"]
EYECATCH_IMG_DIR = "/media/images/eyecatch"
_FAM = "'Noto Sans JP',sans-serif"
# 背景（上から下へのグラデーション2色・ぼかしの円の色）
_EC_BG = {
    "warm":  ("#fffaf4", "#fde6cf", "#f6a55c"),
    "peach": ("#fff6ef", "#fbd8c0", "#f08a4b"),
    "sand":  ("#faf8f5", "#ece4d9", "#e0a96d"),
    "mist":  ("#f6f8fb", "#e2e9f2", "#f2a35e"),
}
# 種類ごとの背景（2つ目は色違い）
_EC_KIND_BG = {
    "basics": ("warm", "peach"), "strategy": ("mist", "sand"), "platform": ("peach", "mist"), "howto": ("sand", "warm"),
    "measure": ("mist", "warm"), "cost": ("warm", "sand"), "industry": ("sand", "peach"), "compare": ("peach", "warm"),
    "trouble": ("mist", "peach"), "tool": ("warm", "mist"), "biz": ("sand", "mist"),
}


# 2行に割るときに区切ってよい所（「・」「、」閉じ括弧の後、助詞の前）。語の途中（「賃貸仲/介」「整/体」）で折らないため
_EC_BREAK_AFTER = set("・、）」』】！？")  # スペースでは折らない（「Claude Code」「Copilot Studio」は1つの名前）
_EC_NO_BREAK = ("生成AI",)  # 和文から英数字に変わっても切らない語
_EC_BREAK_BEFORE = set("のでとをはがにへや（「【")


def _ec_wrap_natural(s, fs, max_w, allow_weak=True):
    """区切りのよい所で2行に割る（両方の行が max_w 以内で、長い方の行が一番短くなる所）。無ければ None。
    先に「・」の後・助詞の前・和文から英数字に変わる所で探し、無いときだけ英語の語の間のスペースで割る
    （「Claude Code」は名前なので、「Claude Code/の料金」を「Claude/Codeの料金」より先に選ぶ）"""
    ascii_in = {m.start() + k for m in re.finditer(r"[A-Za-z0-9][A-Za-z0-9\-\.\+_/']*", s) for k in range(1, len(m.group()))}
    no_break = {m.start() + k for w in _EC_NO_BREAK for m in re.finditer(re.escape(w), s) for k in range(1, len(w))}
    strong, weak = None, None
    for i in range(3, len(s) - 2):
        if i in ascii_in or i in no_break or s[i] in _KINSOKU_START:
            continue
        to_ascii = (s[i].isascii() and s[i].isalnum() and not s[i - 1].isascii() and s[i - 1] not in "（「『【")
        if s[i - 1] in _EC_BREAK_AFTER or s[i] in _EC_BREAK_BEFORE or to_ascii:
            tier = "strong"
        elif s[i - 1] == " " or s[i] == " ":
            tier = "weak"
        else:
            continue
        a_, b_ = s[:i].strip(), s[i:].strip()
        wa, wb = _ec_text_w(a_, fs), _ec_text_w(b_, fs)
        if wa > max_w or wb > max_w:
            continue
        cand = (max(wa, wb), [a_, b_])
        if tier == "strong" and (strong is None or cand[0] < strong[0]):
            strong = cand
        if tier == "weak" and (weak is None or cand[0] < weak[0]):
            weak = cand
    best = strong or (weak if allow_weak else None)
    return best[1] if best else None


def _ec_fit(headline, max_w, sizes=(76, 68, 60, 52, 46), min_fs=44, one_line_min=None):
    """見出しが2行以内に収まる最大の文字の大きさ（無理なら最小で3行まで）。
    one_line_min を渡すと、その大きさ以上で1行に収まるなら1行を先に選ぶ（短い題が2行に割れて読みにくいのを防ぐ）"""
    if one_line_min:
        for cand in sizes:
            if cand >= one_line_min and _ec_text_w(headline, cand) <= max_w:
                return [headline], cand
    # 大きく出せる（58 以上）うちは、区切りのよい所で2行 → 英語の語の間のスペースで2行、の順に探す。
    # それでも無理なときだけ1行に縮める
    big = [c for c in sizes if c >= 58]
    for weak in (False, True):
        for cand in big:
            nat = _ec_wrap_natural(headline, cand, max_w, allow_weak=weak)
            if nat:
                return nat, cand
    for cand in sizes:
        if _ec_text_w(headline, cand) <= max_w:
            return [headline], cand
        nat = _ec_wrap_natural(headline, cand, max_w)
        if nat:
            return nat, cand
    for cand in sizes:
        wr = _ec_wrap(headline, cand, max_w)
        if len(wr) <= 2:
            return wr, cand
    return _ec_wrap(headline, min_fs, max_w)[:3], min_fs


def _ec_pill(p, text, x, y, fs, bg, fg, stroke=None):
    """左寄せの吹き出し。幅を返す"""
    h = fs * 1.9
    w = _ec_text_w(text, fs) + fs * 1.7
    st = f' stroke="{stroke}" stroke-width="2.5"' if stroke else ""
    p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h/2:.1f}" fill="{bg}"{st}/>')
    p.append(f'<text x="{x + w/2:.1f}" y="{y + h/2 + fs*0.36:.1f}" text-anchor="middle" font-family="{_FAM}" '
             f'font-weight="700" font-size="{fs}" fill="{fg}">{html.escape(text)}</text>')
    return w


def eyecatch_svg(headline, sub, tag, uid, kind="basics", label="") -> str:
    """1200x628 のアイキャッチSVG（インライン）。kind はイラストの名前（"compare"・"compare-3" など。頭が EYECATCH_KINDS のどれか。
    末尾 "-b" は背景の色違い）。
    label は業種の名前か「N選」で、タグの横に出す。sub はアイキャッチには出さない（題を大きく見せるため）"""
    W, H = 1200, 628
    alt = kind.endswith("-b")
    illust = kind[:-2] if alt else kind
    kind = illust.split("-")[0]
    if kind not in _EC_KIND_BG:
        kind = illust = "basics"
    c0, c1, blob = _EC_BG[_EC_KIND_BG[kind][1 if alt else 0]]
    g, rg1, rg2, pt = f"ecg-{uid}", f"ecr1-{uid}", f"ecr2-{uid}", f"ecp-{uid}"
    p = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(headline)}">']
    p.append('<defs>'
             f'<linearGradient id="{g}" x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient>'
             f'<radialGradient id="{rg1}"><stop offset="0" stop-color="{blob}" stop-opacity="0.42"/><stop offset="1" stop-color="{blob}" stop-opacity="0"/></radialGradient>'
             f'<radialGradient id="{rg2}"><stop offset="0" stop-color="#ffffff" stop-opacity="0.9"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>'
             f'<pattern id="{pt}" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.6" fill="{blob}" fill-opacity="0.35"/></pattern>'
             '</defs>')
    p.append(f'<rect width="{W}" height="{H}" fill="url(#{g})"/>')
    # ぼかしの円（右上の色、左下の白）と、右側の点の網・曲線
    p.append(f'<circle cx="1010" cy="120" r="360" fill="url(#{rg1})"/>')
    p.append(f'<circle cx="160" cy="560" r="300" fill="url(#{rg2})"/>')
    p.append(f'<circle cx="560" cy="660" r="260" fill="url(#{rg1})" opacity="0.6"/>')
    p.append(f'<rect x="700" y="0" width="500" height="{H}" fill="url(#{pt})" opacity="0.8"/>')
    p.append(f'<path d="M640 {H} C 760 470, 900 520, 1200 360" fill="none" stroke="{blob}" stroke-opacity="0.35" stroke-width="3"/>')
    p.append(f'<path d="M700 {H} C 840 520, 980 560, 1200 430" fill="none" stroke="#ffffff" stroke-opacity="0.8" stroke-width="2"/>')
    # 右のイラスト（白いぼかしの上に置いて背景から浮かせる）
    p.append(f'<circle cx="935" cy="320" r="270" fill="url(#{rg2})"/>')
    p.append(f'<image href="{EYECATCH_IMG_DIR}/{illust}.svg" x="705" y="90" width="460" height="460" '
             'preserveAspectRatio="xMidYMid meet"/>')
    # 左の文字: タグ（＋業種・N選）→ 題 → 短いオレンジの線 → nito
    # 1行に収めるのは 64 以上で収まるときだけ。それより小さくなるなら、区切りのよい所で2行にして大きく見せる
    # （2026-12-02 希一さん「おすすめの真ん中2つの字が小さすぎる」。1行に詰めて 52 になっていた）
    lines, fs = _ec_fit(headline, 600, sizes=(72, 64, 58, 52, 46), min_fs=42, one_line_min=64)
    lh = fs * 1.32
    tag_fs = 26
    tag_h = tag_fs * 1.9
    total = tag_h + 34 + len(lines) * lh + 26 + 8
    x0, y = 72, (H - total) / 2 - 12
    w = _ec_pill(p, tag, x0, y, tag_fs, "#e67e22", "#ffffff")
    if label:
        _ec_pill(p, label, x0 + w + 12, y, tag_fs, "#ffffff", "#cf6a12", stroke="#e67e22")
    y += tag_h + 34
    for i, ln in enumerate(lines):
        p.append(f'<text x="{x0}" y="{y + fs*0.86 + i*lh:.1f}" font-family="{_FAM}" font-weight="700" '
                 f'font-size="{fs}" fill="#2b2b2b">{html.escape(ln)}</text>')
    y += len(lines) * lh + 26
    p.append(f'<rect x="{x0}" y="{y:.1f}" width="72" height="8" rx="4" fill="#e67e22"/>')
    p.append(f'<text x="{x0}" y="{H - 52}" font-family="{_FAM}" font-weight="700" font-size="30" '
             'fill="#2b2b2b" letter-spacing="3">nito</text>')
    p.append('</svg>')
    return "".join(p)


def eyecatch_html(meta, slug=None) -> str:
    """アイキャッチ。image指定があれば写真、なければ gen_og.py の JPEG、それも無ければブランド固定デザインSVGを自動生成。
    SVG だけだと Google 検索のサムネイルに使える画像がページに無く、著者の顔写真が出ていた（2026-10-23 希一さん）。"""
    img = meta.get("image", "")
    if img:
        return f'<div class="post-eyecatch"><img src="{html.escape(img)}" alt="{html.escape(meta["title"])}"></div>'
    if slug and (ROOT / "images" / "og" / f"{slug}.jpg").exists():
        return (f'<div class="post-eyecatch"><img src="/media/images/og/{slug}.jpg" alt="{html.escape(meta["title"])}" '
                f'width="1200" height="628" fetchpriority="high"></div>')
    headline, sub, tag = cover_texts(meta)
    uid = hashlib.md5(f"{headline}|{tag}".encode()).hexdigest()[:8]
    kind, label = eyecatch_kind(slug or "", meta)
    return f'<div class="post-eyecatch post-eyecatch--svg">{eyecatch_svg(headline, sub, tag, uid, kind, label)}</div>'


def card_thumb(meta, cls="rel-card__thumb", uid_salt="c", slug="") -> str:
    """カードのサムネイル。image指定があれば写真、なければ固定デザインSVG（サブ文言なし）。
    同じ記事のサムネイルを1ページに2回出すときは uid_salt を変える（SVG のグラデーションの id がぶつかり、
    先に出た方が display:none だと後の方が灰色になる。2026-12-02 一覧のおすすめ記事）"""
    img = meta.get("image", "")
    if img:
        return f'<div class="{cls}" style="background-image:url(\'{html.escape(img)}\')"></div>'
    # gen_og.py の JPEG があれば画像で出す（SVG をそのまま縮めると文字やイラストの見え方が端末で変わる。2026-12-02 希一さん
    # 「作った画像は PNG や JPEG の画像として載せて」）。一覧用の小さい版（og/thumb/）を優先
    if slug:
        for sub_dir, w, h in (("og/thumb", 640, 335), ("og", 1200, 628)):
            if (ROOT / "images" / sub_dir / f"{slug}.jpg").exists():
                return (f'<div class="{cls} card-thumb--img"><img src="/media/images/{sub_dir}/{slug}.jpg" alt="" '
                        f'width="{w}" height="{h}" loading="lazy" decoding="async"></div>')
    headline, _sub, tag = cover_texts(meta)
    uid = hashlib.md5(f"{headline}|{tag}|{uid_salt}".encode()).hexdigest()[:8]
    kind, label = eyecatch_kind(slug, meta)
    return f'<div class="{cls} card-thumb--svg">{eyecatch_svg(headline, "", tag, uid, kind, label)}</div>'



_REL_CACHE = {}


def _rel_index(posts):
    """関連記事の選び方の下ごしらえ（語の珍しさと、本文から張られている数）。posts ごとに1回だけ作る"""
    key = id(posts)
    if key in _REL_CACHE:
        return _REL_CACHE[key]
    import math
    toks = {}
    for p in posts:
        words = set(p["slug"].lower().split("-"))
        words |= set(str(p["meta"].get("keyword", "")).lower().split())
        toks[p["slug"]] = {w for w in words if w}
    df = {}
    for ws in toks.values():
        for w in ws:
            df[w] = df.get(w, 0) + 1
    n = len(posts)
    idf = {w: math.log((n + 1) / (c + 0.5)) for w, c in df.items()}
    inbound = {p["slug"]: 0 for p in posts}
    for p in posts:
        for s in set(re.findall(r'href="/media/([a-z0-9-]+)/"', p["body"])):
            if s in inbound and s != p["slug"]:
                inbound[s] += 1
    _REL_CACHE[key] = (toks, idf, inbound)
    return _REL_CACHE[key]


def related_picks(current_slug, posts, k=3):
    """関連記事: 主題の近い順（2026-11-20 自社AIO。前は同カテゴリの最新3件で、テーマの離れた新着へ送っていた）。
    点数 = 共通する語（slug と keyword:）の珍しさの合計 ＋ 本文から張られている数（柱ほど高い）＋ 同カテゴリ。同点は新しい順"""
    import math
    toks, idf, inbound = _rel_index(posts)
    current = next(p for p in posts if p["slug"] == current_slug)
    cur = toks[current_slug]
    scored = []
    for p in posts:
        if p["slug"] == current_slug:
            continue
        shared = cur & toks[p["slug"]]
        score = sum(idf[w] for w in shared)
        score += 0.4 * math.log1p(inbound[p["slug"]])
        if p["meta"]["category"] == current["meta"]["category"]:
            score += 0.8
        scored.append((score, p["meta"]["date"], p))
    scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
    return [p for _, _, p in scored[:k]]


def related_cards(current_slug, posts) -> str:
    """関連記事のカード3枚（選び方は related_picks）"""
    picks = related_picks(current_slug, posts)
    cards = []
    for p in picks:
        m = p["meta"]
        cards.append(
            f'            <a href="/media/{p["slug"]}/" class="rel-card">\n'
            f'                {card_thumb(m, slug=p["slug"])}\n'
            f'                <div class="rel-card__date">{m["date"].replace("-", ".")}</div>\n'
            f'                <div class="rel-card__ttl">{html.escape(m["title"])}</div>\n'
            "            </a>"
        )
    return "\n".join(cards)


def extract_faq(body_md: str):
    """本文mdの「## よくある質問」配下の ### Q. 〜 と回答を(質問, 回答)で返す。"""
    faqs = []
    lines = body_md.splitlines()
    in_faq = False
    q = None
    ans = []
    in_code = False
    for line in lines:
        if line.lstrip().startswith("```"):  # コードの囲みの中の「## 」を見出しと数えない
            in_code = not in_code
            continue
        if in_code:
            continue
        if line.startswith("## "):
            in_faq = "よくある質問" in line
            if q:
                faqs.append((q, " ".join(ans).strip())); q, ans = None, []
            continue
        if not in_faq:
            continue
        if line.startswith("### "):
            if q:
                faqs.append((q, " ".join(ans).strip())); ans = []
            q = re.sub(r"^###\s*(Q\.?\s*)?", "", line).strip()
        elif q is not None and line.strip():
            ans.append(line.strip())
    if q:
        faqs.append((q, " ".join(ans).strip()))
    return [(q, a) for q, a in faqs if q and a]


def build_jsonld(post) -> str:
    """記事ページ用のJSON-LD（Article / FAQPage / BreadcrumbList）を生成する。"""
    import json as _json
    meta = post["meta"]
    url = f"{SITE}/media/{post['slug']}/"
    # @id はトップの Organization と同じ。記事の発行元をトップの会社情報（ロゴ・設立者・所在地）に結びつける
    publisher = {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "株式会社nito", "alternateName": "nito", "url": f"{SITE}/",
                 "logo": {"@type": "ImageObject", "url": f"{SITE}/nito-logo-black.png"}}
    author_name = meta.get("author", DEFAULT_AUTHOR)
    author_profile = AUTHORS.get(author_name, {"role": DEFAULT_AUTHOR_ROLE, "bio": DEFAULT_AUTHOR_BIO})
    author_person = {
        "@type": "Person",
        "name": author_name,
        "jobTitle": author_profile.get("role", DEFAULT_AUTHOR_ROLE),
        "description": author_profile["bio"],
        "worksFor": publisher,
    }

    article = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": meta["title"],
        "description": meta["description"],
        "datePublished": meta["date"],
        "dateModified": meta.get("modified", meta["date"]),
        "author": author_person,
        "publisher": publisher,
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "articleSection": meta["category"],
        "inLanguage": "ja",
    }
    # 検索結果のサムネイルに使う画像。無いと本文の著者の顔写真が選ばれる（2026-10-23 希一さん）
    img = og_image_url(meta, post["slug"])
    if not img.endswith("/_default.jpg"):
        article["image"] = img

    breadcrumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ホーム", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "コラム", "item": f"{SITE}/media/"},
            {"@type": "ListItem", "position": 3, "name": meta["title"]},
        ],
    }

    blocks = [article, breadcrumb]

    faqs = post.get("faqs") or []
    if faqs:
        blocks.append({
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in faqs
            ],
        })

    return "\n".join(
        f'<script type="application/ld+json">{_json.dumps(b, ensure_ascii=False)}</script>'
        for b in blocks
    )


def og_image_url(meta, slug) -> str:
    """共有時のサムネイル。front matter の image → media/images/og/<slug>.jpg（gen_og.py で生成）→ サイト既定。
    2026-09-17 まで og:image が無く、Slack/X で共有すると画像なしのカードになっていた。"""
    if meta.get("image"):
        img = meta["image"]
        return img if img.startswith("http") else SITE + img
    if (ROOT / "images" / "og" / f"{slug}.jpg").exists():
        return f"{SITE}/media/images/og/{slug}.jpg"
    return f"{SITE}/media/images/og/_default.jpg"


def build_article(post, posts, template: str) -> str:
    meta = post["meta"]
    author = meta.get("author", DEFAULT_AUTHOR)
    profile = AUTHORS.get(author, {"role": DEFAULT_AUTHOR_ROLE, "bio": DEFAULT_AUTHOR_BIO, "image": DEFAULT_AUTHOR_IMAGE})

    title_short = meta["title"][:20] + ("…" if len(meta["title"]) > 20 else "")

    out = template
    replacements = {
        "{{TITLE}}": html.escape(meta["title"]),
        "{{TITLE_SHORT}}": html.escape(title_short),
        "{{DESCRIPTION}}": html.escape(meta["description"]),
        "{{SLUG}}": post["slug"],
        "{{CATEGORY}}": html.escape(meta["category"]),
        "{{DATE}}": meta["date"].replace("-", "."),
        "{{EYECATCH}}": eyecatch_html(meta, post["slug"]),
        "{{LEAD}}": post["lead"],
        "{{TOC}}": post["toc"],
        "{{BODY}}": post["body"],
        "{{RELATED}}": related_cards(post["slug"], posts),
        "{{JSONLD}}": build_jsonld(post),
        "{{AUTHOR}}": html.escape(author),
        "{{AUTHOR_ROLE}}": html.escape(profile.get("role", DEFAULT_AUTHOR_ROLE)),
        "{{AUTHOR_BIO}}": html.escape(profile["bio"]),
        "{{AUTHOR_IMAGE}}": profile["image"],
        "{{OG_IMAGE}}": og_image_url(meta, post["slug"]),
    }
    # CTA（2026-10-17 希一さん OK）: 主題で文面と行き先を切り替える
    theme = article_cta.theme_of(meta, post["body"], post["slug"])
    body = post["body"]
    if theme == "ai_agent":
        body = article_cta.insert_mid(body, article_cta.mid_cta(meta, post["slug"]))
    elif 'class="bp-cta"' not in body:
        body = article_cta.insert_mid(body, article_cta.mid_cta_llmo(meta, post["slug"]))
    replacements["{{BODY}}"] = body
    replacements["{{BYLINE}}"] = article_cta.byline(author, profile.get("role", DEFAULT_AUTHOR_ROLE), profile["image"])
    # 比較記事は会社を探す読者なので「目的に合わせて読む」を出さない（2026-11-27 希一さん。90日で比較記事からの押下は1回）
    replacements["{{FORK}}"] = article_cta.fork(meta, post["slug"], theme) if post["toc"] and not post["slug"].endswith("-companies") else ""
    replacements["{{END_CTA}}"] = article_cta.end_cta(post["slug"], theme)
    replacements["{{RAIL}}"] = article_cta.rail(post["toc"], theme)
    for key, val in replacements.items():
        out = out.replace(key, val)
    return out


# ===== コラム一覧（/media/）の並べ方（2026-12-02 希一さん） =====
# LP から来た人に「AI検索の話か AI活用の話か」が分かるよう、最初の画面は AIO のノウハウだけにする。
# 比較記事（会社・ツールの N選）は一覧から消さず（内部リンクを減らさない）、別のタブに置く。
#   aio     … AI検索対策のノウハウ（category が AI検索対策・ブランド戦略で、題が AIO の話のもの）
#   ai      … AI活用・AIエージェント（AI検索対策に入っている ChatGPT・Gemini などの使い方・トラブルの記事もここ）
#   compare … 会社・ツールの比較（slug が -companies / -comparison、N選・N社・N製品の題）
LIST_TABS = [
    ("aio", "AI検索対策（AIO）"),
    ("ai", "AI活用・AIエージェント"),
    ("compare", "会社・ツールの比較"),
]
# 題にこの語があれば AIO の話（AI検索対策の category の中で、ツールの使い方の記事と分ける）
AIO_TITLE_RE = re.compile(
    r"AIO|LLMO|GEO|AEO|AI検索|SEO|対策|引用|サイテーション|構造化データ|E-E-A-T|llms\.txt|クローラー"
    r"|ゼロクリック|エンティティ|MEO|ビジネスプロフィール|推奨|選ばれ|自社が出|自社商品を載せ|商品を載せ"
    r"|指名検索|AI経由|ブランド|間違った情報|サーチコンソール|Search Console|Bing Webmaster|広告|出方"
)
# 題で比較記事と見なす形（事例の N選は比較でなくノウハウ）
COMPARE_TITLE_RE = re.compile(r"\d+(選|社|製品)")
# 自動の振り分けを上書きする記事（slug → aio / ai / compare）
LIST_GROUP_OVERRIDE = {
    "ai-search-engine-comparison": "aio",  # AI検索エンジンの出方の実測。会社・ツールの比較ではない
}


def list_group(p) -> str:
    slug, m = p["slug"], p["meta"]
    if slug in LIST_GROUP_OVERRIDE:
        return LIST_GROUP_OVERRIDE[slug]
    if slug.endswith("-companies") or slug.endswith("-comparison"):
        return "compare"
    title = m.get("title", "")
    if m.get("category") in ("AI検索対策", "ブランド戦略") and AIO_TITLE_RE.search(title):
        if COMPARE_TITLE_RE.search(title) and "事例" not in title:
            return "compare"
        return "aio"
    return "ai"


# アイキャッチの種類（eyecatch_svg の kind）。見るのは cover_headline（無ければ題の頭。【年月】を除き、最初の｜？。まで）
_KIND_TROUBLE = re.compile(r"原因|対処|直し方|できない|使えない|エラー|消し方|消す方法|止め方|止まる|消えた|戻し方|オフにする"
                           r"|無効化|削除する方法|英語になる|英語で答える")
_KIND_COST = re.compile(r"費用|料金|価格|相場|いくら|補助金")
_KIND_MEASURE = re.compile(r"測定|計測|確認方法|チェック|見方|診断|測り方|表示を見る")
_KIND_HOWTO = re.compile(r"やり方|始め|手順|作り方|書き方|使い方|方法|設定|進め方|入れ方|頼み方|施策|載せる|選び方|出稿|許可|FAQ")
_KIND_BIZ = re.compile(r"導入|社内|管理者|法人|会社|企業|ガイドライン|漏洩|シャドーAI|事例|業務|研修|ライセンス|Enterprise"
                       r"|Business|Team|チーム|割り当て|定着|稟議|請求書|領収書|インボイス|契約")
_KIND_BASICS = re.compile(r"とは|意味|読み方|違い")
# 媒体・道具ごとの対策（HubSpot・Studio・MEO・ChatGPT・Gemini・AIモードなど）
_KIND_PLATFORM = re.compile(r"HubSpot|Studio|WordPress|WP|MEO|Gemini|ChatGPT|AIモード|Bing|ビジネスプロフィール|Perplexity"
                            r"|AI Overview|構造化データ|llms|クローラー")
# 自動の判定を上書きする記事（slug → kind）
EYECATCH_KIND_OVERRIDE = {}


# 前後の記事で同じイラストが続かないように（2026-12-02 希一さん「前後で出した記事が同じイラストだと似ている感じになる。
# 時系列順にイラストがずれるように」）。種類ごとに複数のイラスト（media/images/eyecatch/<種類>.svg・<種類>-2.svg …）を持ち、
# 記事を古い順に並べて、同じ種類の中で何本目かでイラストを順に回す。背景の色も同じ順で2色を交互にする。
# 新しい記事を足しても古い記事の割り当ては変わらない（古い順に数えるため）。
_EC_ASSIGN = None
# 業種の記事の始めの絵（industry.svg=町 / -2=村 / -3=工事 / -4=街を歩く人 / -5=買い物かご）
_EC_INDUSTRY_START = {"不動産・建設": 2, "EC・通販": 4, "飲食・宿泊": 3, "医療・美容": 0, "製造・SaaS": 1,
                      "士業・金融": 3, "教育": 1, "採用・人材": 3}


def _ec_pool(kind):
    d = ROOT / "images" / "eyecatch"
    extra = sorted((f.stem for f in d.glob(f"{kind}-*.svg")), key=lambda n: int(n.rsplit("-", 1)[1]))
    return [kind] + extra


def _ec_assign_all():
    """slug → (イラスト名＋背景の色違い, label)。記事を古い順に数えて決める。1回だけ作る"""
    global _EC_ASSIGN
    if _EC_ASSIGN is None:
        rows = []
        for md in POSTS_DIR.glob("*.md"):
            meta, _ = parse_front_matter(md.read_text(encoding="utf-8"))
            if meta.get("redirect"):  # 転送済みは一覧に出ないので数えない（数えると一覧で隣の絵がそろうことがある）
                continue
            rows.append((str(meta.get("date", "")), md.stem, meta))
        # 一覧の並び（日付の新しい順、同じ日はファイル名順。build_all）のちょうど逆順で数える。順がずれると日の境目で同じ絵が並ぶ
        rows.sort(key=lambda r: r[1], reverse=True)
        rows.sort(key=lambda r: r[0])
        seen, pools, out = {}, {}, {}
        for _d, slug, meta in rows:
            kind, label = _eyecatch_kind(slug, meta)
            n = seen.get(kind, 0)
            seen[kind] = n + 1
            pool = pools.setdefault(kind, _ec_pool(kind))
            illust = pool[n % len(pool)]
            if kind == "industry":
                # 業種の記事は、同じ業種で使った絵と、1つ前の業種の記事の絵を避ける（業種のボタンで絞っても、
                # 絞らなくても同じ絵が並ばないように）。始めの絵は業種に合うもの
                used = seen.setdefault(("industry", label), set())
                start = _EC_INDUSTRY_START.get(label, 0)
                order = [pool[(start + k) % len(pool)] for k in range(len(pool))]
                prev = seen.get("industry_prev")
                illust = next((x for x in order if x not in used and x != prev),
                              next((x for x in order if x != prev), order[0]))
                used.add(illust)
                seen["industry_prev"] = illust
            out[slug] = (illust + ("-b" if n % 2 else ""), label)
        _EC_ASSIGN = out
    return _EC_ASSIGN


def eyecatch_kind(slug, meta):
    """記事のイラストと label を返す（kind, label）。kind は "compare-3" や "tool-b" の形（eyecatch_svg が読む）。
    label は業種の名前か「N選」"""
    hit = _ec_assign_all().get(slug)
    if hit:
        return hit
    kind, label = _eyecatch_kind(slug, meta)  # 記事のファイルが無いとき（試しの描画など）
    return kind, label


def _eyecatch_kind(slug, meta):
    if slug in EYECATCH_KIND_OVERRIDE:
        return EYECATCH_KIND_OVERRIDE[slug], ""
    title = meta.get("title", "")
    # アイキャッチに出す見出し（cover_headline）で決める。無い記事だけ題の頭で決める
    head = meta.get("cover_headline") or re.split(r"[｜？?。]", re.sub(r"^【[^】]*】", "", title))[0]
    group = list_group({"slug": slug, "meta": meta})
    if group == "compare":
        m = re.search(r"(\d+)(選|社|製品)", title)
        return "compare", (m.group(1) + "選") if m else ""
    ind = INDUSTRY_MAP.get(slug)
    if ind and ind != "全業種共通":
        return "industry", ind
    if _KIND_TROUBLE.search(head):
        return "trouble", ""
    if _KIND_COST.search(head):
        return "cost", ""
    if _KIND_MEASURE.search(head):
        return "measure", ""
    if group == "ai":
        return ("biz" if _KIND_BIZ.search(head) else "tool"), ""
    if _KIND_HOWTO.search(head):
        return "howto", ""
    if _KIND_BASICS.search(head):
        return "basics", ""
    if _KIND_PLATFORM.search(head):
        return "platform", ""
    return "strategy", ""


# 一覧の右側の「おすすめ記事」（2026-12-02 希一さん「AIO対策とは？や自分でできる記事を上に」）。
# LP から来た人が最初に読む AIO の基本と、自社でできる・費用の記事。並びはこの順。転送済みの slug は出さない
RECOMMENDED = [
    "aio-taisaku",
    "ai-search-first-steps",
    "free-ai-search",
    "llmo-self-check",
    "llmo-cost",
]


# AIO のノウハウの中の業種の絞り込み: slug → 業種。未登録の記事は「全業種共通」
INDUSTRY_MAP = {
    "real-estate-ai-search": "不動産・建設",
    "construction-ai-search": "不動産・建設",
    "ec-ai-search": "EC・通販",
    "clinic-ai-search": "医療・美容",
    "beauty-clinic-ai-search": "医療・美容",
    "dental-clinic-ai-search": "医療・美容",
    "restaurant-ai-search": "飲食・宿泊",
    "hotel-travel-ai-search": "飲食・宿泊",
    "cram-school-ai-search": "教育",
    "recruitment-ai-search": "採用・人材",
    "recruitment-agency-ai-search": "採用・人材",
    "manufacturing-ai-search": "製造・SaaS",
    "saas-ai-search": "製造・SaaS",
    "saas-not-cited": "製造・SaaS",
    "shigyo-ai-search": "士業・金融",
    "tax-accountant-ai-search": "士業・金融",
    "lawyer-ai-search": "士業・金融",
    "insurance-finance-ai-search": "士業・金融",
    "startup-ai-search": "全業種共通",
}
# 業種ボタンの表示順（存在するものだけ出す）
INDUSTRY_ORDER = [
    "全業種共通", "不動産・建設", "EC・通販", "医療・美容", "飲食・宿泊",
    "教育", "採用・人材", "製造・SaaS", "士業・金融",
]


def build_list(posts, template: str) -> str:
    groups = {p["slug"]: list_group(p) for p in posts}

    tabs = []
    for i, (key, label) in enumerate(LIST_TABS):
        active = ' class="is-active"' if i == 0 else ""
        tabs.append(f'        <a href="#{key}" data-tab="{key}"{active}>{html.escape(label)}</a>')

    present = set(INDUSTRY_MAP.get(s, "全業種共通") for s, g in groups.items() if g == "aio")
    links = ['        <a href="#" data-ind="all" class="is-active">すべて</a>']
    for ind in INDUSTRY_ORDER:
        if ind in present:
            links.append(f'        <a href="#" data-ind="{html.escape(ind)}">{html.escape(ind)}</a>')

    labels = {"aio": "AI検索対策", "compare": "比較"}
    cards = []
    for p in posts:
        m = p["meta"]
        g = groups[p["slug"]]
        ind = INDUSTRY_MAP.get(p["slug"], "全業種共通") if g == "aio" else ""
        label = labels.get(g) or (m["category"] if m["category"] in ("AI活用", "AIエージェント") else "AI活用")
        cards.append(
            f'        <a href="/media/{p["slug"]}/" class="rel-card" data-tab="{g}" data-ind="{html.escape(ind)}">\n'
            f'            {card_thumb(m, slug=p["slug"])}\n'
            f'            <div class="rel-card__date">{m["date"].replace("-", ".")} ・ {html.escape(label)}</div>\n'
            f'            <div class="rel-card__ttl">{html.escape(m["title"])}</div>\n'
            "        </a>"
        )

    by_slug = {p["slug"]: p for p in posts}
    recs = []
    for slug in RECOMMENDED:
        if slug not in by_slug:
            continue
        m = by_slug[slug]["meta"]
        recs.append(
            f'            <a href="/media/{slug}/" class="rec-card">\n'
            f'                {card_thumb(m, cls="rec-card__thumb", uid_salt="rec", slug=slug)}\n'
            f'                <div class="rec-card__ttl">{html.escape(m["title"])}</div>\n'
            "            </a>"
        )

    out = template
    out = out.replace("{{RECOMMENDED}}", "\n".join(recs))
    out = out.replace("{{TABS}}", "\n".join(tabs))
    out = out.replace("{{CATEGORIES}}", "\n".join(links))
    out = out.replace("{{POSTS}}", "\n".join(cards))
    return out


def update_top_page(posts):
    """トップページの COLUMN マーカー間に最新3記事を挿入する（0件なら空にする）"""
    top = ROOT.parent / "index.html"
    if not top.exists():
        return
    s = top.read_text(encoding="utf-8")
    start_mark = "<!-- COLUMN:START 最新記事はbuild.pyが自動挿入（手で編集しない） -->"
    end_mark = "<!-- COLUMN:END -->"
    if start_mark not in s or end_mark not in s:
        return

    if posts:
        rows = []
        for p in posts[:3]:
            m = p["meta"]
            rows.append(
                f'                <a href="/media/{p["slug"]}/" class="news-row">\n'
                f'                    <span class="news-date">{m["date"].replace("-", ".")}</span>\n'
                f'                    <span class="news-cat">{html.escape(m["category"])}</span>\n'
                f'                    <span class="news-ttl">{html.escape(m["title"])}</span>\n'
                '                    <span class="news-arrow">→</span>\n'
                "                </a>"
            )
        section = (
            '\n    <div class="divider"></div>\n\n'
            '    <div class="container">\n'
            '        <!-- Column Section -->\n'
            '        <section id="column" class="section">\n'
            '            <div class="section-header ani-show-up">\n'
            '                <div class="sec-subtitle">コラム</div>\n'
            '                <h2 class="sec-title">Column</h2>\n'
            "            </div>\n"
            '            <div class="news-list ani-fade-bottom">\n'
            + "\n".join(rows) + "\n"
            "            </div>\n"
            '            <p class="news-more"><a href="/media/" class="btn-more">コラム一覧へ</a></p>\n'
            "        </section>\n"
            "    </div>\n    "
        )
    else:
        section = "\n    "

    before = s[: s.index(start_mark) + len(start_mark)]
    after = s[s.index(end_mark):]
    top.write_text(before + section + after, encoding="utf-8")
    print(f"✔ index.html （トップのコラム欄: {min(len(posts), 3)}件）")


SITE = "https://nito-0210.com"
# サイトマップに含める固定ページ（トップ・サービス・コラム一覧・問い合わせ・プライバシー）
STATIC_PAGES = ["/", "/ai-agent/", "/aio/", "/aio/case/taxnap/", "/media/", "/contact.html", "/privacy.html"]


def post_lastmod(p) -> str:
    """sitemap の lastmod。front matter の date と、md の最終コミット日の新しい方。
    公開後に直した記事が lastmod 固定のままだと再クロールの優先度が上がらない（2026-09-17 実測:
    9/13 に直した記事の最終クロールが 8/11 のまま）。git が無い／shallow の場合は date にフォールバック。"""
    import subprocess
    d = max(p["meta"]["date"], p["meta"].get("modified", ""))
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(POSTS_DIR / f"{p['slug']}.md")],
                             capture_output=True, text=True, timeout=10, cwd=ROOT.parent).stdout.strip()
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", out) and out > d:
            return out
    except Exception:
        pass
    return d


def generate_sitemap(posts):
    """リポジトリ直下に sitemap.xml を生成する（固定ページ＋全記事）。"""
    root = ROOT.parent
    today = date.today().isoformat()
    urls = []
    for path in STATIC_PAGES:
        urls.append((f"{SITE}{path}", today))
    for p in posts:
        urls.append((f"{SITE}/media/{p['slug']}/", post_lastmod(p)))

    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, lastmod in urls:
        lines.append(f"  <url><loc>{loc}</loc><lastmod>{lastmod}</lastmod></url>")
    lines.append("</urlset>")
    (root / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"✔ sitemap.xml （{len(urls)}URL）")


# AI感チェック（lint）: WRITING_GUIDEで禁止している表現を機械的に検出する。
# 「毎回同じ指摘」を防ぐための決定的チェック。ビルド時に必ず全記事をスキャンする。
AI_TELL_PATTERNS = [
    (r"——|――|―|─|—", "ダッシュ（——・―など）。読点や句点で文を区切る"),
    (r"いかがでした", "定型句「いかがでしたか」"),
    (r"本記事では.{0,12}(解説|紹介|まとめ)しました", "定型句「本記事では〜解説しました」"),
    (r"理由は明確です", "紋切り型「理由は明確です。」→ 地の文で書き下す"),
    (r"興味深いのは.{0,20}という点", "紋切り型「興味深いのは〜という点です」"),
    (r"これが示すのは.{0,20}ということ", "紋切り型「これが示すのは〜ということ」"),
    (r"正直に(言うと|書き|言えば)|正直なところ", "「正直に言うと」の類。前置きせず本題を書く"),
    (r"攻め筋", "「攻め筋」。言葉だけ強く中身が薄い。具体的な内容に置き換える"),
    (r"[\U0001F300-\U0001FAFF]", "絵文字"),
]


def lint_posts(md_files):
    """禁止表現を検出して警告を返す。ビルドは止めないが必ず目立たせる。"""
    warnings = []
    for f in md_files:
        text = f.read_text(encoding="utf-8")
        for lineno, line in enumerate(text.splitlines(), 1):
            for pat, desc in AI_TELL_PATTERNS:
                if re.search(pat, line):
                    snippet = line.strip()[:56]
                    warnings.append(f"  {f.name}:{lineno}  [{desc}]  {snippet}")
    return warnings


def redirect_html(to: str) -> str:
    """統合した記事の転送ページ。canonical は # を外した転送先、meta refresh は節の # 付き"""
    url = to if to.startswith("http") else SITE + to
    canon = html.escape(url.split("#")[0])
    url = html.escape(url)
    return (
        '<!DOCTYPE html>\n<html lang="ja">\n<head>\n<meta charset="UTF-8">\n'
        f'<title>移動しました</title>\n<link rel="canonical" href="{canon}">\n'
        f'<meta http-equiv="refresh" content="0; url={url}">\n'
        f'<script>location.replace("{url}");</script>\n</head>\n<body>\n'
        f'<p>この記事は <a href="{url}">{url}</a> に移動しました。</p>\n</body>\n</html>\n'
    )


def main():
    article_tpl = (TEMPLATE_DIR / "article.html").read_text(encoding="utf-8")
    list_tpl = (TEMPLATE_DIR / "list.html").read_text(encoding="utf-8")

    md_files = sorted(POSTS_DIR.glob("*.md"))

    # FAQ構造化データの欠落チェック（2026-09-24）
    # 「## よくある質問」があるのに ### が無いと extract_faq が拾えず、
    # FAQPage/Question の JSON-LD が丸ごと出ない。9/21〜9/23 に15本で起きた。
    faq_broken = []
    for f in md_files:
        text = f.read_text(encoding="utf-8")
        m = re.search(r"^## .*よくある質問.*$", text, flags=re.M)
        if not m:
            continue
        block = text[m.end():]
        nxt = re.search(r"^## ", block, flags=re.M)
        block = block[: nxt.start()] if nxt else block
        if not re.search(r"^### ", block, flags=re.M):
            bold = len(re.findall(r"^\*\*.+\*\*$", block, flags=re.M))
            faq_broken.append(f"  {f.name}: よくある質問に ### が1つも無い"
                              + (f"（太字の行が{bold}件。### に直す）" if bold else ""))
    if faq_broken:
        print("=" * 60)
        print("⚠ FAQ構造化データが出ません（質問は ### で書く）")
        for w in faq_broken:
            print(w)
        print("=" * 60)
        print("")

    # AI感チェック（禁止表現の機械検出）
    lint_warnings = lint_posts(md_files)
    if lint_warnings:
        print("=" * 60)
        print("⚠ AI感チェック: 禁止表現が見つかりました（WRITING_GUIDE参照）")
        for w in lint_warnings:
            print(w)
        print("=" * 60)
        print("")

    posts = []
    errors = []
    redirects = []  # (slug, 転送先)。front matter に redirect: を書いた記事（2026-10-02）
    for f in md_files:
        try:
            meta, body_md = parse_front_matter(f.read_text(encoding="utf-8"))
            date.fromisoformat(meta["date"])  # 形式チェック
        except ValueError as e:
            errors.append(f"{f.name}: {e}")
            continue
        # 統合した記事は転送ページだけを出す。一覧・トップ・sitemap・関連記事には載せない。
        # GitHub Pages は 301 が使えないので canonical＋meta refresh で転送する
        if meta.get("redirect"):
            redirects.append((f.stem, meta["redirect"]))
            continue
        data = load_post_data(f.stem)
        if data:
            body_md = render_data_blocks(body_md, data)
            # 構造化データと sitemap の更新日は「内容が最後に変わった日」。毎朝の確認日では動かさない
            lc = data.get("last_changed", {}).get("date", "")
            if lc > meta["date"]:
                meta["modified"] = lc
        faqs = extract_faq(body_md)
        body_md = convert_takeaways_blocks(body_md)
        body_md = convert_point_blocks(body_md)
        body_md = convert_linkcard_blocks(body_md)
        body_html = markdown.markdown(body_md, extensions=["tables", "sane_lists", "fenced_code"])
        body_html = expand_blogparts(body_html)
        body_html = stack_tables(body_html)
        body_html = even_tables(body_html)
        body_html, toc = add_heading_ids_and_toc(body_html)
        body_html = company_cards(body_html, f.stem)
        lead, body_html = split_lead(body_html)
        posts.append({
            "slug": f.stem,
            "meta": meta,
            "lead": lead,
            "toc": toc,
            "body": body_html,
            "faqs": faqs,
        })

    if errors:
        print("エラーのあった記事（スキップ）:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)

    # 新しい順
    posts.sort(key=lambda p: p["meta"]["date"], reverse=True)

    # CSS のキャッシュ破り: media.css の内容ハッシュを ?v= に付ける。
    # 2026-09-17 実測: Cloudflare が media.css を max-age=14400 で保持し、テンプレート更新後も
    # 最大4時間古い CSS が配られた（HTML は新しいのに見た目が変わらない）。URL を変えれば即反映される。
    css_ver = hashlib.sha1((ROOT / "_template" / "media.css").read_bytes()).hexdigest()[:8]
    def bust(html_text: str) -> str:
        return html_text.replace('/media/_template/media.css"', f'/media/_template/media.css?v={css_ver}"')

    # noindex: true の記事（2026-12-04 希一さん。表示がずっとほぼ0の記事を検索から外す）:
    # ページは残して robots noindex を付け、一覧・トップ・sitemap・ほかの記事の関連記事には載せない。
    # 本文中のリンクは残るので follow にする。戻すときは front matter の1行を消すだけ
    hidden = {p["slug"] for p in posts if p["meta"].get("noindex", "").lower() == "true"}
    all_posts = posts
    posts = [p for p in all_posts if p["slug"] not in hidden]

    for p in all_posts:
        out_dir = ROOT / p["slug"]
        out_dir.mkdir(exist_ok=True)
        page = bust(build_article(p, posts if p["slug"] not in hidden else all_posts, article_tpl))
        if p["slug"] in hidden:
            page = page.replace('<meta name="viewport"', '<meta name="robots" content="noindex, follow">\n    <meta name="viewport"', 1)
        (out_dir / "index.html").write_text(page, encoding="utf-8")
        print(f"✔ media/{p['slug']}/index.html" + ("（noindex）" if p["slug"] in hidden else ""))

    (ROOT / "index.html").write_text(bust(build_list(posts, list_tpl)), encoding="utf-8")
    print("✔ media/index.html （一覧）")

    for slug, to in redirects:
        out_dir = ROOT / slug
        out_dir.mkdir(exist_ok=True)
        (out_dir / "index.html").write_text(redirect_html(to), encoding="utf-8")
        print(f"✔ media/{slug}/index.html （転送 → {to}）")

    update_top_page(posts)
    generate_sitemap(posts)

    # mdが削除された記事のディレクトリを掃除（非公開化に対応）
    keep = {p["slug"] for p in all_posts} | {s for s, _ in redirects} | {"_template", "posts", "images"}
    for d in ROOT.iterdir():
        if d.is_dir() and d.name not in keep and (d / "index.html").exists():
            import shutil
            shutil.rmtree(d)
            print(f"✘ media/{d.name}/ を削除（対応するmdなし）")

    print(f"\n完了: {len(posts)}記事（noindex {len(hidden)}本は別）")

    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
