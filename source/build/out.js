// screenshots and temporary files of the tests
const p=require('path').join(require('os').tmpdir(),'hanja-test')+'/';require('fs').mkdirSync(p,{recursive:true});module.exports=p;
// the friend picker opens on first use: tests start with a choice made (PAL=none|meok|beom|gom, PAL=ask leaves it open)
const {chromium}=require('playwright'),L=chromium.launch.bind(chromium),k=process.env.PAL||'none';
chromium.launch=async o=>{const b=await L(o),set=x=>x.addInitScript(([k,h])=>{try{if(!h)localStorage.setItem('hanja-busu-hi','1');if(k!=='ask')localStorage.getItem('hanja-pal')??localStorage.setItem('hanja-pal',k)}catch{}},[k,process.env.HINT]);
 for(const m of ['newContext','newPage']){const f=b[m].bind(b);b[m]=async o=>{const x=await f(o);await set(x);return x}}return b};
