"""Yabancı dil sayfaları için yerelleştirilmiş görseller (bomba, dcm, kart, ciftler + og).
TR görselleri (assets/*.jpg) olduğu gibi kalır; çıktılar assets/<dil>/*.jpg.
Kullanım: python3 _src/img/make_imgs.py [dil ...]
Gerekenler: playwright (chromium), Pillow, /tmp/fnt/node_modules/@fontsource/{poppins,playfair-display,cairo}
Kırpılan parçalar (logo, melek, şeytan) _src/img/parts/ altında.
"""
import sys, pathlib, base64, asyncio, io
from PIL import Image
from texts import T

ROOT = pathlib.Path(__file__).resolve().parents[2]
PARTS = pathlib.Path(__file__).parent / "parts"
FS = pathlib.Path("/tmp/fnt/node_modules/@fontsource")

def b64(p, mime):
    return f"data:{mime};base64," + base64.b64encode(pathlib.Path(p).read_bytes()).decode()

def ff(fam, pkg, w, style="normal", subsets=("latin", "latin-ext")):
    out = ""
    for s in subsets:
        f = FS / pkg / "files" / f"{pkg}-{s}-{w}-{style}.woff2"
        if f.exists():
            out += f"@font-face{{font-family:'{fam}';src:url({b64(f,'font/woff2')}) format('woff2');font-weight:{w};font-style:{style}}}"
    return out

FONTS = (ff("Pop", "poppins", 600) + ff("Pop", "poppins", 700) + ff("Pop", "poppins", 800) + ff("Pop", "poppins", 900)
         + ff("PF", "playfair-display", 800) + ff("PF", "playfair-display", 900) + ff("PF", "playfair-display", 900, "italic")
         + ff("Cairo", "cairo", 600, subsets=("arabic", "latin")) + ff("Cairo", "cairo", 800, subsets=("arabic", "latin"))
         + ff("Cairo", "cairo", 900, subsets=("arabic", "latin")))

LOGO = b64(PARTS / "logo.png", "image/png")
ANGEL = b64(PARTS / "angel.png", "image/png")
DEVIL = b64(PARTS / "devil.png", "image/png")

def css(code):
    sans = "'Pop'"
    serif = "'PF'"
    extra = ""
    if code == "ko":
        sans = "'Noto Sans CJK KR','Pop'"
        serif = "'Noto Serif CJK KR','PF'"
        extra = "*{word-break:keep-all}"
    if code == "ar":
        sans = "'Cairo'"
        serif = "'Cairo'"
    return FONTS + f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{font-family:{sans},'Noto Color Emoji',sans-serif;color:#1b1033;position:relative}}
.serif{{font-family:{serif},'Noto Color Emoji',serif}}
.brand{{position:absolute;top:96px;left:72px;display:flex;align-items:center;gap:18px;font-weight:700;font-size:31px}}
[dir=rtl] .brand{{left:auto;right:72px}}
.brand img{{width:68px;height:68px;border-radius:16px}}
.tag{{position:absolute;top:104px;right:72px;padding:12px 26px;border-radius:40px;font-weight:800;font-size:23px;letter-spacing:2px}}
[dir=rtl] .tag{{right:auto;left:72px;letter-spacing:0}}
{extra}
"""

def bomba(t, code):
    b = t["bomb"]
    steps = "".join(f'<div class="st"><b>0{i+1}</b><span>{s}</span></div>' for i, s in enumerate(b["steps"]))
    corner = b["corner"].replace("\n", "<br>")
    return f"""<style>
body{{background:#ffc93c}}
.stripe{{position:absolute;left:0;right:0;height:44px;background:repeating-linear-gradient(135deg,#1b1033 0 36px,#ffc93c 36px 72px)}}
.tag{{background:#1b1033;color:#ffc93c}}
h1{{position:absolute;top:220px;left:72px;right:72px;font-weight:900;font-size:{b.get('size',84)}px;line-height:1.02;letter-spacing:-2px;text-transform:uppercase}}
[dir=rtl] h1{{letter-spacing:0;line-height:1.3}}
h1 .acc{{display:block;color:#ff3d7f;font-style:italic;font-weight:900;text-transform:none;letter-spacing:-1px;font-size:1.06em;margin-top:6px}}
.timer{{position:absolute;top:576px;left:72px;right:72px;height:300px;background:#1d1a22;border-radius:34px;box-shadow:0 18px 0 #111,0 30px 50px rgba(0,0,0,.25);display:flex;align-items:center;padding:0 28px;gap:24px}}
.bomb{{font-size:130px;width:200px;text-align:center}}
.disp{{flex:1;height:224px;background:#2a0c0c;border:2px solid #4a1a1a;border-radius:22px;padding:26px 28px;display:flex;flex-direction:column;justify-content:center}}
.disp .n{{font-weight:900;font-size:150px;line-height:1;color:#ff4d3d;text-shadow:0 0 30px rgba(255,60,40,.7);letter-spacing:4px;direction:ltr;text-align:left}}
.disp .l{{color:#ff7a6b;font-weight:800;font-size:20px;letter-spacing:3px;margin-top:14px}}
[dir=rtl] .disp .l{{letter-spacing:0;font-size:24px}}
.steps{{position:absolute;top:924px;left:72px;right:72px;display:flex;gap:16px}}
.st{{flex:1;background:#fff6e6;border:4px solid #1b1033;border-radius:18px;box-shadow:6px 8px 0 #1b1033;padding:22px 20px;min-height:144px}}
.st b{{display:block;color:#ff3d7f;font-size:22px;font-weight:800;margin-bottom:6px}}
.st span{{font-weight:800;font-size:{b.get('ssize',26)}px;line-height:1.22}}
.btn{{position:absolute;top:1152px;left:72px;background:#1b1033;color:#ffc93c;font-weight:800;font-size:33px;padding:30px 44px;border-radius:60px}}
[dir=rtl] .btn{{left:auto;right:72px}}
.corner{{position:absolute;top:1170px;right:72px;text-align:right;font-weight:700;font-size:23px;line-height:1.35}}
[dir=rtl] .corner{{right:auto;left:72px;text-align:left}}
</style>
<div class="stripe" style="top:0"></div><div class="stripe" style="bottom:0"></div>
<div class="brand"><img src="{LOGO}">Jolly Roll</div><div class="tag">{b['tag']}</div>
<h1>{b['t1']}<br>{b['t2']}<span class="acc serif">{b['acc']}</span></h1>
<div class="timer"><div class="bomb">💣</div><div class="disp"><div class="n">00:03</div><div class="l">{b['timer']}</div></div></div>
<div class="steps">{steps}</div>
<div class="btn">{b['btn']}</div><div class="corner">{corner}</div>"""

def dcm(t, code):
    d = t["dcm"]
    return f"""<style>
body{{background:linear-gradient(90deg,transparent 50%,transparent 50%)}}
.L,.R{{position:absolute;top:0;bottom:0;width:540px}}
.L{{left:0;background:linear-gradient(180deg,#3c78fc,#244bcb)}}
.R{{right:0;background:linear-gradient(180deg,#fa3a57,#b61431)}}
.brand{{color:#fff}}
.tag{{background:rgba(255,255,255,.18);color:#fff;border:2px solid rgba(255,255,255,.35);letter-spacing:0;font-weight:700}}
h1{{position:absolute;top:168px;left:40px;right:40px;text-align:center;color:#fff;font-weight:900;font-size:{d.get('size',104)}px;line-height:1.0;letter-spacing:-3px;text-shadow:0 6px 0 rgba(0,0,0,.12)}}
[dir=rtl] h1{{letter-spacing:0;line-height:1.25}}
.ang,.dev{{position:absolute;top:372px;width:340px;height:340px;object-fit:contain}}
.ang{{left:110px;-webkit-mask-image:radial-gradient(circle,#000 62%,transparent 72%)}}
.dev{{left:670px;-webkit-mask-image:radial-gradient(circle,#000 60%,transparent 71%)}}
.vs{{position:absolute;top:470px;left:478px;width:124px;height:124px;border-radius:50%;background:#1b1033;border:6px solid #fff;color:#fff;font-weight:900;font-size:40px;display:flex;align-items:center;justify-content:center;font-family:'Pop'}}
.pill{{position:absolute;top:702px;width:320px;text-align:center;background:#fff;border-radius:14px;padding:12px 0;font-weight:900;font-size:{d.get('psize',38)}px;letter-spacing:3px}}
[dir=rtl] .pill{{letter-spacing:0}}
.pl{{left:120px;color:#244bcb}} .pr{{left:660px;color:#d01f3c}}
.card{{position:absolute;top:800px;width:470px;height:230px;background:#fff;border-radius:26px;display:flex;align-items:center;justify-content:center;text-align:center;padding:26px 30px;font-weight:700;font-size:{d.get('csize',29)}px;line-height:1.3;box-shadow:0 14px 30px rgba(0,0,0,.18)}}
.cl{{left:50px}} .cr{{left:560px}}
.line{{position:absolute;top:1122px;left:0;right:0;text-align:center;color:#fff;font-weight:900;font-size:{d.get('lsize',46)}px}}
.btn{{position:absolute;top:1204px;left:50px;right:50px;background:#fff;border-radius:60px;text-align:center;padding:30px 0;font-weight:700;font-size:33px}}
.btn em{{font-style:normal;color:#d01f3c}}
</style>
<div class="L"></div><div class="R"></div>
<div class="brand"><img src="{LOGO}">Jolly Roll</div><div class="tag">{d['tag']}</div>
<h1>{d['title']}</h1>
<img class="ang" src="{ANGEL}"><img class="dev" src="{DEVIL}"><div class="vs">VS</div>
<div class="pill pl">{d['truth']}</div><div class="pill pr">{d['dare']}</div>
<div class="card cl">{d['c1']}</div><div class="card cr">{d['c2']}</div>
<div class="line serif">{d['line']}</div>
<div class="btn">{d['btn']}</div>"""

def kart(t, code):
    k = t["kart"]
    cards = "".join(f'<div class="kc"><b>{a}</b><span>{b}</span></div>' for a, b in k["cards"])
    return f"""<style>
body{{background:#ffe3ee}}
.brand{{color:#1b1033}}
.b{{position:absolute;left:50%;font-weight:900;white-space:nowrap;padding:20px 50px;transform-origin:center}}
.b1{{top:172px;background:#fff;color:#1b1033;font-size:{k.get('s1',92)}px;transform:translateX(-50%) rotate(-3deg);box-shadow:0 10px 30px rgba(0,0,0,.08)}}
.b2{{top:348px;width:1200px;text-align:center;background:#7b1fa2;color:#fff;font-size:{k.get('s2',74)}px;transform:translateX(-50%) rotate(-3deg)}}
.b3{{top:524px;background:#141a35;color:#fff;font-size:{k.get('s3',84)}px;transform:translateX(-50%) rotate(2deg)}}
.zone{{position:absolute;left:0;right:0;top:760px;bottom:0;background:repeating-linear-gradient(90deg,#ff3d7f 0 60px,#f5306f 60px 120px);border-radius:50% 50% 0 0/90px 90px 0 0}}
.zh{{position:absolute;top:842px;left:0;right:0;text-align:center;color:#fff;font-weight:800;font-size:27px;letter-spacing:5px}}
[dir=rtl] .zh{{letter-spacing:0;font-size:30px}}
.cards{{position:absolute;top:902px;left:50px;right:50px;display:flex;gap:22px}}
.kc{{flex:1;background:#141a35;color:#fff;border:4px solid #fff;border-radius:18px;padding:22px 22px;height:262px}}
.kc b{{display:block;color:#ffc93c;font-weight:800;font-size:22px;letter-spacing:2px;margin-bottom:12px}}
[dir=rtl] .kc b{{letter-spacing:0;font-size:26px}}
.kc span{{font-weight:700;font-size:{k.get('csize',25)}px;line-height:1.3}}
.btn{{position:absolute;top:1192px;left:50%;transform:translateX(-50%);white-space:nowrap;background:#fff;color:#1b1033;border-radius:60px;padding:30px 56px;font-weight:800;font-size:{k.get('bsize',33)}px;box-shadow:0 12px 0 rgba(0,0,0,.12)}}
</style>
<div class="brand"><img src="{LOGO}">Jolly Roll</div>
<div class="b b1 serif">{k['b1']}</div><div class="b b2 serif">{k['b2']}</div><div class="b b3 serif">{k['b3']}</div>
<div class="zone"></div><div class="zh">{k['strip']}</div>
<div class="cards">{cards}</div>
<div class="btn">{k['btn']}</div>"""

def ciftler(t, code):
    c = t["cift"]
    corner = c["corner"].replace("\n", "<br>")
    return f"""<style>
body{{background:radial-gradient(120% 80% at 80% 10%,#4a2e1c 0,#24160f 45%,#120b08 100%);color:#fff6e6}}
.brand{{color:#fff6e6}}
.tag{{border:2px solid #e8b45a;color:#e8b45a;letter-spacing:3px}}
h1{{position:absolute;top:300px;left:72px;right:72px;font-weight:900;font-size:{c.get('size',96)}px;line-height:1.05;letter-spacing:-2px}}
[dir=rtl] h1{{letter-spacing:0;line-height:1.35}}
h1 em{{color:#f0b866;font-style:italic}}
.box{{position:absolute;top:672px;left:72px;right:72px;height:340px;border-radius:30px;background:rgba(255,255,255,.06);border:2px solid rgba(255,255,255,.12)}}
.sc{{position:absolute;top:80px;width:300px;text-align:center}}
.sc b{{display:block;font-family:'PF';font-weight:900;font-size:130px;line-height:1;color:#f0b866}}
.sc span{{font-weight:700;font-size:30px}}
.s1{{left:60px}} .s2{{right:60px}} .s2 b{{color:#fff6e6}}
.vs{{position:absolute;top:130px;left:0;right:0;text-align:center;font-weight:700;font-size:30px;color:rgba(255,255,255,.5)}}
.sub{{position:absolute;top:262px;left:30px;right:30px;text-align:center;font-weight:600;font-size:{c.get('subsize',29)}px;color:rgba(255,246,230,.85)}}
.btn{{position:absolute;top:1180px;left:72px;background:#f0b866;color:#24160f;font-weight:800;font-size:33px;padding:30px 44px;border-radius:60px}}
[dir=rtl] .btn{{left:auto;right:72px}}
.corner{{position:absolute;top:1196px;right:72px;text-align:right;font-weight:600;font-size:22px;line-height:1.4;color:rgba(255,246,230,.75)}}
[dir=rtl] .corner{{right:auto;left:72px;text-align:left}}
</style>
<div class="brand"><img src="{LOGO}">Jolly Roll</div><div class="tag">{c['tag']}</div>
<h1 class="serif">{c['t1']}<br><em>{c['acc']}</em> {c['t2']}</h1>
<div class="box"><div class="sc s1"><b>7</b><span>{c['p1']}</span></div><div class="vs">vs</div><div class="sc s2"><b>5</b><span>{c['p2']}</span></div><div class="sub">{c['sub']}</div></div>
<div class="btn">{c['btn']}</div><div class="corner">{corner}</div>"""

def og(t, code):
    o = t["og"]
    return f"""<style>
html,body{{width:1200px;height:630px}}
body{{background:#1b1033;color:#fff6e6}}
.brand{{top:56px;left:64px;color:#fff6e6}} [dir=rtl] .brand{{right:64px}}
h1{{position:absolute;top:170px;left:64px;width:700px;font-weight:900;font-size:{o.get('size',64)}px;line-height:1.08;letter-spacing:-1px}}
[dir=rtl] h1{{left:auto;right:64px;letter-spacing:0;line-height:1.35}}
h1 em{{color:#ff3d7f;font-style:italic}}
p{{position:absolute;top:470px;left:64px;width:700px;font-weight:600;font-size:28px;color:#ffc93c}}
[dir=rtl] p{{left:auto;right:64px}}
.ph{{position:absolute;top:70px;right:80px;width:300px;height:490px;border-radius:44px;background:#ffc93c;border:10px solid #fff6e6;transform:rotate(6deg);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;box-shadow:0 30px 60px rgba(0,0,0,.4)}}
[dir=rtl] .ph{{right:auto;left:80px;transform:rotate(-6deg)}}
.ph .e{{font-size:120px}} .ph .n{{font-weight:900;font-size:92px;color:#e5332a;direction:ltr}}
</style>
<div class="brand"><img src="{LOGO}">Jolly Roll</div>
<h1 class="serif">{o['h']}<br><em>{o['acc']}</em></h1><p>{o['p']}</p>
<div class="ph"><div class="e">💣</div><div class="n">00:03</div></div>"""

DESIGNS = {"bomba": bomba, "dcm": dcm, "kart": kart, "ciftler": ciftler, "og": og}

async def main(codes):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        br = await p.chromium.launch()
        for code in codes:
            t = T[code]
            out = ROOT / "assets" / code
            out.mkdir(parents=True, exist_ok=True)
            for name, fn in DESIGNS.items():
                w, h = (1200, 630) if name == "og" else (1080, 1350)
                pg = await br.new_page(viewport={"width": w, "height": h})
                d = "rtl" if code == "ar" else "ltr"
                await pg.set_content(f'<!doctype html><html lang="{code}" dir="{d}"><head><meta charset="utf-8"><style>{css(code)}</style></head><body>{fn(t, code)}</body></html>')
                await pg.wait_for_timeout(250)
                png = await pg.screenshot()
                await pg.close()
                im = Image.open(io.BytesIO(png)).convert("RGB")
                if name != "og":
                    im = im.resize((540, 675), Image.LANCZOS)
                im.save(out / f"{name}.jpg", quality=86)
                if name != "og":
                    im.save(out / f"{name}.webp", "WEBP", quality=80, method=6)
            print("ok", code)
        await br.close()

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:] or list(T)))
