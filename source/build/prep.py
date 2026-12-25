import csv,json,math,re,subprocess,os,ast,sys,unicodedata as U
from concurrent.futures import ThreadPoolExecutor
import os.path as _p;B=_p.dirname(_p.dirname(_p.abspath(__file__)))+'/'
R=[(U.normalize('NFKC',r['hanja']),r) for r in csv.DictReader(open(B+'vendor/grade/hanja.csv'))]
for lv in sys.argv[1:]:
    X=[(c,r) for c,r in R if r['level']==lv]; print('##',lv,len(X))
    def get(x):
        h='%05x'%ord(x[0]);f=B+f'vendor/kvg/{h}.svg'
        if not os.path.exists(f): subprocess.run(['curl','-sfL','-o',f,f'https://raw.githubusercontent.com/KanjiVG/kanjivg/master/kanji/{h}.svg'])
    with ThreadPoolExecutor(8) as e:list(e.map(get,X))
    print(' '.join(c+'/'.join('·'.join(m[0])+m[1][0] for m in ast.literal_eval(r['meaning'])) for c,r in X))
    for c,r in X:
        n=int(r['total_strokes']);f=B+f'vendor/kvg/{ord(c):05x}.svg';p=B+f'vendor/hanzi-writer-data-2.0.1/package/{c}.json';m=[]
        P=re.findall(r'<path id="[^"]*-s\d+"[^>]*? d="([^"]+)"',open(f).read()) if os.path.exists(f) else None
        J=json.load(open(p))['medians'] if os.path.exists(p) else None
        if P is None or len(P)!=n:m.append(f'kvg {P and len(P)}/{n}')
        if J is None or len(J)!=n:m.append(f'hw {J and len(J)}/{n}')
        if P and J and len(P)==len(J):
            st=[tuple(map(float,re.match(r'[Mm]\s*([-\d.]+)[ ,]*([-\d.]+)',d).groups())) for d in P]
            H=[(a[0][0]*109/1024,(900-a[0][1])*109/1024) for a in J]
            bad=[i+1 for i,s in enumerate(st) if min(range(len(J)),key=lambda j:math.dist(s,H[j]))!=i and math.dist(s,H[i])>18]
            if bad:m.append(f'order {bad}')
        if m:print(' ',c,m)
