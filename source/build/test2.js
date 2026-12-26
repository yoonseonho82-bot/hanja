const {chromium}=require('playwright'),http=require('http'),fs=require('fs');
const lvs=process.argv.slice(2),S=require('./out.js');
(async()=>{const srv=http.createServer((q,r)=>{const f=q.url.split('?')[0]==='/'?'index.html':q.url.slice(1);try{r.setHeader('content-type',f.endsWith('json')?'application/json':'text/html; charset=utf-8');r.end(fs.readFileSync(__dirname+'/../'+(process.env.APP||'site')+'/'+f))}catch{r.statusCode=404;r.end()}}).listen(0);
const url='http://localhost:'+srv.address().port+'/',b=await chromium.launch();
await Promise.all(lvs.map(async lv=>{const er=[],p=await(await b.newContext({viewport:{width:390,height:844}})).newPage();p.setDefaultTimeout(8000);p.on('pageerror',e=>er.push(e.message));
const wide=async n=>{const w=await p.evaluate(()=>document.documentElement.scrollWidth);if(w>390)er.push(n+' overflow '+w)};
try{await p.goto(url);await p.waitForSelector('.hun');await p.selectOption('#lv',lv);await p.waitForFunction(v=>!document.querySelector('#lv').disabled&&document.querySelector('#lv').value===v,lv);
await wide('study');await p.screenshot({path:S+lv+'-s.png'});
// walk forward through every character with the button, checking the position label; then swipe, keys, rating, review set
const N=+(await p.textContent('#ps')).split('/')[1],seen=new Set();for(let i=0;i<N;i++){const [a,b]=await p.evaluate(()=>[document.querySelector('#ps').textContent,cur()]).catch(()=>[0,0]).then(async r=>r[0]?r:[await p.textContent('#ps'),await p.$eval('#gl',x=>x.getAttribute('aria-label'))]);if(a!==(i+1)+' / '+N)er.push('pos '+a);seen.add(b);if(i<N-1)await p.evaluate(()=>document.querySelector('#nx2').click())}
if(seen.size!==N)er.push('walk '+seen.size);if(!await p.isDisabled('#nx2'))er.push('end not disabled');
const now=()=>p.$eval('#gl',x=>x.getAttribute('aria-label')),swipe=(dx,dy=0)=>p.evaluate(([dx,dy])=>{const e=document.querySelector('#study'),m=(x,y)=>new Touch({identifier:1,target:e,clientX:x,clientY:y});e.dispatchEvent(new TouchEvent('touchstart',{bubbles:true,touches:[m(200,300)],changedTouches:[m(200,300)]}));e.dispatchEvent(new TouchEvent('touchend',{bubbles:true,touches:[],changedTouches:[m(200+dx,300+dy)]}))},[dx,dy]);
const last=await now();await swipe(120);const prev=await now();if(prev===last)er.push('swipe right');await swipe(-120);if(await now()!==last)er.push('swipe left');await swipe(-120);if(await now()!==last)er.push('swipe past end');await swipe(-60,200);await swipe(60,200);if(await now()!==last)er.push('vertical scroll moved card');
await p.keyboard.press('ArrowLeft');if(await now()!==prev)er.push('arrow key');
await p.reload();await p.waitForSelector('.hun');if(await now()!==prev)er.push('position not kept');
await p.click('[data-r="0"]');if(await now()!==last)er.push('rating does not advance');await p.click('[data-set="due"]');if(await now()!==prev||await p.textContent('#ps')!=='1 / 1')er.push('review set');await p.click('[data-set="all"]');if(await p.textContent('#ps')!==N+' / '+N)er.push('back to all '+await p.textContent('#ps'));
await p.click('nav a[href="#list"]');await p.waitForSelector('.grid');await wide('list');const cards=await p.$$eval('[data-c]',x=>x.map(y=>y.dataset.c));
// every card opens
for(const c of cards){await p.evaluate(c=>document.querySelector(`[data-c="${c}"]`).click(),c);await p.waitForSelector('.hun');const t=await p.textContent('#study');if(/undefined|NaN|null/.test(t))er.push(c+' bad text');const g=await p.$$eval('#gl > g:last-child path,#gl > g:last-child text',x=>x.length);if(!g)er.push(c+' no glyph');await wide(c);await p.evaluate(()=>document.querySelector('nav a[href="#list"]').click());await p.waitForSelector('.grid')}
if(cards.length!=={g8:50,g72:50,g7:50,g62:75,g6:75,g52:100,g5:100,g42:250,g4:250,g32:500,g3:317,g2:538}[lv])er.push('cards '+cards.length);await p.click('nav a[href="#quiz"]');
const av=await p.waitForSelector('#mode').then(()=>p.$$eval('#mode option',x=>x.map(o=>o.value)));for(const m of ['mix','read','mean','char','write','blank','same','anti','rad','stroke']){if(!av.includes(m))continue;await p.selectOption('#mode',m);for(let i=0;i<10;i++){const n=await p.$$eval('[data-o]',x=>[x.length,new Set(x.map(y=>y.textContent)).size]);if(n[1]!==n[0]||n[0]<3)er.push(m+' options '+n);if(/undefined/.test(await p.textContent('.q')))er.push(m+' undefined');await p.click('[data-o="0"]');if(!i)await wide(m);await p.click('#nx')}}
await p.click('nav a[href="#exam"]');
for(let k=0;k<3;k++){await p.click('#go');const q=await p.$$eval('.q',x=>x.map(q=>{const o=[...q.querySelectorAll('[data-o]')].map(b=>b.textContent);return[q.textContent.slice(0,80),o.length,new Set(o).size]}));
 for(const a of q)if(a[1]!==a[2]||a[1]<3||/undefined/.test(a[0]))er.push('exam '+a);
 if(q.length!=={g8:50,g72:60,g7:70,g62:80,g6:90,g52:100,g5:100,g42:100,g4:100,g32:150,g3:150,g2:150}[lv])er.push('exam length '+q.length);if(!k){console.log(lv,'exam',q.length,await wide('exam'));fs.writeFileSync(S+lv+'-exam.txt',await p.innerText('#app'))}
 if(k<2)await p.click('#quit')}
await p.evaluate(()=>document.querySelectorAll('[data-o="1"]').forEach(b=>b.click()));await p.click('#sub');console.log(lv,'score',await p.textContent('.score'));
await p.reload();await p.waitForSelector('h3');await p.evaluate(()=>document.querySelector('#tell').close());console.log(lv,'persist',await p.$eval('#lv',x=>x.value),await p.$$eval('#app p',x=>x.at(-1)?.textContent),'cards',cards.length)
}catch(e){er.push(e.message.slice(0,300))}console.log(lv,'ERR',er.length?er:'none')}));await b.close();srv.close()})();
