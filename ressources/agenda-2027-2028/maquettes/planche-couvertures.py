# Planche « toutes les couvertures » : rassemble les aperçus de chaque couverture sur une seule image.
# Utilisation (depuis maquettes/) :
#   rendre covers.html à l'échelle 2 sur fond blanc et sans ombre, par exemple :
#   node -e "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1820,height:900},deviceScaleFactor:2});await p.goto('file://'+process.cwd()+'/covers.html');await p.addStyleTag({content:'body{background:#fff!important} svg{filter:none!important}'});await p.waitForTimeout(600);await p.screenshot({path:'/tmp/covers_w.png',fullPage:true});await b.close()})()"
#   python3 planche-couvertures.py /tmp/covers_w.png
import sys
from PIL import Image, ImageDraw, ImageFont

AP = '../apercus/'
BG = (255, 255, 255)  # fond blanc de la planche
covers2 = sys.argv[1]  # covers.html rendu à l'échelle 2

def card(path, box, spiral=None):
    """Découpe la carte (zone box en coordonnées CSS, image rendue à l'échelle 2)."""
    im = Image.open(path).convert('RGB')
    x0, y0, x1, y1 = [v * 2 for v in box]
    return im.crop((x0, y0, x1, y1)), spiral

# (image, zone CSS, nom, détail, couleur de spirale à dessiner ou None si déjà incluse)
C = []
cx = [40, 640, 1240]  # colonnes de covers.html (spirale comprise)
C += [(covers2, (cx[0], 135, cx[0] + 540, 855), '1 · Damier rose', 'reliure transparente', None),
      (covers2, (cx[1], 135, cx[1] + 540, 855), '2 · Fleurs pastel', 'spirale jaune beurre', None),
      (covers2, (cx[2], 135, cx[2] + 540, 855), '3 · Rayures strawberry matcha', 'reliure transparente', None),
      (covers2, (cx[0], 959, cx[0] + 540, 1679), '4 · Vague rétro', 'spirale orange', None),
      (covers2, (cx[1], 959, cx[1] + 540, 1679), '5 · Bonshommes sourires', 'spirale noire', None)]
two = lambda f, i: (AP + f, (50 + 580 * i, 36, 590 + 580 * i, 756))
one = lambda f: (AP + f, (40, 36, 580, 756))
C += [(*two('couverture-cahier-ligne.png', 0), '6 · Cahier ligné', 'version blanche', (40, 40, 40)),
      (*two('couverture-fleurs.png', 0), '7 · Fleurs', 'fond crème', (95, 124, 44)),
      (*one('couverture-cereales.png'), '8 · Bol de céréales', 'fond rose uni', (240, 240, 240)),
      (*two('couverture-rayures.png', 1), '9 · Rayures rose et vert', 'fines lignes vert forêt', (247, 196, 226)),
      (*one('couverture-tuiles.png'), '10 · Tuiles de lettres', 'fond bleu pâle', (220, 220, 220)),
      (*one('couverture-disco.png'), '11 · Boule disco', 'fond crème étoilé', (169, 139, 201)),
      (*one('couverture-vagues.png'), '12 · Vagues', 'rose, rouge et orange', (232, 145, 47)),
      (*one('couverture-sourires.png'), '13 · Sourires', 'fond beige pâle', (60, 60, 60)),
      (covers2, (cx[2], 959, cx[2] + 540, 1679), 'Endos', 'fond beige uni, logo en petit en bas', None)]

CW, CH = 420, 560          # taille d'une carte sur la planche
SP = 22                    # place de la spirale à gauche
COLS, GX, GY, M = 4, 60, 110, 70
rows = (len(C) + COLS - 1) // COLS
W = M * 2 + COLS * (CW + SP) + (COLS - 1) * GX
H = 190 + rows * (CH + GY) + 20
out = Image.new('RGB', (W, H), BG)
d = ImageDraw.Draw(out)
fT = ImageFont.truetype('cormorant.ttf', 64)
fS = ImageFont.truetype('Poppins400.ttf', 22)
fC = ImageFont.truetype('Poppins400.ttf', 25)
fc = ImageFont.truetype('Poppins400.ttf', 20)
t = 'Agenda 2027-2028 · toutes les idées de couvertures'
d.text((W / 2, 70), t, font=fT, fill=(58, 52, 46), anchor='mm')
d.text((W / 2, 128), 'Maquettes de travail · format 9 × 12 po · couverture mat velours · spirale assortie',
       font=fS, fill=(133, 122, 111), anchor='mm')

def shadow(box):
    sh = Image.new('L', out.size, 0)
    ImageDraw.Draw(sh).rectangle(box, fill=60)
    from PIL import ImageFilter
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    out.paste((120, 95, 70), (0, 0), sh)

for k, (path, box, name, det, spc) in enumerate(C):
    r, c = divmod(k, COLS)
    x = M + c * (CW + SP + GX)
    y = 190 + r * (CH + GY)
    im, _ = card(path, box)
    if spc is None:  # carte de covers.html : la spirale est déjà dessinée
        im = im.resize((CW + SP, round(im.height * (CW + SP) / im.width)), Image.LANCZOS)
        shadow((x + SP, y + 10, x + SP + CW, y + im.height + 6))
        out.paste(im, (x, y + (CH - im.height) // 2))
    else:
        im = im.resize((CW, CH), Image.LANCZOS)
        shadow((x + SP, y + 10, x + SP + CW, y + CH + 6))
        out.paste(im, (x + SP, y))
        # spirale : boucles le long du bord gauche
        n = 26
        for i in range(n):
            yy = y + 14 + i * (CH - 28) / (n - 1)
            d.ellipse((x + SP + 10, yy - 3, x + SP + 16, yy + 3), fill=(120, 110, 100))
            d.rounded_rectangle((x + 2, yy - 5, x + SP + 15, yy + 3), radius=4, outline=spc, width=3)
    d.text((x + SP + CW / 2, y + CH + 34), name, font=fC, fill=(40, 36, 32), anchor='mm')
    d.text((x + SP + CW / 2, y + CH + 64), det, font=fc, fill=(133, 122, 111), anchor='mm')

out.save(AP + 'toutes-les-couvertures.png')
print(out.size)
