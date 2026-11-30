# -*- coding: utf-8 -*-
import os, sys, html, math
sys.path.insert(0, os.path.dirname(__file__))
from content import *

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
V = "3"  # verzija sredstev (cache busting)

def write(path, s):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8", newline="\n").write(s)

# barve teme (enake kot v style.css)
BG, SURF, LINE = "#0b0f0d", "#121815", "#1e2622"
T1, T2, T3, ACC, MUTE = "#e6ebe8", "#8b9690", "#7b8680", "#7fd1a7", "#5c6661"

# ---------- ikone ----------
ICON_GH = '<svg viewBox="0 0 16 16" width="20" height="20" aria-hidden="true" focusable="false"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7.5 8 6 8-6"/></svg>'
ICON_IN = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10.5V17M8 7.5v.01M12 17v-4a2.2 2.2 0 0 1 4.4 0v4M12 10.5V17"/></svg>'
ARROW_UR = '<svg class="arr" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 11.5l7-7M5.5 4.5h6v6"/></svg>'
ARROW_R = '<svg class="arr arr--r" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'
ARROW_L = '<svg class="arr arr--l" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M13 8H3M7 4L3 8l4 4"/></svg>'

# ---------- ilustracije 16:10 (inline SVG v barvah teme) ----------
def ill_road():
    return f'''<rect width="400" height="250" fill="{SURF}"/>
<g fill="none" stroke="{MUTE}" stroke-opacity=".45" stroke-linecap="round"><path d="M-10 80C90 60 170 130 410 95" stroke-width="12"/><path d="M60 260C90 190 170 165 210 112S300 30 330 -10" stroke-width="12"/><path d="M-10 205C110 215 220 185 410 220" stroke-width="8"/></g>
<g fill="{ACC}" stroke="{SURF}" stroke-width="3"><circle cx="118" cy="92" r="10"/><circle cx="214" cy="110" r="10"/><circle cx="300" cy="55" r="10"/><circle cx="170" cy="197" r="10"/></g>
<rect x="236" y="150" width="130" height="58" rx="10" fill="{BG}" stroke="{MUTE}" stroke-opacity=".6" stroke-width="2"/>
<rect x="252" y="168" width="64" height="7" rx="3.5" fill="{T1}"/><rect x="252" y="184" width="96" height="6" rx="3" fill="{ACC}" opacity=".7"/>'''

def ill_book():
    dots = []
    for i in range(24):
        for j in range(15):
            x, y = 22 + i * 15.5, 20 + j * 15.5
            if ((x - 200) / 175) ** 2 + ((y - 125) / 100) ** 2 < 1 and not ((x - 120) ** 2 + (y - 170) ** 2 < 900):
                dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.3"/>')
    return f'''<rect width="400" height="250" fill="{SURF}"/>
<g fill="{MUTE}" opacity=".6">{"".join(dots)}</g>
<path d="M130 165Q215 45 300 90" stroke="{ACC}" stroke-width="3" fill="none" stroke-dasharray="2 7" stroke-linecap="round"/>
<circle cx="130" cy="165" r="9" fill="{T1}" stroke="{SURF}" stroke-width="3"/><circle cx="300" cy="90" r="11" fill="{ACC}" stroke="{SURF}" stroke-width="3"/>'''

def ill_meta():
    rows = ""
    for i, (w, gone) in enumerate([(120, 0), (90, 1), (140, 1), (100, 1), (80, 0)]):
        y = 118 + i * 20
        rows += f'<rect x="108" y="{y}" width="{w}" height="8" rx="4" fill="{T2}" opacity="{.3 if gone else .8}"/>'
        if gone: rows += f'<path d="M104 {y+4}H{112+w}" stroke="{ACC}" stroke-width="3" stroke-linecap="round"/>'
    return f'''<rect width="400" height="250" fill="{SURF}"/>
<rect x="84" y="22" width="232" height="206" rx="14" fill="{BG}" stroke="{MUTE}" stroke-opacity=".6" stroke-width="2"/>
<rect x="104" y="40" width="192" height="64" rx="8" fill="{ACC}" opacity=".18"/><path d="M104 96l44-34 36 26 32-20 80 28v0" fill="{ACC}" opacity=".55"/><circle cx="262" cy="60" r="8" fill="{T1}" opacity=".9"/>
{rows}'''

def ill_fork():
    return f'''<rect width="400" height="250" fill="{SURF}"/>
<path d="M30 195H190Q250 195 250 145V95Q250 55 290 55H380" stroke="{MUTE}" stroke-opacity=".6" stroke-width="12" fill="none" stroke-linecap="round"/>
<g transform="translate(96 165)"><rect x="0" y="0" width="74" height="60" rx="10" fill="{ACC}"/><rect x="74" y="8" width="8" height="44" fill="{T1}"/><rect x="82" y="12" width="28" height="6" fill="{T1}"/><rect x="82" y="42" width="28" height="6" fill="{T1}"/><circle cx="16" cy="30" r="6" fill="{BG}"/></g>
<rect x="300" y="26" width="64" height="48" rx="6" fill="{BG}" stroke="{T2}" stroke-width="2"/><path d="M300 42H364M300 58H364" stroke="{T2}" stroke-width="2" opacity=".5"/>'''

ILL = {"road": ill_road, "book": ill_book, "meta": ill_meta, "fork": ill_fork}
def ill(key, t=None, label=False):
    attrs = f'role="img" aria-label="{e(t["p"][key]["alt"])}"' if label else 'aria-hidden="true" focusable="false"'
    return f'<svg viewBox="0 0 400 250" {attrs}>{ILL[key]()}</svg>'

# ---------- diagram arhitekture (vodoravna in navpična različica) ----------
def arch_svg(nodes, alt):
    def box(x, y, w, h, a, b, accent=False):
        cx = x + w / 2
        lines = [s.strip() for s in b.split(",")]
        stroke = ACC if accent else MUTE
        out = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{SURF}" stroke="{stroke}" stroke-width="{1.6 if accent else 1.2}"/>'
               f'<text x="{cx}" y="{y+30}" text-anchor="middle" font-size="16" font-weight="600" fill="{T1}">{e(a)}</text>')
        for i, ln in enumerate(lines):
            out += f'<text x="{cx}" y="{y+54+i*16}" text-anchor="middle" font-size="12.5" fill="{T2}">{e(ln)}</text>'
        return out
    def ar(d, mid):
        return f'<path d="{d}" stroke="{ACC}" stroke-width="1.8" fill="none" marker-end="url(#{mid})"/>'
    def marker(mid):
        return f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="{ACC}" stroke-width="2"/></marker></defs>'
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
INLINE = """<script>(function(d){d.classList.add('js');try{if(!sessionStorage.getItem('intro')&&!matchMedia('(prefers-reduced-motion: reduce)').matches){sessionStorage.setItem('intro','1');d.classList.add('loading')}}catch(e){}})(document.documentElement)</script>"""

def head(t, title, desc, path_sl, path_en, og_type="website", extra=""):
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
<link rel="preload" href="/fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/geist-latin-ext.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v={V}">
{INLINE}
{extra}</head>
'''

def loader():
    letters = "".join(
        f'<span class="ch" style="--i:{i}"><span>{"&nbsp;" if c == " " else e(c)}</span></span>' for i, c in enumerate("Jaka Štraser"))
    return f'<div class="loader" aria-hidden="true"><div class="loader__in"><div class="loader__name">{letters}</div><div class="loader__pct"></div></div></div>\n'

def lang_switch(t, path_sl, path_en):
    sl_cur = t["lang"] == "sl"
    cur = lambda n: f'<span class="lang__i is-cur" aria-current="true">{n}</span>'
    oth = lambda n, h, hl: f'<a class="lang__i" href="{h}" hreflang="{hl}" lang="{hl}" title="{e(t["lang_label"])}">{n}</a>'
    return (f'<div class="lang" role="group" aria-label="{e(t["toggle_lang"])}">'
            + (cur("SL") + oth("EN", path_en, "en") if sl_cur else oth("SL", path_sl, "sl") + cur("EN")) + '</div>')

def bar(t, path_sl, path_en, always=False):
    pre = t["prefix"]
    return f'''<div class="bar{' bar--always' if always else ''}"><div class="bar__in"><a class="bar__name" href="{pre or ''}/">Jaka Štraser</a>{lang_switch(t, path_sl, path_en)}</div></div>
'''

def foot(t):
    return f'<footer class="foot"><p>{e(t["foot"])}</p></footer>\n'

def tail():
    return f'<script src="/script.js?v={V}" defer></script>\n</body>\n</html>\n'

def tags(items):
    return '<ul class="tags">' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"

def ext(href, label, cls="lnk"):
    return f'<a class="{cls}" href="{href}" target="_blank" rel="noopener">{e(label)}{ARROW_UR}</a>'

# ---------- vrstice projektov ----------
def proj_row(t, key, img_html, href=None, label_hw=False, lvl=3):
    p = t["p"][key]
    hw = f' <span class="pill">{e(t["label_hw"])}</span>' if label_hw else ""
    words = p["name"].split(" ")
    name = e(" ".join(words[:-1]) + (" " if len(words) > 1 else "")) + f'<span class="nw">{e(words[-1])}@@ARR@@</span>'
    if href:
        h3 = f'<h{lvl} class="row__t"><a class="row__a" href="{href}">{name.replace("@@ARR@@", ARROW_UR)}</a>{hw}</h{lvl}>'
        cls = "row row--proj"
    else:
        h3 = f'<h{lvl} class="row__t">{name.replace("@@ARR@@", "")}{hw}</h{lvl}>'
        cls = "row row--proj row--static"
    return f'''<li class="{cls}"><div class="row__img">{img_html}</div><div class="row__b">{h3}<p>{e(p["desc"])}</p>{tags(p["tech"])}</div></li>
'''

def wip(t):
    p = t["p"]["trip"]
    return f'''<div class="wip"><p class="wip__h">{e(t['h_wip'])}</p><p class="wip__n"><span>{e(p['name'])}</span><span class="pill">{e(t['label_wip'])}</span></p><p class="wip__d">{e(p['desc'])}</p></div>
'''

CASES = (("santa", "secret-santa"), ("road", "road-alert"), ("book", "bookwithstraser"))
def cs_url(t, slug): return f'{t["prefix"]}/projekti/{slug}.html'
def santa_img(t, label=False):
    alt = e(t["p"]["santa"]["alt"]) if label else ""
    return f'<img src="/img/secret-santa.webp" width="1440" height="900" alt="{alt}" decoding="async">'

# ---------- domača stran ----------
def index(t):
    p = t["p"]; pre = t["prefix"]; n = t["nav"]
    out = head(t, t["title"], t["desc"], "/", "/en/")
    out += "<body>\n" + loader() + '<div class="spot" aria-hidden="true"></div>\n'
    out += f'<a class="skip" href="#main">{e(t["skip"])}</a>\n'
    out += bar(t, "/", "/en/")
    social = f'<li><a href="{GITHUB}" target="_blank" rel="noopener" aria-label="GitHub">{ICON_GH}</a></li>'
    social += f'<li><a href="mailto:{EMAIL}" aria-label="{e(t["icon_mail"])}">{ICON_MAIL}</a></li>'
    if LINKEDIN:
        social += f'<li><a href="{LINKEDIN}" target="_blank" rel="noopener" aria-label="LinkedIn">{ICON_IN}</a></li>'
    cv = f'<a class="btn" href="/CV.pdf" download>{e(t["btn_cv"])}</a>' if HAS_CV else ""
    out += f'''<div class="shell">
<header class="side">
  <div class="side__top">
    <h1 class="name">Jaka Štraser</h1>
    <p class="role stg" style="--k:0">{e(t['role'])}</p>
    <p class="lead stg" style="--k:1">{e(t['lead'])}</p>
    <p class="status stg" style="--k:2"><span class="status__dot" aria-hidden="true"></span>{e(t['status'])}</p>
  </div>
  <nav class="nav stg" style="--k:3" aria-label="{e(t['nav_label'])}">
    <ul>
      <li><a class="nav__a" href="#o-meni"><span class="nav__line" aria-hidden="true"></span>{e(n['about'])}</a></li>
      <li><a class="nav__a" href="#izkusnje"><span class="nav__line" aria-hidden="true"></span>{e(n['exp'])}</a></li>
      <li><a class="nav__a" href="#projekti"><span class="nav__line" aria-hidden="true"></span>{e(n['projects'])}</a></li>
      <li><a class="nav__a" href="#kontakt"><span class="nav__line" aria-hidden="true"></span>{e(n['contact'])}</a></li>
    </ul>
  </nav>
  <div class="side__bot">
    <ul class="social stg" style="--k:4">{social}</ul>
    <div class="side__act stg" style="--k:5">{lang_switch(t, "/", "/en/")}{cv}</div>
  </div>
</header>
<div class="content">
<main id="main">
<section id="o-meni" class="sec" aria-labelledby="h-about">
  <h2 id="h-about">{e(t['h_about'])}</h2>
''' + "".join(f'  <p>{e(x)}</p>\n' for x in t["about"]) + f'''  <ul class="tags tags--about">{"".join(f"<li>{e(x)}</li>" for x in SKILL_TAGS)}</ul>
</section>

<section id="izkusnje" class="sec" aria-labelledby="h-exp">
  <h2 id="h-exp">{e(t['h_exp'])}</h2>
  <ol class="list">
''' + "".join(
        f'    <li class="row row--exp"><p class="row__when">{e(a)}</p><div><p class="row__t">{e(b)}</p><p class="row__d">{e(c)}</p></div></li>\n'
        for a, b, c in t["exp"]) + f'''  </ol>
</section>

<section id="projekti" class="sec" aria-labelledby="h-proj">
  <h2 id="h-proj">{e(t['h_projects'])}</h2>
  <ul class="list">
''' + proj_row(t, "santa", santa_img(t), cs_url(t, "secret-santa")) \
    + proj_row(t, "road", ill("road"), cs_url(t, "road-alert")) \
    + proj_row(t, "book", ill("book"), cs_url(t, "bookwithstraser")) + f'''  </ul>
  {wip(t)}  <p class="more"><a class="lnk" href="{pre}/projekti/">{e(t['all_projects'])}{ARROW_R}</a></p>
</section>

<section id="kontakt" class="sec sec--last" aria-labelledby="h-contact">
  <h2 id="h-contact">{e(t['h_contact'])}</h2>
  <p class="contact__h">{e(t['contact_h'])}</p>
  <p class="contact__p">{e(t['contact_lead'])}</p>
  <p><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></p>
</section>
</main>
{foot(t)}</div>
</div>
'''
    return out + tail()

# ---------- stran vseh projektov ----------
def all_projects(t):
    pre = t["prefix"]
    out = head(t, t["all_title"], t["all_desc"], "/projekti/", "/en/projekti/")
    out += "<body>\n" + '<div class="spot" aria-hidden="true"></div>\n'
    out += f'<a class="skip" href="#main">{e(t["skip"])}</a>\n'
    out += bar(t, "/projekti/", "/en/projekti/", True)
    out += f'''<div class="page">
<main id="main">
  <p class="back"><a class="lnk lnk--back" href="{pre}/#projekti">{ARROW_L}{e(t['cs']['back'])}</a></p>
  <h1 class="page__h">{e(t['h_projects'])}</h1>
  <p class="page__sub">{e(t['all_intro'])}</p>
  <ul class="list list--page">
''' + proj_row(t, "santa", santa_img(t), cs_url(t, "secret-santa"), lvl=2) \
    + proj_row(t, "road", ill("road"), cs_url(t, "road-alert"), lvl=2) \
    + proj_row(t, "book", ill("book"), cs_url(t, "bookwithstraser"), lvl=2) \
    + proj_row(t, "meta", ill("meta"), lvl=2) \
    + proj_row(t, "fork", ill("fork"), None, True, lvl=2) + f'''  </ul>
  {wip(t)}</main>
{foot(t)}</div>
'''
    return out + tail()

# ---------- študije primera ----------
def case(t, key, slug):
    c = t["cs"][key]; pre = t["prefix"]; p = t["p"][key]
    sl_path = f"/projekti/{slug}.html"; en_path = f"/en/projekti/{slug}.html"
    out = head(t, f"{c['title']} | Jaka Štraser", c["meta"], sl_path, en_path, "article")
    out += "<body>\n" + '<div class="spot" aria-hidden="true"></div>\n'
    out += f'<a class="skip" href="#main">{e(t["skip"])}</a>\n'
    out += bar(t, sl_path, en_path, True)
    links = (ext("https://secret.jastra.si", t["demo"]) if key == "santa" else "") + ext(GITHUB, "GitHub")
    meta = [(t["label_role"], e(t["role"]))]
    if c.get("ctx"): meta.append((t["label_ctx"], e(c["ctx"])))
    meta.append((t["label_tech"], tags(p["tech"])))
    meta.append((t["label_links"], f'<span class="meta__links">{links}</span>'))
    meta_html = "".join(f'<div><dt>{e(a)}</dt><dd>{b}</dd></div>' for a, b in meta)
    shot = (f'<figure class="shot">{santa_img(t, True)}</figure>' if key == "santa"
            else f'<figure class="shot">{ill(key, t, True)}</figure>')
    note = e(t["cs"]["no_code"]) + ((" " + e(t["cs"]["no_demo"])) if key != "santa" else "")
    out += f'''<div class="page">
<main id="main">
<article class="case">
  <p class="back"><a class="lnk lnk--back" href="{pre}/#projekti">{ARROW_L}{e(t['cs']['back'])}</a></p>
  <h1 class="page__h">{e(c['title'])}</h1>
  <p class="page__sub">{e(c['sub'])}</p>
  <dl class="meta">{meta_html}</dl>
  {shot}
  <section aria-labelledby="c1"><h2 id="c1">{e(t['cs']['h_problem'])}</h2><p>{e(c['problem'])}</p></section>
  <section aria-labelledby="c2"><h2 id="c2">{e(t['cs']['h_solution'])}</h2><p>{e(c['solution'])}</p></section>
  <section aria-labelledby="c3"><h2 id="c3">{e(t['cs']['h_arch'])}</h2>
    {arch_svg(c['arch_nodes'], c['arch_alt'])}
    <p class="note">{e(c['arch_note'])}</p>
  </section>
  <section aria-labelledby="c4"><h2 id="c4">{e(t['cs']['h_dec'])}</h2>
    <ul class="dec">
''' + "".join(f"      <li><strong>{e(a)}</strong> {e(b)}</li>\n" for a, b in c["decisions"]) + f'''    </ul>
    <p class="note">{note}</p>
  </section>
</article>
</main>
{foot(t)}</div>
'''
    return out + tail()

for lang in ("sl", "en"):
    t = T[lang]; pre = t["prefix"]
    d = pre[1:] + "/" if pre else ""
    write(("en/index.html" if pre else "index.html"), index(t))
    write(f"{d}projekti/index.html", all_projects(t))
    for key, slug in CASES:
        write(f"{d}projekti/{slug}.html", case(t, key, slug))

# sitemap + robots
urls = ["/", "/en/", "/projekti/", "/en/projekti/"] + [f"{p}/projekti/{s}.html" for p in ("", "/en") for _, s in CASES]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n"
write("sitemap.xml", sm)
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
