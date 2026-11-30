"""Grille « Éléments observables » (modèle de la créatrice) pour Le défi des Olympiades d’hiver (3e cycle).
Usage : python3 observables.py  -> observables-1.png, observables-2.png (format d'une page Lettre)
"""
from PIL import ImageFont
import cairosvg

INK = '#1E1E1E'
FR = '/root/.fonts/KGPerfectPenmanship.ttf'  # police de la créatrice (non versionnée, licence)
FB = FR
W = 720                 # largeur du tableau (px Canva)
C0 = 190                # colonne des critères
PAD = 14
FS = 14.5               # taille du texte
LH = 21                 # interligne
fr = ImageFont.truetype(FR, 100); fb = ImageFont.truetype(FB, 100)


def largeur(t, bold=False):
    f = fb if bold else fr
    return f.getlength(t) * FS / 100


def couper(t, maxw, bold=False):
    mots, out, cur = t.split(' '), [], ''
    for m in mots:
        essai = (cur + ' ' + m).strip()
        if largeur(essai, bold) > maxw and cur:
            out.append(cur); cur = m
        else:
            cur = essai
    out.append(cur)
    return out


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;')


# Contenu : (critère, [lignes]) ; une ligne = (type, texte)
#   'it' italique, 'b' gras, 'sec' sous-titre avec flèche, 'cb' case à cocher, 'sp' espace
COMP = ('Compréhension de la situation-problème', [
    ('it', 'L’élève comprend qu’elle, qu’il…'), ('sp', ''),
    ('b', 'doit répartir les élèves en équipes en tenant compte :'),
    ('cb', 'des 96 élèves inscrits'),
    ('cb', 'des équipes de 8 à 12 élèves, toutes de la même taille'), ('sp', ''),
    ('b', 'doit déterminer le coût des Olympiades en tenant compte :'),
    ('sec', 'Le matériel'),
    ('cb', 'des dossards vendus en ensembles de 8 de la même couleur (une couleur par équipe)'),
    ('cb', 'des 3 paires de raquettes par équipe'),
    ('cb', 'des 3 ensembles de cônes et des 4 cibles en tout'),
    ('cb', 'des médailles vendues en ensembles de 12 (une par élève)'),
    ('sec', 'Les collations'),
    ('cb', 'de la collation obligatoire à 1,50 $ par élève'),
    ('cb', 'du chocolat chaud à 0,50 $ par élève, seulement si le budget le permet'),
    ('sec', 'Le budget'),
    ('cb', 'du budget maximal de 710 $'), ('sp', ''),
    ('b', 'doit préparer l’horaire en tenant compte :'),
    ('cb', 'du début à 9 h et de la fin obligatoire à 11 h 15'),
    ('cb', 'des 5 épreuves de 20 minutes, des déplacements de 5 minutes entre deux épreuves et de la pause de 15 minutes'),
])
MOB = ('Mobilisation des concepts et processus', [
    ('it', 'L’élève…'), ('sp', ''),
    ('b', 'établit les répartitions possibles :'),
    ('cb', 'diviseurs de 96 entre 8 et 12 : 8 et 12 (Ex. : 96 ÷ 8 = 12; 96 ÷ 12 = 8)'),
    ('sp', ''),
    ('b', 'établit le coût du matériel :'),
    ('cb', 'cônes, cibles et médailles (Ex. : 3 × 9 $ = 27 $; 4 × 15 $ = 60 $; 96 ÷ 12 = 8, 8 × 10 $ = 80 $)'),
    ('cb', 'équipes de 8 : dossards 12 × 12,50 $ = 150 $; raquettes 36 × 6 $ = 216 $; total 533 $'),
    ('cb', 'équipes de 12 : dossards 16 × 12,50 $ = 200 $; raquettes 24 × 6 $ = 144 $; total 511 $'),
    ('sp', ''),
    ('b', 'établit le coût total et vérifie le budget :'),
    ('cb', 'collations (Ex. : 96 × 1,50 $ = 144 $) et chocolat chaud (Ex. : 96 × 0,50 $ = 48 $)'),
    ('cb', 'équipes de 8 : 533 $ + 144 $ = 677 $; avec le chocolat 725 $ (dépasse 710 $)'),
    ('cb', 'équipes de 12 : 511 $ + 144 $ + 48 $ = 703 $ (respecte 710 $, il reste 7 $)'),
    ('sp', ''),
    ('b', 'établit l’horaire :'),
    ('cb', 'temps disponible (Ex. : de 9 h à 11 h 15 = 135 min)'),
    ('cb', 'durée totale (Ex. : 5 × 20 = 100; 4 × 5 = 20; 100 + 20 + 15 = 135 min)'),
])
EXP = ('Explicitation des éléments pertinents de la solution', [
    ('cb', 'Laisse des traces de chacune des étapes'),
    ('cb', 'La solution comprend la répartition des équipes (8 équipes de 12), le coût total (703 $), le choix pour le chocolat chaud et l’horaire (fin à 11 h 15)'),
])


def bloc(crit, lignes, y):
    """Retourne (svg, hauteur) d'une rangée du tableau."""
    x1 = C0 + PAD
    maxw = W - x1 - PAD
    s = ''
    yy = y + PAD + 4
    for typ, t in lignes:
        if typ == 'sp':
            yy += LH * 0.5; continue
        if typ == 'cb':
            parts = couper(t, maxw - 22)
            s += f"<rect x='{x1}' y='{yy-11}' width='11' height='11' fill='#fff' stroke='{INK}' stroke-width='1.2'/>"
            for k, p in enumerate(parts):
                s += f"<text x='{x1+20}' y='{yy+k*LH}' font-family='KG Perfect Penmanship' font-size='{FS}' fill='{INK}'>{esc(p)}</text>"
            yy += LH * len(parts) + 2
        elif typ == 'sec':
            yy += 6
            s += (f"<path d='M{x1} {yy-11} L{x1+12} {yy-5.5} L{x1} {yy} L{x1+3.5} {yy-5.5} Z' fill='{INK}'/>"
                  f"<text x='{x1+20}' y='{yy}' font-family='KG Perfect Penmanship' stroke='#1E1E1E' stroke-width='0.7' font-size='{FS}' fill='{INK}'>{esc(t)}</text>")
            yy += LH + 3
        else:
            bold = typ == 'b'
            parts = couper(t, maxw, bold)
            for k, p in enumerate(parts):
                s += (f"<text x='{x1}' y='{yy+k*LH}' font-family='KG Perfect Penmanship' font-size='{FS}' fill='{INK}' "
                      f"{'stroke=\"#1E1E1E\" stroke-width=\"0.7\"' if bold else ''} {'font-style=\"italic\"' if typ == 'it' else ''}>{esc(p)}</text>")
            yy += LH * len(parts) + 2
    h = yy - y + PAD - 6
    # critère centré verticalement
    cl = couper(crit, C0 - 2 * PAD, True)
    cy = y + h / 2 - (len(cl) - 1) * 11 + 5
    for k, p in enumerate(cl):
        s += f"<text x='{C0/2}' y='{cy+k*22}' font-family='KG Perfect Penmanship' stroke='#1E1E1E' stroke-width='0.7' font-size='16' text-anchor='middle' fill='{INK}'>{esc(p)}</text>"
    s = (f"<rect x='0' y='{y}' width='{W}' height='{h}' fill='#fff' stroke='{INK}' stroke-width='1.5'/>"
         f"<line x1='{C0}' y1='{y}' x2='{C0}' y2='{y+h}' stroke='{INK}' stroke-width='1.5'/>") + s
    return s, h


def entete():
    s = (f"<rect x='0' y='0' width='{W}' height='86' fill='#fff' stroke='{INK}' stroke-width='1.5'/>"
         f"<rect x='0' y='0' width='{W}' height='18' fill='{INK}'/>"
         f"<text x='{W-10}' y='14' font-family='KG Perfect Penmanship' font-size='13' text-anchor='end' fill='#fff' stroke='#fff' stroke-width='0.5'>3e cycle</text>"
         f"<text x='{W/2}' y='42' font-family='KG Perfect Penmanship' stroke='#1E1E1E' stroke-width='0.7' font-size='15' text-anchor='middle' fill='{INK}'>Éléments observables</text>"
         f"<text x='{W/2}' y='72' font-family='KG Perfect Penmanship' stroke='#1E1E1E' stroke-width='1' font-size='24' text-anchor='middle' fill='{INK}'>Le défi des Olympiades d’hiver</text>")
    return s, 86


def page(nom, parts):
    s, y = '', 0
    for p in parts:
        if p == 'entete':
            b, h = entete()
        elif p == 'gap':
            y += 16; continue
        else:
            b, h = bloc(*p, y)
        s += b; y += h
    H = y + 2
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W+2}' height='{H}' viewBox='-1 -1 {W+2} {H}'>"
           f"<rect x='-1' y='-1' width='{W+2}' height='{H}' fill='#fff'/>{s}</svg>")
    open(nom + '.svg', 'w', encoding='utf-8').write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=nom + '.png', scale=3)
    return H


if __name__ == '__main__':
    print('p1', page('observables-1', ['entete', COMP]))
    print('p2', page('observables-2', [MOB, 'gap', EXP]))


