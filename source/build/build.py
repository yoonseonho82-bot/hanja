import math,csv,json,re,os,ast,unicodedata as U
import os.path as _p;B=_p.dirname(_p.dirname(_p.abspath(__file__)))+'/'
D={}
for r in csv.DictReader(open(B+'vendor/grade/hanja.csv')):
    c=U.normalize('NFKC',r['hanja'])
    D.setdefault(c,r)
import sys
LV=[('g8','8급'),('g72','7급Ⅱ'),('g7','7급'),('g62','6급Ⅱ'),("g6","6급"),("g52","5급Ⅱ"),("g5","5급"),("g42","4급Ⅱ"),("g4","4급"),("g32","3급Ⅱ"),("g3","3급"),("g2","2급")]
ID=sys.argv[1];NAME=dict(LV)[ID];IDX=[a for a,_ in LV].index(ID);OKL={b for _,b in LV[:IDX+1]}
G=[c for c,r in D.items() if r['level']==NAME]
def strokes(ch,n):
    p=B+f'vendor/hanzi-writer-data-2.0.1/package/{ch}.json';f=B+f'vendor/kvg/{ord(ch):05x}.svg'
    J=json.load(open(p)) if os.path.exists(p) else None
    K=re.findall(r'<path id="[^"]*-s\d+"[^>]*? d="([^"]+)"',open(f).read()) if os.path.exists(f) else None
    if ch in '敎靑淸飮窓': J=None
    if not J and not K: return dict(k=[],d=3)
    diff=0
    if J and K and len(J['strokes'])==len(K):
        st=[tuple(map(float,re.match(r'[Mm]\s*([-\d.]+)[ ,]*([-\d.]+)',d).groups())) for d in K]
        H=[(m[0][0]*109/1024,(900-m[0][1])*109/1024) for m in J['medians']]
        diff=int(any(min(range(len(H)),key=lambda j:math.dist(x,H[j]))!=i and math.dist(x,H[i])>18 for i,x in enumerate(st)))
    if J and len(J['strokes'])==n or not(K and len(K)==n) and J:
        return dict(g=J['strokes'],l=['M'+'L'.join(f'{x} {y}' for x,y in m) for m in J['medians']],d=diff if len(J['strokes'])==n else 2)
    return dict(k=K,d=diff if len(K)==n else 2)
CH=sys.argv[2] if len(sys.argv)>2 else None
if CH: G=open(B+'build/chunks/'+CH+'.list').read().split()
DU={'녀':'여','년':'연','뇨':'요','니':'이','녕':'영','념':'염','닉':'익','래':'내','로':'노','뢰':'뇌','루':'누','리':'이','림':'임','립':'입','력':'역','례':'예','락':'낙','록':'녹','량':'양','령':'영','류':'유','률':'율','륜':'윤','륭':'융','륙':'육','름':'늠','릉':'능','랑':'낭','랭':'냉','란':'난','람':'남','랍':'납','려':'여','련':'연','렬':'열','렴':'염','렵':'엽','료':'요','룡':'용','린':'인','론':'논','롱':'농'}
EXC={'數字':'숫자','不足':'부족','不正':'부정','不動':'부동','不在':'부재','木瓜':'모과','五六月':'오뉴월','六月':'유월','十月':'시월'}
def hun(c):
    return [(re.sub(r'\[.*?\]|\((姓|쪽|半)\)|\(쪽\)','','·'.join(m[0])).strip(),m[1][0]) for m in ast.literal_eval(D[c]['meaning'])]
def josa(s): # has final consonant
    return (ord(s[-1])-0xAC00)%28
out=[];cur=None;err=[]
for n,l in enumerate(open(B+('build/chunks/'+CH if CH else 'build/'+ID)+'.txt').read().strip().split('\n'),1):
    if not l.strip(): continue
    if l.startswith('#EXC '):
        k,v=l[5:].strip().split('=');EXC[k]=v;continue
    p=l.split('|')
    if len(p) not in((5,6) if l[0]=='@' else (4,)): err.append((n,'field count',l[:40]));continue
    if l[0]=='@' and p[0][1:] not in D: err.append((n,'unknown char',l[:20]));continue
    if l[0]!='@' and any(a not in D for a in p[0]): err.append((n,'hanja not in table (variant form?)',p[0]));continue
    if l[0]=='@':
        c=p[0][1:]; r=D[c]
        cur=dict(c=c,h=hun(c),r=r['radical'],s=int(r['total_strokes']),t=p[1],o=p[2],m=p[3],x=p[4],q=int(len(p)>5),w=[])
        if p[1] not in('상형','지사','회의','형성','가차'):err.append((n,p[1]))
        x=p[4]; xc=x[0]
        if xc in D:
            want=[a+' '+b for a,b in hun(xc)]
            cur['_x']=(x,want)
            if x[1:].split(':')[0].strip().split()[-1].split('·')[0] not in ''.join(b for _,b in hun(xc)):err.append((n,'confusable label',x,want))
        out.append(cur);continue
    w,rd,mean,ex=p
    if cur['c'] not in w: err.append((n,'char not in word',w))
    if ex.count('{}')!=1 or rd in ex.replace('{}',''): err.append((n,'example',ex))
    if EXC.get(w)!=rd:
        if len(w)!=len(rd): err.append((n,'len',w,rd))
        for i,(a,b) in enumerate(zip(w,rd)):
            base=[k for _,k in hun(a)]
            ok=set(base)|({DU[k] for k in base if k in DU} if i==0 else set())
            if i and a and b in'율열' and (ord(rd[i-1])-0xAC00)%28 in(0,4): ok|={DU[k] for k in base if k in'률렬'}
            if b not in ok: err.append((n,'reading',w,rd,a,ok))
    k=re.match(r'(으로|로|이|가|을|를|은|는|과|와)(?=[ .,])',ex.split('{}')[1])
    if k:
        k=k[1];f=josa(rd)
        good={'으로':f not in(0,8),'로':f in(0,8),'이':f,'을':f,'은':f,'과':f,'가':not f,'를':not f,'는':not f,'와':not f}[k]
        if not good: err.append((n,'josa',rd,ex))
    cur['w'].append([w,rd,mean,ex,' + '.join(' '.join(hun(a)[0]) for a in w),''.join(a for a in dict.fromkeys(w) if D[a]['level'] not in OKL)])
for c in out:
    if len(c['w'])!=3 and not(ID=='g2' and c['w'] and len(c['w'])<3 and any(w[0].count(c['c'])==1 for w in c['w'])): err.append((c['c'],len(c['w'])))
    c.pop('_x',None)
    z=strokes(c['c'],c['s']);c.update(z)
    if z['d'] not in(2,3) and len(z.get('g')or z['k'])!=c['s']:err.append(('st',c['c']))
if set(x['c'] for x in out)!=set(G): err.append(('set',set(G)^set(x['c'] for x in out)))
print('ERR',err or 'none'); print(len(out),sum(len(c['w']) for c in out),len({w[0] for c in out for w in c['w']}))
print('other-grade',{(w[0],w[5],D[w[5][0]]['level']) for c in out for w in c['w'] if w[5]})
DW={}
for l in open(B+'vendor/dict/hanja.txt'):
    if l[0]!='#' and ':' in l: a=l.split(':');DW.setdefault(a[1],set()).add(a[0])
if ID=='g2':
    print('not in dict',[w[0]+w[1] for c in out for w in c['w'] if w[1] not in DW.get(w[0],())])
    print('under 3 words',''.join(c['c'] for c in out if len(c['w'])<3))
if CH:
    print('chunk ok' if not err else 'FIX');sys.exit(1 if err else 0)
if ID!='g8': out.sort(key=lambda c:G.index(c['c']))
if ID=='g8':
    order='一二三四五六七八九十萬日月火水木金土山東西南北中外大小長白靑寸人父母兄弟女王民國韓軍學校敎室門先生年'
    out.sort(key=lambda c:order.index(c['c']))
os.makedirs(B+'site',exist_ok=True)
def dump(o,f): open(B+'site/'+f,'w').write('[\n'+',\n'.join(json.dumps(c,ensure_ascii=False,separators=(',',':')) for c in o)+'\n]')
sk=[]
for c in out:
    c['n']=len(c.get('g')or c.get('k')or[]); sk.append({'c':c['c'],**{k:c.pop(k) for k in 'glk' if k in c}})
dump(out,ID+'.json');dump(sk,ID+'-s.json')
print(ID,os.path.getsize(B+'site/'+ID+'.json')//1024,'KB +',os.path.getsize(B+'site/'+ID+'-s.json')//1024,'KB')
sys.exit(1 if err else 0)
