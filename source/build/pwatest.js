const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),cp=require('child_process'),crypto=require('crypto');
const S=require('./out.js'),W=S+'pwaT/';fs.rmSync(W,{recursive:true,force:true});cp.execSync(`cp -r ../pwa ${W}`);
const er=[],ck=(n,v,x)=>{console.log(v?'ok  ':'FAIL',n,x??'');if(!v)er.push(n)};let hits=[];
const T={html:'text/html; charset=utf-8',js:'text/javascript',json:'application/json',png:'image/png',woff2:'font/woff2',webmanifest:'application/manifest+json'};
const srv=http.createServer((q,r)=>{let f=decodeURIComponent(q.url.split('?')[0]);if(!f.startsWith('/hanja/')){r.statusCode=404;return r.end()}f=f.slice(7)||'index.html';hits.push(f);try{const b=fs.readFileSync(W+f);r.setHeader('content-type',T[f.split('.').pop()]||'text/plain');r.setHeader('cache-control','max-age=600');r.end(b)}catch{r.statusCode=404;r.end()}});
(async()=>{await new Promise(r=>srv.listen(0,r));const U='http://localhost:'+srv.address().port+'/hanja/',b=await chromium.launch(),mk=async o=>{const c=await b.newContext({viewport:{width:390,height:760},acceptDownloads:true,...o}),p=await c.newPage();p.on('pageerror',e=>er.push('page '+e.message));p.on('request',q=>{if(!q.url().startsWith(U)&&!/^(blob|data):/.test(q.url()))er.push('outside '+q.url())});return[c,p]};
const up=async p=>{await p.waitForSelector('.hun');await p.waitForFunction(()=>document.querySelector('#off').textContent.includes('저장했습니다'),null,{timeout:20000})};
const [c,p]=await mk();await p.goto(U);await up(p);ck('offline copy ready',1);
const d=await c.newCDPSession(p),m=await d.send('Page.getAppManifest');ck('manifest errors',!m.errors.length,JSON.stringify(m.errors));
const ie=(await d.send('Page.getInstallabilityErrors')).installabilityErrors.filter(e=>e.errorId!=='in-incognito');ck('installable',!ie.length,JSON.stringify(ie));
await p.evaluate(()=>document.fonts.ready);ck('fonts',await p.evaluate(()=>[...document.fonts].filter(f=>f.status==='loaded').length>=3));
await p.screenshot({path:S+'p-first.png'});
// server gone
await c.setOffline(true);hits=[];for(const lv of ['g8','g5','g2']){await p.selectOption('#lv',lv);await p.waitForFunction(v=>!document.querySelector('#lv').disabled&&document.querySelector('#lv').value===v,lv)}ck('offline levels',(await p.textContent('#ps')).includes('538'));
const p2=await c.newPage();await p2.goto(U);await p2.waitForSelector('.hun');ck('offline cold start, last grade kept',await p2.inputValue('#lv')==='g2');ck('no server contact',!hits.length,hits.join());await p2.close();
// ratings then export
await p.selectOption('#lv','g8');await p.waitForFunction(()=>!document.querySelector('#lv').disabled);const R=()=>p.evaluate(()=>JSON.parse(localStorage.getItem('hanja-g8-v1')||'{"c":{}}'));
for(let i=0;i<3;i++)await p.click('.rate button >> nth=0');const rec=await R();ck('rated offline',Object.keys(rec.c).length===3);
const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#ex')]);await dl.saveAs(S+'rec.txt');ck('export',/^hanja-record-\d{4}-\d\d-\d\d\.txt$/.test(dl.suggestedFilename()),dl.suggestedFilename());
await c.setOffline(false);
// import on a second device that has its own record
const [c2,q]=await mk();await q.goto(U);await up(q);await q.click('#nx2');await q.click('#nx2');await q.click('#nx2');await q.click('#nx2');await q.click('.rate button >> nth=2');const own=await q.evaluate(()=>Object.keys(JSON.parse(localStorage.getItem('hanja-g8-v1')).c));
const [ch]=await Promise.all([q.waitForEvent('filechooser'),q.click('#im')]);await Promise.all([q.waitForNavigation(),ch.setFiles(S+'rec.txt')]);await q.waitForSelector('.hun');await q.evaluate(()=>document.querySelector('#tell').close());
const got=await q.evaluate(()=>JSON.parse(localStorage.getItem('hanja-g8-v1')).c);ck('import merges',Object.keys(got).length===4&&own.every(k=>got[k])&&Object.keys(rec.c).every(k=>got[k]?.t===rec.c[k].t));ck('import notice',(await q.textContent('#bar')).includes('합쳤습니다'));
fs.writeFileSync(S+'bad.txt','hello');await q.setInputFiles('#imf',S+'bad.txt');await q.waitForFunction(()=>document.querySelector('#bk').textContent.includes('불러올 수 없습니다'));ck('bad file refused',Object.keys(await q.evaluate(()=>JSON.parse(localStorage.getItem('hanja-g8-v1')).c)).length===4);
await q.screenshot({path:S+'p-foot.png',fullPage:true});
// broken deployment: page changed, sw.js lists another hash -> old copy keeps working
const sw=fs.readFileSync(W+'sw.js','utf8'),old=fs.readFileSync(W+'index.html','utf8'),h=s=>crypto.createHash('sha256').update(s).digest('hex'),nw=old.replace('<h1>급수한자 학습장</h1>','<h1>새 버전</h1>');
fs.writeFileSync(W+'sw.js',sw.replace(h(old),'0'.repeat(64)));await q.evaluate(async()=>{const r=await navigator.serviceWorker.getRegistration();await r.update()}).catch(()=>{});await q.waitForTimeout(800);await q.reload();await q.waitForSelector('.hun');await q.evaluate(()=>document.querySelector('#tell').close());ck('half upload ignored',(await q.textContent('h1'))==='급수한자 학습장');
// real update
hits=[];fs.writeFileSync(W+'index.html',nw);fs.writeFileSync(W+'sw.js',sw.replace(h(old),h(nw)));await q.evaluate(async()=>{const r=await navigator.serviceWorker.getRegistration();await r.update()});await q.waitForFunction(()=>document.querySelector('#bar').textContent.includes('새 버전'));
await Promise.all([q.waitForNavigation(),q.click('#bar button')]);await q.waitForSelector('.hun');await q.evaluate(()=>document.querySelector('#tell').close());ck('update applied',(await q.textContent('h1'))==='새 버전');ck('update fetched only changes',new Set(hits.filter(x=>x!=='sw.js')).size===1,[...new Set(hits)].join());ck('record survives update',Object.keys(await q.evaluate(()=>JSON.parse(localStorage.getItem('hanja-g8-v1')).c)).length===4);
await c2.setOffline(true);await q.reload();await q.waitForSelector('.hun');await q.evaluate(()=>document.querySelector('#tell').close());ck('offline after update',(await q.textContent('h1'))==='새 버전');
ck('one cached copy per file',await q.evaluate(async()=>{const k=(await(await caches.open('hanja-files')).keys()).map(r=>r.url.split('?')[0]);return k.length===new Set(k).size&&k.length}),'');
// phone hints
for(const [n,ua,t] of [['kakao','Mozilla/5.0 (Linux; Android 14) Chrome/130 Mobile KAKAOTALK 11.0','다른 브라우저'],['kakao iphone','Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148 KAKAOTALK 11.0','오른쪽 아래 공유 버튼에서 "Safari로 열기"'],['iphone','Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) Version/18.0 Mobile Safari/604.1','공유 버튼']]){const [k,z]=await mk({userAgent:ua});await z.goto(U);await z.waitForSelector('.hun');ck(n+' hint',(await z.textContent('#bar')).includes(t));if(n==='kakao iphone')await z.screenshot({path:S+'kakao.png'});await k.close()}
console.log('ERR',er.length?er:'none');await b.close();srv.close()})().catch(e=>{console.log('ERR',er,e.message);process.exit(1)});
