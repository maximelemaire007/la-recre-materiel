const { chromium } = require('playwright');
const path = require('path');
const F = '/tmp/claude-0/s/107862796474/scratchpad/f/node_modules/@fontsource/';
const ff = (fam, file, w, s='normal') => `@font-face{font-family:'${fam}';src:url(data:font/woff2;base64,${require('fs').readFileSync(F+file).toString('base64')});font-weight:${w};font-style:${s}}`;
const fonts = [
  ff('Cormorant','cormorant-garamond/files/cormorant-garamond-latin-500-normal.woff2',500),
  ff('Cormorant','cormorant-garamond/files/cormorant-garamond-latin-600-normal.woff2',600),
  ff('Cormorant','cormorant-garamond/files/cormorant-garamond-latin-500-italic.woff2',500,'italic'),
  ff('Montserrat','montserrat/files/montserrat-latin-400-normal.woff2',400),
  ff('Montserrat','montserrat/files/montserrat-latin-600-normal.woff2',600),
  ff('Vibes','great-vibes/files/great-vibes-latin-400-normal.woff2',400),
].join('');

// petite branche feuillue en SVG
const sprig = (flip) => `<svg class="sprig${flip?' flip':''}" viewBox="0 0 200 60"><g fill="none" stroke="#B08D57" stroke-width="1.6" stroke-linecap="round">
<path d="M5 30 Q100 28 195 30"/>
${[30,60,90,120,150].map((x,i)=>`<path d="M${x} 30 q12 -16 28 -18 q-6 14 -28 18z" fill="#B08D57" fill-opacity=".18"/><path d="M${x+10} 30 q12 16 28 18 q-6 -14 -28 -18z" fill="#B08D57" fill-opacity=".18"/>`).join('')}
</g><circle cx="195" cy="30" r="3.5" fill="#B08D57"/></svg>`;

const page = (w, h, story) => `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${fonts}
*{margin:0;padding:0;box-sizing:border-box}
body{width:${w}px;height:${h}px;background:#F5EDE4;font-family:Montserrat;color:#3B2F2A;overflow:hidden;position:relative}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse at 50% ${story?'45%':'48%'},#FBF6F0 0%,#F5EDE4 55%,#EAD9CC 100%)}
.frame{position:absolute;inset:44px;border:1.5px solid #B08D57;border-radius:6px}
.frame2{position:absolute;inset:56px;border:1px solid rgba(176,141,87,.45);border-radius:4px}
.wrap{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 110px}
.kicker{font-weight:600;font-size:22px;letter-spacing:12px;color:#B08D57;margin-left:12px}
.name{font-family:Vibes;font-size:${story?112:104}px;line-height:1.05;color:#3B2F2A;margin-top:10px}
.sprigs{display:flex;align-items:center;gap:22px;margin:${story?54:40}px 0 ${story?50:36}px}
.sprig{width:150px;height:46px}.flip{transform:scaleX(-1)}
.star{width:16px;height:16px;background:#B08D57;transform:rotate(45deg)}
.fetes{font-family:Cormorant;font-style:italic;font-weight:500;font-size:${story?80:70}px;color:#8C5A4E}
.ferme{font-weight:600;font-size:${story?28:26}px;letter-spacing:5px;text-transform:uppercase;margin-top:${story?48:34}px}
.dates{font-family:Cormorant;font-weight:600;font-size:${story?124:112}px;line-height:1.02;margin-top:${story?26:18}px;color:#3B2F2A}
.dates .au{display:block;font-style:italic;font-weight:500;font-size:.55em;color:#B08D57;margin:6px 0}
.incl{font-size:${story?24:22}px;letter-spacing:4px;color:#8C5A4E;margin-top:${story?22:16}px;text-transform:uppercase}
.merci{font-family:Cormorant;font-style:italic;font-weight:500;font-size:${story?48:42}px;line-height:1.3;margin-top:${story?70:44}px;max-width:780px}
.flake{position:absolute;color:#B08D57;opacity:.35;font-family:DejaVu Sans}
</style></head><body><div class="glow"></div><div class="frame"></div><div class="frame2"></div>
${[[120,150,34],[930,210,26],[160,h-230,24],[900,h-170,36],[860,h/2,18],[200,h/2+40,20]].map(([x,y,s])=>`<div class="flake" style="left:${x}px;top:${y}px;font-size:${s}px">❄</div>`).join('')}
<div class="wrap">
<div class="kicker">INSTITUT</div>
<div class="name">Marie-Josée Lemaire</div>
<div class="sprigs">${sprig(true)}<div class="star"></div>${sprig(false)}</div>
<div class="fetes">Joyeuses fêtes!</div>
<div class="ferme">La clinique sera fermée</div>
<div class="dates">24 décembre<span class="au">au</span>4 janvier</div>
<div class="incl">inclusivement</div>
<div class="merci">Merci de votre fidélité&nbsp;!<br>Au plaisir de vous chouchouter en 2027.</div>
</div></body></html>`;

(async () => {
  const b = await chromium.launch();
  for (const [name, w, h, story] of [['publication-1080x1350', 1080, 1350, false], ['story-1080x1920', 1080, 1920, true]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.setContent(page(w, h, story), { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(__dirname, name + '.png') });
  }
  await b.close();
})();
