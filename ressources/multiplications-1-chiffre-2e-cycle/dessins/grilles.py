"""Cadres des fiches de multiplication (version 2, selon l'exemple de la créatrice) :
pour chacun des 12 exercices, un cadre avec, à gauche, le signe × et le trait du produit
(les nombres sont des zones de texte dans Canva) et, à droite, un grand tableau c | d | u.
Image transparente de la taille d'une page Lettre (816 x 1056), à poser en 0,0."""
import cairosvg
W, H = 816, 1056
INK = '#1E1E1E'
KG = "font-family='KG Perfect Penmanship'"
BX = [24 + 260 * k for k in range(3)]     # gauche de chaque cadre
BY = [228 + 180 * r for r in range(4)]    # haut de chaque cadre
BW, BH = 248, 172                         # cadre
OP = 74                                   # largeur de la zone de l'opération
TW, HH = 52, 22                           # colonne du tableau, en-tête

def rect(x, y, w, h, sw=1.5):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='none' stroke='{INK}' stroke-width='{sw}'/>"

def line(x1, y1, x2, y2, sw=1.5):
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{INK}' stroke-width='{sw}'/>"

s = ''
for bx in BX:
    for by in BY:
        s += rect(bx, by, BW, BH, 1.6)
        # × devant le multiplicateur (3e ligne de texte : by+8+72 à by+8+108) et trait du produit
        cx, cy = bx + 14, by + 8 + 90
        s += line(cx - 5, cy - 5, cx + 5, cy + 5, 2.6) + line(cx - 5, cy + 5, cx + 5, cy - 5, 2.6)
        s += line(bx + 8, by + 8 + 112, bx + OP, by + 8 + 112, 2.4)
        # tableau de numération
        tx, ty, th = bx + OP + 10, by + 8, BH - 16
        s += rect(tx, ty, 3 * TW, th)
        s += line(tx, ty + HH, tx + 3 * TW, ty + HH)
        for i in (1, 2):
            s += line(tx + i * TW, ty, tx + i * TW, ty + th)
        for i, l in enumerate('cdu'):
            s += (f"<text x='{tx + i * TW + TW / 2}' y='{ty + 16}' {KG} font-size='15' "
                  f"text-anchor='middle' fill='{INK}'>{l}</text>")
svg = f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>{s}</svg>"
open('grilles.svg', 'w', encoding='utf-8').write(svg)
cairosvg.svg2png(bytestring=svg.encode(), write_to='grilles.png', scale=3)
print('fin à droite', BX[2] + BW, 'fin en bas', BY[3] + BH)
