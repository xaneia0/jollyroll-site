#!/usr/bin/env python3
"""jollyroll.online statik site üreticisi. Çalıştır: python3 build.py"""
import json, os, re, html, datetime
from content import PAGES, HOME

SITE = "https://jollyroll.online"
STORE = "https://apps.apple.com/tr/app/id6764370366"
OUT = os.path.join(os.path.dirname(__file__), "..")
TODAY = datetime.date(2026, 12, 14)
TODAY_TR = "14 Aralık 2026"
AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]

def page_date(p):
    """Sayfanın yayın tarihi: content.py'de "date": "YYYY-MM-DD" varsa o, yoksa TODAY."""
    return datetime.date.fromisoformat(p["date"]) if p.get("date") else TODAY

def tr_date(d):
    return f"{d.day} {AYLAR[d.month - 1]} {d.year}"

APPLE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.4 12.6c0-2.4 2-3.6 2.1-3.7-1.2-1.7-3-1.9-3.6-2-1.5-.2-3 .9-3.7.9-.8 0-2-.9-3.2-.9-1.7 0-3.2 1-4 2.4-1.7 3-.4 7.4 1.2 9.8.8 1.2 1.8 2.5 3 2.4 1.2 0 1.7-.8 3.1-.8 1.5 0 1.9.8 3.2.8 1.3 0 2.1-1.2 2.9-2.4.9-1.4 1.3-2.7 1.3-2.8 0 0-2.4-1-2.3-3.7zM14 5.4c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1.1.1 2.1-.6 2.8-1.4z"/></svg>'

def store(ct):
    return f"{STORE}?ct={ct}"

def esc(s):
    return html.escape(s, quote=True)

def slugify(s):
    tr = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
    s = s.translate(tr).lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

APP_LD = {
    "@context": "https://schema.org", "@type": "MobileApplication",
    "name": "Jolly Roll - Parti Oyunları", "operatingSystem": "iOS",
    "applicationCategory": "GameApplication", "inLanguage": "tr",
    "url": SITE + "/", "installUrl": STORE,
    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "TRY"},
    "description": "Arkadaşlarla ve çiftlerle tek telefonda oynanan parti oyunu: Saatli Bomba, Doğruluk mu Cesaret mi, Kim Daha Çok, Ben Hiç ve daha fazlası.",
}

def head(title, desc, path, ld_list, og_type="website"):
    url = SITE + path
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld_list)
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="apple-itunes-app" content="app-id=6764370366">
<meta name="theme-color" content="#1b1033">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="tr_TR">
<meta property="og:site_name" content="Jolly Roll">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/favicon-48.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,900;1,900&family=Poppins:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
var jrC=null;try{{jrC=localStorage.getItem('jr_consent');}}catch(e){{}}
gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500}});
if(jrC==='yes'){{gtag('consent','update',{{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'}});}}
gtag('js',new Date());</script>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-MDN95P9H"></script>

{lds}
</head>
<body>
<header class="site-header"><div class="container">
  <a class="logo" href="/">Jolly <span>Roll</span></a>
  <nav class="nav">
    <a href="/dogruluk-mu-cesaret-mi-sorulari/">Doğruluk mu Cesaret mi</a>
    <a href="/ben-hic-sorulari/">Ben Hiç</a>
    <a href="/evde-arkadaslarla-oynanacak-oyunlar/">Ev Oyunları</a>
    <a class="btn btn-sm" href="{store('header')}">{APPLE} İndir</a>
  </nav>
</div></header>
"""

def footer(ct):
    links = "".join(f'<a href="/{p["slug"]}/">{esc(p["nav"])}</a>' for p in PAGES)
    return f"""
<footer class="site-footer"><div class="container">
  <div class="cols">
    <div><a class="logo" href="/">Jolly <span>Roll</span></a><p style="margin-top:8px;max-width:320px">Arkadaşlarla ve çiftlerle tek telefonda oynanan parti oyunu. App Store'da ücretsiz.</p></div>
    <div><h4>Soru listeleri ve oyunlar</h4>{links}</div>
    <div><h4>Uygulama</h4><a href="{store(ct+'_footer')}">App Store'dan indir</a><a href="/#sss">Sık sorulan sorular</a><a href="/gizlilik/">Gizlilik</a></div>
  </div>
  <p style="margin-top:26px">© 2026 Jolly Roll. Apple ve App Store, Apple Inc.'in ticari markalarıdır.</p>
</div></footer>
<div class="sticky-cta"><a class="btn" href="{store(ct+'_sticky')}">{APPLE} Jolly Roll'u ücretsiz indir</a></div>
<script>(function(){{try{{var u=new URLSearchParams(location.search).get('utm_content');if(!u)return;u=u.replace(/[^\w-]/g,'').slice(0,40);document.querySelectorAll('a[href*="apps.apple.com"]').forEach(function(a){{a.href=a.href.replace(/ct=[^&]*/,'ct=meta_'+u);}});}}catch(e){{}}}})();</script>
<div id="jr-cookie" class="cookie" hidden><p>Siteyi geliştirmek ve reklamlarımızı ölçmek için çerez kullanıyoruz. <a href="/gizlilik/">Ayrıntılar</a></p><div><button type="button" class="btn btn-sm btn-ghost" data-c="no">Reddet</button><button type="button" class="btn btn-sm" data-c="yes">Kabul et</button></div></div>
<script>(function(){{
var PIX='3643245272517743';
function px(){{if(window.fbq)return;!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init',PIX);fbq('track','PageView');}}
var c=null;try{{c=localStorage.getItem('jr_consent');}}catch(e){{}}
var box=document.getElementById('jr-cookie');
if(c==='yes'){{px();}}else if(c!=='no'){{box.hidden=false;}}
box.addEventListener('click',function(e){{var v=e.target.getAttribute('data-c');if(!v)return;try{{localStorage.setItem('jr_consent',v);}}catch(x){{}}box.hidden=true;
if(v==='yes'){{gtag('consent','update',{{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'}});px();}}}});
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href*="apps.apple.com"]');if(!a)return;
gtag('event','app_store_click',{{link_url:a.href,page_path:location.pathname}});if(window.fbq)fbq('track','Lead',{{content_name:'App Store'}});}},true);
}})();</script>
</body>
</html>
"""

def inline_cta(text, sub, img, ct):
    return f"""<div class="inline-cta"><img src="/assets/{img}" alt="" width="92" height="115" loading="lazy">
<div><b>{esc(text)}</b><span>{esc(sub)}</span><a class="btn btn-sm" href="{store(ct)}">{APPLE} Ücretsiz indir</a></div></div>"""

def faq_html(faqs):
    return "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in faqs)

def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in faqs]}

def build_page(p):
    path = f"/{p['slug']}/"
    ct = p["ct"]
    pd = page_date(p)
    blocks, toc = [], []
    count = 0
    for i, sec in enumerate(p["sections"]):
        sid = slugify(sec["h2"])
        toc.append(f'<li><a href="#{sid}">{esc(sec["h2"])}</a></li>')
        part = f'<h2 id="{sid}">{esc(sec["h2"])}</h2>'
        for para in sec.get("intro", []):
            part += f"<p>{para}</p>"
        if sec.get("items"):
            count += len(sec["items"])
            part += '<ol class="qlist">' + "".join(f"<li>{esc(x)}</li>" for x in sec["items"]) + "</ol>"
        for g in sec.get("games", []):
            tags = "".join(f"<span>{esc(t)}</span>" for t in g.get("tags", []))
            part += f'<div class="game"><h3>{esc(g["name"])}</h3><p>{g["how"]}</p><div class="tags">{tags}</div></div>'
        for para in sec.get("outro", []):
            part += f"<p>{para}</p>"
        blocks.append(part)
        if i == 0 or (i == len(p["sections"]) // 2 and len(p["sections"]) > 3):
            c = p["ctas"][0 if i == 0 else 1]
            blocks.append(inline_cta(c[0], c[1], c[2], f"{ct}_{'ust' if i == 0 else 'orta'}"))
    if p.get("related"):
        rel = [x for s in p["related"] for x in PAGES if x["slug"] == s][:3]
    else:
        rel = [x for x in PAGES if x["slug"] != p["slug"]][:3]
    related = "".join(f'<a class="card" href="/{r["slug"]}/"><div class="emoji">{r["emoji"]}</div><h3 style="margin-top:10px">{esc(r["nav"])}</h3><p>{esc(r["card"])}</p><span class="more">Listeyi aç →</span></a>' for r in rel)
    lds = [
        {"@context": "https://schema.org", "@type": "Article", "headline": p["h1"], "description": p["desc"],
         "inLanguage": "tr", "datePublished": pd.isoformat(), "dateModified": pd.isoformat(),
         "author": {"@type": "Organization", "name": "Jolly Roll"},
         "publisher": {"@type": "Organization", "name": "Jolly Roll", "logo": {"@type": "ImageObject", "url": SITE + "/assets/og.jpg"}},
         "image": SITE + "/assets/og.jpg", "mainEntityOfPage": SITE + path},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Jolly Roll", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": p["nav"], "item": SITE + path}]},
        faq_ld(p["faqs"]),
    ]
    body = f"""
<main>
<div class="narrow article-head">
  <div class="crumbs"><a href="/">Jolly Roll</a> › {esc(p['nav'])}</div>
  <h1>{esc(p['h1'])}</h1>
  <p class="lead">{p['lead']}</p>
  <p class="updated">Güncellendi: {tr_date(pd)}</p>
  <nav class="toc" aria-label="İçindekiler"><strong>İçindekiler</strong><ol>{''.join(toc)}<li><a href="#sss">Sık sorulan sorular</a></li></ol></nav>
</div>
<article class="narrow prose">
{''.join(blocks)}
{inline_cta(p['ctas'][-1][0], p['ctas'][-1][1], p['ctas'][-1][2], ct+'_alt')}
<h2 id="sss">Sık sorulan sorular</h2>
{faq_html(p['faqs'])}
<div class="related"><h2 style="margin-top:0">Bunlar da hoşuna gidebilir</h2><div class="grid grid-3">{related}</div></div>
</article>
</main>"""
    html_out = head(p["title"], p["desc"], path, lds, "article") + body + footer(ct)
    d = os.path.join(OUT, p["slug"])
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(html_out)
    return path, count

def build_home():
    h = HOME
    modes = "".join(f'<div class="card"><div class="emoji">{m[0]}</div><h3 style="margin-top:10px">{esc(m[1])}</h3><p>{esc(m[2])}</p></div>' for m in h["modes"])
    steps = "".join(f'<div class="card"><h3>{esc(s[0])}</h3><p>{esc(s[1])}</p></div>' for s in h["steps"])
    guides = "".join(f'<a class="card" href="/{p["slug"]}/"><div class="emoji">{p["emoji"]}</div><h3 style="margin-top:10px">{esc(p["nav"])}</h3><p>{esc(p["card"])}</p><span class="more">Listeyi aç →</span></a>' for p in PAGES)
    shots = "".join(f'<img src="/assets/{x}" alt="{esc(a)}" width="540" height="675" loading="lazy">' for x, a in h["shots"])
    lds = [APP_LD, faq_ld(h["faqs"]),
           {"@context": "https://schema.org", "@type": "WebSite", "name": "Jolly Roll", "url": SITE + "/", "inLanguage": "tr"},
           {"@context": "https://schema.org", "@type": "Organization", "name": "Jolly Roll", "url": SITE + "/", "logo": SITE + "/assets/og.jpg"}]
    body = f"""
<main>
<section class="hero"><div class="container">
  <div>
    <span class="eyebrow">Arkadaş &amp; çift akşamları için</span>
    <h1>Telefonu ortaya koy, <em>gece başlasın.</em></h1>
    <p class="lead">{h['lead']}</p>
    <div class="ctas"><a class="btn" href="{store('home_hero')}">{APPLE} App Store'dan ücretsiz indir</a><a class="btn btn-ghost" href="#modlar">Modları gör</a></div>
    <p class="meta">iPhone için · Ücretsiz indir · Türkçe</p>
  </div>
  <div class="hero-art"><img src="/assets/bomba.jpg" alt="Jolly Roll Saatli Bomba modu" width="540" height="675"><img src="/assets/dcm.jpg" alt="Jolly Roll Doğruluk mu Cesaret mi modu" width="540" height="675"></div>
</div></section>

<section id="modlar"><div class="container">
  <h2 class="section-title">Her ortama bir mod</h2>
  <p class="section-sub">Kalabalık bir ev partisi de olabilir, iki kişilik bir çift akşamı da. Jolly Roll'da hangi ortamdaysanız ona uygun bir oyun var.</p>
  <div class="grid grid-4">{modes}</div>
</div></section>

<section><div class="container">
  <h2 class="section-title">Nasıl oynanır?</h2>
  <div class="grid grid-3 steps">{steps}</div>
  <div class="shots">{shots}</div>
</div></section>

<section><div class="container">
  <h2 class="section-title">Ücretsiz soru listeleri ve oyun fikirleri</h2>
  <p class="section-sub">Uygulamayı indirmeden önce bile işinize yarasın diye hazırladık. Hepsi yazdırılabilir, ekran görüntüsü alınabilir, arkadaş grubuna atılabilir.</p>
  <div class="grid grid-3">{guides}</div>
</div></section>

<section><div class="container">
  <div class="cta-band"><div><h2>Bu akşamın oyunu hazır.</h2><p>Jolly Roll'u indir, telefonu ortaya koy, gerisini oyun halletsin.</p></div><a class="btn" href="{store('home_band')}">{APPLE} Ücretsiz indir</a></div>
</div></section>

<section id="sss"><div class="narrow">
  <h2 class="section-title">Sık sorulan sorular</h2>
  <div style="margin-top:18px">{faq_html(h['faqs'])}</div>
</div></section>
</main>"""
    out = head(h["title"], h["desc"], "/", lds) + body + footer("home")
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(out)

def build_misc(paths):
    latest = max([TODAY] + [page_date(p) for p in PAGES])
    urls = [("/", latest)] + [(f"/{p['slug']}/", page_date(p)) for p in PAGES] + [("/gizlilik/", TODAY)]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u, d in urls:
        sm += f"  <url><loc>{SITE}{u}</loc><lastmod>{d.isoformat()}</lastmod></url>\n"
    sm += "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    open(os.path.join(OUT, "CNAME"), "w").write("jollyroll.online\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")

    gz = head("Gizlilik Politikası | Jolly Roll", "jollyroll.online web sitesinin gizlilik politikası.", "/gizlilik/", [])
    gz += f"""<main><div class="narrow article-head"><div class="crumbs"><a href="/">Jolly Roll</a> › Gizlilik</div><h1>Gizlilik Politikası</h1><p class="updated">Güncellendi: {TODAY_TR}</p></div>
<article class="narrow prose">
<p>Bu sayfa, <b>jollyroll.online</b> web sitesini ziyaret ettiğinizde hangi bilgilerin işlendiğini açıklar. Jolly Roll uygulamasının gizlilik bilgileri için uygulamanın <a href="{STORE}">App Store sayfasındaki</a> “Uygulama Gizliliği” bölümüne bakabilirsiniz.</p>
<h2>Topladığımız bilgiler</h2>
<p>Bu web sitesinde üyelik, form ya da yorum alanı yoktur; sizden ad, e-posta veya telefon gibi kişisel bilgi istemiyoruz.</p>
<h2>Üçüncü taraf hizmetler</h2>
<p>Site GitHub Pages üzerinde barındırılır ve yazı tipleri Google Fonts üzerinden yüklenir. Bu hizmetler, sayfayı size iletebilmek için IP adresi ve tarayıcı bilgisi gibi teknik verileri kendi politikaları kapsamında işleyebilir. Reklamlarımıza tıklayarak geldiyseniz bağlantıdaki kampanya etiketi, App Store'a geçtiğinizde hangi reklamdan geldiğinizi anlamamız için App Store bağlantısına eklenir.</p>
<h2>Çerezler ve ölçüm</h2>
<p>Siteyi nasıl kullandığınızı anlamak için Google Analytics, reklamlarımızın sonuçlarını ölçmek için Meta Pikseli kullanırız. Bu araçlar yalnızca sitenin altındaki bildirimde <b>“Kabul et”</b> seçtiğinizde çerez kullanır ve Meta Pikseli ancak onayınızdan sonra yüklenir. “Reddet” seçerseniz çerez bırakılmaz; Google Analytics bu durumda yalnızca kimlik içermeyen, çerezsiz sinyaller gönderebilir. Tercihinizi değiştirmek için tarayıcınızın site verilerini temizlemeniz yeterlidir.</p>
<h2>Değişiklikler</h2>
<p>Bu politikayı zaman zaman güncelleyebiliriz; güncel sürüm her zaman bu sayfada yer alır.</p>
</article></main>""" + footer("gizlilik")
    os.makedirs(os.path.join(OUT, "gizlilik"), exist_ok=True)
    open(os.path.join(OUT, "gizlilik", "index.html"), "w", encoding="utf-8").write(gz)
    nf = head("Sayfa bulunamadı | Jolly Roll", "Aradığın sayfa bulunamadı.", "/404.html", []).replace('<meta name="robots" content="index,follow,max-image-preview:large">', '<meta name="robots" content="noindex">')
    nf += f'<main class="narrow article-head"><h1>Bu sayfa kaybolmuş 🎲</h1><p class="lead">Aradığın sayfayı bulamadık. <a href="/">Ana sayfaya dön</a> ya da oyuna başla.</p><p style="margin-top:20px"><a class="btn" href="{store("404")}">{APPLE} Jolly Roll\'u indir</a></p></main>' + footer("404")
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(nf)

if __name__ == "__main__":
    paths = []
    for p in PAGES:
        path, n = build_page(p)
        paths.append(path)
        print(f"{path}  {n} madde")
    build_home()
    build_misc(paths)
    print("tamam")
