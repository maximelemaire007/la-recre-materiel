"""Dessins du résoudre « Le défi des Olympiades d'hiver » (3e cycle), même style que la guignolée.
Usage : python3 dessins.py  -> materiel.png, collations.png
"""
import cairosvg

INK = '#1E1E1E'
GRIS = '#D9D9D9'
GRIS_PALE = '#EFEFEF'
KG = "font-family='KG Perfect Penmanship'"  # police de la créatrice (non versionnée, licence)
ST = f"fill='#fff' stroke='{INK}' stroke-width='3' stroke-linejoin='round' stroke-linecap='round'"
STG = f"fill='{GRIS_PALE}' stroke='{INK}' stroke-width='3' stroke-linejoin='round' stroke-linecap='round'"
def ln(w=3):
    return f"fill='none' stroke='{INK}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'"


LN = ln()


def save(name, w, h, body, scale=3):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
         f'<rect width="{w}" height="{h}" fill="#fff"/>{body}</svg>')
    open(name + '.svg', 'w', encoding='utf-8').write(s)
    cairosvg.svg2png(bytestring=s.encode(), write_to=name + '.png', scale=scale)


def txt(x, y, t, size=16, anchor='middle', fill=INK, bold=False):
    b = f"stroke='{fill}' stroke-width='0.8'" if bold else ''
    return f"<text x='{x}' y='{y}' {KG} font-size='{size}' text-anchor='{anchor}' fill='{fill}' {b}>{t}</text>"


# ---------- icônes (centrées sur 0,0, environ 110 × 90) ----------
def dossard():
    return (f"<path d='M-34 -42 L-14 -42 C-12 -30 12 -30 14 -42 L34 -42 L40 44 L-40 44 Z' {STG}/>"
            f"<circle cx='-26' cy='-30' r='3' fill='{INK}'/><circle cx='26' cy='-30' r='3' fill='{INK}'/>"
            f"<rect x='-20' y='-10' width='40' height='34' rx='4' {ST}/>" + txt(0, 18, '7', 26, bold=True))


def raquette(dx, rot):
    return (f"<g transform='translate({dx} 0) rotate({rot})'>"
            f"<ellipse cx='0' cy='-8' rx='17' ry='34' {STG}/>"
            f"<path d='M-10 -30 L10 14 M10 -30 L-10 14 M-15 -8 H15' {ln(1.6)}/>"
            f"<path d='M0 26 V46' {ln(5)}/></g>")


def raquettes():
    return raquette(-20, -12) + raquette(20, 12)


def cones():
    def c(x, s):
        return (f"<g transform='translate({x} 0) scale({s})'>"
                f"<path d='M-18 36 L-4 -36 H4 L18 36 Z' {STG}/>"
                f"<path d='M-11 0 H11 M-8 -14 H8' {LN}/>"
                f"<rect x='-26' y='34' width='52' height='9' rx='3' {ST}/></g>")
    return c(-30, 0.8) + c(30, 0.8) + c(0, 1)


def cible():
    return (f"<circle r='44' {ST}/><circle r='31' {STG}/><circle r='18' {ST}/><circle r='7' fill='{INK}'/>")


def medailles():
    def m(x, y):
        return (f"<g transform='translate({x} {y})'>"
                f"<path d='M-14 -44 L-4 -6 M14 -44 L4 -6' {ln(6)}/>"
                f"<circle cy='10' r='19' {STG}/><path d='M0 1 l3 6 7 1 -5 5 1 7 -6 -3 -6 3 1 -7 -5 -5 7 -1 Z' fill='#fff' stroke='{INK}' stroke-width='1.6' stroke-linejoin='round'/></g>")
    return m(-24, 4) + m(24, 4)


def carte(x, y, w, h, icone, nom, prix, unite, besoin):
    s = f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='18' fill='#fff' stroke='{INK}' stroke-width='3'/>"
    s += txt(x + w / 2, y + 34, nom, 21, bold=True)
    s += f"<g transform='translate({x + w / 2} {y + 108})'>{icone}</g>"
    s += f"<line x1='{x+18}' y1='{y+170}' x2='{x+w-18}' y2='{y+170}' stroke='{GRIS}' stroke-width='2'/>"
    s += txt(x + w / 2, y + 206, prix, 28, bold=True)
    s += txt(x + w / 2, y + 232, unite, 17)
    s += f"<rect x='{x+12}' y='{y+248}' width='{w-24}' height='{h-262}' rx='10' fill='{GRIS_PALE}'/>"
    for k, l in enumerate(besoin):
        s += txt(x + w / 2, y + 274 + k * 22, l, 16.5)
    return s


def materiel():
    W, H = 720, 732
    cw, ch = 222, 350
    cartes = [
        (dossard(), 'Dossards', '12,50 $', 'l’ensemble de 8', ['1 dossard par élève,', 'de la couleur', 'de son équipe']),
        (raquettes(), 'Raquettes', '6 $', 'la paire', ['Relais en raquettes :', '3 paires', 'par équipe']),
        (cones(), 'Cônes', '9 $', 'l’ensemble de 10', ['Course à obstacles :', '3 ensembles', 'en tout']),
        (cible(), 'Cibles', '15 $', 'la cible', ['Lancer de balles', 'de neige :', '4 cibles en tout']),
        (medailles(), 'Médailles', '10 $', 'l’ensemble de 12', ['1 médaille', 'par élève']),
    ]
    s = ''
    gap = (W - 3 * cw) / 2
    for i, c in enumerate(cartes):
        if i < 3:
            x, y = i * (cw + gap), 2
        else:
            x, y = (W - 2 * cw - gap) / 2 + (i - 3) * (cw + gap), ch + 26
        s += carte(x + 2, y, cw - 4, ch, *c)
    save('materiel', W, H, s)


def collation():
    return (f"<path d='M-30 -4 H30 L22 40 H-22 Z' {STG}/>"
            f"<path d='M-34 -4 C-40 -30 -20 -44 0 -40 C20 -44 40 -30 34 -4 Z' {ST}/>"
            f"<path d='M-16 -24 l4 3 M4 -30 l3 4 M16 -18 l4 2' {LN}/>"
            f"<path d='M-12 6 V36 M0 6 V36 M12 6 V36' {ln(1.6)}/>")


def chocolat():
    return (f"<path d='M-30 -16 H26 V24 C26 38 16 44 -2 44 C-20 44 -30 38 -30 24 Z' {STG}/>"
            f"<path d='M26 -4 C46 -4 46 26 26 26' {LN}/>"
            f"<path d='M-16 -26 C-22 -34 -10 -38 -16 -46 M0 -26 C-6 -34 6 -38 0 -46 M16 -26 C10 -34 22 -38 16 -46' {ln(2.4)}/>")


def collations():
    W, H = 720, 334
    cw, ch = 300, 330
    s = carte(40, 2, cw, ch, collation(), 'Collation', '1,50 $', 'la portion', ['Obligatoire :', '1 collation par élève'])
    s += carte(W - 40 - cw, 2, cw, ch, chocolat(), 'Chocolat chaud', '0,50 $', 'la portion', ['À offrir à tous les élèves', 'si le budget le permet'])
    save('collations', W, H, s)


if __name__ == '__main__':
    materiel()
    collations()


def budget_horaire():
    W, H = 720, 360
    s = ''
    # carte budget
    x, w = 2, 250
    s += f"<rect x='{x}' y='2' width='{w}' height='{H-4}' rx='18' fill='#fff' stroke='{INK}' stroke-width='3'/>"
    s += txt(x + w / 2, 38, 'Le budget', 22, bold=True)
    s += (f"<g transform='translate({x + w / 2} 128)'>"
          f"<rect x='-58' y='-34' width='116' height='68' rx='8' {STG}/>"
          f"<circle r='20' {ST}/>" + txt(0, 9, '$', 26, bold=True) +
          f"<circle cx='-40' cy='0' r='5' fill='{INK}'/><circle cx='40' cy='0' r='5' fill='{INK}'/></g>")
    s += f"<line x1='{x+18}' y1='196' x2='{x+w-18}' y2='196' stroke='{GRIS}' stroke-width='2'/>"
    s += txt(x + w / 2, 240, '710 $', 34, bold=True)
    s += txt(x + w / 2, 272, 'au maximum', 18)
    s += txt(x + w / 2, 306, 'pour le matériel', 18) + txt(x + w / 2, 330, 'et les collations', 18)
    # carte horaire
    x2 = 272
    w2 = W - x2 - 2
    s += f"<rect x='{x2}' y='2' width='{w2}' height='{H-4}' rx='18' fill='#fff' stroke='{INK}' stroke-width='3'/>"
    s += txt(x2 + w2 / 2, 38, 'L’horaire', 22, bold=True)
    cx, cy = x2 + 56, 112
    s += (f"<circle cx='{cx}' cy='{cy}' r='34' {STG}/>"
          f"<path d='M{cx} {cy} V{cy-22} M{cx} {cy} L{cx+16} {cy+8}' {ln(3.5)}/>"
          f"<circle cx='{cx}' cy='{cy}' r='3.5' fill='{INK}'/>")
    s += txt(x2 + 110, 102, 'Début : 9 h', 20, 'start', bold=True)
    s += txt(x2 + 110, 132, 'Fin obligatoire : 11 h 15', 20, 'start', bold=True)
    items = ['5 épreuves de 20 minutes chacune',
             '5 minutes de déplacement entre deux épreuves',
             '1 pause obligatoire de 15 minutes',
             'Toutes les équipes font chaque épreuve', '      en même temps.']
    y = 186
    for it in items:
        if it.startswith(' '):
            s += txt(x2 + 42, y - 14, it.strip(), 17.5, 'start'); continue
        s += f"<circle cx='{x2+28}' cy='{y-6}' r='4' fill='{INK}'/>" + txt(x2 + 42, y, it, 17.5, 'start')
        y += 40
    save('budget-horaire', W, H, s)


if __name__ == '__main__':
    budget_horaire()
