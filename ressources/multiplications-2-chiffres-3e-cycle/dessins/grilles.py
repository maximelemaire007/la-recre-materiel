"""Cadres des fiches de multiplication du 3e cycle (3 chiffres x 2 chiffres) :
9 cadres par page (3 x 3), chacun avec le signe x et deux traits (sous le multiplicateur,
puis sous les deux produits partiels). Les nombres sont des zones de texte dans Canva
(une par colonne, interligne P). Image transparente de 816 x 1056, à poser en 0,0."""
import cairosvg
W, H = 816, 1056
INK = '#1E1E1E'
P = 34                                    # interligne réel du texte dans Canva (mesuré dans le PDF) : 7 lignes par rangée
BX = [24 + 260 * k for k in range(3)]     # gauche de chaque cadre
BY = [228 + 7 * P * r for r in range(3)]
BW, BH = 248, 7 * P - 8
DROITE = 180                              # bord droit des nombres, depuis la gauche du cadre
T0 = 7                                    # haut de la 1re ligne de texte dans le cadre (mesuré)

def rect(x, y, w, h, sw=1.6):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='none' stroke='{INK}' stroke-width='{sw}'/>"

def line(x1, y1, x2, y2, sw=2.4):
    return f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{INK}' stroke-width='{sw}'/>"

s = ''
for bx in BX:
    for by in BY:
        s += rect(bx, by, BW, BH)
        cx, cy = bx + 58, by + T0 + 2.5 * P          # x devant le multiplicateur
        s += line(cx - 5, cy - 5, cx + 5, cy + 5, 2.6) + line(cx - 5, cy + 5, cx + 5, cy - 5, 2.6)
        for n in (3, 5):                              # traits sous le multiplicateur et sous les produits partiels
            y = by + T0 + n * P + 3
            s += line(bx + 46, y, bx + DROITE + 14, y)
svg = f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>{s}</svg>"
open('grilles.svg', 'w', encoding='utf-8').write(svg)
cairosvg.svg2png(bytestring=svg.encode(), write_to='grilles.png', scale=3)
