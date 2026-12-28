#!/usr/bin/env python3
"""jollyroll.online statik site üreticisi (çok dilli). Repo kökünden çalıştır: python3 _src/build.py

- Türkçe içerik: _src/content.py  -> site kökü (/)
- Diğer diller:  _src/i18n/<kod>.py -> /<kod>/
- Aynı konudaki sayfalar "key" ile eşleşir; hreflang etiketleri buna göre üretilir.
  Türkçe sayfaların key'leri aşağıdaki TR_KEYS sözlüğünde.
"""
import json, os, re, html, datetime, importlib, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SITE = "https://jollyroll.online"
APP_ID = "6764370366"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
TODAY = datetime.date(2026, 12, 14)
_now = datetime.date.today()
SEO_YEAR = _now.year + 1 if _now.month == 12 and _now.day >= 15 else _now.year   # başlıklardaki {YEAR}
ASSET_V = "20261228"   # style.css önbellek sürümü; CSS değişince artır

TR_KEYS = {
    "dogruluk-mu-cesaret-mi-sorulari": "dcm",
    "ben-hic-sorulari": "nhie",
    "kim-daha-cok-sorulari": "mlt",
    "ciftlere-sorulacak-sorular": "couples",
    "evde-arkadaslarla-oynanacak-oyunlar": "homegames",
    "yilbasi-oyunlari": "newyear",
}

APPLE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.4 12.6c0-2.4 2-3.6 2.1-3.7-1.2-1.7-3-1.9-3.6-2-1.5-.2-3 .9-3.7.9-.8 0-2-.9-3.2-.9-1.7 0-3.2 1-4 2.4-1.7 3-.4 7.4 1.2 9.8.8 1.2 1.8 2.5 3 2.4 1.2 0 1.7-.8 3.1-.8 1.5 0 1.9.8 3.2.8 1.3 0 2.1-1.2 2.9-2.4.9-1.4 1.3-2.7 1.3-2.8 0 0-2.4-1-2.3-3.7zM14 5.4c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1.1.1 2.1-.6 2.8-1.4z"/></svg>'

# Dil ayarları ve arayüz metinleri. "store": o dildeki App Store linki (TR için tr mağazası, diğerlerinde
# kullanıcının kendi ülkesine yönlenen genel link).
LANGS = {
 "tr": dict(name="Türkçe", locale="tr_TR", dir="ltr", prefix="", store=f"https://apps.apple.com/tr/app/id{APP_ID}", module="content",
   months=["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"], date="{d} {m} {y}",
   download="İndir", nav=[("dcm","Doğruluk mu Cesaret mi"),("nhie","Ben Hiç"),("homegames","Ev Oyunları")],
   tagline="Arkadaşlarla ve çiftlerle tek telefonda oynanan parti oyunu. App Store'da ücretsiz.",
   f_lists="Soru listeleri ve oyunlar", f_app="Uygulama", f_dl="App Store'dan indir", faq="Sık sorulan sorular", privacy="Gizlilik",
   tm="Apple ve App Store, Apple Inc.'in ticari markalarıdır.", sticky="Jolly Roll'u ücretsiz indir", free_dl="Ücretsiz indir",
   cookie="Siteyi geliştirmek ve reklamlarımızı ölçmek için çerez kullanıyoruz.", details="Ayrıntılar", reject="Reddet", accept="Kabul et",
   open_list="Listeyi aç →", updated="Güncellendi", toc="İçindekiler", related="Bunlar da hoşuna gidebilir", langs="Diller",
   eyebrow="Arkadaş &amp; çift akşamları için", h1="Telefonu ortaya koy, <em>gece başlasın.</em>", hero_cta="App Store'dan ücretsiz indir",
   see_modes="Modları gör", meta="iPhone için · Ücretsiz indir · Türkçe", modes_t="Her ortama bir mod",
   modes_s="Kalabalık bir ev partisi de olabilir, iki kişilik bir çift akşamı da. Jolly Roll'da hangi ortamdaysanız ona uygun bir oyun var.",
   how_t="Nasıl oynanır?", guides_t="Ücretsiz soru listeleri ve oyun fikirleri",
   guides_s="Uygulamayı indirmeden önce bile işinize yarasın diye hazırladık. Hepsi yazdırılabilir, ekran görüntüsü alınabilir, arkadaş grubuna atılabilir.",
   band_t="Bu akşamın oyunu hazır.", band_s="Jolly Roll'u indir, telefonu ortaya koy, gerisini oyun halletsin.",
   alt_bomb="Jolly Roll Saatli Bomba modu", alt_dcm="Jolly Roll Doğruluk mu Cesaret mi modu",
   app_name="Jolly Roll - Parti Oyunları", app_desc="Arkadaşlarla ve çiftlerle tek telefonda oynanan parti oyunu: Saatli Bomba, Doğruluk mu Cesaret mi, Kim Daha Çok, Ben Hiç ve daha fazlası.",
   currency="TRY", faq_id="sss", modes_id="modlar", ct=""),
}

def load_langs():
    """_src/i18n altındaki her dil dosyası kendi UI sözlüğünü (UI) ve içeriğini (HOME, PAGES) taşır."""
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "i18n")
    if not os.path.isdir(d):
        return
    for fn in sorted(os.listdir(d)):
        if fn.endswith(".py") and not fn.startswith("_"):
            code = fn[:-3]
            mod = importlib.import_module(f"i18n.{code}")
            ui = dict(mod.UI)
            ui.setdefault("prefix", f"/{code}")
            ui.setdefault("store", f"https://apps.apple.com/app/id{APP_ID}")
            ui.setdefault("dir", "ltr")
            ui.setdefault("ct", f"{code}_")
            ui["module"] = f"i18n.{code}"
            for pg in getattr(mod, "PAGES", []):
                pg.setdefault("date", ui.get("published", "2026-12-26"))
            LANGS[code] = ui

CONTENT = {}   # code -> (HOME, PAGES)
KEYINDEX = {}  # key -> {code: path}

def asset(code, name):
    """Dile özel görsel varsa onu kullan (assets/<dil>/<ad>), yoksa ortak görsel."""
    if code and code != "tr" and os.path.exists(os.path.join(OUT, "assets", code, name)):
        return f"/assets/{code}/{name}"
    return f"/assets/{name}"

def img_(code, name):
    return img(code, name)

def img(code, name):
    """<img> için: WebP sürümü varsa onu ver (og görselleri hariç)."""
    u = asset(code, name)
    w = u.rsplit(".", 1)[0] + ".webp"
    return w if os.path.exists(os.path.join(OUT, w.lstrip("/"))) else u

def esc(s):
    return html.escape(s, quote=True)

def slugify(s):
    tr = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
    s = s.translate(tr).lower()
    a = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    if len(a) >= 3:
        return a
    return re.sub(r"[^\w]+", "-", s, flags=re.UNICODE).strip("-") or "bolum"

def page_pub(p):
    return datetime.date.fromisoformat(p["date"]) if p.get("date") else TODAY

def page_date(p):
    """Son güncelleme: "updated" varsa o, yoksa yayın tarihi."""
    if p.get("updated"):
        return datetime.date.fromisoformat(p["updated"])
    return datetime.date.fromisoformat(p["date"]) if p.get("date") else TODAY

def fmt_date(L, d):
    return L["date"].format(d=d.day, m=L["months"][d.month - 1], y=d.year)

def store(L, ct):
    return f"{L['store']}?ct={L['ct']}{ct}"

def page_path(L, slug):
    return f"{L['prefix']}/{slug}/"

def home_path(L):
    return f"{L['prefix']}/"

def page_key(code, p):
    return p.get("key") or (TR_KEYS.get(p["slug"]) if code == "tr" else None)

def hreflang_links(alts):
    """alts: {code: path}. x-default = İngilizce, yoksa Türkçe."""
    if not alts or len(alts) < 2:
        return ""
    out = [f'<link rel="alternate" hreflang="{c}" href="{SITE}{p}">' for c, p in alts.items()]
    xd = alts.get("en") or alts.get("tr")
    out.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}{xd}">')
    return "\n".join(out)

def nav_href(L, code, key):
    for p in CONTENT[code][1]:
        if page_key(code, p) == key:
            return page_path(L, p["slug"])
    return home_path(L)

def head(L, code, title, desc, path, ld_list, og_type="website", alts=None, robots="index,follow,max-image-preview:large"):
    url = SITE + path
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld_list)
    navs = "".join(f'<a href="{nav_href(L, code, k)}">{esc(t)}</a>' for k, t in L["nav"])
    return f"""<!DOCTYPE html>
<html lang="{code}" dir="{L['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
{hreflang_links(alts)}
<meta name="robots" content="{robots}">
<meta name="apple-itunes-app" content="app-id={APP_ID}">
<meta name="theme-color" content="#1b1033">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="{L['locale']}">
<meta property="og:site_name" content="Jolly Roll">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{asset(code, 'og.jpg')}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/favicon-48.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/playfair-display-latin-900-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/poppins-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css?v={ASSET_V}">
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
  <a class="logo" href="{home_path(L)}">Jolly <span>Roll</span></a>
  <nav class="nav">
    {navs}
    <a class="btn btn-sm" href="{store(L, 'header')}">{APPLE} {esc(L['download'])}</a>
  </nav>
</div></header>
"""

def lang_switch(current):
    items = []
    for c, L in LANGS.items():
        cls = ' aria-current="true" style="color:var(--cream)"' if c == current else ""
        items.append(f'<a href="{home_path(L)}" hreflang="{c}" lang="{c}"{cls}>{esc(L["name"])}</a>')
    return "".join(items)

def footer(L, code, ct):
    links = "".join(f'<a href="{page_path(L, p["slug"])}">{esc(p["nav"])}</a>' for p in CONTENT[code][1])
    return f"""
<footer class="site-footer"><div class="container">
  <div class="cols">
    <div><a class="logo" href="{home_path(L)}">Jolly <span>Roll</span></a><p style="margin-top:8px;max-width:320px">{esc(L['tagline'])}</p></div>
    <div><h4>{esc(L['f_lists'])}</h4>{links}</div>
    <div><h4>{esc(L['f_app'])}</h4><a href="{store(L, ct+'_footer')}">{esc(L['f_dl'])}</a><a href="{home_path(L)}#{L['faq_id']}">{esc(L['faq'])}</a><a href="/gizlilik/">{esc(L['privacy'])}</a></div>
    <div><h4>{esc(L['langs'])}</h4>{lang_switch(code)}</div>
  </div>
  <p style="margin-top:26px">© 2026 Jolly Roll. {esc(L['tm'])}</p>
</div></footer>
<div class="sticky-cta"><a class="btn" href="{store(L, ct+'_sticky')}">{APPLE} {esc(L['sticky'])}</a></div>
<div id="jr-cookie" class="cookie" hidden><p>{esc(L['cookie'])} <a href="/gizlilik/">{esc(L['details'])}</a></p><div><button type="button" class="btn btn-sm btn-ghost" data-c="no">{esc(L['reject'])}</button><button type="button" class="btn btn-sm" data-c="yes">{esc(L['accept'])}</button></div></div>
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
<script>(function(){{try{{var u=new URLSearchParams(location.search).get('utm_content');if(!u)return;u=u.replace(/[^\\w-]/g,'').slice(0,40);document.querySelectorAll('a[href*="apps.apple.com"]').forEach(function(a){{a.href=a.href.replace(/ct=[^&]*/,'ct=meta_'+u);}});}}catch(e){{}}}})();</script>
</body>
</html>
"""

def inline_cta(L, text, sub, img, ct):
    return f"""<div class="inline-cta"><img src="{img_(L.get('prefix', '').strip('/'), img)}" alt="" width="92" height="115" loading="lazy">
<div><b>{esc(text)}</b><span>{esc(sub)}</span><a class="btn btn-sm" href="{store(L, ct)}">{APPLE} {esc(L['free_dl'])}</a></div></div>"""

def faq_html(faqs):
    return "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in faqs)

def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in faqs]}

def write(path, text):
    full = os.path.join(OUT, path.strip("/"), "index.html") if not path.endswith(".html") else os.path.join(OUT, path.strip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)

def build_page(code, p):
    L = LANGS[code]
    PAGES = CONTENT[code][1]
    path = page_path(L, p["slug"])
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
            blocks.append(inline_cta(L, c[0], c[1], c[2], f"{ct}_{'ust' if i == 0 else 'orta'}"))
    if p.get("related"):
        rel = [x for s in p["related"] for x in PAGES if x["slug"] == s][:3]
    else:
        rel = [x for x in PAGES if x["slug"] != p["slug"]][:3]
    related = "".join(f'<a class="card" href="{page_path(L, r["slug"])}"><div class="emoji">{r["emoji"]}</div><h3 style="margin-top:10px">{esc(r["nav"])}</h3><p>{esc(r["card"])}</p><span class="more">{esc(L["open_list"])}</span></a>' for r in rel)
    lds = [
        {"@context": "https://schema.org", "@type": "Article", "headline": p["h1"], "description": p["desc"],
         "inLanguage": code, "datePublished": page_pub(p).isoformat(), "dateModified": pd.isoformat(),
         "author": {"@type": "Organization", "name": "Jolly Roll"},
         "publisher": {"@type": "Organization", "name": "Jolly Roll", "logo": {"@type": "ImageObject", "url": SITE + "/assets/og.jpg"}},
         "image": SITE + "/assets/og.jpg", "mainEntityOfPage": SITE + path},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Jolly Roll", "item": SITE + home_path(L)},
            {"@type": "ListItem", "position": 2, "name": p["nav"], "item": SITE + path}]},
        faq_ld(p["faqs"]),
    ]
    key = page_key(code, p)
    alts = KEYINDEX.get(key) if key else None
    body = f"""
<main>
<div class="narrow article-head">
  <div class="crumbs"><a href="{home_path(L)}">Jolly Roll</a> › {esc(p['nav'])}</div>
  <h1>{esc(p['h1'])}</h1>
  <p class="lead">{p['lead']}</p>
  <p class="updated">{esc(L['updated'])}: {fmt_date(L, pd)}</p>
  <nav class="toc" aria-label="{esc(L['toc'])}"><strong>{esc(L['toc'])}</strong><ol>{''.join(toc)}<li><a href="#{L['faq_id']}">{esc(L['faq'])}</a></li></ol></nav>
</div>
<article class="narrow prose">
{''.join(blocks)}
{inline_cta(L, p['ctas'][-1][0], p['ctas'][-1][1], p['ctas'][-1][2], ct+'_alt')}
<h2 id="{L['faq_id']}">{esc(L['faq'])}</h2>
{faq_html(p['faqs'])}
<div class="related"><h2 style="margin-top:0">{esc(L['related'])}</h2><div class="grid grid-3">{related}</div></div>
</article>
</main>"""
    write(path, head(L, code, p["title"], p["desc"], path, lds, "article", alts) + body + footer(L, code, ct))
    return path, count

def build_home(code):
    L = LANGS[code]
    h, PAGES = CONTENT[code]
    modes = "".join(f'<div class="card"><div class="emoji">{m[0]}</div><h3 style="margin-top:10px">{esc(m[1])}</h3><p>{esc(m[2])}</p></div>' for m in h["modes"])
    steps = "".join(f'<div class="card"><h3>{esc(s[0])}</h3><p>{esc(s[1])}</p></div>' for s in h["steps"])
    guides = "".join(f'<a class="card" href="{page_path(L, p["slug"])}"><div class="emoji">{p["emoji"]}</div><h3 style="margin-top:10px">{esc(p["nav"])}</h3><p>{esc(p["card"])}</p><span class="more">{esc(L["open_list"])}</span></a>' for p in PAGES)
    shots = "".join(f'<img src="{img(code, x)}" alt="{esc(a)}" width="540" height="675" loading="lazy">' for x, a in h["shots"])
    app_ld = {"@context": "https://schema.org", "@type": "MobileApplication", "name": L["app_name"], "operatingSystem": "iOS",
              "applicationCategory": "GameApplication", "inLanguage": code, "url": SITE + home_path(L), "installUrl": L["store"],
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": L["currency"]}, "description": L["app_desc"]}
    lds = [app_ld, faq_ld(h["faqs"]),
           {"@context": "https://schema.org", "@type": "WebSite", "name": "Jolly Roll", "url": SITE + home_path(L), "inLanguage": code},
           {"@context": "https://schema.org", "@type": "Organization", "name": "Jolly Roll", "url": SITE + "/", "logo": SITE + "/assets/og.jpg"}]
    alts = {c: home_path(LANGS[c]) for c in LANGS}
    body = f"""
<main>
<section class="hero"><div class="container">
  <div>
    <span class="eyebrow">{L['eyebrow']}</span>
    <h1>{L['h1']}</h1>
    <p class="lead">{h['lead']}</p>
    <div class="ctas"><a class="btn" href="{store(L, 'home_hero')}">{APPLE} {esc(L['hero_cta'])}</a><a class="btn btn-ghost" href="#{L['modes_id']}">{esc(L['see_modes'])}</a></div>
    <p class="meta">{esc(L['meta'])}</p>
  </div>
  <div class="hero-art"><img src="{img(code, 'bomba.jpg')}" alt="{esc(L['alt_bomb'])}" width="540" height="675" fetchpriority="high"><img src="{img(code, 'dcm.jpg')}" alt="{esc(L['alt_dcm'])}" width="540" height="675"></div>
</div></section>

<section id="{L['modes_id']}"><div class="container">
  <h2 class="section-title">{esc(L['modes_t'])}</h2>
  <p class="section-sub">{esc(L['modes_s'])}</p>
  <div class="grid grid-4">{modes}</div>
</div></section>

<section><div class="container">
  <h2 class="section-title">{esc(L['how_t'])}</h2>
  <div class="grid grid-3 steps">{steps}</div>
  <div class="shots">{shots}</div>
</div></section>

<section><div class="container">
  <h2 class="section-title">{esc(L['guides_t'])}</h2>
  <p class="section-sub">{esc(L['guides_s'])}</p>
  <div class="grid grid-3">{guides}</div>
</div></section>

<section><div class="container">
  <div class="cta-band"><div><h2>{esc(L['band_t'])}</h2><p>{esc(L['band_s'])}</p></div><a class="btn" href="{store(L, 'home_band')}">{APPLE} {esc(L['free_dl'])}</a></div>
</div></section>

<section id="{L['faq_id']}"><div class="narrow">
  <h2 class="section-title">{esc(L['faq'])}</h2>
  <div style="margin-top:18px">{faq_html(h['faqs'])}</div>
</div></section>
</main>"""
    write(home_path(L), head(L, code, h["title"], h["desc"], home_path(L), lds, alts=alts) + body + footer(L, code, "home"))

def build_misc():
    TR = LANGS["tr"]
    urls = []
    for code, L in LANGS.items():
        h, PAGES = CONTENT[code]
        latest = max([TODAY] + [page_date(p) for p in PAGES])
        urls.append((home_path(L), latest))
        urls += [(page_path(L, p["slug"]), page_date(p)) for p in PAGES]
    urls.append(("/gizlilik/", TODAY))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u, d in urls:
        sm += f"  <url><loc>{SITE}{u}</loc><lastmod>{d.isoformat()}</lastmod></url>\n"
    sm += "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    open(os.path.join(OUT, "CNAME"), "w").write("jollyroll.online\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")

    gz = head(TR, "tr", "Gizlilik Politikası | Jolly Roll", "jollyroll.online web sitesinin gizlilik politikası.", "/gizlilik/", [])
    gz += f"""<main><div class="narrow article-head"><div class="crumbs"><a href="/">Jolly Roll</a> › Gizlilik</div><h1>Gizlilik Politikası</h1><p class="updated">Güncellendi: {fmt_date(TR, TODAY)}</p></div>
<article class="narrow prose">
<p>Bu sayfa, <b>jollyroll.online</b> web sitesini ziyaret ettiğinizde hangi bilgilerin işlendiğini açıklar. Jolly Roll uygulamasının gizlilik bilgileri için uygulamanın <a href="{TR['store']}">App Store sayfasındaki</a> “Uygulama Gizliliği” bölümüne bakabilirsiniz.</p>
<h2>Topladığımız bilgiler</h2>
<p>Bu web sitesinde üyelik, form ya da yorum alanı yoktur; sizden ad, e-posta veya telefon gibi kişisel bilgi istemiyoruz.</p>
<h2>Üçüncü taraf hizmetler</h2>
<p>Site GitHub Pages üzerinde barındırılır ve yazı tipleri Google Fonts üzerinden yüklenir. Bu hizmetler, sayfayı size iletebilmek için IP adresi ve tarayıcı bilgisi gibi teknik verileri kendi politikaları kapsamında işleyebilir. Reklamlarımıza tıklayarak geldiyseniz bağlantıdaki kampanya etiketi, App Store'a geçtiğinizde hangi reklamdan geldiğinizi anlamamız için App Store bağlantısına eklenir.</p>
<h2>Çerezler ve ölçüm</h2>
<p>Siteyi nasıl kullandığınızı anlamak için Google Analytics, reklamlarımızın sonuçlarını ölçmek için Meta Pikseli kullanırız. Bu araçlar yalnızca sitenin altındaki bildirimde <b>“Kabul et”</b> seçtiğinizde çerez kullanır ve Meta Pikseli ancak onayınızdan sonra yüklenir. “Reddet” seçerseniz çerez bırakılmaz; Google Analytics bu durumda yalnızca kimlik içermeyen, çerezsiz sinyaller gönderebilir. Tercihinizi değiştirmek için tarayıcınızın site verilerini temizlemeniz yeterlidir.</p>
<h2>Değişiklikler</h2>
<p>Bu politikayı zaman zaman güncelleyebiliriz; güncel sürüm her zaman bu sayfada yer alır.</p>
</article></main>""" + footer(TR, "tr", "gizlilik")
    write("/gizlilik/", gz)
    nf = head(TR, "tr", "Sayfa bulunamadı | Jolly Roll", "Aradığın sayfa bulunamadı.", "/404.html", [], robots="noindex")
    nf += f'<main class="narrow article-head"><h1>Bu sayfa kaybolmuş 🎲</h1><p class="lead">Aradığın sayfayı bulamadık. <a href="/">Ana sayfaya dön</a> ya da oyuna başla.</p><p style="margin-top:20px"><a class="btn" href="{store(TR, "404")}">{APPLE} Jolly Roll\'u indir</a></p></main>' + footer(TR, "tr", "404")
    write("/404.html", nf)

def main():
    load_langs()
    for code, L in LANGS.items():
        mod = importlib.import_module(L["module"])
        for p in mod.PAGES:
            for k in ("title", "h1", "desc", "card", "nav"):
                if isinstance(p.get(k), str):
                    p[k] = p[k].replace("{YEAR}", str(SEO_YEAR))
        CONTENT[code] = (mod.HOME, mod.PAGES)
        for p in mod.PAGES:
            k = page_key(code, p)
            if k:
                KEYINDEX.setdefault(k, {})[code] = page_path(L, p["slug"])
    for code in LANGS:
        for p in CONTENT[code][1]:
            path, n = build_page(code, p)
            print(f"{path}  {n} madde")
        build_home(code)
    build_misc()
    print("tamam:", ", ".join(LANGS))

if __name__ == "__main__":
    main()
