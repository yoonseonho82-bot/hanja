// notice of today's review: only when something is due, per grade, new day while open, end of the list
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),S=require('./out.js');
(async()=>{const srv=http.createServer((q,r)=>{const f=q.url==='/'?'index.html':q.url.slice(1).split('?')[0];try{const b=fs.readFileSync(__dirname+'/../pwa/'+f);r.setHeader('content-type',f.endsWith('json')?'application/json':f.endsWith('js')?'text/javascript':f.endsWith('html')?'text/html; charset=utf-8':'application/octet-stream');r.end(b)}catch{r.statusCode=404;r.end()}}).listen(0);
const er=[],ck=(n,v,x='')=>{console.log(v?'ok  ':'FAIL',n,x);if(!v)er.push(n)},b=await chromium.launch(),c=await b.newContext({viewport:{width:360,height:740},reducedMotion:'reduce'}),p=await c.newPage();p.on('pageerror',e=>er.push(e.message));
const t0=new Date('2027-01-05T09:00:00');await p.clock.install({time:t0});const U='http://localhost:'+srv.address().port+'/',open=()=>p.$eval('#tell',d=>d.open),tx=()=>p.textContent('#tell'),ps=()=>p.textContent('#ps'),ch=()=>p.$eval('#gl',x=>x.getAttribute('aria-label')),go=async()=>{await p.goto(U);await p.waitForSelector('.hun');await p.waitForTimeout(100)};
await go();ck('first use: no notice',!await open());
for(const r of [0,1,2])await p.click(`[data-r="${r}"]`);await go();ck('same day: only the missed one',await open()&&/1자 있습니다/.test(await tx())&&/8급 1자/.test(await tx()));await p.click('#tell button:last-child');ck('later: keeps the place',!await open()&&await ps()==='4 / 50',await ps());
await p.selectOption('#lv','g72');await p.waitForFunction(()=>!document.querySelector('#lv').disabled);await p.click('[data-r="1"]');await p.click('[data-r="1"]');
// app left open overnight
await p.clock.setFixedTime(new Date('2027-01-06T08:00:00'));await p.evaluate(()=>document.dispatchEvent(new Event('visibilitychange')));ck('next day, app still open',await open()&&/5자 있습니다/.test(await tx())&&/7급Ⅱ 2자 복습하기8급 3자/.test(await tx()),await tx());await p.waitForTimeout(100);await p.screenshot({path:S+'due1.png'});
await p.click('#tell button >> nth=1');await p.waitForFunction(()=>document.querySelector('#lv').value==='g8');await p.waitForTimeout(150);ck('starts the other grade',await ps()==='1 / 3',await ps());
await p.click('[data-r="2"]');await p.click('[data-r="2"]');await p.click('[data-r="0"]');ck('one still missed',await open()&&/1자가 남았/.test(await tx())&&/7급Ⅱ 2자 복습하기/.test(await tx()),await tx());await p.click('#tell button >> nth=0');ck('again',await ps()==='1 / 1');await p.click('[data-r="2"]');ck('finished, other grade offered',await open()&&/8급 복습을 마쳤습니다/.test(await tx())&&/7급Ⅱ 2자 이어서 복습하기/.test(await tx()),await tx());await p.screenshot({path:S+'due2.png'});
// closed with the back key: the last card still has a way on
await p.keyboard.press('Escape');ck('end button',await p.textContent('#nx2')==='복습 끝'&&await p.isEnabled('#nx2'));await p.click('#nx2');ck('asked again',/이어서 복습하기/.test(await tx()));
await p.click('#tell button:last-child');ck('back to where the new ones were',await ps()==='4 / 50',await ps());
await go();ck('other grade still listed',/2자 있습니다/.test(await tx())&&!/8급 /.test(await tx()));
// three lists in one go, without leaving the app; pressing only 다음 must not get stuck
await p.evaluate(()=>{const d=Math.floor((Date.now()-new Date().getTimezoneOffset()*6e4)/864e5),v={b:1,d:0,t:1,f:0,w:0};localStorage.setItem('hanja-g8-v1',JSON.stringify({c:{一:v,二:v}}));localStorage.setItem('hanja-busu-v1',JSON.stringify({c:{'부一':v}}))});
await go();const seen=[];await p.click('#tell button >> nth=0');for(let k=0;k<3;k++){await p.waitForFunction(()=>!document.querySelector('#tell').open);await p.waitForTimeout(150);seen.push(await p.$eval('#lv',e=>e.value)+' '+await ps());
if(k===0){while(await p.textContent('#nx2')!=='복습 끝')await p.click('#nx2');await p.click('#nx2');ck('only 다음: told what to do',/누르면 복습이 끝납니다/.test(await tx()));await p.click('#tell button >> nth=0');await p.waitForTimeout(100)}
for(let g=0;g<9&&!await open();g++)await p.click('[data-r="2"]');if(k<2)await p.click('#tell button >> nth=0')}
ck('three lists in a row',new Set(seen.map(x=>x.split(' ')[0])).size===3&&/모두 마쳤습니다/.test(await tx()),seen.join(', ')+' | '+await tx());await p.click('#tell button');await go();ck('nothing left',!await open());
console.log('DUE',er.length?er:'none');await b.close();srv.close()})().catch(e=>{console.log('DUE ERR',e.message);process.exit(1)})
