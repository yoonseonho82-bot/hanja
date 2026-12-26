"""busu.txt -> ../site/busu.json (radical cards) and busu-s.json (strokes). Usage: busu.py <dictionary.txt of github.com/skishore/makemeahanzi>. Needs source/vendor (setup.sh) and the level files in ../site."""
import json,os,re,sys,unicodedata as U
N=lambda s:U.normalize('NFKC',s);S='../site/';V='../vendor/hanzi-writer-data-2.0.1/package/'
L="g8 g72 g7 g62 g6 g52 g5 g42 g4 g32 g3 g2".split();A={};K={}
for l in L:
    for h in json.load(open(S+l+'.json')):A[h['c']]=(l,h)
    for h in json.load(open(S+l+'-s.json')):K[h['c']]=h
D={}
for x in open(sys.argv[1]):
    d=json.loads(x);D[d['character']]=d['radical']
raw=lambda c:json.load(open(V+c+'.json')) if os.path.exists(V+c+'.json') else None
ALT={}
for p in '艸艹 水氵 水氺 竹⺮ 辵辶 攴攵 火灬 肉⺼ 示礻 人亻 糸糹 玉王 刀刂 邑阝 阜阝 金釒 犬犭 心忄 心⺗ 手扌 网罒 食飠 衣衤 襾覀 卩㔾 乙乚 巛川 爪爫 老耂 虍虎 戶户 冫⺀ 靑青 八丷 卜⺊'.split():ALT.setdefault(p[0],set()).add(p[1])
# strokes of the radical inside a character, only where the source names the same radical
def rad(c):
    if c in '袁號':return None  # the source marks more than the radical
    j=raw(N(c));r=N(A[c][1]['r'])
    if not j or 'radStrokes' not in j or K.get(c,{}).get('k') or K.get(c,{}).get('g')!=j['strokes']:return None
    q=D.get(N(c));q=N(q) if q and ord(q)>0x3400 else q
    if q==r or q in ALT.get(r,()):return j['radStrokes']
# what an example shows: its brush strokes and which of them are the radical (阝 is written first on the left, last on the right)
def show(c):
    j=raw(N(c));r=N(A[c][1]['r']);n=len(j['strokes']) if j else 0
    if r in '阜邑' and n>3:return j['strokes'],[0,1] if r=='阜' else [n-2,n-1]
    q=rad(c)
    return q and (j['strokes'],q)
T={};P=[];G=0;err=[];names={};use=set()
for x in open('busu.txt'):
    x=x.strip()
    if x.startswith('#'):G+=x[2:] in('기초','기본','도전');continue
    if x[0]=='=':
        for y in x[1:].split(','):names[y[0]]=y[2:]
        continue
    c,name,k,e,m,f,ex=x.split('|');a,b=ex.split('/') if '/' in ex else (ex,'')
    def real(z):  # the grade list has some characters under a second code
        for y in A:
            if N(y)==z:return y
        err.append(c+': 없는 글자 '+z)
    a=[real(z) for z in a];b=[real(z) for z in b]
    for z in a+b:
        if N(A[z][1]['r'])!=c:err.append(c+'가 부수가 아님 '+z)
        if not show(z):err.append(c+' 획 구분 없음 '+z)
        use.add(z)
    j=raw(c);o=dict(c='부'+c,v=c,h=[name.rsplit(' ',1)],g3=G,e=e,m=m,f=[y.split(':') for y in f.split(';')] if f else [],x=[[z,' '.join(A[z][1]['h'][0])] for z in a+b],z=len(a),s=len(j['strokes']) if j else 0,n=len(j['strokes']) if j else 0,cnt=sum(N(h['r'])==c for _,h in A.values()))
    if k!='-':o['k']=k
    P.append(o);T['부'+c]=j;names[c]=name
    if not j:err.append(c+' 부수 획 없음')
R={}
for c,(l,h) in A.items():R.setdefault(N(h['r']),[]).append(c)
miss=[r for r in R if r not in names];extra=[r for r in names if r not in R]
b36='0123456789abcdefghijklmnopqrstuvwxyz'
M={c:''.join(b36[i] for i in q) for c in A if (q:=rad(c))}
print([sum(p['g3']==g for p in P) for g in(1,2,3)],'찾아보기',len(names)-len(P),'이름 없음',miss,'남는 이름',extra,'획 구분',len(M),'/',len(A));print('\n'.join(err))
if miss or extra or len(P)!=90:sys.exit(1)
json.dump(dict(p=P,o=[dict(v=r,h=names[r],x=[[z,' '.join(A[z][1]['h'][0])] for z in R[r][:6]]) for r in names if not any(p['v']==r for p in P)],r=M),open(S+'busu.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(dict(p=[dict(c=c,g=j['strokes'],l=['M'+'L'.join(f'{a} {b}' for a,b in q) for q in j['medians']]) for c,j in T.items() if j],x={c:[g,''.join(b36[i] for i in q)] for c in sorted(use) for g,q in [show(c)]}),open(S+'busu-s.json','w'),ensure_ascii=False,separators=(',',':'))
print(os.path.getsize(S+'busu.json')//1024,'KB',os.path.getsize(S+'busu-s.json')//1024,'KB')
