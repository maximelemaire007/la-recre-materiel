import sys, math
import numpy as np
from PIL import Image, ImageFilter, ImageDraw

rng = np.random.default_rng(7)
W, H = 2000, 2500
HORIZON = 1960

def noise(w, h, scale, seed=None):
    r = np.random.default_rng(seed)
    sw, sh = max(2, int(w / scale)), max(2, int(h / scale))
    n = r.random((sh, sw)).astype(np.float32)
    im = Image.fromarray((n * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    im = im.filter(ImageFilter.GaussianBlur(scale / 3))
    a = np.asarray(im).astype(np.float32) / 255.0
    return (a - a.mean()) / (a.std() + 1e-6)

# ---------- wall ----------
wall = np.zeros((HORIZON, W, 3), np.float32)
base = np.array([236, 226, 212], np.float32)
yy, xx = np.mgrid[0:HORIZON, 0:W].astype(np.float32)
light = 1.05 - 0.13 * (xx / W) ** 1.3 - 0.06 * (yy / HORIZON)      # window light from the left
tex = 0.006 * noise(W, HORIZON, 140, 1) + 0.006 * noise(W, HORIZON, 10, 2) + 0.005 * rng.standard_normal((HORIZON, W))
wall[:] = base * (light + tex)[..., None]
# soft shadow where wall meets table
wall *= (1 - 0.18 * np.clip((yy - (HORIZON - 60)) / 60, 0, 1) ** 2)[..., None]

# ---------- table (dark wood) ----------
TH = H - HORIZON
ty, tx = np.mgrid[0:TH, 0:W].astype(np.float32)
grain_src = rng.random((TH // 3 + 1, 40)).astype(np.float32)
g = Image.fromarray((grain_src * 255).astype(np.uint8)).resize((W, TH), Image.BICUBIC)
g = np.asarray(g.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32) / 255 - 0.5
g2 = noise(W, TH, 90, 3)
wood = np.array([86, 58, 42], np.float32)
shade = 1.0 + 0.22 * g + 0.06 * g2 + 0.004 * rng.standard_normal((TH, W))
shade *= 1.12 - 0.30 * (ty / TH) - 0.12 * (tx / W)
table = wood * shade[..., None]
# light sheen near the back edge
table += (18 * np.exp(-ty / 120) * (1 - 0.5 * tx / W))[..., None]

scene = np.concatenate([wall, table], 0)
scene = np.clip(scene, 0, 255)
img = Image.fromarray(scene.astype(np.uint8)).convert('RGBA')

# ---------- agenda layer (flat) ----------
cover = Image.open(sys.argv[1]).convert('RGB')
CW = 1300
CH = round(cover.height * CW / cover.width)
cover = cover.resize((CW, CH), Image.LANCZOS)

PAD = 140
LW, LH = CW + 2 * PAD, CH + 2 * PAD
ox, oy = PAD, PAD                    # cover origin in layer

# velvet matte: very soft, no gloss, fine grain, gentle light falloff
c = np.asarray(cover).astype(np.float32)
cy, cx = np.mgrid[0:CH, 0:CW].astype(np.float32)
lit = 1.03 - 0.07 * (cx / CW) - 0.03 * (cy / CH)
lit -= 0.035 * (np.clip(1 - cx / 40, 0, 1) ** 2)                       # slight shade at spine side
grain = 0.010 * rng.standard_normal((CH, CW)) + 0.006 * noise(CW, CH, 8, 4)
c = c * (lit + grain)[..., None]
c = c * 0.985 + 255 * 0.012                                             # matte lift (soft-touch look)
cover_arr = np.clip(c, 0, 255).astype(np.uint8)
cov = Image.fromarray(cover_arr).convert('RGBA')

# rounded corners
mask = Image.new('L', (CW, CH), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, CW - 1, CH - 1], radius=10, fill=255)

# punch holes (4:1 pitch)
pitch = CH / 11 / 4
n_holes = int((CH - 30) / pitch)
y0 = (CH - (n_holes - 1) * pitch) / 2
HOLE_X = 26
hd = ImageDraw.Draw(mask)
holes = [y0 + i * pitch for i in range(n_holes)]
for hy in holes:
    hd.rounded_rectangle([HOLE_X - 7, hy - 6, HOLE_X + 7, hy + 6], radius=5, fill=0)
cov.putalpha(mask)

layer = Image.new('RGBA', (LW, LH), (0, 0, 0, 0))
ld = ImageDraw.Draw(layer)

# back cover + page block peeking out on the right / bottom
ld.rounded_rectangle([ox + 4, oy + 6, ox + CW + 14, oy + CH + 8], radius=10, fill=(236, 230, 222, 255))
for i in range(14):
    tone = 250 - (i % 3) * 7
    ld.line([(ox + CW + 1 + i * 0.9, oy + 14), (ox + CW + 1 + i * 0.7, oy + CH - 6)], fill=(tone, tone, tone - 3, 255), width=1)
ld.rectangle([ox + 8, oy + CH - 2, ox + CW + 4, oy + CH + 3], fill=(244, 242, 238, 255))

# helix geometry for the coil
R = 38
axis_x = ox + HOLE_X - R
def helix_pts(hy, t0, t1, steps=40):
    pts = []
    for k in range(steps + 1):
        t = t0 + (t1 - t0) * k / steps
        x = axis_x + R * math.cos(t)
        y = oy + hy + pitch * t / (2 * math.pi) - pitch * 0.5 * (t > math.pi) * 0
        z = math.sin(t)
        pts.append((x, y, z))
    return pts

def draw_coil(target, part):
    d = ImageDraw.Draw(target)
    for hy in holes:
        if part == 'back':
            pts = helix_pts(hy - pitch, math.pi, 2 * math.pi)
            xy = [(p[0], p[1]) for p in pts]
            d.line(xy, fill=(130, 130, 135, 85), width=11, joint='curve')
            d.line(xy, fill=(245, 247, 250, 70), width=6, joint='curve')
            d.line([(p[0]+1, p[1]-2) for p in pts[6:-6]], fill=(255, 255, 255, 150), width=2, joint='curve')
        else:
            pts = helix_pts(hy, 0, math.pi)
            xy = [(p[0], p[1]) for p in pts]
            d.line(xy, fill=(95, 98, 104, 120), width=13, joint='curve')
            d.line(xy, fill=(225, 230, 235, 75), width=9, joint='curve')
            d.line([(p[0] + 1, p[1] - 3) for p in pts[3:-6]], fill=(255, 255, 255, 240), width=3, joint='curve')
            d.line([(p[0] - 1, p[1] + 3) for p in pts[8:-4]], fill=(255, 255, 255, 110), width=2, joint='curve')

# back half of coil (behind cover)
back = Image.new('RGBA', (LW, LH), (0, 0, 0, 0))
draw_coil(back, 'back')
layer = Image.alpha_composite(layer, back)

# dark gaps seen through the holes
hd2 = ImageDraw.Draw(layer)
for hy in holes:
    hd2.rounded_rectangle([ox + HOLE_X - 7, oy + hy - 6, ox + HOLE_X + 7, oy + hy + 6], radius=5, fill=(120, 112, 104, 255))

layer.alpha_composite(cov, (ox, oy))

# coil shadow on the cover
sh = Image.new('RGBA', (LW, LH), (0, 0, 0, 0))
sd = ImageDraw.Draw(sh)
for hy in holes:
    pts = helix_pts(hy, 0.15, math.pi * 0.55)
    sd.line([(p[0] + 9, p[1] + 9) for p in pts], fill=(40, 30, 20, 90), width=7)
sh = sh.filter(ImageFilter.GaussianBlur(4))
clip = Image.new('L', (LW, LH), 0); clip.paste(mask, (ox, oy))
sh.putalpha(Image.fromarray((np.asarray(sh.getchannel('A')).astype(np.float32) * np.asarray(clip) / 255).astype(np.uint8)))
layer = Image.alpha_composite(layer, sh)

front = Image.new('RGBA', (LW, LH), (0, 0, 0, 0))
draw_coil(front, 'front')
layer = Image.alpha_composite(layer, front)

# ---------- place with a slight lean (keystone) ----------
SCALE = 1.0
dst_w = LW
place_x = (W - LW) // 2 + 60
base_y = 2060                         # where the agenda bottom touches the table
place_y = base_y - (oy + CH + 8)

# perspective: top edge slightly narrower (leaning back against the wall)
k = 0.022
src_quad = [(0, 0), (LW, 0), (LW, LH), (0, LH)]
dst_quad = [(LW * k, LH * 0.012), (LW * (1 - k), LH * 0.012), (LW, LH), (0, LH)]
def coeffs(src, dst):
    A = []; B = []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()
layer = layer.transform((LW, LH), Image.PERSPECTIVE, coeffs(src_quad, dst_quad), Image.BICUBIC)

# subtle top-to-bottom light on the leaning agenda
la = np.asarray(layer).astype(np.float32)
gy = np.linspace(1.02, 0.95, LH)[:, None]
la[..., :3] *= gy[..., None]
layer = Image.fromarray(np.clip(la, 0, 255).astype(np.uint8))

alpha = layer.getchannel('A')

# cast shadow on the wall (light from the left -> shadow to the right)
shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
sa = Image.new('L', (W, H), 0)
sa.paste(alpha, (place_x + 55, place_y - 10))
sa = sa.filter(ImageFilter.GaussianBlur(45))
sa = Image.fromarray((np.asarray(sa).astype(np.float32) * 0.42).astype(np.uint8))
wallmask = np.zeros((H, W), np.float32); wallmask[:HORIZON + 40] = 1
sa = Image.fromarray((np.asarray(sa) * wallmask).astype(np.uint8))
shadow.putalpha(sa)
shadow_rgb = Image.new('RGBA', (W, H), (60, 42, 28, 255)); shadow_rgb.putalpha(sa)
img = Image.alpha_composite(img, shadow_rgb)

# tight ambient shadow
sa2 = Image.new('L', (W, H), 0)
sa2.paste(alpha, (place_x + 12, place_y + 6))
sa2 = sa2.filter(ImageFilter.GaussianBlur(10))
sa2 = Image.fromarray((np.asarray(sa2).astype(np.float32) * 0.35).astype(np.uint8))
s2 = Image.new('RGBA', (W, H), (40, 28, 18, 255)); s2.putalpha(sa2)
img = Image.alpha_composite(img, s2)

# contact shadow on the table
cs = Image.new('L', (W, H), 0)
ImageDraw.Draw(cs).ellipse([place_x + PAD - 30, base_y - 14, place_x + PAD + CW + 90, base_y + 30], fill=200)
cs = cs.filter(ImageFilter.GaussianBlur(16))
cs = Image.fromarray((np.asarray(cs).astype(np.float32) * 0.75).astype(np.uint8))
c3 = Image.new('RGBA', (W, H), (20, 12, 8, 255)); c3.putalpha(cs)
img = Image.alpha_composite(img, c3)

img.alpha_composite(layer, (place_x, place_y))

# ---------- photo finish: vignette, light grain, warm grade ----------
out = np.asarray(img.convert('RGB')).astype(np.float32)
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
v = 1 - 0.09 * (((X - W * 0.45) / W) ** 2 + ((Y - H * 0.45) / H) ** 2) * 2.2
out *= v[..., None]
out += rng.standard_normal((H, W, 1)) * 2.2
out[..., 0] *= 1.01; out[..., 2] *= 0.985
out = np.clip(out, 0, 255).astype(np.uint8)
res = Image.fromarray(out).filter(ImageFilter.GaussianBlur(0.4))
res.save(sys.argv[2], quality=93)
res.resize((W // 3, H // 3), Image.LANCZOS).save(sys.argv[3])
