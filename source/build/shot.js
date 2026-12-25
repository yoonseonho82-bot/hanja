const {chromium}=require('playwright'),http=require('http'),fs=require('fs');const S=require('./out.js');
(async()=>{const srv=http.createServer((q,r)=>{const f=q.url.split('?')[0]==='/'?'index.html':q.url.slice(1);try{r.setHeader('content-type',f.endsWith('json')?'application/json':'text/html; charset=utf-8');r.end(fs.readFileSync(__dirname+'/../'+(process.env.APP||'site')+'/'+f))}catch{r.statusCode=404;r.end()}}).listen(0);
const b=await chromium.launch(),p=await b.newPage({viewport:{width:390,height:844}});await p.goto('http://localhost:'+srv.address().port+'/');await p.waitForSelector('.hun');
console.log(await p.$$eval('#lv option',x=>x.map(y=>y.textContent)));
for(const [lv,c] of [['g2','璟'],['g2','嬅'],['g2','馮']]){await p.selectOption('#lv',lv);await p.waitForFunction(v=>!document.querySelector('#lv').disabled&&document.querySelector('#lv').value===v,lv);await p.click('nav a[href="#list"]');await p.waitForSelector('.grid');await p.evaluate(c=>document.querySelector(`[data-c="${c}"]`).click(),c);await p.waitForSelector('.hun');await p.screenshot({path:S+'x-'+lv+c.codePointAt(0)+'.png'});await p.click('#bk')}
await b.close();srv.close()})()
