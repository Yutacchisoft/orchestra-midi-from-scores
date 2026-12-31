# moself.py : 同じ形の小節どうしを比べ、数音だけ違う所を出す
from mofix import *
R=fixed()[0]; S=defaultdict(set)
for n in R.ev: S[n.bar.no,n.part].add((n.t-n.bar.t,n.m,n.d))
out=[]
for p in sorted({k[1] for k in S}):
    bs=[b for b in range(1,428) if (b,p) in S]
    for i,a in enumerate(bs):
        for b in bs[i+1:]:
            x,y=S[a,p],S[b,p]; d=x^y
            if d and len(d)<=4 and len(x&y)>=max(3,2*len(d)): out.append((p,a,b,sorted((str(t),m,str(q)) for t,m,q in x-y),sorted((str(t),m,str(q)) for t,m,q in y-x)))
# 同じ小節に対して「ぴったり同じ」仲間が多いほうを正しいと見る
eq=Counter()
for p in {k[1] for k in S}:
    c=Counter(frozenset(S[b,p]) for b in range(1,428) if (b,p) in S)
    for b in range(1,428):
        if (b,p) in S: eq[p,b]=c[frozenset(S[b,p])]
seen=set()
for p,a,b,x,y in out:
    k=(p,tuple(x),tuple(y))
    if k in seen: continue
    seen.add(k)
    if len(x)<=2 and len(y)<=2 and b-a!=1: print(p,a,b,x,y,'仲間',eq[p,a],eq[p,b])
