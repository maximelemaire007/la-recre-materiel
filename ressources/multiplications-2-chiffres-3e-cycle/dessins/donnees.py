"""Multiplications 3 chiffres x 2 chiffres (3e cycle) : choix et vérification des catégories."""
import random

def partiel_sans_retenue(a, d):
    return all(int(c) * d < 10 for c in str(a))

def cat(a, b):
    u, dz = b % 10, b // 10
    if '0' in str(a):
        return 'zero'
    if partiel_sans_retenue(a, u) and partiel_sans_retenue(a, dz):
        return 'simple'
    if max(u, dz) <= 5:
        return 'petits'
    return 'grands'

random.seed(55)
def tirer(c, n, cond=lambda a, b: True):
    out = set()
    while len(out) < n:  # pas de doublon avec l'exemple 167 x 21
        a, b = random.randint(101, 999), random.randint(11, 99)
        if b % 10 and cat(a, b) == c and cond(a, b) and b % 11:
            out.add((a, b))
    return sorted(out, key=lambda t: random.random())

PAGES = {
    1: tirer('simple', 15),
    2: tirer('petits', 15),
    3: tirer('grands', 15, lambda a, b: min(b % 10, b // 10) >= 4),
    4: tirer('zero', 15, lambda a, b: str(a).count('0') == 1),
}
if __name__ == '__main__':
    for p, ops in PAGES.items():
        print(p, ', '.join(f'{a} × {b} = {a*b}' for a, b in ops))
