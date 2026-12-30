# 楽器どうしの半音の食い違いと、小節ごとの時間を調べる
import json,zlib,sys
from collections import defaultdict,Counter
J=json.loads(zlib.decompress(open(sys.argv[1],'rb').read())); U=1920; N=J['notes']; NN='C Db D Eb E F Gb G Ab A Bb B'.split()
bars=[];t=0;m=J['meter']+[[J['length'],0]]
for (a,l),(z,_) in zip(m,m[1:]):
    x=a
    while x<z-1: bars.append(x); x+=l*U//2
print('小節',len(bars)); tp=J['tempo']+[[J['length'],0]]
def sec(x):
    s=0
    for (a,q),(z,_) in zip(tp,tp[1:]):
        if x<=a: break
        s+=(min(z,x)-a)/U*60/q
    return s
import bisect
O=json.load(open('tch_src.json'))
if len(sys.argv)>2:
    for k in(1,25,49,78,108,184,218,260,267,292,346,388,412,443,471,491,538,598,606,660): i=O.index(k); print(k,i+1,'%d:%02d'%divmod(sec(bars[i]),60))
G=defaultdict(list)
for t,d,p,k,v in N:
    if d>=U*.3: G[bisect.bisect_right(bars,t)-1].append((t,t+d,p,k))
o=[]
for b,L in G.items():
    ev=sorted({x[0] for x in L}); bad=Counter()
    for t in ev:
        S=[x for x in L if x[0]<=t<x[1]-U*.15]; pc=defaultdict(set)
        for a,z,p,k in S: pc[k%12].add(p)
        for c in pc:
            e=(c+1)%12
            if e in pc:
                x,y=pc[c],pc[e]
                if len(x)+len(y)>=3 and min(len(x),len(y))==1: bad[(NN[c],'/'.join(sorted(x)) if len(x)<4 else len(x),NN[e],'/'.join(sorted(y)) if len(y)<4 else len(y))]+=1
    for k,n in bad.items(): o.append((O[b],n)+k)
for x in sorted(o,key=str): print(*x)
