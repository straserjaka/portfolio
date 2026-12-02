# -*- coding: utf-8 -*-
import os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from content import *

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
V = "4"  # verzija sredstev (cache busting)

def write(path, s):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8", newline="\n").write(s)

# barve (enake kot v style.css); v diagramih ni poudarne barve
BG, LINE, T1, T2 = "#0f1110", "#242826", "#e4e6e5", "#9a9f9c"

INLINE = """<script>(function(d){try{if(!sessionStorage.getItem('intro')&&!matchMedia('(prefers-reduced-motion: reduce)').matches){sessionStorage.setItem('intro','1');d.classList.add('loading')}}catch(e){}})(document.documentElement)</script>"""

# ---------- diagram arhitekture (vodoravna in navpična različica) ----------
def arch_svg(nodes, alt):
    def box(x, y, w, h, a, b, strong=False):
        cx = x + w / 2
        lines = [s.strip() for s in b.split(",")]
        out = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" stroke="{T1 if strong else T2}" stroke-opacity="{1 if strong else .55}" stroke-width="1.2"/>'
               f'<text x="{cx}" y="{y+30}" text-anchor="middle" font-size="16" font-weight="600" fill="{T1}">{e(a)}</text>')
        for i, ln in enumerate(lines):
            out += f'<text x="{cx}" y="{y+54+i*16}" text-anchor="middle" font-size="12.5" fill="{T2}">{e(ln)}</text>'
        return out
    def ar(d, mid):
        return f'<path d="{d}" stroke="{T2}" stroke-width="1.5" fill="none" marker-end="url(#{mid})"/>'
    def marker(mid):
        return f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="{T2}" stroke-width="2"/></marker></defs>'
    h = (f'<svg class="diagram diagram--h" viewBox="0 0 760 300" role="img" aria-label="{e(alt)}">{marker("a1")}'
         f'{box(10,100,170,100,nodes[0],nodes[1])}{box(295,100,170,100,nodes[2],nodes[3],True)}'
         f'{box(580,15,170,100,nodes[4],nodes[5])}{box(580,185,170,100,nodes[6],nodes[7])}'
         f'{ar("M182 150H293","a1")}{ar("M467 135C520 135 520 65 578 65","a1")}{ar("M467 165C520 165 520 235 578 235","a1")}</svg>')
    v = (f'<svg class="diagram diagram--v" viewBox="0 0 340 450" role="img" aria-label="{e(alt)}">{marker("a2")}'
         f'{box(70,10,200,100,nodes[0],nodes[1])}{box(70,170,200,100,nodes[2],nodes[3],True)}'
         f'{box(10,340,150,100,nodes[4],nodes[5])}{box(180,340,150,100,nodes[6],nodes[7])}'
         f'{ar("M170 112V168","a2")}{ar("M150 272C150 310 85 300 85 338","a2")}{ar("M190 272C190 310 255 300 255 338","a2")}</svg>')
    return h + v

# ---------- skupno ----------
def head(t, title, desc, path_sl, path_en, og_type="website"):
    this = (path_sl if t["lang"] == "sl" else path_en)
    canon = SITE + this
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="{BG}">
<meta name="color-scheme" content="dark">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="sl" href="{SITE}{path_sl}">
<link rel="alternate" hreflang="en" href="{SITE}{path_en}">
<link rel="alternate" hreflang="x-default" href="{SITE}{path_sl}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Jaka Štraser">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="{t['og_locale']}">
<meta property="og:image" content="{SITE}/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Jaka Štraser, {e(t['role'])}, jastra.si">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}/og.png">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/plex-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/plex-latin-ext.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v={V}">
{INLINE}
</head>
'''

def lang_switch(t, path_sl, path_en):
    other = path_en if t["lang"] == "sl" else path_sl
    ol = "en" if t["lang"] == "sl" else "sl"
    cur = lambda n: f'<span aria-current="true">{n}</span>'
    lnk = lambda n: f'<a href="{other}" hreflang="{ol}" lang="{ol}" title="{e(t["lang_label"])}">{n}</a>'
    return '<span class="lang">' + (cur("SL") + " / " + lnk("EN") if t["lang"] == "sl" else lnk("SL") + " / " + cur("EN")) + '</span>'

def top(t, path_sl, path_en):
    pre = t["prefix"]; n = t["nav"]
    return f'''<div class="loader" aria-hidden="true"><svg viewBox="0 0 32 32" fill="none"><rect class="ld-frame" x="1" y="1" width="30" height="30" rx="8" pathLength="1"/><path class="ld-j" d="M18 8v10.5a4.5 4.5 0 0 1-4.5 4.5H12" pathLength="1"/><circle class="ld-dot" cx="22.5" cy="22.5" r="1.9"/></svg></div>
<a class="skip" href="#main">{e(t['skip'])}</a>
<div class="wrap">
<header class="top">
  <a class="top__name" href="{pre}/">Jaka Štraser</a>
  <nav aria-label="{e(t['nav_label'])}"><a href="{pre}/#projekti">{e(n['projects'])}</a><a href="{pre}/#kontakt">{e(n['contact'])}</a>{lang_switch(t, path_sl, path_en)}</nav>
</header>
'''

def foot(t):
    return f'<footer class="foot"><p>{e(t["foot"])}</p><p><a href="{GITHUB}" target="_blank" rel="noopener">{e(t["l_github"])}</a></p></footer>\n</div>\n</body>\n</html>\n'

CASES = (("santa", "secret-santa"), ("road", "road-alert"), ("book", "bookwithstraser"))
def cs_url(t, slug): return f'{t["prefix"]}/projekti/{slug}.html'
SHOTS = {"santa": ("secret-santa.webp", 1440, 900), "book": ("bookwithstraser.webp", 1360, 712)}
def shot_img(t, key):
    f, w, h = SHOTS[key]
    return f'<img src="/img/{f}" width="{w}" height="{h}" alt="{e(t["p"][key]["alt"])}" decoding="async">'

# ---------- blok projekta ----------
def proj(t, key, href=None, lvl=3):
    p = t["p"][key]
    name = f'<a href="{href}">{e(p["name"])}</a>' if href else e(p["name"])
    img = f'\n  <figure class="shot">{shot_img(t, key)}</figure>' if key in SHOTS else ""
    return f'''<article class="proj">
  <div class="proj__head"><h{lvl} class="proj__n">{name}</h{lvl}><span class="proj__t">{e(p["type"])}</span></div>
  <p>{e(p["desc"])}</p>
  <p class="proj__tech">{e(", ".join(p["tech"]))}</p>{img}
</article>
'''

# ---------- domača stran ----------
def index(t):
    pre = t["prefix"]
    out = head(t, t["title"], t["desc"], "/", "/en/") + "<body>\n" + top(t, "/", "/en/")
    photo = '<img class="me__img" src="/img/jaka.webp" width="144" height="144" alt="" decoding="async" fetchpriority="high">' if HAS_PHOTO else ""
    links = f'<a href="{GITHUB}" target="_blank" rel="noopener">{e(t["l_github"])}</a><a href="mailto:{EMAIL}">{e(t["l_mail"])}</a>'
    if LINKEDIN: links += f'<a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>'
    if HAS_CV: links += f'<a href="/CV.pdf" download>{e(t["l_cv"])}</a>'
    out += f'''<main id="main">
<section class="intro">
  <div class="me">{photo}<div><h1>Jaka Štraser</h1><p class="me__role">{e(t['tagline'])}</p></div></div>
''' + "".join(f'  <p>{e(x)}</p>\n' for x in t["intro"]) + f'''  <p class="links">{links}</p>
</section>

<section id="projekti" class="sec" aria-labelledby="h-proj">
  <h2 id="h-proj">{e(t['h_projects'])}</h2>
''' + proj(t, "santa", cs_url(t, "secret-santa"), 3) + proj(t, "road", cs_url(t, "road-alert")) + proj(t, "book", cs_url(t, "bookwithstraser")) + f'''  <p class="wip">{e(t['wip'])}</p>
  <p><a href="{pre}/projekti/">{e(t['all_projects'])}</a></p>
</section>

<section id="izkusnje" class="sec" aria-labelledby="h-exp">
  <h2 id="h-exp">{e(t['h_exp'])}</h2>
''' + "".join(
        f'  <div class="row"><p class="when">{e(a)}</p><p><span class="o">{e(b)}</span>{(", " + e(c)) if c else ""}</p></div>\n'
        for a, b, c in t["exp"]) + f'''</section>

<section id="znanja" class="sec" aria-labelledby="h-skills">
  <h2 id="h-skills">{e(t['h_skills'])}</h2>
''' + "".join(f'  <p><span class="o">{e(a)}:</span> {e(b)}</p>\n' for a, b in t["skills"]) + f'''</section>

<section id="kontakt" class="sec" aria-labelledby="h-contact">
  <h2 id="h-contact">{e(t['h_contact'])}</h2>
  <p>{e(t['contact_p'])}</p>
  <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</section>
</main>
'''
    return out + foot(t)

# ---------- stran vseh projektov ----------
def all_projects(t):
    pre = t["prefix"]
    out = head(t, t["all_title"], t["all_desc"], "/projekti/", "/en/projekti/") + "<body>\n" + top(t, "/projekti/", "/en/projekti/")
    out += f'''<main id="main">
  <p class="back"><a href="{pre}/#projekti">{e(t['back_home'])}</a></p>
  <h1 class="page__h">{e(t['h_projects'])}</h1>
''' + proj(t, "santa", cs_url(t, "secret-santa"), 2) + proj(t, "road", cs_url(t, "road-alert"), 2) + proj(t, "book", cs_url(t, "bookwithstraser"), 2) \
      + proj(t, "meta", None, 2) + proj(t, "fork", None, 2) + f'''  <p class="wip">{e(t['wip'])}</p>
</main>
'''
    return out + foot(t)

# ---------- študije primera ----------
def case(t, key, slug):
    c = t["cs"][key]; pre = t["prefix"]; p = t["p"][key]
    sl_path = f"/projekti/{slug}.html"; en_path = f"/en/projekti/{slug}.html"
    out = head(t, f"{c['title']} | Jaka Štraser", c["meta"], sl_path, en_path, "article") + "<body>\n" + top(t, sl_path, en_path)
    repo = REPOS.get(key)
    links = (f'<a href="https://secret.jastra.si" target="_blank" rel="noopener">{e(t["demo"])}</a>' if key == "santa" else "") \
        + (f'<a href="{repo}" target="_blank" rel="noopener">{e(t["l_github"])}</a>' if repo else "")
    links_html = f'<p class="links">{links}</p>\n  ' if links else ""
    shot = f'<figure class="shot">{shot_img(t, key)}</figure>' if key in SHOTS else ""
    note = "" if repo else e(t["cs"]["no_code"])
    out += f'''<main id="main">
<article class="case">
  <p class="back"><a href="{pre}/projekti/">{e(t['cs']['back'])}</a></p>
  <h1 class="page__h">{e(c['title'])}</h1>
  <p class="page__sub">{e(c['sub'])}</p>
  <p class="casemeta"><span class="o">{e(t['label_tech'])}:</span> {e(", ".join(p['tech']))}</p>
  {links_html}{shot}
  <section aria-labelledby="c1"><h2 id="c1">{e(t['cs']['h_problem'])}</h2><p>{e(c['problem'])}</p></section>
  <section aria-labelledby="c2"><h2 id="c2">{e(t['cs']['h_solution'])}</h2><p>{e(c['solution'])}</p></section>
  <section aria-labelledby="c3"><h2 id="c3">{e(t['cs']['h_arch'])}</h2>
    {arch_svg(c['arch_nodes'], c['arch_alt'])}
    <p class="note">{e(c['arch_note'])}</p>
  </section>
  <section aria-labelledby="c4"><h2 id="c4">{e(t['cs']['h_dec'])}</h2>
    <ul class="dec">
''' + "".join(f"      <li><strong>{e(a)}</strong> {e(b)}</li>\n" for a, b in c["decisions"]) + f'''    </ul>
    {('<p class="note">' + note + '</p>') if note else ''}
  </section>
</article>
</main>
'''
    return out + foot(t)

for lang in ("sl", "en"):
    t = T[lang]; pre = t["prefix"]
    d = pre[1:] + "/" if pre else ""
    write(("en/index.html" if pre else "index.html"), index(t))
    write(f"{d}projekti/index.html", all_projects(t))
    for key, slug in CASES:
        write(f"{d}projekti/{slug}.html", case(t, key, slug))

urls = ["/", "/en/", "/projekti/", "/en/projekti/"] + [f"{p}/projekti/{s}.html" for p in ("", "/en") for _, s in CASES]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n"
write("sitemap.xml", sm)
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
