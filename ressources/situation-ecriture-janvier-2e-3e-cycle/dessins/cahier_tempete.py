"""Pages dessinées du cahier « Le jour de la grande tempête » (2e et 3e cycle), même style que les lutins.
Usage : python3 cahier_tempete.py -> plan-debut, plan-suite, banque, relis, choix, attentes (.png/.svg)
"""
import cahier_lutins as L
from cahier_lutins import txt, wrap, save, tableau, approbation, W, INK, GRIS, GRIS_P, larg


def plan():
    s, h = tableau(0, 'Situation initiale (le début)', [
        ('Quand?', 'Le moment de l’histoire', 3, False),
        ('Qui?', 'Le nom des personnages, leurs caractéristiques physiques et leurs traits de caractère', 6, False),
        ('Où?', 'Le lieu de l’histoire', 3, False),
        ('Fait quoi?', 'Ce que fait le personnage principal au début de la tempête', 4, False),
        ('Voulait?', 'Ce que le personnage principal veut faire', 4, False)], pas=31)
    save('plan-debut', h + 2, s)
    s, h = tableau(0, 'Élément déclencheur et péripéties (le milieu)', [
        ('Mais…', 'L’élément déclencheur : que se passe-t-il pendant la tempête?', 3, False),
        ('Péripétie 1', 'Le personnage essaie de régler le problème, mais ça ne fonctionne pas.', 3, True),
        ('Péripétie 2', 'Il essaie autre chose, ou une nouvelle difficulté arrive.', 3, True),
        ('Dénouement', 'La solution qui fonctionne!', 3, True)], pas=27)
    y = h + 14
    b, h2 = tableau(y, 'Situation finale (la fin)', [
        ('Finalement…', 'Comment se termine ton histoire? Qu’est-ce qui a changé?', 3, False)], pas=27)
    s += b; y += h2 + 14
    b, ha = approbation(y); s += b
    save('plan-suite', y + ha + 2, s)


def banque():
    rows = [('Personnages', 'ami, amie, voisin, voisine, petit frère, grande sœur, chien, déneigeur, bonhomme de neige, lièvre, renard, harfang des neiges'),
            ('Moments', 'un matin de janvier, à l’aube, pendant la nuit, au milieu de l’après-midi, à la tombée du jour, après la tempête'),
            ('Lieux', 'rue enneigée, cour, patinoire, glissade, boisé, sentier, banc de neige, fort de neige, sous-sol, cabanon, chalet'),
            ('Verbes', 'pelleter, glisser, patiner, grelotter, s’enfoncer, tourbillonner, souffler, découvrir, suivre, se perdre, chuchoter, s’écrier'),
            ('Adjectifs', 'glacial, blanc, immaculé, poudreux, gelé, tourbillonnant, silencieux, mystérieux, gigantesque, épuisé, courageux'),
            ('Sons de l’hiver', 'le crissement des bottes, le sifflement du vent, le grattement de la pelle, le craquement de la glace, le silence de la neige'),
            ('Émotions', 'surpris, inquiet, effrayé, nerveux, découragé, déterminé, soulagé, heureux, fier, émerveillé'),
            ('Marqueurs de relation', 'au début, un matin, soudain, tout à coup, ensuite, puis, pendant ce temps, quelques minutes plus tard, heureusement, malheureusement, enfin, finalement')]
    c0 = 190; fs = 15; lh = 21
    corps, y = '', 39
    for cat, ex in rows:
        out = wrap(ex, fs, W - c0 - 30)
        rh = max(62, len(out) * lh + 28)
        corps += f"<line x1='1' y1='{y}' x2='{W-1}' y2='{y}' stroke='{INK}' stroke-width='1.4'/>"
        cl = wrap(cat, fs, c0 - 26)
        yc = y + rh / 2 + 6 - (len(cl) - 1) * lh / 2
        for k, l in enumerate(cl):
            corps += txt(16, yc + k * lh, l, fs, gras=True)
        y0 = y + rh / 2 + 6 - (len(out) - 1) * lh / 2
        for k, l in enumerate(out):
            corps += txt(c0 + 14, y0 + k * lh, l, fs)
        y += rh
    s = f"<rect x='1' y='1' width='{W-2}' height='{y-1}' fill='#fff' stroke='{INK}' stroke-width='2'/>"
    s += f"<rect x='1' y='1' width='{W-2}' height='38' fill='{GRIS}' stroke='{INK}' stroke-width='2'/>"
    s += txt(c0 / 2, 27, 'Catégorie', 17, 'middle', True) + txt(c0 + (W - c0) / 2, 27, 'Exemples', 17, 'middle', True)
    s += corps + f"<line x1='{c0}' y1='1' x2='{c0}' y2='{y}' stroke='{INK}' stroke-width='1.4'/>"
    save('banque', y + 2, s)


def relis():
    items = ['J’ai donné un titre à mon histoire.',
             'J’ai présenté mes personnages, le lieu et le moment.',
             'J’ai expliqué clairement l’élément déclencheur.',
             'J’ai écrit au moins deux péripéties.',
             'J’ai écrit le dénouement et la situation finale.',
             'J’ai organisé mon histoire en paragraphes.',
             'J’ai utilisé des marqueurs de relation.',
             'Mes phrases commencent par une majuscule et se terminent par un point.',
             'J’ai vérifié les accords dans mes groupes du nom.',
             'J’ai vérifié les accords entre le sujet et le verbe.',
             'J’ai vérifié l’orthographe des mots.']
    plus = ['J’ai écrit au moins un dialogue bien ponctué.',
            'J’ai décrit la tempête avec des mots des sens.',
            'J’ai varié le début de mes phrases.']
    pas, y0 = 44, 18
    s = ''
    def ligne(i, y, t):
        r = ''
        if i % 2 == 0:
            r += f"<rect x='12' y='{y-4}' width='{W-24}' height='{pas}' rx='8' fill='{GRIS_P}'/>"
        r += f"<rect x='28' y='{y+6}' width='22' height='22' rx='3' fill='#fff' stroke='{INK}' stroke-width='2'/>"
        return r + txt(64, y + 24, t, 16)
    for i, t in enumerate(items):
        s += ligne(i, y0 + i * pas, t)
    y = y0 + len(items) * pas + 10
    s += f"<line x1='12' y1='{y}' x2='{W-12}' y2='{y}' stroke='{INK}' stroke-width='1.4' stroke-dasharray='6 5'/>"
    s += txt(28, y + 30, 'En plus pour le 3e cycle :', 17, gras=True)
    y += 44
    for i, t in enumerate(plus):
        s += ligne(i, y + i * pas, t)
    h = y + len(plus) * pas + 12
    cadre = f"<rect x='1.5' y='1.5' width='{W-3}' height='{h-3}' rx='16' fill='none' stroke='{INK}' stroke-width='2.4'/>"
    save('relis', h, cadre + s)


def choix():
    cartes = [('1', 'Le bonhomme de neige a disparu!', 'Le bonhomme de neige construit la veille a disparu. Des traces mènent jusqu’au boisé…'),
              ('2', 'Perdu dans la poudrerie!', 'Le personnage part glisser ou patiner avec un ami. La poudrerie se lève et on ne voit plus rien…'),
              ('3', 'La panne de courant!', 'Le courant manque dans tout le quartier. Il fait de plus en plus froid, et un bruit étrange vient du sous-sol…')]
    cw, gap = 226, 17
    h = 196
    s = ''
    for i, (n, t, d) in enumerate(cartes):
        x = 2 + i * (cw + gap)
        s += f"<rect x='{x}' y='2' width='{cw}' height='{h-4}' rx='14' fill='#fff' stroke='{INK}' stroke-width='2.2'/>"
        s += f"<rect x='{x+14}' y='16' width='22' height='22' rx='3' fill='#fff' stroke='{INK}' stroke-width='2'/>"
        s += txt(x + 46, 34, f'Choix {n}', 16, gras=True)
        yy = 64
        for l in wrap(t, 16, cw - 28):
            s += txt(x + 14, yy, l, 16, gras=True); yy += 21
        yy += 6
        for l in wrap(d, 14, cw - 28):
            s += txt(x + 14, yy, l, 14); yy += 19
    save('choix', h, s)


def attentes():
    rows = [('Longueur', 'environ 150 à 200 mots', 'environ 250 à 350 mots'),
            ('Paragraphes', '3 paragraphes : le début, le milieu et la fin', '5 paragraphes : une étape du schéma narratif par paragraphe'),
            ('En plus', 'au moins 2 péripéties', 'au moins 2 péripéties, un dialogue et une description de la tempête')]
    c0, c1 = 150, 285
    fs, lh = 14.5, 19
    s = f"<rect x='1' y='1' width='{W-2}' height='34' fill='{GRIS}'/>"
    s += txt(c0 + c1 / 2, 24, '2e cycle', 16, 'middle', True) + txt(c0 + c1 + (W - c0 - c1) / 2, 24, '3e cycle', 16, 'middle', True)
    y = 35
    for a, b, c in rows:
        lb, lc = wrap(b, fs, c1 - 24), wrap(c, fs, W - c0 - c1 - 24)
        rh = max(len(lb), len(lc)) * lh + 18
        s += f"<line x1='1' y1='{y}' x2='{W-1}' y2='{y}' stroke='{INK}' stroke-width='1.2'/>"
        s += txt(12, y + rh / 2 + 5, a, fs, gras=True)
        for k, l in enumerate(lb): s += txt(c0 + 12, y + 22 + k * lh, l, fs)
        for k, l in enumerate(lc): s += txt(c0 + c1 + 12, y + 22 + k * lh, l, fs)
        y += rh
    s += f"<line x1='{c0}' y1='1' x2='{c0}' y2='{y}' stroke='{INK}' stroke-width='1.2'/><line x1='{c0+c1}' y1='1' x2='{c0+c1}' y2='{y}' stroke='{INK}' stroke-width='1.2'/>"
    s += f"<rect x='1' y='1' width='{W-2}' height='{y-1}' fill='none' stroke='{INK}' stroke-width='2'/>"
    save('attentes', y + 2, s)


if __name__ == '__main__':
    plan(); banque(); relis(); choix(); attentes()
