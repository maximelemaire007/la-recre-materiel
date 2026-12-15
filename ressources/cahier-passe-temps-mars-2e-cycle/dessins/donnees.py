"""Données vérifiées du cahier passe-temps de mars (2e cycle)."""
import random, itertools

# ---------- Mots cachés ----------
MOTS = ["TREFLE", "PANTOUFLE", "TULIPE", "PRINTEMPS", "LAPIN", "PANIER",
        "CAROTTE", "POMME", "VACANCES", "LUGE", "OEUF", "NID"]
DIRS = {"→": (0, 1), "↓": (1, 0), "↘": (1, 1)}
N = 12

def compte(g, m):
    c = 0
    for r in range(N):
        for k in range(N):
            for dr, dc in DIRS.values():
                for mot in (m,):
                    ok = True
                    for i, ch in enumerate(mot):
                        rr, cc = r + dr * i, k + dc * i
                        if not (0 <= rr < N and 0 <= cc < N) or g[rr][cc] != ch:
                            ok = False; break
                    c += ok
    return c

def mots_caches(seed):
    rnd = random.Random(seed)
    g = [[None] * N for _ in range(N)]
    pos = {}
    for m in sorted(MOTS, key=len, reverse=True):
        for _ in range(2000):
            d = rnd.choice(list(DIRS)); dr, dc = DIRS[d]
            r = rnd.randrange(N - dr * (len(m) - 1)); c = rnd.randrange(N - dc * (len(m) - 1))
            if all(g[r + dr*i][c + dc*i] in (None, ch) for i, ch in enumerate(m)):
                for i, ch in enumerate(m): g[r + dr*i][c + dc*i] = ch
                pos[m] = (r + 1, c + 1, d); break
        else:
            return None
    lettres = "ABCDEFGHIJLMNOPRSTUV"
    for r in range(N):
        for c in range(N):
            if g[r][c] is None: g[r][c] = rnd.choice(lettres)
    if all(compte(g, m) == 1 for m in MOTS) and len({d for *_, d in pos.values()}) == 3:
        return g, pos
    return None

for s in range(1, 500):
    res = mots_caches(s)
    if res: GRILLE, POS = res; break

# ---------- Multiplications (30, tables de 2 à 9, sans doublon) ----------
rnd = random.Random(31)
faits = [(a, b) for a in range(2, 10) for b in range(2, 10)]
rnd.shuffle(faits)
MULT, vus = [], set()
for a, b in faits:
    if (min(a, b), max(a, b)) in vus: continue
    vus.add((min(a, b), max(a, b))); MULT.append((a, b))
    if len(MULT) == 30: break

# ---------- Message secret : BON PRINTEMPS ----------
CODE = {"A": 12, "B": 63, "C": 72, "E": 18, "H": 30, "I": 20, "L": 28, "M": 48,
        "N": 42, "O": 36, "P": 35, "R": 40, "S": 32, "T": 54, "U": 45, "V": 56}
MESSAGE = [["B", "O", "N"], ["P", "R", "I", "N", "T", "E", "M", "P", "S"]]
CALCULS = {"B": "7 × 9", "O": "4 × 9", "N": "6 × 7", "P": "5 × 7", "R": "5 × 8", "I": "4 × 5",
           "T": "6 × 9", "E": "3 × 6", "M": "6 × 8", "S": "4 × 8"}
assert len(set(CODE.values())) == len(CODE)
for l, cal in CALCULS.items():
    a, b = map(int, cal.split(" × ")); assert a * b == CODE[l]

# ---------- Sudokus ----------
def solutions(g, n, br, bc, limite=2):
    g = [row[:] for row in g]; out = []
    def ok(r, c, v):
        if v in g[r] or any(g[i][c] == v for i in range(n)): return False
        r0, c0 = r // br * br, c // bc * bc
        return all(g[i][j] != v for i in range(r0, r0 + br) for j in range(c0, c0 + bc))
    def rec():
        for r in range(n):
            for c in range(n):
                if g[r][c] == 0:
                    for v in range(1, n + 1):
                        if ok(r, c, v):
                            g[r][c] = v; rec(); g[r][c] = 0
                            if len(out) >= limite: return
                    return
        out.append([row[:] for row in g])
    rec(); return out

def sudoku(n, br, bc, indices, seed):
    rnd = random.Random(seed)
    base = solutions([[0]*n for _ in range(n)], n, br, bc, 1)[0]
    perm = list(range(1, n + 1)); rnd.shuffle(perm)
    sol = [[perm[v - 1] for v in row] for row in base]
    cases = [(r, c) for r in range(n) for c in range(n)]
    for _ in range(500):
        rnd.shuffle(cases)
        g = [[0]*n for _ in range(n)]
        for r, c in cases[:indices]: g[r][c] = sol[r][c]
        if len(solutions(g, n, br, bc)) == 1: return g, sol
    raise ValueError

S4, S4_SOL = sudoku(4, 2, 2, 8, 3)
S6, S6_SOL = sudoku(6, 2, 3, 16, 9)
SYMB = {1: "T", 2: "U", 3: "O", 4: "P"}  # trèfle, tulipe, œuf, pantoufle

if __name__ == "__main__":
    for row in GRILLE: print(" ".join(row))
    for m in MOTS: print(m, POS[m])
    print(MULT)
    for m in sum(MESSAGE, []): print(m, CALCULS[m], CODE[m])
    f = lambda g, s=None: [" ".join((s[v] if s else str(v)) if v else "." for v in row) for row in g]
    for a, b in zip(f(S4, SYMB), f(S4_SOL, SYMB)): print(a, "   ", b)
    for a, b in zip(f(S6), f(S6_SOL)): print(a, "   ", b)
