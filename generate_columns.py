# -*- coding: utf-8 -*-
"""Generate 5 SEO column pages with a shared template."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://dalian-sekouzu.github.io"
DATE = "2026-12-11"

STYLE = r"""
:root{--navy:#123A63;--deep:#0B2A49;--ink:#1E2A38;--muted:#64748B;--line:#D8E2EC;--paper:#fff;--mist:#F2F6FA;--accent:#0AA2C0;--accent-soft:#E8F7FB;--max:1000px}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:88px}
body{font-family:"Yu Gothic","Hiragino Kaku Gothic ProN",Meiryo,"Noto Sans JP",sans-serif;color:var(--ink);line-height:1.9;background:var(--paper);-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
img{max-width:100%;display:block}
.wrap{width:min(var(--max),calc(100% - 40px));margin:0 auto}
header{position:sticky;top:0;z-index:100;background:rgba(255,255,255,.96);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.hin{max-width:1280px;margin:0 auto;padding:14px 28px;display:flex;align-items:center;justify-content:space-between;gap:24px}
.brand{display:flex;flex-direction:column;line-height:1.25}
.brand strong{font-size:20px;color:var(--navy);letter-spacing:.04em}
.brand span{font-size:10px;letter-spacing:.22em;color:var(--muted)}
nav ul{display:flex;gap:22px;list-style:none;font-size:13px}
nav a{color:#3B4A59;transition:color .2s}
nav a:hover{color:var(--accent)}
.crumb{font-size:12px;color:var(--muted);padding:18px 0;border-bottom:1px solid var(--line)}
.crumb a:hover{color:var(--accent)}
.crumb span{margin:0 8px;color:#A9B7C4}
.a-head{background:var(--deep);color:#fff;position:relative;overflow:hidden}
.a-head::before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(127,212,232,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(127,212,232,.09) 1px,transparent 1px);background-size:64px 64px}
.a-head-in{position:relative;padding:56px 0 50px}
.cat{display:inline-block;font-size:11px;letter-spacing:.14em;color:#7FD4E8;border:1px solid rgba(127,212,232,.5);padding:5px 12px;margin-bottom:18px}
.a-head h1{font-size:clamp(25px,3.6vw,38px);line-height:1.5;font-weight:800;margin-bottom:18px}
.lead{font-size:16px;line-height:2;color:#D9EAF5;max-width:820px}
.meta{margin-top:22px;font-size:12px;color:#A9C8DE;display:flex;gap:20px;flex-wrap:wrap}
.a-body{padding:44px 0 20px}
.a-body h2{font-size:22px;color:var(--navy);line-height:1.5;margin:42px 0 16px;padding-left:14px;border-left:4px solid var(--accent)}
.a-body h2:first-child{margin-top:0}
.a-body h3{font-size:17px;color:var(--navy);margin:28px 0 10px}
.a-body p{margin-bottom:16px;font-size:15px;line-height:2}
.a-body ul,.a-body ol{margin:0 0 18px;padding-left:0;list-style:none}
.a-body li{position:relative;padding-left:20px;margin-bottom:9px;font-size:15px;line-height:1.9}
.a-body ul li::before{content:"";position:absolute;left:2px;top:12px;width:7px;height:7px;background:var(--accent);border-radius:50%}
.a-body ol{counter-reset:c}
.a-body ol li{counter-increment:c;padding-left:32px}
.a-body ol li::before{content:counter(c);position:absolute;left:0;top:3px;width:21px;height:21px;background:var(--navy);color:#fff;border-radius:50%;font-size:11px;display:grid;place-items:center;line-height:1}
.atbl{width:100%;border-collapse:collapse;margin:20px 0 24px;font-size:14px}
.atbl th{background:var(--navy);color:#fff;padding:12px 14px;text-align:left;font-weight:700}
.atbl td{border:1px solid var(--line);padding:12px 14px}
.atbl tr:nth-child(even) td{background:var(--mist)}
.atbl td strong{color:var(--navy);font-size:16px}
.point{background:var(--accent-soft);border-left:4px solid var(--accent);padding:18px 22px;margin:22px 0;font-size:14px;line-height:1.95;color:#24506A}
.point b{color:var(--navy)}
.note{background:#FFF8EA;border-left:4px solid #E0A13A;padding:16px 22px;margin:22px 0;font-size:14px;line-height:1.9;color:#6E5529}
.il{color:var(--accent);text-decoration:underline}
.faq-sec{background:var(--mist);padding:56px 0}
.faq-sec h2{font-size:24px;color:var(--navy);text-align:center;margin-bottom:28px}
.faq-list{max-width:820px;margin:0 auto}
.faq-item{background:#fff;border:1px solid var(--line);border-bottom:0}
.faq-item:last-child{border-bottom:1px solid var(--line)}
.faq-q{width:100%;text-align:left;background:#fff;border:0;padding:18px 22px;font-size:15px;font-weight:700;color:var(--navy);cursor:pointer;display:flex;justify-content:space-between;gap:16px;align-items:center;font-family:inherit}
.faq-q::after{content:"＋";color:var(--accent);font-size:20px;flex:none}
.faq-item.open .faq-q::after{content:"－"}
.faq-a{display:none;padding:0 22px 18px;color:var(--muted);font-size:14px;line-height:1.9}
.faq-item.open .faq-a{display:block}
.rel-sec{padding:52px 0}
.rel-sec h2{font-size:22px;color:var(--navy);margin-bottom:18px}
.rel-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}
.rel-grid a{background:#fff;border:1px solid var(--line);padding:18px 20px;font-size:14px;color:var(--navy);transition:.2s;border-left:3px solid var(--accent)}
.rel-grid a:hover{transform:translateY(-2px);box-shadow:0 8px 20px rgba(11,42,73,.08)}
.rel-grid a span{display:block;font-size:11px;color:var(--accent);letter-spacing:.1em;margin-bottom:6px}
.cta{background:var(--navy);color:#fff;text-align:center;padding:52px 20px}
.cta h2{font-size:24px;margin-bottom:10px}
.cta p{color:#B9D4E8;font-size:14px;margin-bottom:22px}
.cta a{display:inline-block;background:#fff;color:var(--navy);padding:14px 28px;font-weight:800;font-size:14px;margin:4px}
.cta a.alt{background:transparent;border:1px solid rgba(255,255,255,.6);color:#fff}
.cta a.alt:hover{background:rgba(255,255,255,.12)}
footer{background:var(--deep);color:#9FB8CA;text-align:center;padding:24px 15px;font-size:12px}
.mobile-bar{display:none}
@media(max-width:760px){
  .hin{padding:12px 16px;flex-direction:column;gap:8px}
  nav ul{flex-wrap:wrap;justify-content:center;gap:8px 16px;font-size:12px}
  .wrap{width:calc(100% - 32px)}
  .a-head-in{padding:44px 0 40px}
  .a-body h2{font-size:20px}
  .rel-grid{grid-template-columns:1fr}
  .atbl{font-size:13px}
  .atbl th,.atbl td{padding:10px 8px}
  .mobile-bar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:999;background:#fff;border-top:2px solid var(--accent);box-shadow:0 -4px 18px rgba(11,42,73,.14)}
  .mobile-bar a{flex:1;text-align:center;padding:12px 4px;font-size:13px;font-weight:800;color:var(--navy)}
  .mobile-bar a:first-child{background:var(--navy);color:#fff}
  body{padding-bottom:52px}
}
"""

MAIL_WEEK = "mailto:wangqihua5212@outlook.com?subject=%E5%BB%BA%E7%AF%89%E6%96%BD%E5%B7%A5%E5%9B%B3%E3%83%BB%E8%A8%AD%E8%A8%88%E5%9B%B3%E3%83%BB%E8%A8%AD%E5%82%99%E6%96%BD%E5%B7%A5%E5%9B%B3%E3%83%BBBIM%E3%81%AB%E9%96%A2%E3%81%99%E3%82%8B%E3%81%94%E7%9B%B8%E8%AB%87"

HEADER = """<header><div class="hin">
<a class="brand" href="index.html"><strong>大連CADチーム</strong><span>DALIAN CAD TEAM / CHINA</span></a>
<nav aria-label="メインナビゲーション"><ul>
<li><a href="index.html">ホーム</a></li>
<li><a href="index.html#services">業務内容</a></li>
<li><a href="index.html#price">料金</a></li>
<li><a href="#faq">よくあるご質問</a></li>
<li><a href="index.html#contact">お問い合わせ</a></li>
</ul></nav></div></header>"""

def faq_html(faqs):
    items = "".join(
        '<div class="faq-item"><button class="faq-q" type="button">'+q+'</button><div class="faq-a">'+a+'</div></div>'
        for q, a in faqs
    )
    return '<section class="faq-sec" id="faq"><div class="wrap"><h2>よくあるご質問</h2><div class="faq-list">'+items+'</div></div></section>'

def related_html(current):
    titles = {
        "column-price.html": ("料金・見積り", "施工図外注の料金相場｜枚数単価と時間単価の考え方"),
        "column-duration.html": ("納期・進行", "RC造施工図の作成期間はどれくらい？枚数別の目安と短縮のコツ"),
        "column-cad-trace.html": ("CADトレース", "CADトレース（PDF→CAD）の料金と失敗しない発注のポイント"),
        "column-bim.html": ("BIM", "BIM（Revit）モデリングの外注ガイド｜料金・進め方・活かし方"),
        "column-mep.html": ("設備・積算", "設備施工図・積算（数量拾い）の外注ガイド｜料金と対応範囲"),
    }
    links = []
    for f, (cat, t) in titles.items():
        if f == current:
            continue
        links.append('<a href="'+f+'"><span>'+cat+'</span>'+t+' →</a>')
    links.append('<a href="cad-service.html"><span>サービス案内</span>RC造施工図の外注・CAD業務のご案内 →</a>')
    links.append('<a href="index.html"><span>ホーム</span>大連CADチームのご案内 →</a>')
    return '<section class="rel-sec"><div class="wrap"><h2>関連する記事・ページ</h2><div class="rel-grid">'+''.join(links)+'</div></div></section>'

def cta_html():
    return ('<section class="cta"><div class="wrap"><h2>初回のテスト作図を無料で承ります</h2>'
            '<p>図面の種類・枚数・ご希望納期をお知らせください。日本語メールでご相談いただけます。</p>'
            '<a href="'+MAIL_WEEK+'">平日にメールで相談する</a>'
            '<a class="alt" href="mailto:dl_jitian@vip.163.com">24時間メールで相談する</a>'
            '</div></section>')

FOOTER = '<footer><p>© 2026 大連CADチーム All Rights Reserved.　/　DALIAN CAD TEAM · CHINA</p></footer>'
MOBILE = '<div class="mobile-bar"><a href="'+MAIL_WEEK+'">メールで相談</a><a href="index.html#contact">連絡先を見る</a></div>'
SCRIPT = """<script>
(function(){
var items=document.querySelectorAll('.reveal');
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:.08});
items.forEach(function(i){io.observe(i);});
var h=document.querySelector('header');
window.addEventListener('scroll',function(){h.style.boxShadow=window.scrollY>10?'0 6px 20px rgba(11,42,73,.08)':'none';});
document.querySelectorAll('.faq-q').forEach(function(b){b.addEventListener('click',function(){var it=b.parentElement;document.querySelectorAll('.faq-item').forEach(function(i){if(i!==it)i.classList.remove('open');});it.classList.toggle('open');});});
})();
</script>"""

def build(fname, seo_title, desc, cat, h1, lead, body, faqs):
    canon = SITE+"/"+fname
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type":"BreadcrumbList","itemListElement":[
                {"@type":"ListItem","position":1,"name":"ホーム","item":SITE+"/"},
                {"@type":"ListItem","position":2,"name":"コラム","item":SITE+"/"},
                {"@type":"ListItem","position":3,"name":h1,"item":canon}
            ]},
            {"@type":"Article","headline":h1,"description":desc,"datePublished":DATE,"dateModified":DATE,
             "author":{"@type":"Organization","name":"大連CADチーム"},
             "publisher":{"@type":"Organization","name":"大連CADチーム"},
             "mainEntityOfPage":canon,"inLanguage":"ja"},
            {"@type":"FAQPage","mainEntity":[
                {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs
            ]}
        ]
    }
    head = ('<!DOCTYPE html>\n<html lang="ja">\n<head>\n<meta charset="UTF-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
        '<title>'+seo_title+'</title>\n'
        '<meta name="description" content="'+desc+'">\n'
        '<meta name="robots" content="index,follow">\n'
        '<link rel="canonical" href="'+canon+'">\n'
        '<meta property="og:site_name" content="大連CADチーム">\n'
        '<meta property="og:locale" content="ja_JP">\n'
        '<meta property="og:type" content="article">\n'
        '<meta property="og:url" content="'+canon+'">\n'
        '<meta property="og:title" content="'+h1+'">\n'
        '<meta property="og:description" content="'+desc+'">\n'
        '<meta property="og:image" content="'+SITE+'/assets/og-image.jpg">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        '<meta name="twitter:title" content="'+h1+'">\n'
        '<meta name="twitter:description" content="'+desc+'">\n'
        '<meta name="twitter:image" content="'+SITE+'/assets/og-image.jpg">\n'
        '<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>\n'
        '<style>'+STYLE+'</style>\n</head>\n<body>\n')
    main = (HEADER+'\n<main>\n'
        '<div class="wrap"><div class="crumb"><a href="index.html">ホーム</a><span>›</span>コラム<span>›</span>'+cat+'</div></div>\n'
        '<section class="a-head"><div class="wrap a-head-in">'
        '<span class="cat">'+cat+'</span><h1>'+h1+'</h1><p class="lead">'+lead+'</p>'
        '<div class="meta"><span>大連CADチーム</span><span>2026.12.11 公開</span><span>読了目安 約5分</span></div>'
        '</div></section>\n'
        '<article class="wrap a-body">'+body+'</article>\n'
        +faq_html(faqs)+related_html(fname)+cta_html()+'</main>\n'
        +FOOTER+MOBILE+SCRIPT+'</body>\n</html>\n')
    with open(os.path.join(BASE,fname),'w',encoding='utf-8',newline='\n') as f:
        f.write(head+main)
    print(fname, len(head+main), 'chars')

# ============ 1. 料金相場 ============
build(
 "column-price.html",
 "施工図外注の料金相場｜11,000円／枚～【大連CADチーム】",
 "建築施工図の外注料金の目安を解説。施工図11,000円／枚～、設計図11,500円／枚～、CADトレース7,000円／枚～、図面修正1,500円／時～。数量割引や見積りで確認すべきポイントも紹介。",
 "料金・見積り",
 "建築施工図の外注料金はいくら？枚数単価と時間単価の考え方",
 "施工図の外注費は「1枚いくら」か「1時間いくら」かで見積もられることが多く、図面の種類や作業内容によって適した方式が変わります。この記事では当チームの実際の料金体系をもとに、見積りの考え方と比較するときの確認点を整理します。",
 """<h2>施工図外注の料金には2つの方式がある</h2>
<p>建築CAD業務の見積りは、おもに<b>枚数単価</b>と<b>時間単価</b>の2通りです。新規に図面を作成する施工図・設計図は枚数単価、修正や仕上げの調整が中心の作業は時間単価が適しています。業務内容に合わせて方式を使い分けることが、費用を抑える第一歩です。</p>

<h2>建築施工図・設計図の枚数単価</h2>
<table class="atbl"><thead><tr><th>業務</th><th>数量（月間）</th><th>料金</th></tr></thead><tbody>
<tr><td>施工図作成（A1・A2・A3共通）</td><td>1～50枚</td><td><strong>11,000円／枚</strong></td></tr>
<tr><td>施工図作成</td><td>51枚以上</td><td><strong>10,500円／枚</strong></td></tr>
<tr><td>建築設計図（平面詳細図・階段詳細図など）</td><td>—</td><td><strong>11,500円／枚～</strong></td></tr>
<tr><td>建築設計図（展開図など作業量の少ない図面）</td><td>—</td><td><strong>9,500円／枚～</strong></td></tr>
</tbody></table>
<p>月間のご依頼枚数が51枚以上になると施工図の単価が下がります。まとめてご発注いただくほど単価が抑えられる設計です。</p>

<h2>CADトレース・図面修正の料金</h2>
<table class="atbl"><thead><tr><th>業務</th><th>数量</th><th>料金</th></tr></thead><tbody>
<tr><td>CADトレース（PDF→CAD）</td><td>1～49枚</td><td><strong>7,000円／枚</strong></td></tr>
<tr><td>CADトレース</td><td>50枚以上</td><td><strong>6,500円／枚</strong></td></tr>
<tr><td>竣工図作成・図面修正</td><td>—</td><td><strong>1,500円／時～</strong></td></tr>
</tbody></table>

<h2>設備施工図・BIMは時間単価</h2>
<p>設備施工図の作成と積算（数量拾い）、およびBIMモデリングは時間単価でのご案内となります。いずれも<b>2,900円／時間～</b>です。作業範囲が事前に決めにくい業務は、時間単価のほうが実態に合います。</p>
<table class="atbl"><thead><tr><th>業務</th><th>料金</th></tr></thead><tbody>
<tr><td>設備施工図作成</td><td><strong>2,900円／時～</strong></td></tr>
<tr><td>BIM・Revit業務</td><td><strong>2,900円／時～</strong></td></tr>
</tbody></table>

<h2>料金が変わる4つのポイント</h2>
<ol>
<li><b>図面の内容と複雑さ</b>：躯体図か意匠詳細図か、納まりが複雑かどうか。</li>
<li><b>ご依頼枚数</b>：数量割引の対象になるか。</li>
<li><b>支給資料の状態</b>：元データが揃っているか、トレースが必要か。</li>
<li><b>納期</b>：通常より短い納期の場合は個別に相談。</li>
</ol>
<div class="point"><b>見積り比較の確認点：</b>単価だけでなく、<b>社内ダブルチェックの有無</b>、<b>疑点整理（質疑リスト）への対応</b>、<b>日本語での確認</b>、<b>納品形式（DWG/PDF）</b>が含まれるかを確認すると、総コストで比較できます。</div>

<h2>まずは初回テスト作図で確認</h2>
<p>料金表はあくまで目安です。図面の内容・作業量・納期により別途お見積りとなる場合がありますが、<a class="il" href="index.html#price">料金の目安</a>を事前にご確認いただくと打ち合わせがスムーズです。当チームでは実力をご確認いただくため、<b>初回のテスト作図を無料</b>で承っています。</p>""",
 [("施工図の料金は1枚いくらですか？","月間1～50枚が11,000円／枚、51枚以上が10,500円／枚です（A1・A2・A3共通）。"),
  ("CADトレースの料金を教えてください。","1～49枚が7,000円／枚、50枚以上が6,500円／枚です。"),
  ("図面修正の料金は？","竣工図作成・図面修正は1,500円／時間～です。作業範囲を確認のうえお見積りします。"),
  ("価格に税金は含まれますか？","表示価格は目安です。税金の取扱いはお見積り時にご案内いたします。"),
  ("まとめて依頼すると安くなりますか？","施工図は51枚以上、CADトレースは50枚以上で単価が下がります。")])

# ============ 2. 作成期間 ============
build(
 "column-duration.html",
 "RC造施工図の作成期間はどれくらい？短縮のコツ【大連CADチーム】",
 "RC造施工図の作成期間を左右する要素を解説。支給資料の完成度、図面の複雑さ、数量、疑点対応が納期に与える影響と、手戻りを減らして納期を守る進め方を紹介します。",
 "納期・進行",
 "RC造施工図の作成期間はどれくらい？枚数別の目安と短縮のコツ",
 "「施工図の作成にどれくらいかかるのか」は、発注側が最も気にする点のひとつです。正確な納期は図面の内容次第ですが、期間を決める要素を知っておくと、スケジュールを立てやすくなります。",
 """<h2>作成期間は何で決まるのか</h2>
<p>施工図の納期は、単に「枚数÷担当者数」では決まりません。実際には<b>支給資料の完成度</b>、<b>図面の複雑さ</b>、<b>疑点への回答速度</b>、<b>社内確認の往復</b>の4つが大きく影響します。このうち発注側でコントロールしやすいのは、資料と疑点対応です。</p>

<h2>作業量の目安と見積りの考え方</h2>
<p>躯体施工図（基礎伏図・床伏図・見上図・階段躯体図など）は、通り芯や寸法の整理が必要で、1枚あたりの作業量は図面によって差があります。意匠仕上施工図（平面詳細図・展開図・天井伏図）も納まりの検討が入るため、内容によって変わります。そのため当チームでは、<b>図面内容と作業量を確認したうえで、枚数と納期をセットでご提示</b>する方式をとっています。</p>
<div class="point"><b>ご相談時に伝えていただきたい情報：</b>図面の種類、おおよその枚数、図面サイズ（A1／A2／A3）、支給資料の形式（PDF／DWG）、希望納期。これらがあれば、より具体的なスケジュールをご案内できます。</div>

<h2>期間を左右する4つの要素</h2>
<ol>
<li><b>支給資料の完成度</b>：設計図が揃い、寸法が確定していれば手戻りが減ります。</li>
<li><b>図面の複雑さ</b>：納まりが複雑な箇所が多いほど検討時間がかかります。</li>
<li><b>ご依頼枚数</b>：枚数が多い場合はチーム内で分担し、並行して進めます。</li>
<li><b>疑点対応の速さ</b>：質疑へのご回答が早いほど、作図を止めずに進められます。</li>
</ol>

<h2>疑点リストを事前に整理する意味</h2>
<p>作図中に図面の不整合や指示の曖昧な点を見つけた場合、当チームは速やかに<b>質疑リスト</b>を提出します。ここで回答が遅れると、その分だけ納期が延びます。作図前に疑点を出し切る仕組みがあるかどうかは、納期の安定性に直結します。</p>

<h2>社内ダブルチェックが納期に効く理由</h2>
<p>作図後の社内ダブルチェックは、品質のためだけではありません。納品後に大幅な手戻りが発生すると、結果的に納期が遅れます。責任者による確認を納品前に行うことで、<b>「納品後のやり直し」による納期超過を防ぎます</b>。これは一見遠回りに見えて、全体としては短縮につながります。</p>

<h2>納期を短縮するための依頼側のポイント</h2>
<ul>
<li>支給資料を最新版で揃えて渡す（図面・仕様書・変更履歴）</li>
<li>疑点リストにまとめて回答する（都度回答より一括回答が早い）</li>
<li>確認窓口を1名に決め、判断を速くする</li>
<li>連絡は日本語メールに統一し、時差なくやり取りする</li>
</ol>
<div class="note">電話・オンライン会議は行っておりません。ご連絡・ご確認は日本語メールベースで対応いたします。</div>

<h2>初回テスト作図で進め方を確認</h2>
<p>納期の感覚をつかむには、<a class="il" href="column-cad-trace.html">小さな範囲のテスト作図</a>が有効です。当チームでは初回テスト作図を無料で承っておりますので、進め方と回答の速さを実際にご確認ください。</p>""",
 [("施工図の作成期間はどれくらいですか？","図面の内容と作業量により変わるため、枚数・納期を確認したうえでお見積り時にご案内します。"),
  ("納期を短くするには何をすればよいですか？","支給資料を揃え、疑点にまとめて回答いただくことが最も効果的です。"),
  ("疑点はどのように伝えますか？","作図中に不整合を発見した場合、質疑リストを作成してメールでご提示します。"),
  ("電話やオンライン会議での打ち合わせはできますか？","時差のないメールベースのやり取りのみ行っており、電話・オンライン会議は行っておりません。"),
  ("短い納期にも対応できますか？","内容によりますので、ご希望納期をお知らせいただき個別にご相談ください。")])

# ============ 3. CADトレース ============
build(
 "column-cad-trace.html",
 "CADトレース（PDF→CAD）の料金と注意点｜7,000円／枚～【大連CADチーム】",
 "PDFや画像をCADデータに変換するCADトレースの料金は7,000円／枚～（50枚以上6,500円／枚）。発注前に確認すべき解像度・縮尺・レイヤーなど、精度を左右するポイントを解説します。",
 "CADトレース",
 "CADトレース（PDF→CAD）の料金と失敗しない発注のポイント",
 "古い図面や他社から受け取ったPDFをCADデータとして再利用したい——そんな場面で使われるのがCADトレースです。この記事では、料金の目安と、発注前に確認しておきたいポイントを整理します。",
 """<h2>CADトレースとは</h2>
<p>PDFや画像として手元にある図面を、AutoCADなどの編集可能なCADデータ（DWG）に変換する作業です。元データが紙やPDFしか残っていない場合でも、トレースによって図面修正や施工図作成の下地として活用できるようになります。当チームでは<a class="il" href="index.html#price">7,000円／枚～</a>で承っています。</p>

<h2>料金の目安</h2>
<table class="atbl"><thead><tr><th>数量（月間）</th><th>料金</th></tr></thead><tbody>
<tr><td>1～49枚</td><td><strong>7,000円／枚</strong></td></tr>
<tr><td>50枚以上</td><td><strong>6,500円／枚</strong></td></tr>
</tbody></table>
<p class="note">※特殊図面・大型図面・複雑な図面については、別途お見積りいたします。</p>

<h2>発注前に確認したい5つのポイント</h2>
<ol>
<li><b>解像度</b>：PDFや画像が粗いと、細い線や文字の判別が難しくなります。</li>
<li><b>縮尺</b>：縮尺が不明だと寸法の再現に影響します。わかる範囲でお知らせください。</li>
<li><b>線の太さ</b>：線種を使い分けたい場合は、どの線を区別するかを指示します。</li>
<li><b>文字</b>：文字をテキストとして起こすか、図形として残すかを確認します。</li>
<li><b>レイヤー構成</b>：用途に応じてレイヤーを分けるかどうかを決めます。</li>
</ol>
<div class="point"><b>精度を左右するのは元データです：</b>可能であれば高解像度のPDFをご支給ください。判別が難しい箇所は、作図前に<b>質疑リスト</b>としてまとめてご確認いただく流れです。</div>

<h2>トレース後の活用</h2>
<p>起こしたCADデータは、そのまま<a class="il" href="cad-service.html">図面修正</a>や施工図作成の下地として使えます。竣工図作成・図面修正は<a class="il" href="index.html#price">1,500円／時間～</a>で対応しており、トレースと修正をまとめてご依頼いただくこともできます。</p>

<h2>納品形式と進め方</h2>
<p>ご指定の形式（DWG／PDFなど）で納品します。進め方は「資料確認 → お見積り → メールで資料受領 → トレース → 社内確認 → 納品」です。日本語でのメール確認に対応していますので、内容や指示の細かい調整もやり取りしながら進められます。</p>""",
 [("PDFからでもCAD化できますか？","はい、PDF・画像等からのCADトレースに対応しています。"),
  ("料金はいくらですか？","1～49枚が7,000円／枚、50枚以上が6,500円／枚です。"),
  ("文字も編集できるようになりますか？","ご指示により、テキストとして起こす／図形として残すを選べます。"),
  ("レイヤーを分けてもらえますか？","用途に応じてレイヤー構成をご相談のうえ対応します。"),
  ("納品形式は指定できますか？","DWG／PDFなど、ご指定の形式で納品いたします。")])

# ============ 3. BIM ============
build(
 "column-bim.html",
 "BIM（Revit）モデリング外注ガイド｜料金・進め方【大連CADチーム】",
 "BIM（Revit）モデリングの外注ガイド。3次元モデリング、干渉チェック、納まり検討の進め方、料金2,900円／時～、対応範囲と注意点を解説します。",
 "BIM",
 "BIM（Revit）モデリングの外注ガイド｜料金・進め方・活かし方",
 "BIMは平面図では見つけにくい設備や構造の干渉を、3次元モデルで事前に確認できる手法です。この記事では、Revitモデリングを外注する際の進め方と、当チームの対応範囲を説明します。",
 """<h2>BIMモデリングでできること</h2>
<p>当チームでは、クライアントからご提供いただいた意匠図・構造施工図を基に、Autodesk Revitで高精度な3次元モデルを作成します。主な業務は次の3つです。</p>
<ul>
<li><b>3次元モデリング</b>：図面情報をもとに建物の形状をモデル化。</li>
<li><b>干渉チェック</b>：構造・設備などの重なりや干渉を事前に検出。</li>
<li><b>3次元納まりの検討</b>：施工前に納まりを立体的に確認。</li>
</ul>

<h2>担当と料金</h2>
<p>BIM専任の担当者が1名在籍しています。施工図経験が10年以上あり、さらに<b>9年間のBIM実務経験</b>を持つ担当が対応します。料金は<b>2,900円／時間～</b>です。図面からモデルを作成する作業量は建物の規模や詳細度によって変わるため、範囲を確認のうえお見積りいたします。</p>

<h2>進め方</h2>
<ol>
<li>意匠図・構造施工図など、モデル化の基となる資料をご支給。</li>
<li>図面内容と作成範囲・詳細度（LOD）を確認。</li>
<li>Revitで3次元モデルを作成。</li>
<li>干渉チェック、3次元納まりの検討。</li>
<li>ご指定の形式でモデルおよび関連図面を納品。</li>
</ol>
<div class="point"><b>着手前にそろえたい資料：</b>意匠図・構造施工図に加え、可能であれば設備図もご支給ください。情報が揃うほど、モデルと実際の納まりの整合性が高まります。</div>

<h2>施工図との連携</h2>
<p>当チームは施工図・設計図にも対応しているため、<a class="il" href="cad-service.html">2次元図面</a>と3次元モデルを一貫して扱えます。モデル作成で見つかった納まりの課題を、そのまま施工図の修正に反映できる点が特長です。</p>

<h2>対応範囲について</h2>
<div class="note">基本設計・実施設計、および電気設備の専門業務は現在お受けしておりません。ご不明な点は<a class="il" href="index.html#contact">お問い合わせ</a>時にご確認ください。</div>""",
 [("BIMモデルはどのソフトで作成しますか？","Autodesk Revitを使用します。"),
  ("対応できる業務は？","3次元モデリング、干渉チェック、3次元納まりの検討に対応します。"),
  ("料金はいくらですか？","2,900円／時間～です。範囲を確認のうえお見積りします。"),
  ("基となる図面は何が必要ですか？","意匠図・構造施工図をご支給ください。可能であれば設備図もご支給ください。"),
  ("電気設備のBIMも依頼できますか？","電気設備の専門業務は現在お受けしておりません。")])

# ============ 4. 設備・積算 ============
build(
 "column-mep.html",
 "設備施工図・積算（数量拾い）の外注ガイド｜料金と範囲【大連CADチーム】",
 "設備施工図・積算の外注ガイド。機械設備（空調・換気・衛生配管）の施工図、竣工図、数量拾い出し、Excel集計表の作成に対応。料金2,900円／時～、対応ソフトも紹介。",
 "設備・積算",
 "設備施工図・積算（数量拾い）の外注ガイド｜料金と対応範囲",
 "設備図は建築図と異なる専門知識が必要で、外注先選びに悩むケースが多くあります。この記事では、当チームが対応する設備施工図と積算業務の範囲、体制、料金を整理します。",
 """<h2>対応する設備施工図の範囲</h2>
<p>当チームでは、<b>機械設備</b>（空調・換気・衛生配管）の施工図作成と竣工図作成に対応しています。設備専任の担当者が3名在籍し、うち1名は<b>20年の実務経験を持つ元検査課長</b>です。残る2名もいずれも15年以上の実務経験者です。</p>
<table class="atbl"><thead><tr><th>担当</th><th>経験</th></tr></thead><tbody>
<tr><td>設備専任 1名</td><td><strong>20年（元検査課長）</strong></td></tr>
<tr><td>設備専任 2名</td><td><strong>15年以上</strong></td></tr>
</tbody></table>

<h2>積算（数量拾い）とは</h2>
<p>図面から機器や配管の数量を拾い出し、<b>Excel集計表</b>にまとめる業務です。ゼネコン・サブコンでの見積り経験を活かし、正確な数量拾い出しに対応します。見積り作業の下準備や、発注数量の確認にご活用いただけます。</p>

<h2>料金と対応ソフト</h2>
<p>設備施工図作成・積算の料金は<b>2,900円／時間～</b>です。対応ソフトはAutoCAD、<b>Tfas（主力）</b>、Rebro（基本操作）です。使用ソフトにご指定がある場合は、お問い合わせ時にご相談ください。</p>
<div class="point"><b>品質管理：</b>作図後は必ず社内ダブルチェックを実施します。事前の疑点整理を徹底し、手戻りを防ぐ体制です。</div>

<h2>対象外となる業務</h2>
<div class="note">基本設計・実施設計、および<b>電気設備の専門業務</b>は現在お受けしておりません。機械設備（空調・換気・衛生配管）が対象です。</div>

<h2>ご依頼の流れ</h2>
<p>まずは図面内容と範囲をご相談ください。作業量に基づき正式見積もりをご提示し、メールで資料を受領して着手します。作図中に不整合を見つけた場合は質疑リストを速やかに提出し、社内確認を経てご指定形式で納品します。初回は<a class="il" href="index.html#contact">無料のテスト作図</a>も承っています。</p>""",
 [("どの設備に対応していますか？","機械設備（空調・換気・衛生配管）の施工図・竣工図に対応します。"),
  ("積算（数量拾い）も依頼できますか？","はい。機器・配管の数量拾い出しとExcel集計表作成に対応します。"),
  ("料金はいくらですか？","2,900円／時間～です。作業範囲を確認のうえお見積りします。"),
  ("対応ソフトは何ですか？","AutoCAD、Tfas（主力）、Rebro（基本操作）に対応します。"),
  ("電気設備も対応範囲ですか？","電気設備の専門業務は現在お受けしておりません。")])

print("done")
