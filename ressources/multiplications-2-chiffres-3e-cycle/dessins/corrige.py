"""Calques du corrigé (3e cycle) : une image transparente par page (816 x 1056, à poser en 0,0
sur une copie des fiches). Couleurs : tout en noir (retenues, produits partiels, retenues de l'addition), sauf la
réponse (produit final) en rouge. La disposition suit l'exemple de la créatrice : retenues du
chiffre des unités juste au-dessus du multiplicande, celles des dizaines une rangée plus haut.
Les multiplications et la position de chaque chiffre sont lues dans le PDF des fiches
(argument 1), pour que tout tombe dans les bonnes colonnes."""
import sys, cairosvg, pdfplumber
K = 816 / 612
# Choix de la créatrice pour le corrigé : tout en noir, sauf la réponse (produit final) en rouge.
NOIR, REPONSE = '#000000', '#ff3131'
RED = BLUE = GREEN = NOIR
FONT = "font-family='Quicksand' font-weight='bold'"
# décalages verticaux (haut des caractères), mesurés dans les exemples de la créatrice
D_RET_ROUGE, D_RET_BLEU = -6.0, -16.6        # petits chiffres : +5 px mesurés sur l'exemple
D_P1, D_P2, D_TOT, D_RET_VERT = 58.0, 83.4, 115.0, 57.6
PAS_REP = 16.5                                      # espacement des chiffres des réponses (comme 1311 et 21850 dans l'exemple)
G, P = 25.1, 14.5                                   # tailles des chiffres et des retenues
ASC = 1.08                                          # haut de la boîte (pdfplumber) -> ligne de base, mesuré sur l'exemple

def mots(pg):
    ch = [c for c in pg.chars if c['text'].isdigit() and 'Quicksand' in c['fontname']
          and abs(c['size'] * K - G) < 0.5 and tuple(c.get('non_stroking_color') or (0,)) in ((0,), (0, 0, 0))]
    ch.sort(key=lambda c: (round(c['top'], 0), c['x0']))
    out = []
    for c in ch:
        x0, x1, t = c['x0'] * K, c['x1'] * K, c['top'] * K
        if out and abs(out[-1]['t'] - t) < 1 and -1 < x0 - out[-1]['x1'] < 9:
            out[-1]['s'] += c['text']; out[-1]['x1'] = x1; out[-1]['cx'].append((x0 + x1) / 2)
        else:
            out.append({'s': c['text'], 'x0': x0, 'x1': x1, 't': t, 'cx': [(x0 + x1) / 2]})
    return out

def exercices(pg):
    ws = mots(pg)
    a_s = [w for w in ws if len(w['s']) == 3]
    res = []
    for a in a_s:
        b = [w for w in ws if len(w['s']) == 2 and 20 < w['t'] - a['t'] < 35 and abs(w['x1'] - a['x1']) < 12]
        if len(b) == 1:
            res.append((a, b[0]))
    return res

def chiffre(x, top, d, size, col):
    return (f"<text x='{x:.1f}' y='{top + ASC * size:.1f}' {FONT} font-size='{size}' "
            f"text-anchor='middle' fill='{col}'>{d}</text>")

def retenues(a, m):
    """Retenues de a x m (chiffre m), par rang du chiffre qui les reçoit (1 = dizaines, 2 = centaines)."""
    out, c = {}, 0
    for rang, d in enumerate(reversed(str(a))):
        c = (int(d) * m + c) // 10
        if c and rang < len(str(a)) - 1:
            out[rang + 1] = c
    return out

def svg_page(pg):
    s = ''
    for wa, wb in exercices(pg):
        a, b = int(wa['s']), int(wb['s'])
        u, dz = b % 10, b // 10
        cx = wa['cx']
        pas = (cx[-1] - cx[0]) / (len(cx) - 1)
        col = lambda k: cx[-1] - k * pas            # colonnes du multiplicande (retenues)
        rep = lambda k: cx[-1] - k * PAS_REP        # colonnes des réponses, alignées sur les unités
        t = wa['t']
        for k, c in retenues(a, u).items():
            s += chiffre(col(k), t + D_RET_ROUGE, c, P, RED)
        for k, c in retenues(a, dz).items():
            s += chiffre(col(k), t + D_RET_BLEU, c, P, BLUE)
        p1, p2, tot = str(a * u), str(a * dz * 10), str(a * b)
        for k, d in enumerate(reversed(p1)):
            s += chiffre(rep(k), t + D_P1, d, G, RED)
        for k, d in enumerate(reversed(p2)):
            s += chiffre(rep(k), t + D_P2, d, G, BLUE)
        c = 0
        for k in range(len(tot)):                    # retenues de l'addition
            s1 = (a * u // 10 ** k) % 10 + (a * dz * 10 // 10 ** k) % 10 + c
            c = s1 // 10
            if c and k + 1 < len(p2):
                s += chiffre(rep(k + 1) - 8, t + D_RET_VERT, c, P, GREEN)
        for k, d in enumerate(reversed(tot)):
            s += chiffre(rep(k), t + D_TOT, d, G, REPONSE)
    s += (f"<text x='786' y='{168 + ASC * 21}' {FONT} font-size='21' text-anchor='end' "
          f"fill='{NOIR}'>Corrigé</text>")
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='816' height='1056' viewBox='0 0 816 1056'>{s}</svg>"

if __name__ == '__main__':
    pdf = pdfplumber.open(sys.argv[1])
    for i, pg in enumerate(pdf.pages, 1):
        ex = exercices(pg)
        print(i, len(ex), [f"{a['s']}x{b['s']}={int(a['s'])*int(b['s'])}" for a, b in ex])
        cairosvg.svg2png(bytestring=svg_page(pg).encode(), write_to=f'corrige-p{i}.png', scale=3)
