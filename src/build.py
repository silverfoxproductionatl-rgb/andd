#!/usr/bin/env python3
"""andD (株式会社and D) renewal proposal | page generator.
Run from the repository root:  python3 src/build.py
Writes index.html, company/, news/, contact/, 404.html and copies the CSS / JS into assets/
with a content hash in the link, so browsers always load the latest files after a deploy."""
import hashlib, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
SITE = "andD"
TEL = "090-2453-5851"
TEL_LINK = "tel:09024535851"
ADDRESS = "〒152-0003 東京都目黒区碑文谷5-2-5 A&amp;Tビル5階"
VENUE_URL = "https://www.lacollezione.net/"
MARCHE_IG = "https://www.instagram.com/osakamarche2025/"
SPEAKER_URL = "https://mssystem.co.jp"
SILVERFOX = "https://silverfoxpro.com/"

# ---------- assets with cache-busting hash ----------
def asset(name, sub):
    data = (SRC / name).read_bytes()
    (ROOT / "assets" / sub).mkdir(parents=True, exist_ok=True)
    (ROOT / "assets" / sub / name).write_bytes(data)
    return f"assets/{sub}/{name}?v={hashlib.sha1(data).hexdigest()[:8]}"
CSS = asset("style.css", "css")
JS = asset("main.js", "js")

NAV = [("company/", "COMPANY", "会社概要"), ("#service", "SERVICE", "事業内容"),
       ("news/", "NEWS", "お知らせ"), ("contact/", "CONTACT", "お問い合わせ")]

def ext(url, label, cls="btn"):
    return f'<a class="{cls}" href="{url}" target="_blank" rel="noopener"><span class="ext">{label} </span></a>'

def page(path, title, desc, body, current=None, cover=False):
    depth = 1 if path else 0
    p = "../" * depth
    def href(h):
        return p + h
    nav = "".join(
        f'<a href="{href(h)}"{" aria-current=\"page\"" if current == h else ""}>{en}<small>{ja}</small></a>'
        for h, en, ja in NAV)
    full_title = f"{title} | {SITE}" if title else f"{SITE} | あなたのニーズに更なる価値を！"
    html = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="website">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{p}assets/img/venue.webp">
<link rel="icon" href="{p}assets/img/favicon.png">
<link rel="apple-touch-icon" href="{p}assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&amp;family=Shippori+Mincho:wght@500;600&amp;family=Zen+Kaku+Gothic+New:wght@400;500;700&amp;display=swap">
<link rel="stylesheet" href="{p}{CSS}">
{COVER_HEAD if cover else ""}</head>
<body>
{COVER_HTML.replace("{P}", p) if cover else ""}<a class="skip" href="#main">本文へスキップ</a>
<div class="proposal"><span class="l"><b>PROPOSAL</b>　これは and-d.info リニューアルのご提案用サンプルサイトです（公式サイトではありません・検索エンジン非公開）</span><span class="s"><b>PROPOSAL</b>　リニューアル提案用サンプル</span></div>
<header class="hd">
  <div class="wrap">
    <a class="logo" href="{p or './'}" aria-label="andD トップへ"><img src="{p}assets/img/logo.png" alt="and D" width="41" height="44"></a>
    <button class="burger" type="button" aria-controls="gnav" aria-expanded="false" aria-label="メニュー"><span></span><span></span><span></span></button>
    <nav class="nav" id="gnav" aria-label="メインメニュー">{nav}<a class="cta-m" href="{p}contact/">お問い合わせ</a><a class="tel-m" href="{TEL_LINK}">電話 {TEL}</a></nav>
    <a class="cta" href="{p}contact/">お問い合わせ</a>
  </div>
</header>
<main id="main">
{body.replace("{P}", p)}
</main>
<footer class="ft">
  <div class="wrap">
    <div class="ft-top">
      <a class="logo" href="{p or './'}" aria-label="andD トップへ"><img src="{p}assets/img/logo-white.png" alt="and D" width="50" height="54"><span>株式会社and D</span></a>
      <nav class="ft-nav" aria-label="フッターメニュー">{"".join(f'<a href="{href(h)}">{en}</a>' for h, en, ja in NAV)}</nav>
    </div>
    <div class="ft-bottom">
      <address>株式会社and D（andD）<br>{ADDRESS}<br>TEL <a href="{TEL_LINK}">{TEL}</a></address>
      <p class="credit">© andD All Rights Reserved.<br>Website designed by <a href="{SILVERFOX}" target="_blank" rel="noopener">Silver Fox Production ATL, Inc.</a></p>
    </div>
  </div>
</footer>
<script src="{p}{JS}" defer></script>
</body>
</html>
"""
    out = ROOT / path / "index.html" if path else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out

# ---------- opening cover (top page, once per browser session) ----------
COVER_HEAD = """<script>(function(){var d=document.documentElement,s=false;try{s=sessionStorage.getItem('andd-cover')==='1';sessionStorage.setItem('andd-cover','1')}catch(e){}if(!s&&!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))d.classList.add('cover-play')})();</script>
"""
COVER_HTML = """<div class="cover" aria-hidden="true">
  <div class="cv-half cv-l"></div><div class="cv-half cv-r"></div>
  <div class="cv-in">
    <div class="cv-logo"><img src="{P}assets/img/logo.png" alt="" width="180" height="194"></div>
    <span class="cv-line"></span>
    <p class="cv-tag">Adding further value to your needs</p>
  </div>
</div>
"""

# ---------- card builder ----------
def card(group, img, alt, kicker, title, summary, detail_html, badge="", vis=None, cls=""):
    vis_html = vis or f'<img src="{{P}}assets/img/{img}.webp" alt="{alt}" loading="lazy" decoding="async">'
    b = f'<span class="badge">{badge}</span>' if badge else ""
    return f"""<li class="card {cls} rv" data-group="{group}">
  <button class="hit" type="button" aria-haspopup="dialog">
    <div class="c-img"><img src="{{P}}assets/img/{img}.webp" alt="{alt}" loading="lazy" decoding="async">{b}</div>
    <div class="c-txt"><span class="k">{kicker}</span><h3>{title}</h3><p>{summary}</p><span class="open">詳しく見る</span></div>
  </button>
  <div class="detail"><div class="d-vis">{vis_html}</div><div class="d-body">{detail_html}</div></div>
</li>"""

SERVICES = [
    card("svc", "venue", "LACOLLEZIONE 1階の白い多目的スペース", "EVENT SPACE ／ 1F", "LACOLLEZIONE 1F",
         "表参道の路面に面した約170㎡。POP UPストアや展示会、期間限定ギャラリーに。",
         f"""<span class="k">EVENT SPACE ／ LACOLLEZIONE 1F</span>
<h2>路面に開く、約170㎡の白い空間</h2>
<p>安藤忠雄建築のコレッツィオーネビル1階にある、約170平米の多目的スペースです。路面に面した多目的スペースは表参道でも珍しく、POP UPストアや展示会、期間限定のギャラリーなど幅広い目的でご利用いただいています。</p>
<p>コンクリート打ちっぱなしの躯体に、そのまま白の塗装を施した内装も好評です。</p>
<dl><dt>広さ</dt><dd>約170㎡</dd><dt>エリア</dt><dd>表参道・南青山（表参道駅から徒歩約4分）</dd><dt>主な用途</dt><dd>POP UPストア／展示会／ギャラリー／撮影</dd></dl>
<div class="acts">{ext(VENUE_URL, "会場サイトを見る", "btn g")}<a class="btn" href="{{P}}contact/">空き状況を問い合わせる</a></div>""",
         badge="1F"),
    card("svc", "venue-3", "LACOLLEZIONE 3階の多目的スペース", "EVENT SPACE ／ 3F", "LACOLLEZIONE 3F",
         "約200㎡のフロア。アパレル展示会からパーティー、トークイベントまで。",
         f"""<span class="k">EVENT SPACE ／ LACOLLEZIONE 3F</span>
<h2>展示会もパーティーも、約200㎡の多目的フロア</h2>
<p>安藤忠雄建築のコレッツィオーネビル3階にある、約200平米の多目的スペースです。立地と土地柄からアパレル業界の展示会でのご利用が多く、ウェディングの二次会や企業パーティー、トークイベントなど幅広いジャンルにお使いいただけます。</p>
<dl><dt>広さ</dt><dd>約200㎡</dd><dt>エリア</dt><dd>表参道・南青山（表参道駅から徒歩約4分）</dd><dt>主な用途</dt><dd>展示会／企業パーティー／ウェディング二次会／トークイベント</dd></dl>
<div class="acts">{ext(VENUE_URL, "会場サイトを見る", "btn g")}<a class="btn" href="{{P}}contact/">空き状況を問い合わせる</a></div>""",
         badge="3F"),
    card("svc", "production", "andD が制作したイベントの様子", "EVENT PRODUCTION", "イベント制作＆自主企画",
         "会場選定からケータリング、施工・装飾、演出、当日運営までワンストップで。",
         f"""<span class="k">EVENT PRODUCTION &amp; ORIGINAL EVENTS</span>
<h2>「こんな相談、どこにすれば？」から始められます</h2>
<p>イベント主催者さまの小さなお悩みから、実現まで伴走します。モットーは「即断即決」と「やりたいイベントが実現できるように工夫する」こと。</p>
<ul><li>会場選定</li><li>ケータリングの手配・メニューのご提案</li><li>会場施工・装飾</li><li>舞台進行・演出・演出技術</li><li>イベント当日の運営</li></ul>
<p>自主企画として、2025年8月には大阪・梅田スカイビルで「おおさかマルシェ」を開催しました。</p>
<div class="acts"><a class="btn g" href="{{P}}contact/">イベントの相談をする</a>{ext(MARCHE_IG, "おおさかマルシェ（Instagram）")}</div>"""),
    card("svc", "speaker", "波動スピーカー", "WAVE SPEAKER", "波動スピーカー販売",
         "エムズシステムの波動スピーカー正規販売代理店。表参道で視聴会を開催。",
         f"""<span class="k">WAVE SPEAKER</span>
<h2>空間ごと響かせる、波動スピーカー</h2>
<p>株式会社エムズシステムが手掛ける「波動スピーカー」の正規販売代理店です。音を鳴らすだけでなく、空間全体の響きが変わる体験は、実際に聴いていただくのがいちばん。表参道の LACOLLEZIONE で視聴会を開催しています。</p>
<dl><dt>取扱い</dt><dd>エムズシステム 波動スピーカー（正規販売代理店）</dd><dt>視聴会</dt><dd>LACOLLEZIONE（表参道）にて開催</dd></dl>
<div class="acts"><a class="btn g" href="{{P}}contact/">視聴会を予約する</a>{ext(SPEAKER_URL, "メーカーサイト")}</div>"""),
]

MARCHE_VIS = '<div class="duo"><img src="{P}assets/img/marche-1.webp" alt="おおさかマルシェ告知画像 1"><img src="{P}assets/img/marche-2.webp" alt="おおさかマルシェ告知画像 2"><img src="{P}assets/img/marche-3.webp" alt="おおさかマルシェ告知画像 3"></div>'
NEWS = [
    card("news", "marche-1", "おおさかマルシェ", "お知らせ", "おおさかマルシェ開催",
         '<span class="n-date">2025年8月8日</span>',
         f"""<span class="k">お知らせ ・ 2025年8月8日</span>
<h2>おおさかマルシェ開催</h2>
<p>2025年8月31日に、大阪・梅田スカイビルにて「おおさかマルシェ」を開催いたします。</p>
<dl><dt>日時</dt><dd>2025年8月31日（日）11:00〜18:00</dd><dt>場所</dt><dd>梅田スカイビル タワーL 36階</dd></dl>
<div class="acts">{ext("https://www.google.com/maps/search/?api=1&amp;query=%E6%A2%85%E7%94%B0%E3%82%B9%E3%82%AB%E3%82%A4%E3%83%93%E3%83%AB", "Googleマップ", "btn g")}{ext(MARCHE_IG, "Instagram")}</div>""",
         vis=MARCHE_VIS, cls="n-card"),
]

CONTACT_BAND = f"""<section class="sec last"><div class="wrap">
  <div class="contact-band rv">
    <div><h2>Contact</h2><p>会場のご利用、イベント制作のご相談、視聴会のご予約など、お気軽にお問い合わせください。</p></div>
    <div class="acts">
      <a class="tel" href="{TEL_LINK}"><small>お電話でのお問い合わせ</small><b>{TEL}</b></a>
      <a class="btn" href="{{P}}contact/">フォームでお問い合わせ</a>
    </div>
  </div>
</div></section>"""

# ---------- TOP ----------
page("", "", "表参道・安藤忠雄建築のイベントスペース LACOLLEZIONE の運営、イベント制作、波動スピーカー販売の株式会社and D。", f"""
<section class="hero" aria-label="andD">
  <ul class="hero-slides" aria-hidden="true">
    <li class="on"><img src="{{P}}assets/img/venue.webp" alt="" fetchpriority="high"></li>
    <li><img src="{{P}}assets/img/venue-3.webp" alt="" loading="lazy"></li>
    <li><img src="{{P}}assets/img/production.webp" alt="" loading="lazy"></li>
  </ul>
  <div class="hero-dots" role="tablist" aria-label="写真の切り替え"><button type="button" class="on" aria-label="写真1"></button><button type="button" aria-label="写真2"></button><button type="button" aria-label="写真3"></button></div>
  <div class="hero-in"><div class="wrap">
    <div class="hero-copy">
      <p class="k up">EVENT SPACE &amp; PRODUCTION — OMOTESANDO</p>
      <h1 class="up d1">あなたのニーズに<br>更なる価値を！</h1>
      <p class="en up d2">Adding further value to your needs!</p>
      <div class="hero-actions up d3"><a class="btn g" href="#service">事業内容を見る</a><a class="btn w" href="{{P}}contact/">お問い合わせ</a></div>
    </div>
    <ul class="facts">
      <li><b data-count="2016">2016</b><span>設立</span></li>
      <li><b>表参道</b><span>安藤忠雄建築の会場</span></li>
      <li><b><span class="sr">約</span><i data-count="170" style="font-style:normal">170</i> / <i data-count="200" style="font-style:normal">200</i>㎡</b><span>1F・3F 多目的スペース</span></li>
      <li><b>One-stop</b><span>会場選定から当日運営まで</span></li>
    </ul>
  </div></div>
</section>

<section class="sec" id="service"><div class="wrap">
  <div class="sec-hd"><h2><small>SERVICE ／ 事業内容</small>Service</h2></div>
  <ul class="grid g4">{"".join(SERVICES)}</ul>
</div></section>

<section class="sec" id="about"><div class="wrap">
  <div class="sec-hd"><h2><small>ABOUT ／ andDについて</small>About『and D』</h2><a class="more" href="{{P}}company/">会社概要</a></div>
  <div class="about">
    <div class="ph rv"><img src="{{P}}assets/img/venue-2.webp" alt="andD が携わったイベントの会場風景" loading="lazy"></div>
    <div class="rv">
      <p class="lead">良い空間と良いサービスは、当たり前。<br>最大の付加価値は、<em>スタッフ一人ひとりの「人間力」</em>です。</p>
      <p>2016年設立の弊社は、イベント会場の管理運営業務を中心に、「あなたのニーズに更なる価値を！」を経営理念として、お客さまを陰で支えるポジションに価値を見出しています。</p>
      <div class="name-origin"><b>and D</b><span>お客さま <i>and</i> D。Dは代表・佐藤 龍の「龍＝Dragon」の頭文字です。</span></div>
      <p>イベントや撮影でのご縁は一期一会。それでも、会場やサービスをきっかけに生まれたご縁を大切に、何かあったときに思い出していただける存在でありたいと考えています。</p>
      <p class="sign">株式会社and D 代表取締役<b>佐藤 龍</b></p>
    </div>
  </div>
</div></section>

<section class="sec" id="news"><div class="wrap">
  <div class="sec-hd"><h2><small>NEWS ／ お知らせ</small>News</h2><a class="more" href="{{P}}news/">すべて見る</a></div>
  <ul class="grid g3">{"".join(NEWS)}</ul>
</div></section>
{CONTACT_BAND}
""", cover=True)

# ---------- COMPANY ----------
page("company", "会社概要", "株式会社and D の会社概要。代表取締役 佐藤 龍。", f"""
<section class="ptitle"><div class="wrap"><p class="k">COMPANY ／ 会社概要</p><h1>Company</h1><p>お客さま and D ── 陰で支えるポジションに、価値を。</p></div></section>
<section class="sec"><div class="wrap">
  <dl class="tbl rv">
    <dt>会社名</dt><dd>株式会社and D（andD）</dd>
    <dt>設立</dt><dd>2016年</dd>
    <dt>代表取締役</dt><dd>佐藤 龍</dd>
    <dt>所在地</dt><dd>{ADDRESS}</dd>
    <dt>電話番号</dt><dd><a href="{TEL_LINK}">{TEL}</a></dd>
    <dt>資本金</dt><dd>100万円</dd>
    <dt>事業内容</dt><dd><ul><li>イベントスペースの管理・運営（LACOLLEZIONE／表参道）</li><li>イベント制作・自主企画</li><li>イベントスペースのコンサルティング</li><li>波動スピーカーの販売代理店事業</li></ul></dd>
  </dl>
</div></section>
<section class="sec"><div class="wrap">
  <div class="sec-hd"><h2><small>OUR VALUES ／ 大切にしていること</small>Values</h2></div>
  <ul class="grid g3 vals">
    <li class="rv"><h3>人間力という付加価値</h3><p>これからの差別化は、施設のポテンシャルではなく「個の存在」。スタッフ一人ひとりが最大の付加価値です。</p></li>
    <li class="rv"><h3>即断即決</h3><p>主催者さまの小さなお悩みにも、スピード感をもってお応えします。</p></li>
    <li class="rv"><h3>一期一会のご縁</h3><p>イベントが終わったあとも、何かあったときに思い出していただける存在を目指します。</p></li>
  </ul>
</div></section>
{CONTACT_BAND}
""", current="company/")

# ---------- NEWS ----------
page("news", "お知らせ", "株式会社and D からのお知らせ。", f"""
<section class="ptitle"><div class="wrap"><p class="k">NEWS ／ お知らせ</p><h1>News</h1><p>イベント情報や会社からのお知らせを掲載します。</p></div></section>
<section class="sec"><div class="wrap">
  <ul class="grid g3">{"".join(NEWS)}</ul>
</div></section>
{CONTACT_BAND}
""", current="news/")

# ---------- CONTACT ----------
page("contact", "お問い合わせ", "株式会社and D へのお問い合わせ。会場利用・イベント制作・波動スピーカー視聴会のご相談。", f"""
<section class="ptitle"><div class="wrap"><p class="k">CONTACT ／ お問い合わせ</p><h1>Contact</h1><p>会場のご利用、イベント制作のご相談、視聴会のご予約など、お気軽にどうぞ。</p></div></section>
<section class="sec last"><div class="wrap">
  <div class="c-grid">
    <div class="c-ways">
      <a class="way rv" href="{TEL_LINK}"><span class="k">TEL ／ お電話</span><b>{TEL}</b><p>スマートフォンからはタップで発信できます。</p></a>
      <div class="way rv"><span class="k">ADDRESS ／ 所在地</span><p style="color:var(--ink);font-size:15px;margin-top:6px">株式会社and D<br>{ADDRESS}</p></div>
      <a class="way rv" href="{VENUE_URL}" target="_blank" rel="noopener"><span class="k">VENUE ／ 会場</span><b>LACOLLEZIONE ↗</b><p>表参道駅から徒歩約4分。会場の詳細は専用サイトへ。</p></a>
    </div>
    <form class="form rv" data-demo novalidate>
      <div class="row"><label for="f-type">お問い合わせ内容</label><select id="f-type" name="type"><option>会場（LACOLLEZIONE）のご利用</option><option>イベント制作のご相談</option><option>波動スピーカー・視聴会</option><option>その他</option></select></div>
      <div class="row"><label for="f-name">お名前（ふりがな）<span class="req">必須</span></label><input id="f-name" name="name" type="text" required autocomplete="name"></div>
      <div class="row"><label for="f-co">会社名・店舗名</label><input id="f-co" name="company" type="text" autocomplete="organization"></div>
      <div class="row"><label for="f-tel">電話番号</label><input id="f-tel" name="tel" type="tel" autocomplete="tel" inputmode="tel"></div>
      <div class="row"><label for="f-mail">メールアドレス<span class="req">必須</span></label><input id="f-mail" name="email" type="email" required autocomplete="email"></div>
      <div class="row"><label for="f-msg">お問い合わせ内容<span class="req">必須</span></label><textarea id="f-msg" name="message" required placeholder="ご希望の日程・人数・ご予算などがあればご記入ください"></textarea></div>
      <div class="row"><label class="agree"><input type="checkbox" name="agree" required> プライバシーポリシーに同意する<span class="req">必須</span></label></div>
      <button class="btn g" type="submit">送信内容を確認する</button>
      <p class="form-msg" tabindex="-1" role="status">このページはリニューアル提案用のサンプルのため、フォームはまだ送信先に接続されていません。正式公開時に送信機能を設定します。お急ぎの方はお電話（<a href="{TEL_LINK}">{TEL}</a>）でお問い合わせください。</p>
      <p class="note">※ 正式公開時にフォーム送信サービスと接続します。</p>
    </form>
  </div>
  <details class="privacy rv"><summary>プライバシーポリシー</summary>
    <p>当社は、お預かりした個人情報を、サービスのご提供、ご案内、必要なご連絡のために利用します。法令に基づく場合や、人の生命・身体・財産の保護に必要な場合を除き、ご本人の同意なく第三者に開示しません。業務を委託する場合は、適切な管理体制の委託先と契約を結んだうえで取り扱います。社内では閲覧できる者を限定し、従業員への教育を行います。リンク先のサイトでの個人情報の扱いについては、各サイトのポリシーをご確認ください。本ポリシーを変更する場合は当サイトでお知らせします。</p>
  </details>
</div></section>
""", current="contact/")

# ---------- 404 ----------
(ROOT / "404.html").write_text("""<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>404 | andD</title><style>body{margin:0;font-family:system-ui,sans-serif;display:grid;place-items:center;min-height:100vh;text-align:center;color:#1d1f1d}a{color:#2f8f38}</style></head><body><div><p style="font-size:64px;margin:0;font-weight:900">404</p><p>ページが見つかりません</p><p><a href="/andd/">トップへ戻る</a></p></div></body></html>""", encoding="utf-8")
print("built")
