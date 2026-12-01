"""Calques du corrigé : produits et retenues en rouge, une image transparente par page
(816 x 1056, à poser en 0,0 sur la copie « Corrigé » du design Canva).
Les positions des chiffres du multiplicande sont lues dans le PDF des fiches, pour que
chaque retenue et chaque chiffre du produit tombe dans la bonne colonne (c, d, u)."""
import cairosvg, pdfplumber
from donnees import PAGES
W, H, K = 816, 1056, 816 / 612          # points PDF -> pixels Canva
RED = '#D62828'
KG = "font-family='KG Perfect Penmanship'"
BX = [24 + 260 * k for k in range(3)]
BY = [228 + 180 * r for r in range(4)]
pdf = pdfplumber.open('../fiches-multiplications-1-chiffre.pdf')

def centres(page, k, r, a):
    """Centres x (px) des chiffres du multiplicande, de gauche à droite."""
    y = 272 + 180 * r                    # haut de la ligne du multiplicande dans Canva
    ch = [c for c in page.chars if c['text'].isdigit()
          and abs(c['top'] * K - (y - 7.3)) < 6 and BX[k] < c['x0'] * K < BX[k] + 74]
    ch.sort(key=lambda c: c['x0'])
    assert ''.join(c['text'] for c in ch) == str(a), (k, r, a, [c['text'] for c in ch])
    return [(c['x0'] + c['x1']) / 2 * K for c in ch]

def texte(x, y, t, size):
    return (f"<text x='{x:.1f}' y='{y:.1f}' {KG} font-size='{size}' text-anchor='middle' "
            f"fill='{RED}'>{t}</text>")

for p, ops in PAGES.items():
    page, s = pdf.pages[p - 1], ''
    s += (f"<text x='795' y='162' {KG} font-size='26' text-anchor='end' fill='{RED}'>Corrigé</text>")
    for i, (a, b) in enumerate(ops):
        r, k = divmod(i, 3)
        by = BY[r]
        cx = centres(page, k, r, a)                        # c, d, u (ou d, u)
        # retenues : au-dessus du chiffre de rang suivant
        x, c, rang = a, 0, 0
        while x:
            c = ((x % 10) * b + c) // 10
            x //= 10
            rang += 1
            if c and x:
                s += texte(cx[-1 - rang], by + 36, c, 15)
        # produit : sous le trait, aligné à droite comme les nombres
        s += (f"<text x='{BX[k] + 70}' y='{by + 150}' {KG} font-size='25' text-anchor='end' "
              f"fill='{RED}'>{a * b}</text>")
    svg = f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>{s}</svg>"
    cairosvg.svg2png(bytestring=svg.encode(), write_to=f'corrige-p{p}.png', scale=3)
    print(p, [(a, b, a * b) for a, b in ops])
