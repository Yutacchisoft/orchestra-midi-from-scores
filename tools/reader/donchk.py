# 書き起こしの読み違い探し: 同じ瞬間に、2段以上が弾いている音と半音でぶつかり、ほかのどの段にも無い音を出している段
from donp import parse
from fractions import Fraction as Q
from collections import defaultdict
NN=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
M={}
for pg,n0,bl,rows in parse():
    for i,l in enumerate(bl): M[n0+i]=[(nm,row[0][0],vs[i][1],vs[i][2]) for row in rows for nm,vs in row]
M={b:[(q,m,N,d) for q,m,N,d in v if q not in('Sz','GT','Tri')] for b,v in M.items()}
L=0; f=lambda n:NN[n%12]+str(n//12-1)
R=defaultdict(list)
for b in sorted(M):
    ev=[(n[0],n[0]+n[1],{z[1] for z in n[2]},nm) for nm,_,N,d in M[b] for n in N if n[2] and nm!='Pk']
    ts=sorted({e[0] for e in ev})
    for t in ts:
        on=[e for e in ev if e[0]<=t<e[1]]
        pc=defaultdict(set)
        for e in on:
            for p in e[2]: pc[p%12].add(e[3])
        for e in on:
            for p in e[2]:
                if len(pc[p%12])==1 and max(len(pc[(p+1)%12]-{e[3]}),len(pc[(p-1)%12]-{e[3]}))>=2 and e[1]-e[0]>=1: R[b].append((str(t),e[3],f(p),{NN[k]:len(v) for k,v in sorted(pc.items())}))
for b,v in R.items():
    seen=set()
    for x in v:
        if x[1:3] in seen: continue
        seen.add(x[1:3]); print(b,*x)
