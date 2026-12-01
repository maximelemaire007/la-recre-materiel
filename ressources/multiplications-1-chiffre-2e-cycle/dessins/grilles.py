"""Grilles des fiches de multiplication : opération posée (retenue, multiplicande,
multiplicateur, produit) et tableau de numération c | d | u, pour 12 exercices.
Image transparente de la taille d'une page Lettre (816 x 1056), à poser en 0,0."""
import cairosvg
W, H = 816, 1056
INK = '#1E1E1E'
KG = "font-family='KG Perfect Penmanship'"
X0 = [24 + 262 * k for k in range(3)]     # gauche de chaque colonne d'exercices (cercle)
COLX = [x + 52 for x in X0]               # gauche de la grille de l'opération
ROWY = [240 + 180 * r for r in range(4)]  # haut de chaque exercice
CW, RH = 30, 36                           # case de l'opération
TX, TW, TH, HH = 10, 32, 160, 22         # tableau : décalage, largeur de colonne, hauteur, en-tête

def rect(x, y, w, h, sw=1.5):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='none' stroke='{INK}' stroke-width='{sw}'/>"

def line(x1, y1, x2, y2, sw=1.5):
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{INK}' stroke-width='{sw}'/>"

s = ''
for gx in COLX:
    for gy in ROWY:
        # opération : 3 colonnes x 4 rangées
        s += rect(gx, gy, 3 * CW, 4 * RH)
        for i in (1, 2):
            s += line(gx + i * CW, gy, gx + i * CW, gy + 4 * RH)
        s += line(gx, gy + RH, gx + 3 * CW, gy + RH)
        s += line(gx, gy + 2 * RH, gx + 3 * CW, gy + 2 * RH)
        s += line(gx, gy + 3 * RH, gx + 3 * CW, gy + 3 * RH, 3.5)   # trait du produit
        # signe ×
        cx, cy = gx - 12, gy + 2.5 * RH
        s += line(cx - 6, cy - 6, cx + 6, cy + 6, 3) + line(cx - 6, cy + 6, cx + 6, cy - 6, 3)
        # tableau de numération
        tx = gx + 3 * CW + TX
        s += rect(tx, gy, 3 * TW, TH)
        s += line(tx, gy + HH, tx + 3 * TW, gy + HH)
        for i in (1, 2):
            s += line(tx + i * TW, gy, tx + i * TW, gy + TH)
        for i, l in enumerate('cdu'):
            s += (f"<text x='{tx + i * TW + TW / 2}' y='{gy + 16}' {KG} font-size='15' "
                  f"text-anchor='middle' fill='{INK}'>{l}</text>")
svg = f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>{s}</svg>"
open('grilles.svg', 'w', encoding='utf-8').write(svg)
cairosvg.svg2png(bytestring=svg.encode(), write_to='grilles.png', scale=3)
print('tableau de la 3e colonne finit à', COLX[2] + 3 * CW + TX + 3 * TW)
