// my own pictures: sheet of poses, single picture, broken file, stays after reload, delete, nothing sent out, record untouched
process.env.PAL='ask';
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),S=require('./out.js');
(async()=>{let posts=0;const srv=http.createServer((q,r)=>{if(q.method!=='GET')posts++;const f=q.url==='/'?'index.html':q.url.slice(1).split('?')[0];try{const b=fs.readFileSync(__dirname+'/../pwa/'+f);r.setHeader('content-type',f.endsWith('json')?'application/json':f.endsWith('js')?'text/javascript':f.endsWith('html')?'text/html; charset=utf-8':'application/octet-stream');r.end(b)}catch{r.statusCode=404;r.end()}}).listen(0);
const er=[],ck=(n,v,x='')=>{console.log(v?'ok  ':'FAIL',n,x);if(!v)er.push(n)},b=await chromium.launch(),U='http://localhost:'+srv.address().port+'/';
const c=await b.newContext({viewport:{width:360,height:740},serviceWorkers:'block'}),p=await c.newPage(),out=[];p.setDefaultTimeout(9000);p.on('pageerror',e=>er.push(e.message));p.on('request',r=>{if(!/^(data|blob):/.test(r.url())&&!r.url().startsWith(U))out.push(r.url())});p.on('response',r=>{if(r.status()>399&&!/favicon/.test(r.url()))er.push('missing '+r.url())});
await p.goto(U);await p.waitForSelector('#pick[open]');
// eight differently coloured discs; background transparent, or white as after a messenger turned it into a jpeg
const mk=(w,h,kind,type)=>p.evaluate(([w,h,kind,type])=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');if(type==='image/jpeg'){g.fillStyle='#fff';g.fillRect(0,0,w,h)}if(kind==='sheet')for(let i=0;i<8;i++){g.fillStyle=`hsl(${i*45} 80% 50%)`;g.beginPath();g.arc((i%4+.5)*w/4,((i>>2)+.5)*h/2,h*.2,0,7);g.fill()}else{g.fillStyle='#2a8';g.fillRect(w*.02,h*.02,w*.96,h*.96)}return c.toDataURL(type,.8).split(',')[1]},[w,h,kind,type]).then(s=>Buffer.from(s,'base64'));
const F=async(n,...a)=>({name:n,mimeType:a[3],buffer:await mk(...a)}),count=()=>p.$$eval('#my button',a=>a.length),status=()=>p.textContent('#pick [role=status]');
const shot=n=>p.screenshot({path:S+'mine-'+n+'.png'}),pal=()=>p.evaluate(()=>localStorage.getItem('hanja-pal')),rec=()=>p.evaluate(()=>localStorage.getItem('hanja-g8-v1'));
const hue=s=>p.$eval(s,async i=>{await i.decode();const c=document.createElement('canvas');c.width=c.height=1;const g=c.getContext('2d');g.drawImage(i,i.naturalWidth/2,i.naturalHeight/2,1,1,0,0,1,1);const[r,q,b]=g.getImageData(0,0,1,1).data,M=Math.max(r,q,b),m=Math.min(r,q,b),d=M-m||1;return Math.round(((M===r?(q-b)/d+6:M===q?(b-r)/d+2:(r-q)/d+4)%6)*60/45)%8});
await p.setInputFiles('#pick input',[await F('a.png',1600,800,'sheet','image/png'),await F('b.jpg',1000,500,'sheet','image/jpeg'),await F('wide.png',800,400,'one','image/png'),await F('tall.jpg',300,900,'one','image/jpeg'),{name:'bad.png',mimeType:'image/png',buffer:Buffer.from('no')}]);
await p.waitForFunction(()=>/넣었|못했/.test(document.querySelector('#pick [role=status]').textContent));const z=await status();
ck('four in, one refused',await count()===4&&/4개를 넣었/.test(z)&&/1개는 읽지/.test(z),z);await shot('pick');
const kinds=await p.evaluate(()=>new Promise(ok=>{const q=indexedDB.open('hanja-mine',1);q.onsuccess=()=>{const g=q.result.transaction('f').objectStore('f').getAll();g.onsuccess=()=>{q.result.close();ok(g.result.map(m=>Object.keys(m.p).length).join())}}}));ck('sheets cut, pictures whole',kinds==='7,7,1,1',kinds);
await p.click('#my button >> nth=0');await p.waitForSelector('.fb img');const id=await pal();ck('chosen',/^my\d+$/.test(id));ck('study pose',await hue('.fb img')===0);await shot('study');
for(const[r,k]of[[2,2],[1,1],[0,3]]){await p.click(`[data-r="${r}"]`);const h=await hue('#pop img');ck('reaction '+r,h===k,h)}
await p.waitForTimeout(300);const r0=await rec();
await p.reload();await p.waitForSelector('.fb img');ck('stays after reload',await hue('.fb img')===0&&await pal()===id&&!await p.$eval('#pick',d=>d.open)&&await rec()===r0);
await p.waitForSelector('#tell[open]');await p.click('#tell [data-l]');await p.click('[data-r="2"]');await p.waitForSelector('#tell .wk');const e=await p.textContent('#tell');ck('stamp and goal',await hue('#tell>img')===6&&/새로운 모습까지 50자/.test(e),e);await shot('end');await p.click('#tell>button');
await p.evaluate(async()=>{const a=await(await fetch('g8.json')).json();localStorage.setItem('hanja-g8-v1',JSON.stringify({c:Object.fromEntries(a.map(h=>[h.c,{b:3,d:99999,t:1,f:1,w:0}])),x:[]}))});await p.reload();await p.waitForSelector('.fb img');ck('level done pose',await hue('.fb img')===5);
await p.selectOption('#lv','g72');await p.waitForFunction(()=>!document.querySelector('#lv').disabled);ck('50 known pose',await hue('.fb img')===4);
if(await p.$eval('#tell',d=>d.open))await p.click('#tell>button >> nth=-1');
await p.click('#pb');await p.click('#my button >> nth=2');await p.click('[data-r="2"]');ck('one picture everywhere',await p.$eval('#pop img',i=>i.src)===await p.$eval('.fb img',i=>i.src));
await p.click('#pb');await p.click('#dl');await shot('del');await p.click('#my button >> nth=0');await p.waitForFunction(()=>document.querySelectorAll('#my button').length===3);await p.click('#my button >> nth=1');await p.waitForFunction(()=>document.querySelectorAll('#my button').length===2);ck('taken out, dialog open',await p.$eval('#pick',d=>d.open));
await p.keyboard.press('Escape');await p.waitForFunction(()=>localStorage.getItem('hanja-pal')==='none');ck('chosen picture taken out: plain screen',!await p.$('.fb'));
await p.reload();await p.waitForSelector('.hun');await p.click('#pb');ck('two left after reload',await count()===2);
// pictures lost with the browser data: asks again instead of an empty picture
await p.click('#my button >> nth=0');await p.waitForSelector('.fb');await p.evaluate(()=>new Promise(ok=>{const q=indexedDB.open('hanja-mine',1);q.onsuccess=()=>{const t=q.result.transaction('f','readwrite');t.objectStore('f').clear();t.oncomplete=()=>{q.result.close();ok()}}}));await p.reload();await p.waitForSelector('#pick[open]');ck('lost pictures: asks again',!await p.$('#my')&&!await p.$('#dl'));
for(const[w,h]of[[320,568],[740,360],[1280,800]]){await p.setViewportSize({width:w,height:h});ck('fits '+w,await p.$eval('#pick',d=>d.scrollWidth<=d.clientWidth))}
ck('nothing sent',posts===0&&out.length===0,out.join());
console.log('ERR',er.length?er.join(' | '):'none');await b.close();srv.close()})().catch(e=>{console.log('ERR',e.message);process.exit(1)});
