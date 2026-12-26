// app icon: 범이 on mint. icon-mask keeps the face inside the circle that some phones cut out.
const {chromium}=require('playwright'),fs=require('fs'),R=__dirname+'/../',BG='#a8e0d1'; // the tail is left out: it would be cut off at the edge
const art=require(R+'pal/beom.js')('open','smile','down').replace(/<ellipse[^>]*fill="#0002"\/>/,'').replace(/<path d="M66 190[\s\S]*?(?=<ellipse cx="80")/,'');
if(art.includes('M66 190'))throw Error('tail');
(async()=>{const b=await chromium.launch();
await Promise.all([['icon-192',192,1],['icon-512',512,1],['icon-180',180,1],['icon-mask',512,.76]].map(async([n,s,k])=>{const p=await b.newPage({viewport:{width:s,height:s}});
await p.setContent(`<body style="margin:0;background:${BG};overflow:hidden"><div style="position:absolute;width:512px;height:512px;transform-origin:0 0;transform:scale(${s/512}) translate(${256*(1-k)}px,${k<1?66:0}px) scale(${k})"><div style="position:absolute;left:-62px;top:-20px;width:640px">${art}</div></div>`);
await p.screenshot({path:R+'pwa/'+n+'.png'})}));await b.close()})();
