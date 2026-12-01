"""Les 48 multiplications (4 pages x 12) et le texte des colonnes de chiffres pour Canva."""
import json
PAGES = {
 1: [(12,3),(21,4),(43,2),(16,4),(27,3),(15,5),(72,4),(83,2),(67,2),(45,8),(59,5),(76,6)],
 2: [(123,3),(201,4),(312,3),(142,2),(110,5),(232,3),(301,3),(421,2),(213,3),(125,3),(316,2),(104,6)],
 3: [(215,4),(247,2),(118,5),(162,4),(109,6),(316,3),(271,3),(207,4),(181,5),(126,3),(392,2),(148,2)],
 4: [(125,4),(136,3),(234,3),(153,6),(128,7),(195,5),(184,5),(145,6),(123,8),(167,4),(256,3),(118,8)],
}
def retenues(a, b):
    """Liste des retenues (par position : vers d, vers c) pour vérification."""
    out, c, x = [], 0, a
    while x:
        p = (x % 10) * b + c
        c = p // 10
        x //= 10
        out.append(c if x else 0)
    return out
for p, ops in PAGES.items():
    for a, b in ops:
        assert a * b < 1000, (a, b)
def colonnes(p):
    """9 textes (colonne k = 0..2, chiffre j = c, d, u) avec 19 lignes chacun."""
    cols = {}
    for k in range(3):
        for j in range(3):
            lignes = []
            for r in range(4):
                a, b = PAGES[p][3 * r + k]
                sa, sb = f'{a:>3}', f'{b:>3}'
                lignes += [' ', sa[j] if sa[j] != ' ' else ' ', sb[j] if sb[j] != ' ' else ' ', ' ']
                if r < 3:
                    lignes.append(' ')
            cols[(k, j)] = '\n'.join(lignes)
    return cols
if __name__ == '__main__':
    for p, ops in PAGES.items():
        print(p, [(f'{a}×{b}', a * b, retenues(a, b)) for a, b in ops])
