# 逆向き: こちらでは休みなのに、印刷譜に玉がある (小節,段)
import os,json; os.environ['LAYN']='x'
from cmpp import *
import nin4
from ninfix4 import apply
R=apply(); G=json.load(open('sc/nin_4_geo.json')); E=defaultdict(set)
for n in R.ev: E[n.bar.no,nin4.staff4(n.v,nin4.names(n.bar.no))].add(n.t)
out=[];C=defaultdict(list)
for a,z,lo,hi,L in nin4.LAY:
    N=L.split(); T={(s.page,round(g.t)):g for s in load('nin',a,z,len(N)) for g in s.G}
    for b in range(lo,hi+1):
        p,l,r,t,sp=G[str(b)]
        for i,s in enumerate(N):
            H=[h for h in T[p,round(t[i])].H if l+.8*sp<h[0]<r-.5*sp and h[3]>float(os.environ.get('Q','.975')) and -7<=h[1]<=15]
            xs=[]
            for h in sorted(H):
                if not xs or h[0]-xs[-1]>1.0*sp: xs.append(h[0])
            k=len(E.get((b,s),()))
            if s in('Tim','Tri','Cym','BD','CB'): C[s].append((b,k,len(xs)))
            elif k==0 and (len(xs)>1 or xs and abs((xs[0]-l)/(r-l)-.5)>.17) and not(len({h[1] for h in H})==1 and H[0][1] in(5,6) and len(xs)==1): out.append((b,s))
            elif len(xs)>k and k<=12: C['多い'].append((b,s,k,len(xs)))
print('休みなのに玉',len(out),out[:80]); print('多い',len(C['多い']),C['多い'][:60])
for s in('Tim','Tri','Cym','BD','CB'): print(s,'違う',[x for x in C[s] if x[1]!=x[2]][:70])
json.dump(out,open('ninimg/rest.json','w')); json.dump([x[:2] for x in C['多い']],open('ninimg/more.json','w'))
