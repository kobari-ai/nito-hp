---
title: 【2026年12月】GoogleビジネスプロフィールのAI対策とは？MEOへの影響・AIモード・口コミ要約
date: 2026-10-19
modified: 2026-12-26
category: AI検索対策
keyword: googleビジネスプロフィール ai
cta: llmo
description: GoogleビジネスプロフィールのAI対策を公式ヘルプで整理。MEO対策へのAI検索の影響、AIモード・Gemini・ChatGPTが店舗情報をどこから読むか、口コミ要約、Gemini連携の条件と社内で決めることまで。
cover_tag: 店舗の対策
cover_headline: ビジネスプロフィールとAI
cover_sub: MEOへの影響・AIモード・口コミ要約
---

Googleビジネスプロフィール（以下 GBP）のAI対策の中心は、業種・営業時間・属性・写真を正確に埋め、クチコミに返信し続けることです。Googleは生成AI検索向けのガイドで、ビジネスプロフィールを使うとAIの回答にも表示されやすくなると書いており、MEOで整えた情報はAI検索でも土台になります。

ChatGPTやPerplexityはGoogleマップとは別の提供元も使います。この記事は2026年12月10日確認の各社ヘルプをもとに、**AIが店舗情報を使う場面とMEOへの影響、AIごとの情報源、会社として決定すること**を整理します。GBPの対策も外部に任せるかは、nitoの計測をもとに目安を示します。

:::takeaways
- Googleの生成AI検索向けのガイドは、AI向けの特別なファイルやマークアップは不要とし、**ビジネスプロフィールを使うとAIの回答にも表示されやすくなる**と書いている
- GeminiアプリとGoogleマップのマップに相談はGoogleマップの情報を使う。**ChatGPTは近くの店の一覧に第三者の提供元を使う**ため、MEOだけではAI検索の全部に備えられない
- マップのクチコミの要約はクチコミから作成され、店舗側は書き換えられない。GeminiからGBPを管理する機能は、**オーナー確認済みのプロフィールを1つだけ持つ個人のGoogleアカウント**が条件
- nitoの計測では、AIにAIO対策の支援会社を聞いたとき、GBPかMEOの語が出た回答は**工務店で82％、BtoBのSaaS企業・人材紹介・M&A仲介では0％**だった
:::

## AIは店舗情報をどこで使う？

日本でGBPの情報がAIの回答に入りうる場面は、検索のAIモードとAIによる概要・マップの場所のヒント・クチコミの要約・マップに相談の4つです。「駅の近くで個室のある居酒屋」「土曜に診てもらえる歯医者」のような相談は、検索窓にもマップにも入力されます。Googleのヘルプとブログを並べると、それぞれの場面でAIが使う情報は次のとおりです。

<figure class="post-figure"><img src="/media/images/gbp-ai-search/01_fig_where.png" alt="AIが店舗情報を使う4つの場面の図。検索のAIモード、マップの場所のヒント、クチコミの要約、マップに相談" loading="lazy"></figure>

| 場面 | AIが使う情報 | 日本での提供 |
|---|---|---|
| 検索のAIモードとAIによる概要 | 検索の索引のページと、GBP・Merchant Centerなどのビジネスの情報 | AIモードは[2025年9月に日本語で提供開始](https://blog.google/intl/ja-jp/products/explore-get-answers/ai-mode-search/) |
| マップの場所のヒントと質問 | ヒントはクチコミとオンライン上の情報、質問は場所に関する情報 | 2026年2月13日の発表で日本のAndroidとiOSに |
| マップのクチコミの要約 | ユーザーのクチコミ | 同じ発表で日本のAndroidとiOSに |
| マップに相談 | Googleマップの最新情報 | 2026年8月7日から数週間かけて順に |

マップの場所のヒントは、Google Japan Blogの[2026年2月13日の記事](https://blog.google/intl/ja-jp/products/explore-get-answers/maps-gemini-tips/)が紹介した機能です。レストランやホテルのページを下にスクロールすると、クチコミやオンラインの情報をGeminiが分析した予約方法や駐車のコツが出ます。同じ記事はお店のページで「無料駐車場はありますか？」と尋ねる使い方と、Geminiによるクチコミの要約も日本で使えるとしています。

<figure class="post-figure"><img src="/media/images/gbp-ai-search/02_blog_maps_tips.png" alt="Google Japan Blog の Gemini で Google マップの場所の詳細を確認する節" loading="lazy"><figcaption>GeminiでGoogleマップの場所の詳細を確認する（Google Japan Blog）</figcaption></figure>

AIモードの回答にGoogle上の店舗情報がどれだけ使われているかを、Googleは公表していません。第三者の調査ではGMO TECHが[2026年8月6日に公表した結果](https://prtimes.jp/main/html/rd/p/000005478.000000136.html)があります。2026年5月から7月の4時点について、AIモードの日本語のローカル検索21業種・約10万9,500クエリの延べ約44万回答を、Ahrefs Brand Radarのデータで調べたものです。**約7割の回答でGoogle上の店舗カードを参照したとみられ、参照情報に占める店舗カードの割合は5月の38.0％から7月の48.8％に増えました**。店舗カードにはGBPのほか、公式サイトなどの情報も入ります。業種の差は大きく、7月4日時点で引用に占める店舗情報の割合は居酒屋が87.5％、フィットネスが9.8％でした。

利用者の側から見たマップのGeminiの使い方と設定は、[GoogleマップのGeminiの記事](/media/google-maps-gemini/)にまとめています。

## MEO対策はAI検索でどう変わる？

MEOで整えてきた情報はAI検索が広がっても使われ続けます。変わったのは地図の一覧での順位より、**条件に合う候補としてAIの回答に名前が挙がるか**が問われるようになった点です。

### 店の探し方の変化

Google Japan Blogは、AIモードが特に役立つ場面に地域のおすすめ探しを挙げ、初期の利用者は従来の検索の2〜3倍の長さの質問をしていたと書いています。AIモードは長い質問を小さな検索に分けて調べ、まとめて回答します。マップに相談の紹介でも「今夜使える照明付きの公営テニスコートを探して」のような条件つきの質問が例でした。短い語で検索して地図の一覧から選ぶ流れが、条件を並べてAIに相談し数件の候補を文章で受け取る流れに置き換わりつつあります。

### 影響を受ける検索と受けにくい検索

店名で調べる検索や、地図アプリで近くの店を探してルートを見る使い方は、AIの回答があっても大きくは変わりません。変わるのはまだ店が未定の人が「子連れで入れる」「駐車場がある」「当日予約できる」のような条件で候補を絞る場面です。どの検索がどれだけ減るかをGoogleは公表していないため、ここはnitoの見立てです。**自社の場合はGBPのパフォーマンス画面で検索語の一覧を開き、店名の語と条件の語のどちらで見られているかを先に確認しておく**と、手を入れる順番を判断しやすくなります。

### マップの順位とAIの回答の関係

GBPヘルプの「[Google のローカル検索結果のランキングを改善するヒント](https://support.google.com/business/answer/7091?hl=ja)」は、ローカル検索の結果を主に関連性・距離・知名度で決定すると説明しています。関連性は検索語とプロフィールが合う度合い、知名度はリンクしているサイトの数やクチコミの数などで評価されます。AIモードやマップに相談が候補の店を同じ仕組みで選んでいるかは、どのヘルプにも書かれていません。距離は店舗側では変えられないため、**手を入れられるのは関連性を左右する情報の中身と、知名度につながるクチコミ**です。

### AI検索対策の依頼でGBPも見るべき？

工務店やリフォーム会社のように地域で選ばれる業種では、AIが「AIO対策の支援会社」を回答するときにGBPやMEOを含めて語ることが多く、BtoBの業種ではほぼ出てきません。**店舗や地域で選ばれる会社はGBPも一緒に見られる支援会社を選び、BtoBの会社はGBPを対策の中心に置かなくてよい**というのが、AIの回答での語られ方から見たnitoの目安です。

nitoは自社のAI検索対策として、「〇〇におすすめのAIO対策の支援会社を教えて」の形で業種を入れた7問と、「AIO対策の会社でおすすめを教えて」のように業種を入れない3問の計10問を、ChatGPT・Gemini・GoogleのAIによる概要・AIモードの4つに毎晩1回ずつ聞いています。2026年11月11日から12月25日までの45夜分の回答で、「ビジネスプロフィール」「Googleマイビジネス」「GBP」か「MEO」の語が出た回答の割合を計測しました。支援会社の紹介文の中に出た語も含めています。以下は2026年12月26日時点の記録です。

| 質問の業種 | GBPかMEOの語が出た回答 |
|---|---|
| 工務店 | 82％（179回中146回） |
| リフォーム会社 | 73％（179回中130回） |
| 保険代理店 | 36％（179回中64回） |
| 製造業 | 1％（175回中1回） |
| 人材紹介会社・BtoBのSaaS企業・M&A仲介会社 | 0％（179回・177回・179回のいずれも0回） |

業種を入れない3問では、GBPかMEOの語が出た回答は1〜14％でした。

保険代理店はAIによる差が大きく、AIモードでは45回中31回出たのに対し、ChatGPTでは44回中4回でした。工務店を聞いた2026年12月22日のAIモードの回答は、「『〇〇市 自然素材 工務店』のような地域×強みの検索では、施工事例・施主の声・Googleビジネスプロフィール（MEO）・第三者メディアの整合性がAIの推薦基準に直結する」と書いています。これはAIの回答の中の説明で、Googleが公表した基準ではありません。

計測したのは語が出た回答の割合で、GBPを整えた会社がAIに選ばれやすくなることまでは、この数字からは言えません。**支援会社に相談する前に、自社の業種と地域でAIに同じ形の質問をして、回答にGBPやMEOが出てくるかを確認しておく**と、GBPまで任せるかを判断しやすくなります。

## AIは店舗情報をどこから取得する？

GoogleのAI機能はGoogleマップとGBPの情報が共通の土台で、ここはMEOの施策がそのまま効果がある範囲です。ChatGPTとPerplexityは別の提供元も使うため、GBPを整えただけでは同じ情報が届くとは言えません。

<figure class="post-figure"><img src="/media/images/meo-ai-search/01_fig_sources.png" alt="AIごとに店舗情報をどこから取得するかの図。GoogleのAIモードとAIによる概要、マップに相談、GeminiアプリはGoogleマップとビジネスプロフィールの情報、ChatGPTは提携する検索の提供元と第三者の提供元（Yelpなど）、Perplexityは旅行はTripadvisorと提携、店舗は説明なし" loading="lazy"></figure>

| AI | 店舗情報について公式に書いてあること | 公式に書いていないこと |
|---|---|---|
| GoogleのAIモードとAIによる概要 | GBPやMerchant Centerを使うとAIの回答に表示されやすくなる | どの項目をどう使うか |
| Googleマップのマップに相談 | Googleマップの最新情報を使って提案する | 候補の店の選び方 |
| Geminiアプリ | Googleマップの公開情報で住所・説明・評価・営業時間を確認する | 候補の店の選び方 |
| ChatGPT | 検索の提供元と組むことがある。近くの店の一覧は第三者の提供元から | 日本の店の提供元。GBPを使うか |
| Perplexity | 旅行の情報にTripadvisorのクチコミを組み込む（Tripadvisorの発表） | 一般の店舗情報の出どころ |

### Geminiアプリ

Geminiアプリのヘルプ「[Gemini アプリで場所や経路の検索をする](https://support.google.com/gemini/answer/16622866?hl=ja&co=GENIE.Platform%3DDesktop)」には、GeminiがGoogleマップの公開情報を使うとはっきり書かれています。店や施設を探すこと、場所の住所・説明・ウェブサイト・評価・営業時間を確認することができ、質問の例には「近くに本格的なメキシコ料理店はない？テーブル席があるところで。」のような条件つきの相談が並んでいました。

<figure class="post-figure"><img src="/media/images/meo-ai-search/04_help_gemini_maps.png" alt="Gemini アプリ ヘルプの場所や経路の検索のページ。Google マップの公開情報を使って場所の住所や評価、営業時間を確認できると書かれている" loading="lazy"><figcaption>Gemini アプリで場所や経路の検索をする（Gemini アプリ ヘルプ）</figcaption></figure>

nitoが2026年10月7日に、ある士業の案件で地域名をつけた質問をGeminiに10回聞いたところ、9回はGoogleマップの店舗カードで回答し、その9回は引用元のリンクが0件でした。1つの案件の実測ですが、ヘルプの記述と合っています。**Geminiに地域の店を聞かれたときは、GBPの住所・説明・営業時間がそのまま回答の材料になる**と考えて準備しておくのがおすすめです。

### ChatGPT

OpenAIのヘルプ「[Searching the web with ChatGPT](https://help.openai.com/en/articles/9237897-chatgpt-search)」は、ChatGPTの検索がほかの検索の提供元と組むことがあると書き、提供元のプライバシーポリシーとしてMicrosoftとShopifyを挙げています。位置はIPアドレスからおおよそを推定し、近くの店の一覧などを出すために信頼できる第三者の提供元へ位置を渡すことがあるとも書かれていました。レストランの予約はOpenTable・Resy・Yelpの空きを見せ、OpenTableは全世界、Resyは米国、Yelpは米国とカナダでの提供です。

ヘルプにGoogleマップやGBPの名前は出てきません。提供元の側ではYelpが2026年8月10日に、ChatGPTの地域のおすすめにYelpのクチコミ・評価・写真・事業の情報を出す連携を公表しましたが、日本の店の情報をどこから取るかには触れていません。

### ChatGPTとPerplexityに向けて追加すること

GBPの外で備えることは3つです。1つ目はヘルプがサイトを検索結果に載せる条件に挙げるOpenAIの検索用クローラー OAI-SearchBot を許可することで、robots.txtやCDNの設定で止めていないかを制作会社に確認してもらいます。2つ目は公式サイトにメニューの料金・所要時間・対応できる地域や症状・対応しない条件を書くことです。**料金は要問い合わせだけのページは、料金の条件がついた相談に回答する材料になりません**。3つ目は予約サイト・ポータルサイト・地域の紹介サイトの営業時間や電話番号をGBPと統一することです。GBPを修正する日に、外部の掲載先の一覧も一緒に見直すと手間が増えません。

業種ごとの書き方は[飲食店](/media/restaurant-ai-search/)・[クリニック](/media/clinic-ai-search/)・[歯科医院](/media/dental-clinic-ai-search/)・[建設・リフォーム](/media/construction-ai-search/)・[不動産](/media/real-estate-ai-search/)の記事にあります。

## Googleは公式に何と書いている？

Googleが公式に書いているのは、AI向けの特別な準備は不要で、GBPを使うとAIの回答に表示されやすくなるという所までです。**GBPのどの項目をAIが重く見るかは、どの公式ページにも書かれていません**。MEO業者の提案資料にはAIが重視する項目を言い切るものもあるため、書いてあることと書いていないことに分けました。

| 論点 | 公式に書いてあること | 書いていないこと |
|---|---|---|
| AI機能に出る条件 | 索引に登録され、スニペットを表示でき、検索の技術要件を満たすこと。Search Consoleで検索の生成AI機能にサイトが含まれていること | AIモードがどの店を選ぶかの基準 |
| GBPの役割 | GBPやMerchant Centerを使うと、AIの回答とその他の検索結果の両方で表示されやすくなる | GBPのどの項目をAIが重く見るか |
| 特別な準備 | AI向けのファイルやマークアップ、特別な schema.org の構造化データは不要 | 投稿の頻度とAIの関係 |
| ローカル検索の順位 | 主に関連性・距離・知名度を組み合わせて決定する | AIモードの店の並びが同じ仕組みか |
| クチコミの要約 | ユーザーのクチコミだけをもとにAIが作成する（開発者向けドキュメント） | 要約に入るクチコミの選び方 |
| 効果の計測 | 生成AIパフォーマンスレポートでAIによる概要とAIモードのクリックと表示が見られる | GBPの閲覧数のうちAI経由の内訳 |

1〜3行目はGoogle 検索セントラルの「[Google 検索の生成 AI 機能向けにウェブサイトを最適化する](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide?hl=ja)」（2026年12月9日更新）、4行目はGBPヘルプのランキングのヒント、5行目はGoogle Maps Platform の開発者向けドキュメント「[AI によるクチコミの要約](https://developers.google.com/maps/documentation/places/web-service/review-summaries?hl=ja)」によります。以前の「AI 機能とウェブサイト」のページは、2026年12月10日時点でこのガイドへ転送されています。

右の列を埋める説明は業者の経験則か推測です。**社内で予算を通すときに根拠を示せるのは、ヘルプが挙げる基本の項目のほう**です。ウェブサイト側の手入れは[AIによる概要の記事](/media/ai-overviews-guide/)の企業の対策の節で扱っています。

## Googleビジネスプロフィールで整える5つの項目

GBPヘルプは情報が充実して正確なほどローカル検索結果に出やすいと説明しています。AIが参照するかをGoogleは項目ごとに書いていないため、ローカル検索のヘルプが勧める項目から埋めていきます。

### ① ビジネスの種類とサービス

ヘルプの説明によると関連性とは、検索語とプロフィールが合う度合いのことです。ヘルプが関連性の例に挙げるのはビジネスの種類（カテゴリ）です。工務店なら注文住宅やリフォーム、クリニックなら診療の内容のように、**サービスの項目もあわせて埋めておくと、検索語とプロフィールを照らし合わせる手がかりが増えます**。

### ② 営業時間と特別営業時間

[マップに相談を紹介したブログ](https://blog.google/intl/ja-jp/products/connect-communicate/japanese-ask-maps/)の質問の例には「今夜使える」のような時刻の条件が入っています。ヘルプも特別営業時間を含めた入力を勧めており、祝日や年末年始の時間まで入れておけば、時間の条件がついた相談にも回答できる情報がそろいます。

### ③ 属性とメニュー

駐車場やWi-Fiの有無などの属性は、ヘルプが入力を勧める項目です。マップの場所への質問の例も「テラス席はありますか？」「無料駐車場はありますか？」でした。**来店前に聞かれそうな条件は属性の項目でも入れておきます**。属性に無い条件は説明文やサービスの項目に文で書いておくと、相談の言葉と照らし合わせられる材料が増えます。飲食店ならメニューの項目も使えるため、料理名と価格まで入れておくのがおすすめです。

### ④ 説明文

説明文はAIに候補を書かせることもできます。GBPヘルプの「[ビジネス プロフィールの説明を管理する](https://support.google.com/business/answer/13682007?hl=ja)」では、プロフィールやウェブサイトの情報をもとに候補が出る手順を次のように案内しています。

1. ビジネス プロフィールに移動する
2. ［プロフィールを編集］を押す
3. ［説明］の横の編集アイコンを押す
4. ［説明の候補を見る］を押す
5. 候補を確認して［使用］を押し、修正してから［保存］を押す

<figure class="post-figure post-figure--sp"><img src="/media/images/gbp-ai-search/04_help_description_sp.png" alt="ビジネス プロフィールのヘルプの AI を活用してビジネスの説明を生成する手順" loading="lazy"><figcaption>AI を活用してビジネスの説明を生成する手順（ビジネス プロフィール ヘルプ）</figcaption></figure>

この手順はヘルプの記載によるもので、nitoは実際の画面では検証していません。ヘルプは一部の地域と言語だけの機能とし、生成された文が正確か確認するよう求めています。変更の反映は通常10分ほどですが、30営業日ほどかかる場合もあるとのことです。書く中身は別のヘルプ「[Google マップに表示されるビジネスの概要について](https://support.google.com/business/answer/6088158?hl=ja)」の案内どおり、価格やセールではなく商品やサービスと他にない特長にします。

### ⑤ 写真と動画

ランキングのヘルプは写真や動画で商品やサービスを紹介するよう勧めています。外観・店内・メニュー・駐車場の写真があれば、AIの回答から店のページを開いた人が来店前に確認できます。後で触れるGeminiのビジネス ノートブックも、店の外観などの写真を追加することを提案の例に挙げています。

## クチコミはAIにどう要約される？

マップのクチコミの要約はユーザーのクチコミだけから作成され、店舗側は書き換えられません。マップで店を短く紹介する文も、店舗側が書いたものとは限りません。GBPヘルプの「Google マップに表示されるビジネスの概要について」は、マップの概要を説明・編集者による概要・クチコミ抜粋の3種類に分けています。

**編集者による概要は店舗側で編集できず、プレイス トピックやクチコミ抜粋はクチコミから作成されます**。Geminiによるクチコミの要約も、Google Maps Platform の開発者向けドキュメントではユーザーのクチコミだけをもとにした要約で、「Gemini で要約」と表示されます。概要が無関係な場所に結びついている場合や、提供していないサービスに触れている場合は、マップアプリの［概要を報告］から報告できます。

<figure class="post-figure"><img src="/media/images/gbp-ai-search/05_help_overview.png" alt="ビジネス プロフィールのヘルプのビジネスの概要のページ。ビジネスの説明と編集者による概要の説明" loading="lazy"><figcaption>ビジネスの概要の種類（ビジネス プロフィール ヘルプ）</figcaption></figure>

### 返信と依頼の仕方

ランキングのヘルプによると、好意的なクチコミや有用な返信があるとビジネスが目に留まりやすくなります。要約を変えられるのはクチコミの中身だけなので、**来店した人に具体的な体験を書いてもらう依頼と、全件への返信**が店舗側の打てる手です。返信は来店前にクチコミを参照する人に向けた、駐車場の場所や予約の方法のような補足の置き場で、AIの回答に入れたい事実は属性や説明に書きます。クチコミを頼むリンクやQRコードの作成方法は、GBPヘルプの「[リンクまたは QR コードを作成してクチコミをリクエストする](https://support.google.com/business/answer/16816815?hl=ja)」にあります。

### やってはいけない依頼

Googleマップの「[禁止または制限されているコンテンツ](https://support.google.com/contributionpolicy/answer/7400114?hl=ja)」は、割引や無料の商品と引き換えにクチコミを頼む行為を禁じています。否定的なクチコミの投稿を妨げることや、肯定的なクチコミだけを選んで募ることも禁止です。一方、特典をつけずに実体験の投稿を促すことは認められています。

<figure class="post-figure"><img src="/media/images/gbp-ai-search/06_policy_reviews.png" alt="マップのユーザー投稿コンテンツのポリシーの虚偽のエンゲージメントの節" loading="lazy"><figcaption>虚偽のエンゲージメントの禁止（マップのユーザー投稿コンテンツのポリシー）</figcaption></figure>

## GeminiにGBPをつなぐと何ができる？

GeminiのウェブアプリにGBPを接続すると、営業時間の更新やクチコミへの返信の下書きをGeminiで進められます。2026年6月10日、GoogleはGeminiアプリにGBPを接続する機能を[公式ブログ](https://blog.google/innovation-and-ai/products/gemini-app/gemini-features-for-businesses/)で発表しました。GBPヘルプの「[Google ビジネス プロフィールを Gemini ウェブアプリで管理する](https://support.google.com/business/answer/17142585?hl=ja&co=GENIE.Platform%3DDesktop)」によると、接続するとGeminiで次の作業ができます。

- 営業時間・連絡先・予約などのリンク・属性の更新
- クチコミへの返信の下書きと投稿の作成
- クチコミの要約とフィードバックのテーマの整理
- パフォーマンスの指標・検索キーワードの確認

接続するとビジネス ノートブックも作成でき、不足している情報の更新や写真の追加をGeminiが提案します。

### 接続の条件と会社への影響

会社でGBPを持つときの運用に、条件の多くが直接かかわります。

| ヘルプの条件 | 会社で起きること |
|---|---|
| オーナー確認済みのGBPを1つだけ所有・管理している | 複数の店舗を持つアカウントでは使えない。複数社を受け持つ代理店の担当者も同じ |
| GBPにつながった個人のGoogleアカウントでログインする | 仕事用・学校用のアカウントは不可。会社のプロフィールを社員個人のアカウントで扱うことになる |
| 18歳以上で、Geminiの［履歴］がオン | Geminiの会話が保存される設定が前提 |
| Geminiのウェブアプリが使える地域 | 日本の店舗も対象 |
| gemini.google.com だけで使える | スマホのGeminiアプリでは使えない。スマホでもブラウザで gemini.google.com を開けば使える |

<figure class="post-figure"><img src="/media/images/gbp-ai-search/07_help_gemini_req.png" alt="ビジネス プロフィールのヘルプの Gemini ウェブアプリで管理するための必要なもの。プロフィールを1つのみ所有または管理していることなど" loading="lazy"><figcaption>Gemini でビジネス プロフィールを管理するのに必要なもの（ビジネス プロフィール ヘルプ）</figcaption></figure>

**最初の判断は、会社のプロフィールを社員個人のGoogleアカウントに結びつけてよいか**です。GBPヘルプの「[ビジネス プロフィールのオーナーと管理者を管理する](https://support.google.com/business/answer/3403100?hl=ja)」では、オーナーはユーザーの追加と削除やプロフィールの削除までできます。管理者はそれ以外の編集はほぼ同じようにできるため、Geminiを使う担当者を管理者にとどめ、オーナーは経営者が持つ分け方もあります。担当者が辞めるときに権限を外す手順は、接続の前に決定しておきましょう。

## AIモードの自動通話は日本で使える？

2026年12月10日時点で、AIモードが店に電話して確認する自動通話を日本で使えるという記載はありません。Google 検索ヘルプの「[AI モードを使用してローカルの在庫状況と価格を確認する](https://support.google.com/websearch/answer/17104441?hl=ja&co=GENIE.Platform%3DDesktop)」によると、店のウェブサイトに予約枠や在庫が載っていない場合、AIモードは利用者の代わりに店へ電話して確認します。GBPヘルプの「[Google からビジネスへの自動通話またはテキスト メッセージについて](https://support.google.com/business/answer/7690269?hl=ja)」はこの通話を一部の地域と言語に限った提供とし、地域として挙げているのは米国（インディアナ州など5州を除く州）です。

自動通話を受けるかどうかは、GBPの詳細設定で選択できます。GBPヘルプの「[プロフィールの詳細設定を管理する](https://support.google.com/business/answer/10737668?hl=ja)」では、その他アイコンから［ビジネス プロフィールの設定］の［詳細設定］に進むと、自動通話とテキスト メッセージの許可・拒否と、ほかのGoogleのサービスとのデータ共有を切り替えられます。

<figure class="post-figure"><img src="/media/images/gbp-ai-search/08_help_settings.png" alt="ビジネス プロフィールのヘルプの詳細設定の使用可能な設定。Google からの自動通話とテキスト メッセージなど" loading="lazy"><figcaption>使用可能な詳細設定（ビジネス プロフィール ヘルプ）</figcaption></figure>

## 社内で決定すること

GBPそのものは無料ですが、GBPヘルプの「[サードパーティと連携してビジネス プロフィールを管理するためのヒント](https://support.google.com/business/answer/7163406?hl=ja)」によると、管理を外部に頼む場合は多くが有料です。費用をかける前に、次の6つを社内で決定しておくと、業者の提案を比べやすくなります。

<figure class="post-figure"><img src="/media/images/gbp-ai-search/09_fig_decide.png" alt="社内で決定する6つのことの図。誰のアカウントで持つか、Geminiに接続するか、誰が情報を修正するか、クチコミの頼み方、自動通話を受けるか、何で計測するか" loading="lazy"></figure>

| 決定すること | 決定する人の例 | 根拠になる公式ページ |
|---|---|---|
| メインのオーナーを誰のアカウントにするか | 経営者 | オーナーと管理者の役割 |
| Geminiに接続するか | 経営者とマーケ担当 | Gemini ウェブアプリで管理する |
| 営業時間・属性・写真を誰が修正するか | 店舗の責任者 | ランキングのヒント |
| クチコミの頼み方と返信のルール | マーケ担当 | 投稿のポリシー |
| 自動通話を許可するか | 店舗の責任者 | 詳細設定 |
| 何で効果を計測するか | マーケ担当 | パフォーマンス・Search Console |

### 効果の計測方法

GBPヘルプの「[ビジネス プロフィールのパフォーマンスとインサイトを確認する](https://support.google.com/business/answer/9918094?hl=ja)」では、検索とマップでのプロフィールの閲覧数・クリック数などが見られます。[Googleアナリティクスにつなぐ](https://support.google.com/analytics/answer/16930347?hl=ja)こともできますが、どちらのヘルプにもAIモードから見られた分を分ける項目の説明はありません。サイト側はSearch Consoleの[生成AIパフォーマンスレポート](https://support.google.com/webmasters/answer/16984139?hl=ja)で、AIによる概要とAIモードでサイトへのリンクが表示された回数を確認できます。Geminiアプリの分はこのレポートに含まれません。

| 見るもの | どこで見るか | 頻度の目安 |
|---|---|---|
| プロフィールの閲覧数・通話・ルート | GBPのパフォーマンス | 月1回 |
| AIによる概要・AIモードでのサイトの表示 | Search Consoleの生成AIパフォーマンスレポート | 月1回 |
| AIの回答に名前が挙がるか | AIモード・マップに相談・Gemini・ChatGPTに同じ質問 | 月1回 |
| 外部の掲載先の情報が一致しているか | 予約サイト・ポータルの店舗ページ | 情報を変えた日 |

**AI経由の数字が取れない部分は、自社の条件でAIに質問し、名前が挙がるかを日付つきで記録する**のが現実的な計測方法です。質問は地域名と業種だけのもの・自社の強みの条件を追加したもの・店名を入れてどんな店かを聞くものの3つを用意し、都道府県でなく市区町村名や駅名を入れて毎月同じ文面で聞くと、回答の変化を追えます。地域がずれるときは市区町村や郵便番号を質問に入れるよう、ChatGPTのヘルプも案内しています。

GBPの外の情報まで含めて、AIの回答での紹介のされ方を計測し、公式サイトや外部の掲載先を修正する仕事は、nitoが[AIO対策・LLMO対策のコンサルティングと実行支援](/aio/)として請けています。あるSaaS企業の支援では、狙った質問の1つで3か月のうちにAIの回答で名前が挙がる割合が10％から45％になりました。

## 失敗しやすい例

AI対策のつもりで、GBPのガイドラインやポリシーに触れてしまう例を3つ挙げました。

### ビジネス名に地域名やサービス名を追加する

「[Google に掲載するビジネス情報のガイドライン](https://support.google.com/business/answer/3038177?hl=ja)」は、ビジネス名に看板や書類で使っている実際の名称を使うよう求めています。不要な情報を名前に入れると、プロフィールが停止される場合もあるため注意が必要です。業種を突然大きく変えるのも避けたい操作です。Googleは[2025年5月27日の発表](https://blog.google/intl/ja-jp/products/explore-get-answers/google-business-profiles-ai-fake-reviews/)で、カテゴリが突然カフェから配管工に変わるような不審な編集をGeminiで見分けているとしました。

### 業者を同時に何社も入れる

業者と組むなら一度に1社ずつ検証するのが、GBPヘルプの勧める進め方です。同じヘルプはGoogleでの上位表示を保証する業者や、Googleの社員を名乗る業者を注意すべき兆候に挙げています。ヘルプはAIモードに触れていませんが、AIモードで必ず上位に出すという約束も根拠を示せない点は同じです。

### サイトとGBPで情報が食い違う

GBPヘルプの「[Google がビジネス プロフィールとローカル検索結果の情報を入手する方法と、それらの用途](https://support.google.com/business/answer/2721884?hl=ja)」は、プロフィールの情報源に公式サイトなどの公開情報と、第三者がライセンスを持つデータを挙げています。Googleは自分のプロフィール以外からも店の情報を集めているため、営業時間や料金がサイトとGBPで違うと、どちらが正しいか利用者には判断できません。片方を修正したら、もう片方も同じ日に修正します。

## よくある質問

### MEO業者のAI対策プランは続けるべきですか？

業者が実際に何をしているかで判断します。営業時間や属性の更新、写真の追加、クチコミへの返信、外部の掲載先の点検をしているなら、AI検索の土台を整える作業でもあります。GBPヘルプは業者に頼む場合も月に1度は成果を確認するよう勧めており、月次の報告が地図の順位だけでプロフィールの中身が何か月も変わっていない契約は見直しの対象です。

### GeminiはGoogleマップのクチコミを参照しますか？

Geminiアプリのヘルプは、Googleマップの公開情報で場所の評価や営業時間を確認できると書いていますが、クチコミの本文を回答にどう使うかは書いていません。GeminiとGoogleマップがつながっていても、Geminiからクチコミを追加することはできません。

## 出典

いずれも2026年10月19日に取得し、「最適化する」のガイド、Gemini ウェブアプリで管理する、自動通話、情報を入手する方法、Geminiアプリの場所の検索、OpenAIのヘルプ、生成AIパフォーマンスレポートは2026年12月10日に再確認しました。

- Google 検索セントラル「[Google 検索の生成 AI 機能向けにウェブサイトを最適化する](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide?hl=ja)」（2026年12月9日更新）
- Search Console ヘルプ「[生成 AI パフォーマンス レポート（検索）](https://support.google.com/webmasters/answer/16984139?hl=ja)」
- Google ビジネス プロフィール ヘルプ
  - 「[Google のローカル検索結果のランキングを改善するヒント](https://support.google.com/business/answer/7091?hl=ja)」
  - 「[Google マップに表示されるビジネスの概要について](https://support.google.com/business/answer/6088158?hl=ja)」
  - 「[ビジネス プロフィールの説明を管理する](https://support.google.com/business/answer/13682007?hl=ja)」
  - 「[Google ビジネス プロフィールを Gemini ウェブアプリで管理する](https://support.google.com/business/answer/17142585?hl=ja&co=GENIE.Platform%3DDesktop)」
  - 「[ビジネス プロフィールのオーナーと管理者を管理する](https://support.google.com/business/answer/3403100?hl=ja)」
  - 「[プロフィールの詳細設定を管理する](https://support.google.com/business/answer/10737668?hl=ja)」
  - 「[Google からビジネスへの自動通話またはテキスト メッセージについて](https://support.google.com/business/answer/7690269?hl=ja)」
  - 「[リンクまたは QR コードを作成してクチコミをリクエストする](https://support.google.com/business/answer/16816815?hl=ja)」
  - 「[ビジネス プロフィールのパフォーマンスとインサイトを確認する](https://support.google.com/business/answer/9918094?hl=ja)」
  - 「[サードパーティと連携してビジネス プロフィールを管理するためのヒント](https://support.google.com/business/answer/7163406?hl=ja)」
  - 「[Google に掲載するビジネス情報のガイドライン](https://support.google.com/business/answer/3038177?hl=ja)」
  - 「[Google がビジネス プロフィールとローカル検索結果の情報を入手する方法と、それらの用途](https://support.google.com/business/answer/2721884?hl=ja)」
- マップユーザーの投稿コンテンツに関するポリシー「[禁止または制限されているコンテンツ](https://support.google.com/contributionpolicy/answer/7400114?hl=ja)」
- Gemini アプリ ヘルプ「[Gemini アプリで場所や経路の検索をする](https://support.google.com/gemini/answer/16622866?hl=ja&co=GENIE.Platform%3DDesktop)」
- Google 検索ヘルプ「[AI モードを使用してローカルの在庫状況と価格を確認する](https://support.google.com/websearch/answer/17104441?hl=ja&co=GENIE.Platform%3DDesktop)」
- アナリティクス ヘルプ「[Google ビジネス プロフィール（GBP）を Google アナリティクスに接続する](https://support.google.com/analytics/answer/16930347?hl=ja)」
- Google Maps Platform「[AI によるクチコミの要約](https://developers.google.com/maps/documentation/places/web-service/review-summaries?hl=ja)」
- Google Japan Blog「[Google 検索における「AI モード」を日本語で提供開始](https://blog.google/intl/ja-jp/products/explore-get-answers/ai-mode-search/)」（2025年9月9日）
- Google Japan Blog「[Google マップの新機能で、お出かけをもっとスムーズに](https://blog.google/intl/ja-jp/products/explore-get-answers/maps-gemini-tips/)」（2026年2月13日）
- Google Japan Blog「[Google マップの新機能「マップに相談」を日本で提供開始](https://blog.google/intl/ja-jp/products/connect-communicate/japanese-ask-maps/)」（2026年8月7日）
- Google Japan Blog「[AI を活用した Google マップのクチコミなどの信頼維持に向けた取り組み](https://blog.google/intl/ja-jp/products/explore-get-answers/google-business-profiles-ai-fake-reviews/)」（2025年5月27日）
- Google Blog「[Save time and grow your business with new Gemini tools](https://blog.google/innovation-and-ai/products/gemini-app/gemini-features-for-businesses/)」（2026年6月10日）
- OpenAI Help Center「[Searching the web with ChatGPT](https://help.openai.com/en/articles/9237897-chatgpt-search)」
- Yelp Official Blog「[Yelp Brings Reservations and Waitlist to ChatGPT](https://blog.yelp.com/news/yelp-chatgpt-integration/)」（2026年8月10日）
- Tripadvisor Group「[Tripadvisor Group and Perplexity Partner to Reimagine Travel Planning…](https://tripadvisor.mediaroom.com/press-releases?item=126807)」（2025年1月9日）
- GMO TECH「[AIがお店を探すとき、頼りにしている情報は何か](https://prtimes.jp/main/html/rd/p/000005478.000000136.html)」（PR TIMES、2026年8月6日）
