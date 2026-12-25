# words.py 漢字... : 공개 한자어 목록에서 그 글자가 든 단어(2~5자, 급수표 한자만). 가나다순
import sys,csv,unicodedata as U
import os.path as _p;B=_p.dirname(_p.dirname(_p.abspath(__file__)))+'/'
L={}
O=['8급','7급Ⅱ','7급','6급Ⅱ','6급','5급Ⅱ','5급','4급Ⅱ','4급','3급Ⅱ','3급','2급']
for r in csv.DictReader(open(B+'vendor/grade/hanja.csv')): L.setdefault(U.normalize('NFKC',r['hanja']),r['level'])
W=[l.rstrip().split(':')[:2] for l in open(B+'vendor/dict/hanja.txt') if l[0]!='#' and ':' in l]
for c in ''.join(sys.argv[1:]):
    a=[w+h+('' if all(L[x] in O for x in w) else '*') for h,w in W if c in w and 2<=len(w)<=5 and all(x in L for x in w)]
    print('##',c,len(a),' '.join(a[:150]))
