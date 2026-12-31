# 2つの版で違う音を、印刷譜の玉の位置で判定する: ninarb.py 楽章 最初のページ 最後のページ 段,…
import sys,json; import nin1; from nin1 import *; import cmpp
from cmpp import BOT,CL
def notes(R):
    D=defaultdict(dict)
    for n in R.ev: D[n.bar.no,n.v].setdefault((n.t-n.bar.t,n.m),n)
    return D
if __name__=='__main__':
    k,a,z,names=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4].split(',')
    if k==4:
        import nin4; from nin4 import staff4; NB_=nin4.names
    else: NB_=lambda b:names; staff4=lambda v,N:staff(v)
    A,B=rd(1,k),rd(2,k); a_,b_=notes(A),notes(B); G=json.load(open(f'sc/nin_{k}_geo.json')); SY={(s.page,round(g.t)):(s,g) for l in (nin4.LAY if k==4 else [(a,z,0,0,' '.join(names))]) for s in cmpp.load('nin',l[0],l[1],len(l[4].split())) for g in s.G}
    NM='C Db D Eb E F Gb G Ab A Bb B'.split(); nm=lambda m:NM[m%12]+str(m//12-1); out=[]
    for q in sorted(set(a_)|set(b_)):
        x,y=a_.get(q,{}),b_.get(q,{}); px={t for t in x}-set(y); py=set(y)-set(x)
        if not px and not py: continue
        g=G[str(q[0])]; page,l,r,tops,sp=g; names=NB_(q[0]); sf_=staff4(q[1],names)
        if sf_ not in names: out.append((q,page,'段なし '+str(len(px)),'段なし '+str(len(py)))); continue
        i=names.index(sf_); s,st=SY[page,round(tops[i])]
        P_=[h for h in st.RW if l-.3*sp<h[0]<r-.2*sp]
        allx=[n for n in A.ev if n.bar.no==q[0]]; lo=min([n.x for n in allx]+[1e9])
        def look(n):
            L=[m.x for m in (A if n in x.values() else B).ev if m.bar.no==q[0]]; lo=min(L); f=(n.x-lo)/max(n.bar.x1-lo,1); e=n.h.let[1]*7+n.h.let[0]; H=[min([h[0] for h in P_] or [l])]; lo2=H[0]
            best=None
            for c in CL(names[i]):
                for o in(0,7,-7):
                    w=[h for h in P_ if h[1]==e-BOT[c]+o and abs((h[0]-lo2)/max(r-lo2,1)-f)<.1]
                    if w and (best is None or (c==CL(names[i])[0] and o==0)): best=(c,o)
            return '○' if best==(CL(names[i])[0],0) else '△' if best else '×'
        f=lambda S,D:' '.join(f'{t}:{nm(m)}{look(D[t,m])}' for t,m in sorted(S))
        ex=[(t,m,str(x[t,m].d),str(y[t,m].d)) for t,m in set(x)&set(y) if x[t,m].d!=y[t,m].d]
        out.append((q,page,f(px,x),f(py,y)))
    json.dump([[list(q),p,u,v] for q,p,u,v in out],open(f'ninimg/arb{k}.json','w'),ensure_ascii=False)
    for q,p,u,v in out: print(q[0],q[1],f'p{p}','|1:',u[:130],'|2:',v[:130])
    print('違う',len(out))
