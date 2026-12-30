"""Dessins au trait (style coloriage) du cahier d'avril, écrits en SVG.
Lancer : python3 illustrations.py  → crée svg/*.svg ; rendu PNG avec rendu.js."""
import math, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)
def Sw(w=9): return f'fill="white" stroke="black" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
def Lw(w=7): return f'fill="none" stroke="black" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
S, L = Sw(), Lw()

def svg(name, body, vb="0 0 400 400"):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="1000" height="1000">'
                f'<rect x="-1000" y="-1000" width="3000" height="3000" fill="white"/>{body}</svg>')

def pts(p): return " ".join(f"{x:.1f},{y:.1f}" for x, y in p)

# --- feuille d'érable
right = [(200,38),(224,100),(262,80),(250,150),(322,106),(306,152),(360,160),(304,214),(320,250),(250,238),(207,272)]
leaf = right + [(400-x, y) for x, y in reversed(right[1:])]
def erable(tx=0, ty=0, sc=1):
    return (f'<g transform="translate({tx},{ty}) scale({sc})">'
            f'<line x1="200" y1="268" x2="200" y2="362" {S}/>'
            f'<polygon points="{pts(leaf)}" {S}/>'
            f'<path d="M200 262 L200 95 M200 230 L300 160 M200 230 L100 160 M200 250 L270 236 M200 250 L130 236" {L}/></g>')
svg("erable", erable())

# --- parapluie
def parapluie():
    n, x0, x1 = 6, 55, 345
    w = (x1 - x0) / n
    d = f"M{x0} 200 Q200 30 {x1} 200"
    for i in range(n):
        a = x1 - i * w; b = a - w
        d += f" Q{(a+b)/2} 172 {b} 200"
    ribs = " ".join(f"M200 78 Q{200+(x-200)*0.55} 120 {x} 200" for x in [x0 + w*i for i in range(1, n)])
    return (f'<line x1="200" y1="78" x2="200" y2="48" {S}/>'
            f'<path d="M200 200 L200 318 Q200 352 228 352 Q256 352 256 326" {Lw(9)}/>'
            f'<path d="{d} Z" {S}/><path d="{ribs}" {L}/>')
svg("parapluie", parapluie())

# --- bottes de pluie
def botte(dx):
    return (f'<g transform="translate({dx},0)">'
            f'<path d="M95 110 H175 V258 Q175 268 186 270 L238 280 Q262 286 262 310 V330 H95 Z" {S}/>'
            f'<rect x="88" y="96" width="94" height="30" rx="10" {S}/>'
            f'<path d="M95 312 H262 M120 150 V230" {L}/></g>')
svg("bottes", botte(-55) + botte(70))

# --- jonquille
def jonquille(tx=0, ty=0, sc=1, tige=True):
    cx, cy = 200, 150
    petals = "".join(
        f'<ellipse cx="{cx}" cy="{cy-52}" rx="30" ry="50" transform="rotate({a} {cx} {cy})" {S}/>' for a in range(0, 360, 60))
    zz = []
    for i in range(24):
        r = 40 if i % 2 == 0 else 33
        t = 2 * math.pi * i / 24
        zz.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    stem = ""
    if tige:
        stem = (f'<path d="M200 190 Q196 290 200 375" {Lw(9)}/>'
                f'<path d="M198 372 Q140 330 128 236 Q172 290 198 330 Z" {S}/>'
                f'<path d="M202 372 Q262 320 280 250 Q234 300 204 338 Z" {S}/>')
    return (f'<g transform="translate({tx},{ty}) scale({sc})">{stem}{petals}'
            f'<path d="M{cx} {cy-50} V{cy-86} M{cx} {cy+50} V{cy+86}" {L} transform="rotate(30 {cx} {cy})"/>'
            f'<polygon points="{pts(zz)}" {S}/><circle cx="{cx}" cy="{cy}" r="17" {S}/></g>')
svg("jonquille", jonquille())

# --- planète Terre
def terre():
    return ('<defs><clipPath id="c"><circle cx="200" cy="200" r="140"/></clipPath></defs>'
            f'<circle cx="200" cy="200" r="140" {S}/>'
            '<g clip-path="url(#c)">'
            f'<path d="M95 110 Q130 80 175 95 Q190 125 165 150 Q175 185 140 200 Q120 240 95 230 Q70 190 80 150 Z" {S}/>'
            f'<path d="M215 85 Q265 70 300 110 Q320 150 290 165 Q255 150 240 175 Q215 165 225 130 Q200 110 215 85 Z" {S}/>'
            f'<path d="M210 230 Q255 205 290 235 Q300 290 255 320 Q225 330 220 295 Q195 265 210 230 Z" {S}/>'
            f'<path d="M120 300 Q150 285 170 305 Q160 335 130 330 Z" {S}/></g>'
            f'<circle cx="200" cy="200" r="140" fill="none" stroke="black" stroke-width="10"/>')
svg("terre", terre())

# --- bac de recyclage
def bac():
    arrow = ('<defs><marker id="m" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
             '<path d="M0 0 L10 5 L0 10 Z" fill="black"/></marker></defs>')
    A, B, C = (200, 190), (250, 280), (150, 280)
    def seg(p, q):
        x1 = p[0] + (q[0]-p[0])*0.18; y1 = p[1] + (q[1]-p[1])*0.18
        x2 = p[0] + (q[0]-p[0])*0.72; y2 = p[1] + (q[1]-p[1])*0.72
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" fill="none" stroke="black" stroke-width="9" stroke-linecap="round" marker-end="url(#m)"/>'
    return (arrow + f'<path d="M110 140 H290 L270 352 H130 Z" {S}/>'
            f'<rect x="92" y="108" width="216" height="34" rx="12" {S}/>'
            f'<path d="M175 108 V92 H225 V108" {S}/>'
            + seg(A, B) + seg(B, C) + seg(C, A))
svg("recyclage", bac())

# --- arbre
def arbre():
    circles = [(200,130,80),(130,175,60),(270,175,60),(160,225,58),(240,225,58),(200,200,70)]
    out = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="black"/>' for x, y, r in circles)
    inn = "".join(f'<circle cx="{x}" cy="{y}" r="{r-9}" fill="white"/>' for x, y, r in circles)
    return (f'<path d="M178 372 Q186 320 184 250 H216 Q214 320 222 372 Z" {S}/>'
            f'<path d="M150 372 H250" {L}/>' + out + inn +
            f'<path d="M200 270 V230 M200 250 L170 220 M200 245 L232 215 M150 160 q12 -14 24 0 M240 130 q12 -14 24 0 M190 95 q12 -14 24 0" {L}/>')
svg("arbre", arbre())

# --- livre ouvert
def livre(tx=0, ty=0, sc=1):
    lines = "".join(f'<path d="M95 {y} Q140 {y-8} 180 {y+2} M220 {y+2} Q260 {y-8} 305 {y}" {Lw(5)}/>' for y in range(160, 280, 26))
    return (f'<g transform="translate({tx},{ty}) scale({sc})">'
            f'<path d="M200 140 Q140 112 60 128 V318 Q140 300 200 330 Q260 300 340 318 V128 Q260 112 200 140 Z" {S}/>'
            f'<path d="M60 318 V336 Q140 318 200 348 Q260 318 340 336 V318" {Lw(9)}/>'
            f'<path d="M200 140 V330" {L}/>{lines}</g>')
svg("livre", livre())

# --- chaudière (seau à eau d'érable sur un érable)
def chaudiere():
    bark = " ".join(f"M{x} {y} q8 20 0 40" for x, y in [(85,40),(120,110),(95,200),(135,260),(80,320)])
    return (f'<rect x="50" y="10" width="115" height="390" {S}/>'
            f'<path d="{bark}" {L}/>'
            f'<path d="M165 160 L222 168" {Sw(12)}/>'
            f'<path d="M190 150 L262 112 L340 150 Z" {S}/>'
            f'<path d="M198 178 H330 L314 330 H214 Z" {S}/>'
            f'<path d="M204 222 H324 M209 290 H319" {L}/>'
            f'<path d="M222 172 q-4 10 0 14 q4 -4 0 -14 Z" {Sw(5)}/>')
svg("chaudiere", chaudiere())

# --- cabane à sucre
def sapin(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M0 -110 L40 -50 H20 L55 0 H-55 L-20 -50 H-40 Z" {S}/>'
            f'<rect x="-9" y="0" width="18" height="24" {S}/></g>')
def cabane():
    planks = " ".join(f"M{x} 212 V345" for x in range(122, 300, 26))
    return (sapin(52, 320, 0.8) + sapin(352, 320, 0.8) +
            f'<rect x="95" y="205" width="210" height="142" {S}/>'
            f'<path d="{planks}" {Lw(4)}/>'
            f'<path d="M72 212 L200 120 L328 212 Z" {S}/>'
            f'<rect x="176" y="96" width="48" height="40" {S}/>'
            f'<path d="M168 100 L200 78 L232 100 Z" {S}/>'
            f'<path d="M185 70 q-14 -18 0 -34 q14 -16 0 -32 M215 66 q-12 -16 0 -30 q12 -14 0 -28" {L}/>'
            f'<rect x="178" y="262" width="44" height="85" {S}/>'
            f'<rect x="118" y="238" width="40" height="38" {S}/><path d="M138 238 V276 M118 257 H158" {Lw(5)}/>'
            f'<rect x="242" y="238" width="40" height="38" {S}/><path d="M262 238 V276 M242 257 H282" {Lw(5)}/>'
            f'<path d="M20 350 H380" {L}/>')
svg("cabane", cabane())

# --- tire d'érable
def tire():
    snow = "M78 262 " + " ".join(f"q{17} -16 34 0" for _ in range(7))
    strips = " ".join(f"M{x} {y} q14 -10 28 0 q14 10 28 0" for x, y in [(98,292),(178,300),(250,288)])
    return (f'<rect x="64" y="248" width="272" height="92" rx="16" {S}/>'
            f'<path d="{snow}" {L}/>'
            f'<path d="{strips}" {Lw(10)}/>'
            f'<line x1="252" y1="236" x2="176" y2="84" {Sw(14)}/>'
            f'<line x1="252" y1="236" x2="176" y2="84" stroke="white" stroke-width="2"/>'
            f'<ellipse cx="196" cy="122" rx="32" ry="48" transform="rotate(-27 196 122)" {S}/>'
            f'<path d="M172 100 q24 -6 40 8 M168 124 q26 -6 44 10 M174 148 q20 -4 34 6" {Lw(5)}/>')
svg("tire", tire())

# --- pile de livres avec une jonquille
def pile():
    def book(x, y, w, h):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" {S}/>'
                f'<path d="M{x+18} {y} V{y+h} M{x+w-18} {y} V{y+h}" {Lw(5)}/>'
                f'<path d="M{x+40} {y+h/2} H{x+w-40}" {Lw(5)}/>')
    return (jonquille(130, 18, 0.62) + book(80, 318, 250, 50) + book(70, 268, 260, 50) + book(92, 218, 222, 50))
svg("pile-livres", pile())

# --- mandalas
def petal_ring(r, n, rx, ry, rot0=0, w=5):
    return "".join(f'<ellipse cx="200" cy="{200-r}" rx="{rx}" ry="{ry}" transform="rotate({rot0+360*i/n} 200 200)" {Sw(w)}/>' for i in range(n))
def scallop_border(r, n, h):
    d = ""
    for i in range(n):
        a0 = 2*math.pi*i/n; a1 = 2*math.pi*(i+1)/n; am = (a0+a1)/2
        x0, y0 = 200 + r*math.cos(a0), 200 + r*math.sin(a0)
        x1, y1 = 200 + r*math.cos(a1), 200 + r*math.sin(a1)
        xm, ym = 200 + (r+h)*math.cos(am), 200 + (r+h)*math.sin(am)
        d += (f"M{x0:.1f} {y0:.1f} " if i == 0 else "") + f"Q{xm:.1f} {ym:.1f} {x1:.1f} {y1:.1f} "
    return f'<path d="{d}Z" {Sw(5)}/>'
def fish(sc=1):
    return (f'<g transform="scale({sc})">'
            f'<path d="M22 0 L48 -20 Q44 0 48 20 Z" {Sw(5)}/>'
            f'<ellipse cx="0" cy="0" rx="30" ry="19" {Sw(5)}/>'
            f'<circle cx="-14" cy="-4" r="4" fill="black"/>'
            f'<path d="M-2 -14 Q6 0 -2 14 M6 -10 Q12 0 6 10" {Lw(4)}/>'
            f'<path d="M-4 -19 Q6 -30 16 -16" {Sw(5)}/></g>')
def ring_of(fn, r, n, rot0=0, tang=True):
    out = ""
    for i in range(n):
        a = rot0 + 360*i/n
        out += f'<g transform="rotate({a} 200 200) translate(200 {200-r}) rotate({90 if tang else 0})">{fn()}</g>'
    return out
def mandala_poissons():
    c = lambda r, w=5: f'<circle cx="200" cy="200" r="{r}" {Sw(w)}/>'
    bub = lambda r, k, n: "".join(f'<circle cx="{200+r*math.cos(2*math.pi*(i+.5)/n+k):.1f}" cy="{200+r*math.sin(2*math.pi*(i+.5)/n+k):.1f}" r="6" {Sw(4)}/>' for i in range(n))
    return (scallop_border(190, 32, 8) + c(190) + c(146) +
            ring_of(lambda: fish(0.9), 168, 8, 0, False) + bub(178, 0, 8) + bub(158, 0, 8) +
            c(130) + ring_of(lambda: fish(0.55), 110, 8, 22.5, False) + petal_ring(110, 8, 6, 10, 0) + c(90) +
            petal_ring(66, 16, 10, 20) + c(44) + petal_ring(26, 8, 8, 14) + c(11))
svg("mandala-poissons", mandala_poissons())

def drop():
    return f'<path d="M0 -22 Q16 0 12 10 Q0 24 -12 10 Q-16 0 0 -22 Z" {Sw(5)}/>'
def petite_fleur():
    p = "".join(f'<ellipse cx="0" cy="-15" rx="8" ry="13" transform="rotate({a})" {Sw(4)}/>' for a in range(0, 360, 60))
    return p + f'<circle r="8" {Sw(4)}/>'
def feuille():
    return f'<path d="M0 -30 Q20 -8 0 30 Q-20 -8 0 -30 Z M0 -24 V24" {Sw(5)}/>'
def mandala_printemps():
    c = lambda r, w=5: f'<circle cx="200" cy="200" r="{r}" {Sw(w)}/>'
    return (scallop_border(190, 36, 7) + c(190) +
            ring_of(petite_fleur, 170, 16, 0, False) + c(148) +
            ring_of(drop, 124, 10, 18, False) + ring_of(feuille, 124, 10, 0, False) + c(98) +
            petal_ring(70, 16, 10, 22) + c(46) +
            jonquille(200-200*0.3, 200-150*0.3, 0.3, tige=False))
svg("mandala-printemps", mandala_printemps())
print(sorted(os.listdir(OUT)))
