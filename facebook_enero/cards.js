// Tarjetas H para el muro de Facebook (1080x1350). Uso: node gen_muro.js datos.json OUT 1,18,...
const { chromium } = require('playwright'); const fs=require('fs');
const [DATA,OUT,SEL]=process.argv.slice(2); const F='/tmp/fs/package/files/';
const ff=(w,s)=>`@font-face{font-family:'EB Garamond';font-weight:${w};font-style:${s};src:url(data:font/woff2;base64,${fs.readFileSync(F+`eb-garamond-latin-${w}-${s}.woff2`).toString('base64')})}`;
const FONTS=ff(400,'normal')+ff(500,'normal')+ff(400,'italic');
const C={noche:'#0f162f',oro:'#d6ad62',crema:'#ece6d0',gris:'#2a3358'};
function stars(n,s){const r=()=>{s=(s*9301+49297)%233280;return s/233280};let o='';for(let i=0;i<n;i++)o+=`<circle cx="${r()*1080}" cy="${r()*1350}" r="${(r()*2+.6).toFixed(1)}" fill="#fff" opacity="${(r()*.4+.1).toFixed(2)}"/>`;return o}
const html=([sit,dicho,who,cita,ref],n)=>{const L=cita.length,f=L<=45?104:L<=75?88:76;
const autor=who==='Platón'||who==='Sócrates'?`Platón, ${ref}`:`${who} en Platón, ${ref}`;
return `<style>${FONTS}*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;background:${C.noche};position:relative;overflow:hidden;font-family:Inter;color:${C.crema}}</style>
<svg style="position:absolute;inset:0" width="1080" height="1350">${stars(70,n*7+3)}</svg>
<div style="position:absolute;top:70px;left:72px;right:72px;display:flex;align-items:center;gap:24px;padding-bottom:32px;border-bottom:2px solid ${C.gris}">
<div style="width:104px;height:104px;border-radius:50%;border:3px solid ${C.oro};display:flex;align-items:center;justify-content:center;font:500 60px 'EB Garamond';color:${C.oro}">Π</div>
<div style="flex:1"><div style="font:700 46px Inter">Platón</div><div style="font:400 33px Inter;opacity:.65">en línea desde el 427 a.C.</div></div>
<div style="font:600 32px Inter;color:${C.oro};border:2px solid ${C.oro};border-radius:30px;padding:6px 20px">H·${String(n).padStart(2,'0')}</div></div>
<div id="c" style="position:absolute;top:210px;bottom:130px;left:72px;right:72px;display:flex;flex-direction:column;justify-content:center"><div id="i">
<div style="font:700 58px/1.2 Inter;color:#fff">${sit}</div>
<div style="margin-top:28px;background:#fff;color:#111;border-radius:28px;padding:32px 40px;font:500 52px/1.25 Inter">${dicho}</div>
<div style="margin-top:64px;font:700 54px/1.2 Inter;color:${C.oro}">${who}, hace 2.400 años:</div>
<div style="margin-top:26px;border-left:6px solid ${C.oro};padding:6px 0 10px 38px;font:italic 400 ${f}px/1.1 'EB Garamond'">«${cita}»</div>
<div style="margin-top:22px;padding-left:44px;font:500 34px Inter;opacity:.75">${autor}</div></div></div>
<div style="position:absolute;bottom:60px;left:0;right:0;text-align:center;font:500 34px Inter;letter-spacing:1px;color:${C.oro}">Un Platón en tu vida</div>`};
(async()=>{const D=JSON.parse(fs.readFileSync(DATA));const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const n of SEL.split(',').map(Number)){await p.setContent(html(D[n-1],n));await p.evaluate(()=>document.fonts.ready);
const h=await p.evaluate(()=>[i.getBoundingClientRect().height,c.getBoundingClientRect().height]);if(h[0]>h[1])console.log('AVISO',n,h);
await p.screenshot({path:`${OUT}/H${String(n).padStart(2,'0')}_muro.png`})}await b.close()})();
