// Rend chaque couverture en calques séparés (illustration, texte, logo) à 300 ppp. Appelé par calques-procreate.py.
const {chromium}=require('playwright');const D=process.argv[2],OUT=process.argv[3];
const jobs=[
 ['01-damier-rose','_print_covers.html','#g .item:nth-child(1) svg'],
 ['02-bonshommes-sourires','_print_covers.html','#g .item:nth-child(5) svg'],
 ['03-fleurs','couverture-fleurs.html','#w svg:nth-of-type(1)'],
 ['04-bol-de-cereales','couverture-cereales.html','#w svg'],
 ['05-rayures-vert-et-rose','couverture-rayures.html','#w svg:nth-of-type(2)'],
 ['06-boule-disco','couverture-disco.html','#w svg'],
 ['07-vagues','_print_vagues.html','.card'],
 ['08-endos-beige-logo','couverture-cereales-endos.html','#w svg'],
];
const BASE='html,body,.wrap,.card{background:transparent!important} svg,.card{filter:none!important}';
const T='text, text *, text + path';
const MODES={
 illustration:`${T}, svg image{visibility:hidden!important}`,
 texte:`svg *, canvas{visibility:hidden!important} ${T}{visibility:visible!important}`,
 logo:`svg *, canvas{visibility:hidden!important} svg image{visibility:visible!important}`,
};
(async()=>{const b=await chromium.launch();
for(const [name,file,sel] of jobs){
 for(const [m,css] of Object.entries(MODES)){
  const p=await b.newPage({viewport:{width:1900,height:1000},deviceScaleFactor:5});
  await p.goto('file://'+D+'/'+file);await p.addStyleTag({content:BASE+' '+css});await p.waitForTimeout(1500);
  const el=await p.$(sel);await el.screenshot({path:`${OUT}/${name}--${m}.png`,omitBackground:true});await p.close()}
 console.log(name)}
await b.close()})();
