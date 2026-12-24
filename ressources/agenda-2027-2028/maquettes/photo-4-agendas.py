"""Photo réaliste de plusieurs agendas (vue du dessus) sur un fond beige à la chaux.
Usage: python3 mockup4.py sortie.jpg apercu.png couv1.png couv2.png couv3.png couv4.png
"""
import sys, math
import numpy as np
from PIL import Image, ImageFilter, ImageDraw

rng = np.random.default_rng(7)
W, H = 2400, 3000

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
    base = np.array([221, 204, 175], np.float32)
    def stroke_layer(n, smin, smax, blur, amin, amax):
        lay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        for _ in range(n):
            sw = r.uniform(smin, smax); sh = sw * r.uniform(0.18, 0.45)
            light = r.random() < 0.62
            col = (np.array([241, 232, 212]) if light else np.array([200, 180, 148])) * r.uniform(0.98, 1.02)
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

wall = limewash(W, H, 11)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
wall *= (1.05 - 0.09 * (xx / W) ** 1.3 - 0.05 * (yy / H))[..., None]   # window light from the left
img = Image.fromarray(np.clip(wall, 0, 255).astype(np.uint8)).convert('RGBA')

# ---------- one agenda: velvet-matte cover, page block, clear coil ----------
def agenda_layer(cover_path, CW, seed):
    r = np.random.default_rng(seed)
    cover = Image.open(cover_path).convert('RGB')
    CH = round(cover.height * CW / cover.width)
    cover = cover.resize((CW, CH), Image.LANCZOS)
    PAD = 110
    LW, LH = CW + 2 * PAD, CH + 2 * PAD
    ox, oy = PAD, PAD

    c = np.asarray(cover).astype(np.float32)
    cy, cx = np.mgrid[0:CH, 0:CW].astype(np.float32)
    lit = 1.03 - 0.06 * (cx / CW) - 0.03 * (cy / CH)
    lit -= 0.03 * (np.clip(1 - cx / 35, 0, 1) ** 2)
    grain = 0.009 * r.standard_normal((CH, CW)) + 0.005 * noise(CW, CH, 8, seed + 1)
    c = c * (lit + grain)[..., None]
    c = c * 0.985 + 255 * 0.012                      # soft-touch matte lift, no gloss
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
    ld.rounded_rectangle([ox + 4 * s, oy + 6 * s, ox + CW + 14 * s, oy + CH + 9 * s], radius=int(10 * s), fill=(236, 230, 222, 255))
    for i in range(int(14 * s) + 1):
        tone = 250 - (i % 3) * 7
        ld.line([(ox + CW + 1 + i * 0.9, oy + 14 * s), (ox + CW + 1 + i * 0.9, oy + CH - 6 * s)], fill=(tone, tone, tone - 3, 255), width=1)
    ld.rectangle([ox + 8 * s, oy + CH - 2, ox + CW + 4 * s, oy + CH + 4 * s], fill=(244, 242, 238, 255))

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
    for dx, dy, blur, op in [(34, 42, 38, 0.38), (8, 10, 8, 0.30)]:
        sa = Image.new('L', img.size, 0)
        sa.paste(alpha, (x + dx, y + dy))
        sa = sa.filter(ImageFilter.GaussianBlur(blur))
        sa = Image.fromarray((np.asarray(sa).astype(np.float32) * op).astype(np.uint8))
        sl = Image.new('RGBA', img.size, (64, 44, 26, 255)); sl.putalpha(sa)
        img = Image.alpha_composite(img, sl)
    img.alpha_composite(lay, (x, y))
    return img

covers = sys.argv[3:7]
CW = 880
spots = [(670, 820, 2.2), (1720, 830, -1.6), (680, 2190, -1.2), (1730, 2170, 2.0)]
for i, (path, (cx, cy, ang)) in enumerate(zip(covers, spots)):
    img = place(img, agenda_layer(path, CW, 20 + i), cx, cy, ang)

# ---------- photo finish ----------
out = np.asarray(img.convert('RGB')).astype(np.float32)
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
out *= (1 - 0.09 * (((X - W * 0.45) / W) ** 2 + ((Y - H * 0.45) / H) ** 2) * 2.2)[..., None]
out += rng.standard_normal((H, W, 1)) * 2.0
out[..., 0] *= 1.01; out[..., 2] *= 0.985
res = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.4))
res.save(sys.argv[1], quality=93)
res.resize((W // 3, H // 3), Image.LANCZOS).save(sys.argv[2])
