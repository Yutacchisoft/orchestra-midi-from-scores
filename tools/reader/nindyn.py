# 2つの版の強弱の記号を声部ごとに比べる。nindyn.py
import sys; from nin1 import *
from tomidi import snapdyn
K=int(sys.argv[1]) if len(sys.argv)>1 else 1; A,B=rd(1,K),rd(2,K)
def tab(R):
    snapdyn(R); u={x:v for v,x in R.uid.items()}; o=defaultdict(list)
    for x,L in R.dyn.items():
        for t,k in L:
            b=next(b for b in R.B if b.t<=t<b.t+b.len or b is R.B[-1]); o[b.no,u[x]].append((t-b.t,k))
    return {k:sorted(v) for k,v in o.items()}
a,b=tab(A),tab(B); c=Counter(); W=defaultdict(list)
for k in sorted(set(a)|set(b)):
    x,y=a.get(k,[]),b.get(k,[])
    if [q[1] for q in x]!=[q[1] for q in y]: W[k[0],' '.join(f'{t}:{d}' for t,d in x),' '.join(f'{t}:{d}' for t,d in y)].append(k[1])
    elif any(abs(p[0]-q[0])>Q(1,2) for p,q in zip(x,y)): W[k[0],' '.join(f'{t}:{d}' for t,d in x),' '.join(f'{t}:{d}' for t,d in y)].append(k[1])
print('記号',sum(map(len,a.values())),sum(map(len,b.values())),'違う',len(W))
for (n,x,y),v in sorted(W.items()): print(n,'1[',x,'] 2[',y,']',','.join(v))
def hr(R):
    u={x:v for v,x in R.uid.items()}; no=lambda t:next((b.no+float((t-b.t)/b.len) for b in R.B if b.t<=t<b.t+b.len),R.B[-1].no+1)
    return {(u[q],s,round(no(p),1),round(no(e),1)) for q,p,e,s in R.hair if q in u}
x,y=hr(A),hr(B); print('増減',len(x),len(y))
near=lambda p,Y:any(p[:2]==q[:2] and abs(p[2]-q[2])<1.1 and abs(p[3]-q[3])<2.1 for q in Y)
for t,X,Y in(('1だけ',x,y),('2だけ',y,x)):
    G=defaultdict(list)
    for p in X:
        if not near(p,Y): G[p[1],int(p[2]),int(p[3])].append(p[0])
    print(t,len(G)); print('  '+' | '.join(f'{"<" if s>0 else ">"}{p}-{q} {",".join(sorted(v))}' for (s,p,q),v in sorted(G.items(),key=lambda z:z[0][1])))
