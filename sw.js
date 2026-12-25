// Every file is kept on the device. V maps each file to its SHA-256, so an update downloads only what changed.
const V={
"fonts/sans-400.woff2": "c8df4002a96d44cd87a120965bebfc667f0cdb7caa6ce9a6ac692acec8790a37",
"fonts/sans-500.woff2": "8539980220b8a0c1fb44f0f66d81c5d006e140d216e12816a35e78d1e3f7726a",
"fonts/sans-700.woff2": "deeb3338e9fe76214d02954b65bf1f3891ffc00b3cdd54e15e26a2850484af8d",
"fonts/serif-600.woff2": "73002a8c91be3ad44046886a522aecd19cabbc47a0ffd8399b5272f7a949ef38",
"g2-s.json": "8e9fd0c2d2cd91b9d7e568ec8ef2d06c8f7b45ca4529e813bd50a76356ffd849",
"g2.json": "ebd92c83c3872a30bd97e064ab06f38de14936b4f84d52adda38106159a01a3c",
"g3-s.json": "ad3f8ac3e2389d4ce54ab8eb932bc9391c0c37687bddd2b6778675c456c5369d",
"g3.json": "2ee0aaf98d7925466bec06e05fb2dc7c5f55abeb7a65c5dcdfb6e9c4409ceae9",
"g32-s.json": "fad368a13e38b1c41629ddbfbff4e524f05871fd73959d223db2f07f6b98ac7f",
"g32.json": "c1a1d64f332baf47d722af9b53cb5fb306a8a13689263ce01e067234e89cc6af",
"g4-s.json": "870466f0443f1528a3f9398db52aa3b245dc8a97115d735b3350d50cba4795cf",
"g4.json": "00931c43be05a47eecb11c1daefacf956af29a1af2dab57a318695b7e29f6a95",
"g42-s.json": "681a7775653910d58738ba33ec04804f429d92ed4978821da65774009d9c8412",
"g42.json": "ebbb3e753a9f0775b14d34ae291a1d36e79ca6142704aad317c155385bac039b",
"g5-s.json": "babded240ed1d485aa5dca2a0ca990545d3e67f05df02d92327156a864ad1f26",
"g5.json": "316df964837f3f35a39a470b03a07362f6c2c8fc4598fcd8810f63466b544ee6",
"g52-s.json": "ce99ad7db8d7e071f1a8fe0831acf51fac7b152715e99fd03744acc2dbf3a779",
"g52.json": "407fd8c0bf1b7e8825988c585b32f879d58b7229ef6a363ffe227fe6f15a7465",
"g6-s.json": "a66e1b9cfedb812d964288b75f98ccecda6c54e87d432db8f5518350ab0a81b8",
"g6.json": "c09eb59050bbb253945049aa17fc48d068e98164c992b3e6dc28ecea06ececae",
"g62-s.json": "116597d69140201a6d722b77eb4938ba4d5efd2f102c802166a288456fbd041c",
"g62.json": "3b3febb1fc34592abc141cdeb94fbcc769281cc9f783446f9ff936627685ec30",
"g7-s.json": "aa37ca9e2b0fa4c9b2594bc5b6e519eefc61a1e17f33be086bed8ec8a64c5c01",
"g7.json": "29b15aee6319b28e290b77a19475a6caaa88a3bdf1f8f89c847247ebc708c70c",
"g72-s.json": "216cb7b3fe17fd97af0ee4705873e6bdb9a60d51bc31adfd8098f778da40ad23",
"g72.json": "3650d5239a1a973b349335ea45f94e28afac47628fb6dd69ad97dd193c3712df",
"g8-s.json": "0f62761bc7a1f2c6949ab29276e08bbbacbd5a1d67169c8aac2a4206322580ef",
"g8.json": "6893878bf6bac6280642bffb0936e9a745d1bba2f3fccde812a162d06611c7a4",
"icon-180.png": "7992c12ef23d3e45925b90a1b86f0c58108c5774edf4ca7d2767f8a9010835d5",
"icon-192.png": "cefda9e2e78cb37dfa072fac623f3f43dd60e601fc2d3de1f90fc1f1759c7b5d",
"icon-512.png": "02877c0cf4904068c7237fb46f10866628d5519aca455b91ab474cc2a4b6474e",
"icon-mask.png": "813a539efe877f37015bafa9614cb65047c747d01f906a3d2d3a2a163caa4c68",
"index.html": "6bcebeee9cf235df211d8ae5e6768461f5ed662820f03999e2a5fd532878f21f",
"licenses/ARPHICPL.TXT": "5590533436c70f10f2f524ee61456238c290175c6662fbe1c700b5f038a6d328",
"licenses/OFL-plex.txt": "7e6b2818edbd8f6a01ae80641cc8f16a51080d08fb4e532be3a0b6f74adb07da",
"licenses/OFL-serif.txt": "5e0da210fb04058a8c0087985d2d456b931c2579811a49655721d3cf0c36b6d6",
"manifest.webmanifest": "7798e7ac3b8d80b3153e1e30302d003bb286c3c12383ae31349d01eefa23898b"
};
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
