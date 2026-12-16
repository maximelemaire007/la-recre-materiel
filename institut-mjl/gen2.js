const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const F = '/tmp/claude-0/s/107862796474/scratchpad/f/node_modules/@fontsource/';
const b64 = f => fs.readFileSync(f).toString('base64');
const ff = (fam, file, w, s='normal') => `@font-face{font-family:'${fam}';src:url(data:font/woff2;base64,${b64(F+file)});font-weight:${w};font-style:${s}}`;
const fonts = [
  ff('Cormorant','cormorant-garamond/files/cormorant-garamond-latin-500-normal.woff2',500),
  ff('Cormorant','cormorant-garamond/files/cormorant-garamond-latin-500-italic.woff2',500,'italic'),
  ff('Josefin','josefin-sans/files/josefin-sans-latin-400-normal.woff2',400),
  ff('Josefin','josefin-sans/files/josefin-sans-latin-600-normal.woff2',600),
].join('');
const photo = 'data:image/jpeg;base64,' + b64(path.join(__dirname,'photo-accueil.jpg'));
const logo = 'data:image/png;base64,' + b64(path.join(__dirname,'logo-or.png'));
const GOLD = '#84754E', INK = '#3A352B';

const page = (w, h, s) => { const k = s ? 1.12 : 1; const ph = s ? 1000 : 640; return `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${fonts}
*{margin:0;padding:0;box-sizing:border-box}
body{width:${w}px;height:${h}px;background:#FFFFFF;color:${INK};font-family:Josefin;overflow:hidden;position:relative}
.photo{position:absolute;top:0;left:0;width:100%;height:${ph}px;background:url(${photo}) center ${s?'38%':'45%'}/cover}
.photo:after{content:'';position:absolute;inset:0;background:linear-gradient(to bottom,rgba(255,255,255,0) 55%,#fff 100%)}
.badge{position:absolute;top:${s?120:48}px;left:50%;transform:translateX(-50%);background:rgba(255,255,255,.92);padding:16px 34px 12px;font-weight:600;font-size:${22*k}px;letter-spacing:8px;color:${GOLD};border:1px solid ${GOLD}}
.body{position:absolute;left:0;right:0;top:${ph}px;bottom:${s?110:40}px;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;text-align:center}
.ferme{font-weight:600;font-size:${26*k}px;letter-spacing:6px;text-transform:uppercase;}
.dates{font-family:Cormorant;font-weight:500;font-size:${84*k}px;line-height:1;margin-top:${18*k}px}
.dates i{color:${GOLD};font-size:.62em;padding:0 10px}
.incl{font-size:${20*k}px;letter-spacing:5px;color:${GOLD};text-transform:uppercase;margin-top:${14*k}px}
.rule{width:90px;height:1.5px;background:${GOLD};margin:${30*k}px 0}
.merci{font-family:Cormorant;font-style:italic;font-size:${38*k}px;line-height:1.3}
.logo{height:${s?230:170}px}
</style></head><body>
<div class="photo"></div><div class="badge">HORAIRE DES FÊTES</div>
<div class="body"><div class="txt" style="display:flex;flex-direction:column;align-items:center">
<div class="ferme">La clinique sera fermée</div>
<div class="dates">${s?'du 24 décembre<br><i>au</i> 4 janvier':'du 24 décembre <i>au</i> 4 janvier'}</div>
<div class="incl">inclusivement</div>
<div class="rule"></div>
<div class="merci">Merci de votre fidélité et joyeuses Fêtes!<br>Au plaisir de vous retrouver en 2027.</div>
</div><img class="logo" src="${logo}">
</div></body></html>`; };

(async () => {
  const b = await chromium.launch();
  for (const [name, w, h, s] of [['publication-1080x1350', 1080, 1350, false], ['story-1080x1920', 1080, 1920, true]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.setContent(page(w, h, s), { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(__dirname, name + '.png') });
  }
  await b.close();
})();
