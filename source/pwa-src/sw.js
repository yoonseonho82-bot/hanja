// Every file is kept on the device. V maps each file to its SHA-256, so an update downloads only what changed.
const V=/*FILES*/{};
const C='hanja-files',key=p=>new URL(p+'?h='+V[p],registration.scope).href;
const get=async p=>{
  const r=await fetch(new URL(p,registration.scope),{cache:'no-cache'});
  if(!r.ok)throw Error(p+' '+r.status);
  const b=await r.clone().arrayBuffer(),d=await crypto.subtle.digest('SHA-256',b);
  // a half-finished upload must never replace a working copy
  if([...new Uint8Array(d)].map(x=>x.toString(16).padStart(2,'0')).join('')!==V[p])throw Error('changed '+p);
  return new Response(b,{headers:{'content-type':r.headers.get('content-type')||''}});
};
addEventListener('install',e=>e.waitUntil((async()=>{
  const c=await caches.open(C);
  await Promise.all(Object.keys(V).map(async p=>{if(!await c.match(key(p)))await c.put(key(p),await get(p))}));
})()));
addEventListener('activate',e=>e.waitUntil((async()=>{
  const c=await caches.open(C),keep=new Set(Object.keys(V).map(key));
  // other apps on the same address share this storage: touch only files of this folder
  for(const r of await c.keys())if(r.url.startsWith(registration.scope)&&!keep.has(r.url))await c.delete(r);
  await clients.claim();
})()));
addEventListener('message',e=>{if(e.data==='update')skipWaiting()});
addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||!u.href.startsWith(registration.scope))return;
  let p=decodeURIComponent((u.origin+u.pathname).slice(registration.scope.length));
  if(p==='')p='index.html';
  if(!(p in V))return;
  e.respondWith((async()=>{const c=await caches.open(C);return await c.match(key(p))||fetch(e.request)})());
});
