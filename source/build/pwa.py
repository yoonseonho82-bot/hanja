"""site/ -> pwa/ : installable, offline copy of the app. Run after patch.py."""
import json,re,hashlib,shutil,subprocess,pathlib,glob
R=pathlib.Path(__file__).resolve().parent.parent;S=R/'site';O=R/'pwa';F=R/'vendor/fonts';P=R/'pwa-src'
shutil.rmtree(O,ignore_errors=True);O.mkdir();(O/'fonts').mkdir();(O/'licenses').mkdir()
s=(S/'index.html').read_text()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
s=re.sub(r'<meta name="claude:search"[^>]*>\n','',s)
s=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>\n','',s)
r('content="width=device-width,initial-scale=1">','''content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<meta name="theme-color" media="(prefers-color-scheme:light)" content="#ffffff"><meta name="theme-color" media="(prefers-color-scheme:dark)" content="#151211">
<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-180.png">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="한자 학습장">''')
face=''.join(f'@font-face{{font-family:"{n}";font-weight:{w};font-display:swap;src:url(fonts/{f}.woff2) format("woff2")}}' for n,w,f in[('Hanja Sans',400,'sans-400'),('Hanja Sans',500,'sans-500'),('Hanja Sans',700,'sans-700'),('Hanja Serif',600,'serif-600'),('Hanja Round','400 700','round')])
r('<style>','<style>\n'+face)
s=s.replace('"IBM Plex Sans KR"','"Hanja Sans"').replace('"Noto Serif KR"','"Hanja Serif"')
r('</style>','''#bar{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;justify-content:space-between;max-width:1120px;margin:auto;padding:8px max(16px,3vw);background:var(--tint)}#bar[hidden]{display:none}#bar span{flex:1 1 12em}
@media(display-mode:standalone){#fs{display:none}}
</style>''')
r('<body>\n','<body>\n<div id="bar" role="status" hidden></div>\n')
r('<p id="sync">학습 기록은 이 브라우저에 저장됩니다.</p>','''<p id="sync">학습 기록은 이 기기에만 저장됩니다. 다른 기기로 옮기거나 따로 보관하려면 파일로 내보내세요.</p>
<div class="row" style="margin:0 0 10px"><button id="ex">기록 내보내기</button><button id="im">기록 불러오기</button><input type="file" id="imf" accept=".txt,.json,text/plain,application/json" hidden></div><p id="bk" role="status"></p>
<p id="off">모든 급수를 이 기기에 저장하는 중입니다. 잠시만 앱을 열어 두세요.</p>''')
s=re.sub(r'<a href="https://raw\.githubusercontent[^"]*">Arphic','<a href="licenses/ARPHICPL.TXT">Arphic',s)
r('CC BY-SA 3.0</a>).</p>','CC BY-SA 3.0</a>). 글꼴: <a href="licenses/OFL-plex.txt">IBM Plex Sans KR</a>, <a href="licenses/OFL-serif.txt">Noto Serif KR</a>, 주아체(<a href="licenses/OFL-jua.txt">Jua</a>)에서 필요한 글자만 뽑아 이름을 바꿔 썼습니다(SIL OFL). 설명 영상의 목소리는 사람이 아니라 기계가 만든 소리입니다(Supertonic 3).</p>')
r('</body>',(P/'extra.html').read_text()+'</body>')
assert 'fonts.googleapis' not in s
(O/'index.html').write_text(s)
for f in S.glob('*.json'):shutil.copy(f,O)
for f in S.glob('*.bin'):shutil.copy(f,O)
shutil.copytree(S/'pal',O/'pal')
for f in('ARPHICPL.TXT','OFL-plex.txt','OFL-serif.txt','OFL-jua.txt'):shutil.copy(F/f,O/'licenses')
(O/'manifest.webmanifest').write_text(json.dumps(dict(name='급수한자 학습장',short_name='한자 학습장',description='한자 급수시험 8급부터 2급까지 익히는 학습 앱',lang='ko',start_url='./',scope='./',display='standalone',background_color='#a8e0d1',theme_color='#a8e0d1',icons=[dict(src='icon-192.png',sizes='192x192',type='image/png'),dict(src='icon-512.png',sizes='512x512',type='image/png'),dict(src='icon-mask.png',sizes='512x512',type='image/png',purpose='maskable')]),ensure_ascii=False,indent=1))
# ---- fonts: only the characters the app uses, renamed (Reserved Font Name)
cs=set(map(chr,range(32,127)))|set(s)
for f in S.glob('*.json'):
    if not f.stem.endswith('-s'):cs|=set(json.dumps(json.loads(f.read_text()),ensure_ascii=False))
cs={c for c in cs if ord(c)>=32}
tag=hashlib.sha256(('jua'+''.join(sorted(cs))).encode()).hexdigest()[:12];CA=F/('cache-'+tag)
if not CA.exists():
    from fontTools.ttLib import TTFont
    from fontTools.subset import Subsetter,Options
    from fontTools.varLib import instancer
    from concurrent.futures import ProcessPoolExecutor
    CA.mkdir()
    def one(j):
        src,out,fam=j;f=TTFont(F/src)
        o=Options();o.flavor='woff2';o.hinting=False;o.name_IDs=['*'];o.notdef_outline=True
        z=Subsetter(o);z.populate(unicodes=[ord(c) for c in cs]);z.subset(f)
        if 'fvar' in f:f=instancer.instantiateVariableFont(f,{'wght':600})
        for n in f['name'].names:
            if n.nameID in(1,3,4,6,16,18,25):n.string=fam.replace(' ','') if n.nameID in(3,6,25) else fam
        f.flavor='woff2';f.save(CA/(out+'.woff2'))
        have=set(f.getBestCmap());return out,''.join(sorted(c for c in cs if ord(c) not in have))
    with ProcessPoolExecutor(4) as ex:
        for n,m in ex.map(one,[('plex-Regular.ttf','sans-400','Hanja Sans'),('plex-Medium.ttf','sans-500','Hanja Sans'),('plex-Bold.ttf','sans-700','Hanja Sans'),('serif.ttf','serif-600','Hanja Serif'),('jua.ttf','round','Hanja Round')]):print(n,'missing',len(m),m[:60])
for f in CA.glob('*.woff2'):shutil.copy(f,O/'fonts')
subprocess.run(['node',str(R/'build/icon.js')],check=True)
V={str(f.relative_to(O)):hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(O.rglob('*')) if f.is_file()}
w=(P/'sw.js').read_text();assert w.count('/*FILES*/{}')==1
(O/'sw.js').write_text(w.replace('/*FILES*/{}',json.dumps(V,indent=0)))
(O/'.nojekyll').write_text('')
print(len(V),'files',round(sum(f.stat().st_size for f in O.rglob('*') if f.is_file())/1e6,1),'MB')
