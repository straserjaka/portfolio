# -*- coding: utf-8 -*-
"""Preveri WCAG AA kontrast barv teme. Zagon: python tools/contrast.py (izhod 1 ob napaki)."""
import sys

def lin(c):
    c /= 255
    return c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4

def lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return .2126 * lin(r) + .7152 * lin(g) + .0722 * lin(b)

def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + .05) / (lb + .05)

def over(fg, bg, alpha):
    f = fg.lstrip("#"); g = bg.lstrip("#")
    mix = [round(int(f[i:i+2], 16) * alpha + int(g[i:i+2], 16) * (1 - alpha)) for i in (0, 2, 4)]
    return "#%02x%02x%02x" % tuple(mix)

BG, SURF, LINE = "#0b0f0d", "#121815", "#1e2622"
TXT, TXT2, TXT3, TXT3_SPEC, ACC = "#e6ebe8", "#8b9690", "#7b8680", "#5c6661", "#7fd1a7"
TAG_BG = over(ACC, BG, .1)

# (opis, ospredje, ozadje, minimum)
CHECKS = [
    ("glavno besedilo / ozadje", TXT, BG, 4.5),
    ("glavno besedilo / površina", TXT, SURF, 4.5),
    ("drugotno besedilo / ozadje", TXT2, BG, 4.5),
    ("drugotno besedilo / površina", TXT2, SURF, 4.5),
    ("tretjestopenjsko besedilo / ozadje", TXT3, BG, 4.5),
    ("tretjestopenjsko besedilo / površina (hover vrstice)", TXT3, SURF, 4.5),
    ("poudarek (povezave) / ozadje", ACC, BG, 4.5),
    ("poudarek / površina", ACC, SURF, 4.5),
    ("oznaka tehnologije: poudarek / rgba(127,209,167,.1)", ACC, TAG_BG, 4.5),
    ("oznaka tehnologije na površini", ACC, over(ACC, SURF, .1), 4.5),
    ("fokusni obris 2px / ozadje (nebesedilo, 3:1)", ACC, BG, 3.0),
    ("obroba slike #1e2622 / ozadje (okras, brez zahteve)", LINE, BG, 0),
]

if __name__ == "__main__":
    bad = 0
    for name, fg, bg, need in CHECKS:
        r = ratio(fg, bg)
        ok = r >= need
        bad += not ok
        print(f"{'OK  ' if ok else 'FAIL'} {r:5.2f}:1  (min {need})  {name}")
    print()
    print(f"Določena #5c6661 na ozadju: {ratio(TXT3_SPEC, BG):.2f}:1, na površini: {ratio(TXT3_SPEC, SURF):.2f}:1 (pod 4,5, zato za besedilo uporabljen {TXT3})")
    sys.exit(1 if bad else 0)
