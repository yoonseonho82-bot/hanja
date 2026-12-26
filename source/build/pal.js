// study friends: first-use choice, change later, record untouched, reactions, props, week stamps, plain screen unchanged
process.env.PAL='ask';
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),S=require('./out.js');
(async()=>{const srv=http.createServer((q,r)=>{const f=q.url==='/'?'index.html':q.url.slice(1).split('?')[0];try{const b=fs.readFileSync(__dirname+'/../pwa/'+f);r.setHeader('content-type',f.endsWith('json')?'application/json':f.endsWith('js')?'text/javascript':f.endsWith('html')?'text/html; charset=utf-8':'application/octet-stream');r.end(b)}catch{r.statusCode=404;r.end()}}).listen(0);
const er=[],ck=(n,v,x='')=>{console.log(v?'ok  ':'FAIL',n,x);if(!v)er.push(n)},b=await chromium.launch(),U='http://localhost:'+srv.address().port+'/';
await Promise.all(['meok','beom','gom','none'].map(async k=>{
const c=await b.newContext({viewport:{width:360,height:740},serviceWorkers:'block',colorScheme:k==='gom'?'dark':'light'}),p=await c.newPage(),t=n=>k+': '+n;p.setDefaultTimeout(15000);p.on('pageerror',e=>er.push(k+' '+e.message));p.on('response',r=>{if(r.status()>399&&!/favicon/.test(r.url()))er.push('missing '+r.url())});
await p.clock.install({time:new Date('2027-01-07T09:00:00')});
await p.goto(U);await p.waitForSelector('.hun');const shot=async n=>{await p.evaluate(()=>Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode().catch(()=>{}))]));await p.screenshot({path:S+'pal-'+k+'-'+n+'.png'})},src=s=>p.$eval(s,i=>i.getAttribute('src')),open=s=>p.$eval(s,d=>d.open);
ck(t('asks on first use'),await open('#pick'));if(k==='meok')await shot('pick');
await p.click(`#pick [data-p=${k}]`);await p.waitForFunction(()=>localStorage.getItem('hanja-pal'));ck(t('chosen'),!await open('#pick')&&await p.evaluate(()=>localStorage.getItem('hanja-pal'))===k);
const fb=await p.$('.fb');ck(t('friend shown'),k==='none'?!fb:await src('.fb img')===`pal/${k}-brush.webp`);
if(k!=='none')ck(t('own colour'),await p.$eval('.plate',e=>getComputedStyle(e).borderTopColor)==={meok:'rgb(191, 227, 245)',beom:'rgb(168, 224, 209)',gom:'rgb(249, 210, 122)'}[k]);
ck(t('scheme'),await p.evaluate(()=>getComputedStyle(document.documentElement).colorScheme)===(k==='none'?'light dark':'light'));
await shot('study');
if(k==='none'){ck(t('plain plate'),await p.$eval('.plate',e=>getComputedStyle(e).backgroundColor)==='rgb(196, 40, 28)');await p.click('[data-r="2"]');ck(t('no reaction'),await p.$eval('#pop',e=>getComputedStyle(e).visibility)==='hidden');await p.click('[data-r="0"]')}
else for(const [r,z] of [[2,'joy'],[1,'hmm'],[0,'ok']]){await p.click(`[data-r="${r}"]`);ck(t('reaction '+z),await src('#pop img')===`pal/${k}-${z}.webp`);if(r===2){await p.clock.runFor(300);await p.waitForTimeout(300);await shot('pop')}}
await p.reload();await p.waitForSelector('.hun');ck(t('kept, notice next'),!await open('#pick')&&await open('#tell')&&/1자 있습니다/.test(await p.textContent('#tell')));await shot('greet');
await p.click('#tell [data-l]');await p.click('[data-r="2"]');const e=await p.textContent('#tell');ck(t('finished'),await open('#tell')&&/마쳤/.test(e));ck(t('week and goal'),k==='none'?!await p.$('.wk'):await p.$$eval('.wk i',a=>a.map(x=>+x.classList.contains('on')).join(''))==='0001000'&&/50자 남았어요/.test(e),e);await p.clock.runFor(2000);await shot('end');await p.click('#tell>button');
// quiz: right and wrong
await p.evaluate(()=>location.hash='quiz');await p.waitForSelector('.op');await p.click('.op button');await shot('quiz');ck(t('quiz friend'),k==='none'?!await p.$('.say img'):/(joy|ok)/.test(await src('.say img')));
for(let i=0;i<10;i++){await p.click('#nx');if(i<9)await p.click('.op button')}await shot('score');ck(t('score'),!!await p.$('#ag')&&!!await p.$('img.big')===(k!=='none'));
for(const v of ['list','exam']){await p.evaluate(v=>location.hash=v,v);await p.waitForTimeout(150);await shot(v)}
// props follow the record
const rec=await p.evaluate(()=>JSON.stringify(Object.entries(localStorage).filter(x=>/-v1$/.test(x[0]))));
await p.evaluate(()=>location.hash='study');await p.waitForSelector('.hun');
await p.click('#pb');await p.click('#pick [data-p='+(k==='gom'?'meok':'gom')+']');await p.waitForTimeout(150);ck(t('change keeps the record'),await p.evaluate(()=>JSON.stringify(Object.entries(localStorage).filter(x=>/-v1$/.test(x[0]))))===rec&&!!await p.$('.fb'));
await p.click('.fb');await p.click('#pick [data-p='+k+']');await p.waitForTimeout(150);
const all=async(lv,b)=>{await p.evaluate(async([lv,b])=>{const a=await(await fetch(lv+'.json')).json();localStorage.setItem('hanja-'+lv+'-v1',JSON.stringify({c:Object.fromEntries(a.map(h=>[h.c,{b,d:99999,t:1,f:1,w:0}])),x:[]}))},[lv,b]);await p.reload();await p.waitForSelector('.hun')};
if(k!=='none'){await all('g8',3);ck(t('level done'),await src('.fb img')===`pal/${k}-p3.webp`);await p.selectOption('#lv','g72');await p.waitForFunction(()=>!document.querySelector('#lv').disabled);ck(t('50 known'),await src('.fb img')===`pal/${k}-p2.webp`)}
// hold 이전
{const ps=async()=>+(await p.textContent('#ps')).split(' ')[0],press=async ms=>{const r=await(await p.$('#pv')).boundingBox();await p.mouse.move(r.x+r.width/2,r.y+r.height/2);await p.clock.pauseAt(await p.evaluate(()=>Date.now()+2000));await p.mouse.down();await p.clock.runFor(ms);const n=await ps();await p.mouse.up();await p.clock.resume();return n};
if(await p.$eval('#tell',d=>d.open))await p.click('#tell>button');while(await ps()<5)await p.click('#nx2');
if(k==='gom'){const r=await(await p.$('#pv')).boundingBox();await p.mouse.move(r.x+20,r.y+20);await p.mouse.down();await p.waitForTimeout(150);await shot('hold');await p.mouse.up();while(await ps()<5)await p.click('#nx2');}
await press(50);ck(t('short press: one back'),await ps()===4);await press(200);ck(t('let go early: one back'),await ps()===3);await p.click('#nx2');await p.click('#nx2');
const n=await press(600);ck(t('half a second: first'),n===1&&await ps()===1&&await p.$eval('#pv',b=>b.disabled));await p.click('#nx2');ck(t('goes on from there'),await ps()===2)}
await p.click('#pb');await p.keyboard.press('Escape');ck(t('closing changes nothing'),await p.evaluate(()=>localStorage.getItem('hanja-pal'))===k);
}));
console.log('ERR',er.length?er.join(' | '):'none');await b.close();srv.close()})().catch(e=>{console.log('ERR',e.message);process.exit(1)})
