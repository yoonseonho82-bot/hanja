import sys,random
B=[]
for l in open(f'chunks/{sys.argv[1]}.txt').read().split('\n'):
    if not l.strip() or l[0]=='#': continue
    if l[0]=='@': B.append([l])
    else: B[-1].append(l)
if len(sys.argv)>4 or sys.argv[2]=='few': S=[b for b in B if len(b)<4]
else: random.seed(int(sys.argv[2])); S=random.sample(B,int(sys.argv[3]))
for b in S: print('\n'.join(b))
