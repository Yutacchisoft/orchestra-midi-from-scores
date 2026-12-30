# 移調の取り違え検査: 各パートを半音ずつずらし、ほかのパートと響きが一番合うのがずらさない時か
from pms import *
d=sys.argv[1]
for k in map(int,sys.argv[2:]):
    R=perform(movements(P+f'dl_{d}/s.pdf')[k-1]); D=('Tri','Cym','BD','Dr'); ev=[n for n in R.ev if n.part not in D]; g=defaultdict(lambda:defaultdict(set)); st=Q(1,2)
    for n in ev:
        a=n.t
        while a<n.t+n.d: g[int(a/st)][n.uid].add(n.m%12); a=(int(a/st)+1)*st
    out=[]
    for u in sorted({n.uid for n in ev}):
        sc=[]
        for sh in range(-6,6):
            z=c=0
            for t,q in g.items():
                if u in q:
                    o=Counter(x for v,s in q.items() if v[0]!=u[0] for x in s); T=sum(o.values())
                    if T:
                        for x in q[u]: z+=o[(x+sh)%12]/T; c+=1
            sc.append(z/max(c,1))
        b=max(range(12),key=lambda i:sc[i])-6; r=sorted(sc)[-2] if b==0 else max(sc); out.append((u[0]+str(u[1]),b,round(sc[6],2),round(r,2)))
    print(k,'ずれの疑い',[o for o in out if o[1]!=0],'全体',[(o[0],o[2],o[3]) for o in out])
