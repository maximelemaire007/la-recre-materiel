"""Fabrique les fichiers PSD à calques pour Procreate (dossier ../procreate/).

Usage : python3 calques-procreate.py   (depuis maquettes/ ; demande node, playwright et psd-tools)
Chaque couverture devient un PSD de 9,25 x 12,25 po à 300 ppp (fond perdu compris)
avec les calques « Illustration », « Texte » et, pour l'endos, « Logo ».
"""
import glob, os, subprocess, tempfile
from PIL import Image
from psd_tools import PSDImage
from psd_tools.api.layers import PixelLayer
from psd_tools.constants import Compression
from psd_tools.psd.image_data import ImageData

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, '..', 'procreate')
W, H = 2775, 3675

# copies temporaires : sans fausse spirale, et vagues en plus haute définition
s = open(os.path.join(D, 'covers.html')).read()
s = s.replace("function spiral(col){", "function spiral(col){return '';", 1)
s = s.replace('<clipPath id="clip"><rect x="20" y="0" width="${W-20}" height="${H}" rx="10"/></clipPath>',
              '<clipPath id="clip"><rect x="0" y="0" width="${W}" height="${H}"/></clipPath>')
open(os.path.join(D, '_print_covers.html'), 'w').write(s)
open(os.path.join(D, '_print_vagues.html'), 'w').write(
    open(os.path.join(D, 'couverture-vagues.html')).read().replace("S=3,", "S=5,", 1))

tmp = tempfile.mkdtemp()
try:
    subprocess.run(['node', os.path.join(D, 'calques-procreate.js'), D, tmp], check=True)
finally:
    for f in ('_print_covers.html', '_print_vagues.html'):
        os.remove(os.path.join(D, f))

def fit(im):
    im = im.convert('RGBA').resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    t = (im.height - H) // 2
    return im.crop((0, t, W, t + H))

os.makedirs(OUT, exist_ok=True)
for n in sorted(set(os.path.basename(f).split('--')[0] for f in glob.glob(tmp + '/*--*.png'))):
    psd = PSDImage.new('RGB', (W, H))
    for m, label in [('illustration', 'Illustration'), ('texte', 'Texte'), ('logo', 'Logo')]:
        im = fit(Image.open(f'{tmp}/{n}--{m}.png'))
        if im.getchannel('A').getextrema()[1] < 60:
            continue
        if m == 'illustration':
            im.putalpha(255)
        psd.append(PixelLayer.frompil(im, psd, label, compression=Compression.RLE))
    comp = psd.composite().convert('RGB')
    idata = ImageData(compression=Compression.RLE)
    idata.set_data([c.tobytes() for c in comp.split()], psd._record.header)
    psd._record.image_data = idata
    psd.save(os.path.join(OUT, n + '.psd'))
    print(n)
