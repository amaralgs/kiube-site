#!/usr/bin/env python3
"""Writes the 1200x630 social preview images as SVG (assets/share-en.svg, share-pt.svg).
Render them to PNG with tools/share_image.sh."""
import math, pathlib
ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
C = dict(W="#FFFFFF", Y="#FFC800", G="#00A650", B="#0051BA", O="#FF6A00", R="#D50000")
NAVY = "#0a0f24"

def iso_cube(cx, cy, s, top, left, right):
    cos, sin = math.cos(math.radians(30)) * s, math.sin(math.radians(30)) * s
    def P(a, b, c):
        return (cx + (a - b) * cos / 3, cy + (a + b) * sin / 3 - c * s / 3)
    out = []
    def quad(pts, col):
        d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        out.append(f'<polygon points="{d}" fill="{col}" stroke="#05080f" stroke-width="{s*0.03:.1f}" stroke-linejoin="round"/>')
    k = 0.07
    for i, ch in enumerate(top):
        r, c = divmod(i, 3)
        a0, a1, b0, b1 = c + k, c + 1 - k, r + k, r + 1 - k
        quad([P(a0, b0, 3), P(a1, b0, 3), P(a1, b1, 3), P(a0, b1, 3)], C[ch])
    for i, ch in enumerate(left):
        r, c = divmod(i, 3)
        a0, a1, z0, z1 = c + k, c + 1 - k, 3 - r - k, 3 - r - 1 + k
        quad([P(a0, 3, z0), P(a1, 3, z0), P(a1, 3, z1), P(a0, 3, z1)], C[ch])
    for i, ch in enumerate(right):
        r, c = divmod(i, 3)
        b0, b1, z0, z1 = c + k, c + 1 - k, 3 - r - k, 3 - r - 1 + k
        quad([P(3, b0, z0), P(3, b1, z0), P(3, b1, z1), P(3, b0, z1)], C[ch])
    return "".join(out)

TEXT = {
    "en": ("Learn the cube.", "One move at a time.", "7 steps · flat view + 3D moves · no account"),
    "pt": ("Aprenda o cubo.", "Um movimento por vez.", "7 etapas · vista plana + 3D · sem conta"),
}

def svg(lang):
    l1, l2, l3 = TEXT[lang]
    grid = "".join(f'<path d="M{x} 0V630" stroke="#fff" stroke-opacity=".05"/>' for x in range(0, 1201, 40)) + \
           "".join(f'<path d="M0 {y}H1200" stroke="#fff" stroke-opacity=".05"/>' for y in range(0, 631, 40))
    cube = iso_cube(270, 315, 250, "YWYWWWYWY", "GGGGGGGGG", "RRRRRRRRR")
    mono = "Menlo, 'SF Mono', Consolas, monospace"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<rect width="1200" height="630" fill="{NAVY}"/>{grid}
<rect x="0" y="618" width="1200" height="12" fill="#FFC800"/>
{cube}
<text x="560" y="205" font-family="{mono}" font-weight="800" font-size="46" fill="#00C466" letter-spacing="6">KIUBE</text>
<text x="560" y="295" font-family="{mono}" font-weight="800" font-size="43" fill="#F2F5FF">{l1}</text>
<text x="560" y="355" font-family="{mono}" font-weight="800" font-size="43" fill="#FFC800">{l2}</text>
<text x="560" y="425" font-family="Helvetica, Arial, sans-serif" font-size="28" fill="#9BA7CC">{l3}</text>
<text x="560" y="540" font-family="{mono}" font-weight="700" font-size="28" fill="#F2F5FF">kiube.werker.com.br</text>
</svg>
'''

for lang in ("en", "pt"):
    (ASSETS / f"share-{lang}.svg").write_text(svg(lang))
print("share svgs written")
