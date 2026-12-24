"""Photo réaliste de plusieurs agendas (vue du dessus) sur un fond beige à la chaux.
Usage: python3 mockup4.py sortie.jpg apercu.png couv1.png couv2.png couv3.png couv4.png
"""
import sys, math
import numpy as np
from PIL import Image, ImageFilter, ImageDraw

rng = np.random.default_rng(7)
import os
K = float(os.environ.get('SCALE', '1'))      # 2 = haute résolution 4800 x 6000
W, H = int(2400 * K), int(3000 * K)

def noise(w, h, scale, seed=None):
    r = np.random.default_rng(seed)
    sw, sh = max(2, int(w / scale)), max(2, int(h / scale))
    n = r.random((sh, sw)).astype(np.float32)
    im = Image.fromarray((n * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    im = im.filter(ImageFilter.GaussianBlur(scale / 3))
    a = np.asarray(im).astype(np.float32) / 255.0
    return (a - a.mean()) / (a.std() + 1e-6)

# ---------- limewash background: beige with criss-cross brush strokes ----------
def limewash(w, h, seed):
    r = np.random.default_rng(seed)
    base = np.array([241, 234, 221], np.float32)
    def stroke_layer(n, smin, smax, blur, amin, amax):
        lay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        for _ in range(n):
            sw = r.uniform(smin, smax); sh = sw * r.uniform(0.18, 0.45)
            light = r.random() < 0.62
            col = (np.array([251, 248, 241]) if light else np.array([232, 223, 207])) * r.uniform(0.98, 1.02)
            a = int(r.uniform(amin, amax))
            st = Image.new('RGBA', (int(sw) + 4, int(sh) + 4), (0, 0, 0, 0))
            ImageDraw.Draw(st).ellipse([2, 2, sw, sh], fill=(int(col[0]), int(col[1]), int(col[2]), a))
            ang = r.choice([35, -35, 55, -55]) + r.normal(0, 14)
            st = st.rotate(ang, expand=True, resample=Image.BICUBIC)
            x = int(r.uniform(-sw / 2, w)); y = int(r.uniform(-sw / 2, h))
            lay.alpha_composite(st, (max(0, x), max(0, y)))
        return lay.filter(ImageFilter.GaussianBlur(blur))
    img = Image.new('RGBA', (w, h), tuple(int(v) for v in base) + (255,))
    img = Image.alpha_composite(img, stroke_layer(600, 450, 1200, 45, 18, 40))
    img = Image.alpha_composite(img, stroke_layer(1700, 160, 520, 14, 12, 30))
    img = Image.alpha_composite(img, stroke_layer(1900, 60, 200, 4, 6, 16))
    a = np.asarray(img.convert('RGB')).astype(np.float32)
    streak = Image.fromarray((r.random((h // 2, w // 2)) * 255).astype(np.uint8)).resize((w, h))
    streak = streak.filter(ImageFilter.GaussianBlur(1.0)).rotate(35, resample=Image.BICUBIC)
    sk = np.asarray(streak).astype(np.float32) / 255 - 0.5
    a *= (1 + 0.022 * sk + 0.006 * r.standard_normal((h, w)))[..., None]
    return a

# ---------- linen tablecloth: pale beige woven texture ----------
def linen(w, h, seed):
    r = np.random.default_rng(seed)
    base = np.array([238, 230, 216], np.float32)
    def streaks(length, thick, horizontal, sd):
        rr = np.random.default_rng(sd)
        if horizontal:
            small = rr.random((int(h / thick), int(w / length))).astype(np.float32)
        else:
            small = rr.random((int(h / length), int(w / thick))).astype(np.float32)
        im = Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        a = np.asarray(im).astype(np.float32) / 255
        return (a - a.mean()) / (a.std() + 1e-6)
    # weft (horizontal) and warp (vertical) threads: fine, irregular, varying along their length
    hz = 0.55 * streaks(45, 2.6, True, seed + 1) + 0.45 * streaks(160, 2.6, True, seed + 2)
    vt = 0.55 * streaks(45, 2.6, False, seed + 3) + 0.45 * streaks(160, 2.6, False, seed + 4)
    tex = 0.018 * hz + 0.014 * vt
    # slubs: occasional short thicker threads, typical of linen
    sl = streaks(70, 3.5, True, seed + 5)
    tex += 0.022 * np.clip(sl - 2.0, 0, 2)
    sl2 = streaks(70, 3.5, False, seed + 6)
    tex += 0.016 * np.clip(sl2 - 2.1, 0, 2)
    # very faint weave
    y = np.arange(h, dtype=np.float32)[:, None]; x = np.arange(w, dtype=np.float32)[None, :]
    tex += 0.006 * np.cos(2 * np.pi * x / 4.2) * np.cos(2 * np.pi * y / 4.2)
    tex += 0.004 * r.standard_normal((h, w))
    img = base * (1 + tex)[..., None]
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.5))
    return np.asarray(im).astype(np.float32)

# ---------- smooth studio backdrop: very pale pink, almost white ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
base = np.array([246, 234, 234], np.float32)
soft = 1.0 + 0.012 * (1 - xx / W) + 0.008 * (1 - yy / H) + 0.004 * noise(W, H, 400 * K, 12)
wall = base * soft[..., None] + rng.standard_normal((H, W, 1)) * 0.8
img = Image.fromarray(np.clip(wall, 0, 255).astype(np.uint8)).convert('RGBA')

# ---------- one agenda: velvet-matte cover, page block, clear coil ----------
def agenda_layer(cover_path, CW, seed):
    r = np.random.default_rng(seed)
    cover = Image.open(cover_path).convert('RGB')
    CH = round(cover.height * CW / cover.width)
    cover = cover.resize((CW, CH), Image.LANCZOS)
    PAD = int(110 * K)
    LW, LH = CW + 2 * PAD, CH + 2 * PAD
    ox, oy = PAD, PAD

    c = np.asarray(cover).astype(np.float32)
    cy, cx = np.mgrid[0:CH, 0:CW].astype(np.float32)
    lit = 1.03 - 0.06 * (cx / CW) - 0.03 * (cy / CH)
    lit -= 0.03 * (np.clip(1 - cx / 35, 0, 1) ** 2)
    grain = 0.007 * r.standard_normal((CH, CW)) + 0.005 * noise(CW, CH, 8, seed + 1)
    c = c * (lit + grain)[..., None]
    # matte print: softer saturation and contrast than the screen file
    gray = c.mean(axis=2, keepdims=True)
    c = gray + (c - gray) * 0.85
    c = 128 + (c - 128) * 0.96
    c = c * 0.992 + 255 * 0.006                      # soft-touch matte lift, no gloss
    cov = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).convert('RGBA')

    s = CW / 1300.0
    mask = Image.new('L', (CW, CH), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, CW - 1, CH - 1], radius=int(10 * s), fill=255)
    pitch = CH / 11 / 4                               # 4:1 pitch
    n_holes = int((CH - 30 * s) / pitch)
    y0 = (CH - (n_holes - 1) * pitch) / 2
    HOLE_X = 26 * s
    hr = 6.5 * s
    holes = [y0 + i * pitch for i in range(n_holes)]
    md = ImageDraw.Draw(mask)
    for hy in holes:
        md.rounded_rectangle([HOLE_X - hr, hy - hr, HOLE_X + hr, hy + hr], radius=hr * 0.8, fill=0)
    cov.putalpha(mask)

    layer = Image.new('RGBA', (LW, LH), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    R = 38 * s
    axis_x = ox + HOLE_X - R
    def helix(hy, t0, t1, steps=40):
        return [(axis_x + R * math.cos(t0 + (t1 - t0) * k / steps),
                 oy + hy + pitch * (t0 + (t1 - t0) * k / steps) / (2 * math.pi)) for k in range(steps + 1)]
    def w_(v):
        return max(1, int(round(v * s)))
    def coil(part):
        lay = Image.new('RGBA', (LW, LH), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for hy in holes:
            if part == 'back':
                p = helix(hy - pitch, math.pi, 2 * math.pi)
                d.line(p, fill=(130, 130, 135, 85), width=w_(11), joint='curve')
                d.line(p, fill=(245, 247, 250, 70), width=w_(6), joint='curve')
                d.line([(x + 1, y - 2 * s) for x, y in p[6:-6]], fill=(255, 255, 255, 150), width=w_(2), joint='curve')
            else:
                p = helix(hy, 0, math.pi)
                d.line(p, fill=(95, 98, 104, 120), width=w_(13), joint='curve')
                d.line(p, fill=(225, 230, 235, 75), width=w_(9), joint='curve')
                d.line([(x + 1, y - 3 * s) for x, y in p[3:-6]], fill=(255, 255, 255, 240), width=w_(3), joint='curve')
                d.line([(x - 1, y + 3 * s) for x, y in p[8:-4]], fill=(255, 255, 255, 110), width=w_(2), joint='curve')
        return lay

    layer = Image.alpha_composite(layer, coil('back'))
    hd = ImageDraw.Draw(layer)
    for hy in holes:
        hd.rounded_rectangle([ox + HOLE_X - hr, oy + hy - hr, ox + HOLE_X + hr, oy + hy + hr], radius=hr * 0.8, fill=(214, 208, 198, 255))
    layer.alpha_composite(cov, (ox, oy))

    sh = Image.new('RGBA', (LW, LH), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    for hy in holes:
        sd.line([(x + 9 * s, y + 9 * s) for x, y in helix(hy, 0.15, math.pi * 0.55)], fill=(40, 30, 20, 90), width=w_(7))
    sh = sh.filter(ImageFilter.GaussianBlur(4 * s))
    clip = Image.new('L', (LW, LH), 0); clip.paste(mask, (ox, oy))
    sh.putalpha(Image.fromarray((np.asarray(sh.getchannel('A')).astype(np.float32) * np.asarray(clip) / 255).astype(np.uint8)))
    layer = Image.alpha_composite(layer, sh)
    layer = Image.alpha_composite(layer, coil('front'))
    return layer

def place(img, layer, cx, cy, angle):
    lay = layer.rotate(angle, expand=True, resample=Image.BICUBIC)
    x = int(cx - lay.width / 2); y = int(cy - lay.height / 2)
    alpha = lay.getchannel('A')
    # soft drop shadow (light from the top-left), then a tight contact shadow
    for dx, dy, blur, op in [(int(34 * K), int(42 * K), 38 * K, 0.38), (int(8 * K), int(10 * K), 8 * K, 0.30)]:
        sa = Image.new('L', img.size, 0)
        sa.paste(alpha, (x + dx, y + dy))
        sa = sa.filter(ImageFilter.GaussianBlur(blur))
        sa = Image.fromarray((np.asarray(sa).astype(np.float32) * op).astype(np.uint8))
        sl = Image.new('RGBA', img.size, (64, 44, 26, 255)); sl.putalpha(sa)
        img = Image.alpha_composite(img, sl)
    img.alpha_composite(lay, (x, y))
    return img

covers = sys.argv[3:7]
CW = int(880 * K)
spots = [(670 * K, 820 * K, 0), (1720 * K, 820 * K, 0), (670 * K, 2190 * K, 0), (1720 * K, 2190 * K, 0)]
for i, (path, (cx, cy, ang)) in enumerate(zip(covers, spots)):
    img = place(img, agenda_layer(path, CW, 20 + i), cx, cy, ang)

# ---------- photo finish ----------
out = np.asarray(img.convert('RGB')).astype(np.float32)
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
out *= (1 - 0.015 * (((X - W * 0.45) / W) ** 2 + ((Y - H * 0.45) / H) ** 2) * 2.2)[..., None]
out += rng.standard_normal((H, W, 1)) * 2.0
out[..., 0] *= 1.01; out[..., 2] *= 0.985
# brighter, airy exposure: lift midtones, soft roll-off in the highlights
out = np.clip(out, 0, 255) / 255.0
out = out ** 0.85
out = 1 - (1 - out) * 0.90
out = out * 255
res = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.4 * K))
res.save(sys.argv[1], quality=97, subsampling=0, dpi=(300, 300))
res.save(os.path.splitext(sys.argv[1])[0] + '.png', dpi=(300, 300))
res.resize((800, 1000), Image.LANCZOS).save(sys.argv[2])
