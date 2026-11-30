# Generator strani

Stran je statična (HTML, CSS, malo JavaScripta) in se objavi brez build koraka.
HTML datoteke pa so ustvarjene iz dveh skript v tej mapi, da sta slovenska in angleška različica vedno usklajeni.

- `content.py` : vsa besedila v SL in EN, povezave in podatki (`LINKEDIN`, `HAS_CV`, projekti, časovnica, študije primera).
- `gen.py` : predloge in ilustracije; iz `content.py` ustvari HTML.
- `contrast.py` : preveri WCAG AA kontrast barv teme (`python tools/contrast.py`).

## Ponovna izdelava

Potrebuješ samo Python 3 (brez dodatnih paketov). V korenu repozitorija:

    python tools/gen.py

To prepiše:

- `index.html`, `en/index.html`
- `projekti/*.html` (vključno z `index.html`), `en/projekti/*.html`
- `sitemap.xml`, `robots.txt`

Drug izhodni imenik podaš kot argument: `python tools/gen.py ../izhod`.

## Kaj generator ne ustvari

`style.css`, `fonts/` (IBM Plex Sans iz Google Fonts), `img/jaka.webp` (iz CV.pdf), `img/`, `og.png`, `favicon.svg`, `favicon-32.png` in `apple-touch-icon.png` so običajne datoteke, ki jih urejaš neposredno.

## Pogosta opravila

- Spremeni besedilo ali dodaj povezavo: uredi `content.py`, zaženi generator, preglej `git diff`, naredi commit.
- LinkedIn: nastavi `LINKEDIN` v `content.py`. Gumb se pojavi v uvodu in v kontaktu; z `None` izgine.
- Ne urejaj generiranih HTML datotek ročno, ker jih naslednji zagon prepiše.
