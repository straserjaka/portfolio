# -*- coding: utf-8 -*-
import os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from content import *

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
FONT = "https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&display=swap"

def write(path, s):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8", newline="\n").write(s)

# ---------- ilustracije (inline SVG, brez zunanjih datotek) ----------
G, D, L = "#2e7d55", "#14281d", "#e3efe7"

def ill_road():
    return f'''<svg viewBox="0 0 400 300" width="400" height="300" role="img" aria-label="{{alt}}"><rect width="400" height="300" fill="{L}"/>
<path d="M-10 90C90 70 170 150 410 110" stroke="#fff" stroke-width="14" fill="none"/>
<path d="M60 310C90 220 170 190 210 130S300 30 330 -10" stroke="#fff" stroke-width="14" fill="none"/>
<path d="M-10 240C110 250 220 215 410 255" stroke="#fff" stroke-width="10" fill="none"/>
<g fill="{G}" stroke="#f5faf6" stroke-width="3"><circle cx="118" cy="108" r="11"/><circle cx="214" cy="128" r="11"/><circle cx="300" cy="62" r="11"/><circle cx="170" cy="236" r="11"/></g>
<rect x="232" y="196" width="130" height="54" rx="10" fill="#f5faf6" stroke="{D}" stroke-width="2"/>
<rect x="248" y="212" width="70" height="7" rx="3.5" fill="{D}"/><rect x="248" y="228" width="98" height="6" rx="3" fill="{G}" opacity=".6"/></svg>'''

def ill_book():
    dots = []
    import math
    for i in range(24):
        for j in range(16):
            x, y = 22 + i * 15.5, 22 + j * 15.5
            # groba oblika kopnega
            if ((x - 200) / 175) ** 2 + ((y - 150) / 110) ** 2 < 1 and not ((x - 120) ** 2 + (y - 200) ** 2 < 900):
                dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.3"/>')
    return f'''<svg viewBox="0 0 400 300" width="400" height="300" role="img" aria-label="{{alt}}"><rect width="400" height="300" fill="{L}"/>
<g fill="{D}" opacity=".28">{"".join(dots)}</g>
<path d="M130 190Q215 70 300 110" stroke="{G}" stroke-width="3" fill="none" stroke-dasharray="2 7" stroke-linecap="round"/>
<circle cx="130" cy="190" r="9" fill="{D}" stroke="#f5faf6" stroke-width="3"/><circle cx="300" cy="110" r="11" fill="{G}" stroke="#f5faf6" stroke-width="3"/></svg>'''

def ill_meta():
    rows = ""
    for i, (w, gone) in enumerate([(120, 0), (90, 1), (140, 1), (100, 1), (80, 0)]):
        y = 150 + i * 22
        rows += f'<rect x="96" y="{y}" width="{w}" height="8" rx="4" fill="{D}" opacity="{.18 if gone else .5}"/>'
        if gone: rows += f'<path d="M92 {y+4}H{100+w}" stroke="{G}" stroke-width="3" stroke-linecap="round"/>'
    return f'''<svg viewBox="0 0 400 300" width="400" height="300" role="img" aria-label="{{alt}}"><rect width="400" height="300" fill="{L}"/>
<rect x="72" y="36" width="256" height="228" rx="14" fill="#f5faf6" stroke="{D}" stroke-width="2"/>
<rect x="92" y="54" width="216" height="80" rx="8" fill="{G}" opacity=".25"/><path d="M92 124l50-40 40 30 36-24 90 34v0" fill="{G}" opacity=".6"/><circle cx="268" cy="80" r="9" fill="#f5faf6"/>
{rows}</svg>'''

def ill_fork():
    return f'''<svg viewBox="0 0 400 300" width="400" height="300" role="img" aria-label="{{alt}}"><rect width="400" height="300" fill="{L}"/>
<path d="M30 230H190Q250 230 250 170V110Q250 70 290 70H380" stroke="{D}" stroke-width="12" fill="none" stroke-linecap="round"/>
<g transform="translate(96 200)"><rect x="0" y="0" width="74" height="60" rx="10" fill="{G}"/><rect x="74" y="8" width="8" height="44" fill="{D}"/><rect x="82" y="12" width="28" height="6" fill="{D}"/><rect x="82" y="42" width="28" height="6" fill="{D}"/><circle cx="16" cy="30" r="6" fill="#f5faf6"/></g>
<rect x="300" y="40" width="64" height="48" rx="6" fill="#f5faf6" stroke="{D}" stroke-width="2"/><path d="M300 56H364M300 72H364" stroke="{D}" stroke-width="2" opacity=".4"/></svg>'''

ILL = {"road": ill_road, "book": ill_book, "meta": ill_meta, "fork": ill_fork}
def ill(key, t):
    return ILL[key]().replace("{alt}", e(t["p"][key]["alt"]))

# ---------- diagram arhitekture ----------
def arch_svg(nodes, alt):
    # 4 vozlišča: levo (0,1) -> sredina (2,3) -> desno zgoraj (4,5) in desno spodaj (6,7)
    def box(x, y, w, h, a, b, accent=False):
        fill = "#e3efe7" if accent else "#f5faf6"
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{D}" stroke-width="1.6"/>'
                f'<text x="{x+w/2}" y="{y+h/2-3}" text-anchor="middle" font-size="16" font-weight="700" fill="{D}">{e(a)}</text>'
                f'<text x="{x+w/2}" y="{y+h/2+16}" text-anchor="middle" font-size="12.5" fill="#44574b">{e(b)}</text>')
    ar = lambda d: f'<path d="{d}" stroke="{G}" stroke-width="2.2" fill="none" marker-end="url(#a)"/>'
    s = f'''<svg class="diagram" viewBox="0 0 760 270" width="760" height="270" role="img" aria-label="{e(alt)}">
<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="{G}" stroke-width="2"/></marker></defs>
{box(10,95,170,80,nodes[0],nodes[1])}
{box(295,95,170,80,nodes[2],nodes[3],True)}
{box(580,20,170,80,nodes[4],nodes[5])}
{box(580,170,170,80,nodes[6],nodes[7])}
{ar("M182 135H293")}{ar("M467 120C520 120 520 60 578 60")}{ar("M467 150C520 150 520 210 578 210")}
</svg>'''
    return s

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
<meta name="theme-color" content="#f5faf6">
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
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONT}">
<link rel="stylesheet" href="/style.css?v=1">
<script>document.documentElement.classList.add('js')</script>
</head>
'''

def header(t, path_sl, path_en):
    pre = t["prefix"]
    other = path_en if t["lang"] == "sl" else path_sl
    n = t["nav"]
    return f'''<body>
<a class="skip" href="#main">{e(t['skip'])}</a>
<canvas id="dots" aria-hidden="true"></canvas>
<header class="top">
  <div class="top__in">
    <a class="brand" href="{pre or '/'}{'/' if pre else ''}"><span class="brand__mark" aria-hidden="true">jš</span><span class="brand__name">Jaka Štraser</span></a>
    <nav aria-label="{e(t['nav_label'])}">
      <ul>
        <li><a href="{pre}/#projekti">{e(n['projects'])}</a></li>
        <li><a href="{pre}/#izkusnje">{e(n['exp'])}</a></li>
        <li><a href="{pre}/#znanja">{e(n['skills'])}</a></li>
        <li><a href="{pre}/#kontakt">{e(n['contact'])}</a></li>
      </ul>
    </nav>
    <a class="lang" href="{other}" hreflang="{'en' if t['lang']=='sl' else 'sl'}" lang="{'en' if t['lang']=='sl' else 'sl'}" title="{e(t['lang_label'])}">{t['lang_name']}</a>
  </div>
</header>
'''

def footer(t):
    return f'''<footer class="foot"><div class="wrap"><p>{e(t['foot'])}</p></div></footer>
<script src="/script.js?v=1" defer></script>
</body>
</html>
'''

def btn(href, label, kind="ghost", ext=True):
    rel = ' target="_blank" rel="noopener"' if ext else ""
    return f'<a class="btn btn--{kind}" href="{href}"{rel}>{e(label)}</a>'

def tech(items):
    return '<ul class="tech">' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"

# ---------- domača stran ----------
def index(t):
    p = t["p"]; pre = t["prefix"]
    cs = lambda k: f'{pre}/projekti/{k}.html'
    out = head(t, t["title"], t["desc"], "/", "/en/")
    out += header(t, "/", "/en/")
    hero_btns = btn("#projekti", t["btn_projects"], "solid", False)
    if HAS_CV: hero_btns += btn("/CV.pdf", t["btn_cv"], "ghost")
    hero_btns += btn(GITHUB, "GitHub", "ghost")
    if LINKEDIN: hero_btns += btn(LINKEDIN, "LinkedIn", "ghost")
    out += f'''<main id="main">
<section class="hero" aria-labelledby="h1">
  <div class="wrap">
    <p class="badge"><span class="badge__dot" aria-hidden="true"></span>{e(t['status'])}</p>
    <h1 id="h1">Jaka Štraser</h1>
    <p class="hero__role">{e(t['role'])}</p>
    <p class="hero__lead">{e(t['lead'])}</p>
    <p class="hero__loc">{e(t['loc'])}</p>
    <div class="actions">{hero_btns}</div>
  </div>
</section>

<section id="projekti" class="sec" aria-labelledby="h-proj">
  <div class="wrap">
    <h2 id="h-proj">{e(t['h_projects'])}</h2>
    <p class="sec__intro">{e(t['projects_intro'])}</p>

    <article class="feat">
      <a class="feat__img" href="{cs('secret-santa')}" tabindex="-1" aria-hidden="true"><img src="/img/secret-santa.webp" width="1440" height="900" alt="" loading="eager" fetchpriority="low"></a>
      <div class="feat__txt">
        <h3><a href="{cs('secret-santa')}">{e(p['santa']['name'])}</a></h3>
        <p>{e(p['santa']['desc'])}</p>
        {tech(p['santa']['tech'])}
        <div class="actions">{btn('https://secret.jastra.si', t['demo'], 'solid')}{btn(cs('secret-santa'), t['case'], 'ghost', False)}</div>
        <p class="note">{e(p['santa']['note'])}</p>
      </div>
    </article>

    <div class="pair">
      <article class="proj">
        <div class="proj__img">{ill('road', t)}</div>
        <h3><a href="{cs('road-alert')}">{e(p['road']['name'])}</a></h3>
        <p>{e(p['road']['desc'])}</p>
        {tech(p['road']['tech'])}
        <div class="actions">{btn(cs('road-alert'), t['case'], 'ghost', False)}</div>
      </article>
      <article class="proj">
        <div class="proj__img">{ill('book', t)}</div>
        <h3><a href="{cs('bookwithstraser')}">{e(p['book']['name'])}</a></h3>
        <p>{e(p['book']['desc'])}</p>
        {tech(p['book']['tech'])}
        <div class="actions">{btn(cs('bookwithstraser'), t['case'], 'ghost', False)}</div>
      </article>
    </div>

    <article class="row">
      <div class="row__img">{ill('meta', t)}</div>
      <div><h3>{e(p['meta']['name'])}</h3><p>{e(p['meta']['desc'])}</p>{tech(p['meta']['tech'])}</div>
    </article>
    <article class="row">
      <div class="row__img">{ill('fork', t)}</div>
      <div><h3>{e(p['fork']['name'])} <span class="tag">{e(t['label_hw'])}</span></h3><p>{e(p['fork']['desc'])}</p>{tech(p['fork']['tech'])}</div>
    </article>

    <div class="wip">
      <h3>{e(t['h_wip'])}</h3>
      <article>
        <p class="wip__name">{e(p['trip']['name'])} <span class="tag tag--wip">{e(t['label_wip'])}</span></p>
        <p>{e(p['trip']['desc'])}</p>
      </article>
    </div>
  </div>
</section>

<section id="izkusnje" class="sec" aria-labelledby="h-exp">
  <div class="wrap">
    <h2 id="h-exp">{e(t['h_exp'])}</h2>
    <ol class="timeline">
''' + "".join(
        f'      <li><p class="tl__t">{e(a)}</p><p class="tl__s">{e(b)}{(" · " + e(c)) if c else ""}</p></li>\n'
        for a, b, c in t["exp"]) + f'''    </ol>
  </div>
</section>

<section id="znanja" class="sec" aria-labelledby="h-skills">
  <div class="wrap">
    <h2 id="h-skills">{e(t['h_skills'])}</h2>
    <dl class="skills">
''' + "".join(f'      <div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>\n' for a, b in t["skills"]) + f'''    </dl>
  </div>
</section>

<section id="kontakt" class="sec sec--last" aria-labelledby="h-contact">
  <div class="wrap">
    <h2 id="h-contact">{e(t['h_contact'])}</h2>
    <p class="sec__intro">{e(t['contact_lead'])}</p>
    <p class="mail"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <ul class="links">
''' + (f'      <li><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></li>\n' if LINKEDIN else "") + f'''      <li><a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a></li>
''' + ('      <li><a href="/CV.pdf" target="_blank" rel="noopener">CV</a></li>\n' if HAS_CV else "") + f'''    </ul>
  </div>
</section>
</main>
'''
    out += footer(t)
    return out

# ---------- študije primera ----------
def case(t, key, slug, links):
    c = t["cs"][key]; pre = t["prefix"]
    sl_path = f"/projekti/{slug}.html"; en_path = f"/en/projekti/{slug}.html"
    out = head(t, f"{c['title']} | Jaka Štraser", c["meta"], sl_path, en_path, "article")
    out += header(t, sl_path, en_path)
    out += f'''<main id="main">
<article class="case">
  <div class="wrap wrap--narrow">
    <p class="back"><a href="{pre}/#projekti">{e(t['cs']['back'])}</a></p>
    <h1>{e(c['title'])}</h1>
    <p class="case__sub">{e(c['sub'])}</p>
'''
    if key == "santa":
        out += f'    <figure class="shot"><img src="/img/secret-santa.webp" width="1440" height="900" alt="{e(t["p"]["santa"]["alt"])}"></figure>\n'
    out += f'''    <section aria-labelledby="c1"><h2 id="c1">{e(t['cs']['h_problem'])}</h2><p>{e(c['problem'])}</p></section>
    <section aria-labelledby="c2"><h2 id="c2">{e(t['cs']['h_solution'])}</h2><p>{e(c['solution'])}</p></section>
    <section aria-labelledby="c3"><h2 id="c3">{e(t['cs']['h_arch'])}</h2>
      {arch_svg(c['arch_nodes'], c['arch_alt'])}
      <p class="note">{e(c['arch_note'])}</p>
    </section>
    <section aria-labelledby="c4"><h2 id="c4">{e(t['cs']['h_dec'])}</h2>
      <ul class="dec">
''' + "".join(f"        <li><strong>{e(a)}</strong> {e(b)}</li>\n" for a, b in c["decisions"]) + f'''      </ul>
    </section>
    <section aria-labelledby="c5"><h2 id="c5">{e(t['cs']['h_links'])}</h2>
      <div class="actions">{links}</div>
      <p class="note">{e(t['cs']['no_code'])}{(' ' + e(t['cs']['no_demo'])) if key != 'santa' else ''}</p>
    </section>
  </div>
</article>
</main>
'''
    out += footer(t)
    return out

for lang in ("sl", "en"):
    t = T[lang]; pre = t["prefix"]
    write(("en/index.html" if pre else "index.html"), index(t))
    for key, slug in (("santa", "secret-santa"), ("road", "road-alert"), ("book", "bookwithstraser")):
        links = btn("https://secret.jastra.si", t["demo"], "solid") if key == "santa" else ""
        links += btn(GITHUB, "GitHub", "ghost")
        write(f"{pre[1:]+'/' if pre else ''}projekti/{slug}.html", case(t, key, slug, links))

# sitemap + robots
urls = ["/", "/en/"] + [f"{p}/projekti/{s}.html" for p in ("", "/en") for s in ("secret-santa", "road-alert", "bookwithstraser")]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n"
write("sitemap.xml", sm)
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
