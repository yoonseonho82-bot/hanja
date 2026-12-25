import csv,ast,sys,unicodedata as U
D={}
for r in csv.DictReader(open(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+'/vendor/grade/hanja.csv')): D.setdefault(U.normalize('NFKC',r['hanja']),r)
for c in ' '.join(sys.argv[1:]).replace(' ',''):
    r=D.get(c); print(c, r and (r['level'],r['radical'],r['total_strokes']+'획',' / '.join('·'.join(m[0])+' '+m[1][0] for m in ast.literal_eval(r['meaning']))))
