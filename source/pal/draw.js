// draws every pose of the three characters into img/ (webp, transparent). Needs vendor/fonts.
const {chromium}=require('playwright'),fs=require('fs'),cp=require('child_process'),D=__dirname+'/';
const P={brush:['open','smile','one','brush'],joy:['smile','open','up','',{jump:1}],hmm:['up','flat','down','q'],ok:['open','smile','one']};
const X={meok:{stamp:['smile','smile','one','stamp'],p2:['smile','smile','down','scarf'],p3:['open','smile','down','gat']},beom:{stamp:['smile','smile','side','stamp'],p2:['smile','open','down','cape'],p3:['open','smile','down','tag']},gom:{stamp:['smile','smile','side','stamp'],p2:['smile','smile','down','book'],p3:['open','smile','down','hat']}};
(async()=>{const b=await chromium.launch(),t=D+'tmp.html';fs.mkdirSync(D+'img',{recursive:true});
for(const n in X){const M=require('./'+n+'.js');for(const [k,a] of Object.entries({...P,...X[n]})){
 fs.writeFileSync(t,`<meta charset=utf-8><style>@font-face{font-family:J;src:url(../vendor/fonts/jua.ttf)}@font-face{font-family:S;font-weight:600;src:url(../vendor/fonts/serif.ttf)}body{margin:0;padding:60px;width:440px}svg{width:440px;display:block;overflow:visible}</style>`+M(...a));
 const p=await b.newPage({viewport:{width:560,height:640}});await p.goto('file://'+t);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:D+'img/'+n+'-'+k+'.png',omitBackground:true});await p.close()}}
await b.close();fs.unlinkSync(t);
// one frame per character, so a change of pose does not move it
cp.execFileSync('python3',['-c',`
from PIL import Image;import glob,os,sys
os.chdir(sys.argv[1])
for n in('meok','beom','gom'):
    fs=glob.glob(n+'-*.png');im=[Image.open(f) for f in fs];b=[i.getbbox() for i in im]
    x0=min(v[0] for v in b);y0=min(v[1] for v in b);x1=max(v[2] for v in b);y1=max(v[3] for v in b)
    c=280;h=max(c-x0,x1-c)
    for f,i in zip(fs,im):
        i=i.crop((c-h,y0,c+h,y1));i.thumbnail((400,400));i.save(f[:-3]+'webp',quality=86,method=6);os.remove(f)
    print(n,i.size)
`,D+'img'],{stdio:'inherit'})})()
