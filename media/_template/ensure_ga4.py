#!/usr/bin/env python3
"""サイト内の全HTMLにGA4スニペットが入っているか確認し、無ければ<head>直後に差し込む。
冪等（既に入っていればスキップ）。静的サイトに「全ページ共通GA4」を近似的に実現する。
あわせて、LP など CLARITY_PAGES のページにだけ Microsoft Clarity（ヒートマップ）を GA4 ブロックの直後に差し込む（記事には入れない。2026-12-11 希一さん）。
GA4 の直後に置くのは、/aio/ の build_aio_prod.py が本番 head の「GA4〜twitter:image」を引き継ぐので、次のビルドでも消えないようにするため。
Clarity プロジェクト: nito（2026-12-11 作成）。記事の CTA を見たくなったら CLARITY_PAGES か下の判定に足す

使い方: python3 media/_template/ensure_ga4.py
"""
import re
from pathlib import Path

GA_ID = "G-4LTJW13T70"
ROOT = Path(__file__).resolve().parent.parent.parent  # リポジトリ直下（nito-hp/）

SNIPPET = (
    "\n    <!-- Google Analytics 4 -->\n"
    f'    <script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>\n'
    "    <script>\n"
    "      window.dataLayer = window.dataLayer || [];\n"
    "      function gtag(){dataLayer.push(arguments);}\n"
    "      gtag('js', new Date());\n"
    f"      gtag('config', '{GA_ID}');\n"
    "    </script>"
)

CLARITY_ID = "zr97zt84iz"
# Clarity を入れるページ（ヒートマップで直す LP と入口だけ）
CLARITY_PAGES = {
    "index.html",
    "aio/index.html",
    "ai-agent/index.html",
    "contact.html",
    "media/index.html",
}
CLARITY_SNIPPET = (
    "\n    <!-- Microsoft Clarity -->\n"
    '    <script type="text/javascript">\n'
    "      (function(c,l,a,r,i,t,y){\n"
    "        c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};\n"
    '        t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;\n'
    "        y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);\n"
    f'      }})(window, document, "clarity", "script", "{CLARITY_ID}");\n'
    "    </script>"
)

# 対象外：テンプレート（プレースホルダ入り）は生成物側で処理済みなので触らない
EXCLUDE_DIRS = {".git", "node_modules"}
EXCLUDE_FILES = {"media/_template/article.html", "media/_template/list.html"}


def main():
    changed = 0
    skipped = 0
    for path in ROOT.rglob("*.html"):
        rel = path.relative_to(ROOT).as_posix()
        if any(part in EXCLUDE_DIRS for part in path.parts):
            continue
        if rel in EXCLUDE_FILES:
            continue
        html = path.read_text(encoding="utf-8")
        orig = html
        if GA_ID not in html and "<head>" in html:
            html = html.replace("<head>", "<head>" + SNIPPET, 1)
        if rel in CLARITY_PAGES and CLARITY_ID not in html and "<head>" in html:
            # GA4 ブロックの直後。GA4 が標準の形でなければ <head> 直後
            m = re.search(r"gtag\('config', '" + re.escape(GA_ID) + r"'\);\s*</script>", html)
            if m:
                html = html[: m.end()] + CLARITY_SNIPPET + html[m.end():]
            else:
                html = html.replace("<head>", "<head>" + CLARITY_SNIPPET, 1)
        if html == orig:
            skipped += 1
            continue
        path.write_text(html, encoding="utf-8")
        print(f"＋追加: {rel}")
        changed += 1
    print(f"\n完了: 追加 {changed} / 既設 {skipped}")


if __name__ == "__main__":
    main()
