// Grabación por fotogramas de la web publicada (vista de ordenador, 900x1000). Uso: node cap6.js
// La muerte es una respuesta preparada de la página. La de la sucesión es la que la IA dio a Jaime (texto de su captura), servida a la página real.
const {chromium}=require('playwright');const fs=require('fs');
const A=fs.readFileSync(__dirname+'/../pag5/cap5.js','utf8').match(/const A='(.*)';/)[1].replace(/\\n/g,'\n');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:900,height:1000},deviceScaleFactor:3});
await c.route('https://preguntale-a-platon.onrender.com/**',r=>r.request().url().endsWith('/pregunta')?r.fulfill({status:200,contentType:'application/json',headers:{'access-control-allow-origin':'*','access-control-allow-headers':'*'},body:r.request().method()=='OPTIONS'?'':JSON.stringify({texto:A})}):r.abort());
const p=await c.newPage(),box={},Q1='¿Hay que tener miedo a la muerte?',Q2='¿Cómo resolver bien la sucesión en una empresa?';
const foto=n=>p.screenshot({path:n+'.jpg',type:'jpeg',quality:94}),bb=async(n,l)=>box[n]=await l.boundingBox();
await p.goto('https://unplatonentuvida.com/',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(3000);
await foto('home');await bb('h1',p.locator('h1'));await bb('campo',p.locator('form.pregunta'));
await p.click('#pregunta');let k=0;for(const ch of Q1){await p.keyboard.type(ch);await foto('h'+String(k++).padStart(2,'0'))}
await bb('boton',p.locator('form.pregunta button'));
await p.click('form.pregunta button');await p.waitForSelector('.cap');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(900);
await foto('muerte');await bb('m_yo',p.locator('.yo').last());await bb('m_p',p.locator('.pl').last().locator('p').first());box.m_f=await p.evaluate(f=>{const e=[...document.querySelectorAll('.pl')].pop().querySelector('p'),w=document.createTreeWalker(e,4);let n;while(n=w.nextNode()){const i=n.data.indexOf(f);if(i>=0){const r=document.createRange();r.setStart(n,i);r.setEnd(n,i+f.length);return [...r.getClientRects()].map(q=>[q.left,q.top,q.right,q.bottom])}}},'Temerla es creer que sabes lo que no sabes.');await bb('m_cap',p.locator('.cap').last());
await p.goto('https://unplatonentuvida.com/',{waitUntil:'networkidle'});await p.evaluate(()=>{document.fonts.ready;try{sessionStorage.clear()}catch(e){}});await p.waitForTimeout(3000);
await p.click('#pregunta');k=0;for(const ch of Q2){await p.keyboard.type(ch);await foto('s'+String(k++).padStart(2,'0'))}
await p.click('form.pregunta button');await p.waitForSelector('.cap');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(900);
await foto('suc');await bb('s_yo',p.locator('.yo').last());await bb('s_p',p.locator('.pl').last().locator('p').first());box.s_f=await p.evaluate(f=>{const e=[...document.querySelectorAll('.pl')].pop().querySelector('p'),w=document.createTreeWalker(e,4);let n;while(n=w.nextNode()){const i=n.data.indexOf(f);if(i>=0){const r=document.createRange();r.setStart(n,i);r.setEnd(n,i+f.length);return [...r.getClientRects()].map(q=>[q.left,q.top,q.right,q.bottom])}}},'Empieza por no dar por hecho que quien manda bien sabrá enseñar a mandar,');await bb('s_cap',p.locator('.cap').last());
await p.locator('.cap').last().locator('summary').first().click();await p.waitForTimeout(400);await foto('suc_ab');await bb('ab_cap',p.locator('.cap').last());
await p.locator('.cap').last().evaluate(e=>e.scrollIntoView({block:'center'}));await p.waitForTimeout(400);await foto('suc_ab2');await bb('ab2_cap',p.locator('.cap').last());
fs.writeFileSync('box.json',JSON.stringify(box,null,1));console.log(JSON.stringify(box));await b.close()})()
