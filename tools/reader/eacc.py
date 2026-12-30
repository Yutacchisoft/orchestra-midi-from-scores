# 同じ小節・同じ高さで、前に付いた臨時記号の効き目を書き忘れている所（記号なしの音が前と違う高さ）
import re; from elgar_src import S; from elgarp import *
key={}; n=0
for blk in S.split('@')[1:]:
    L=blk.strip().split('\n'); n0=int(L[0].split()[1]); prevs={}
    for l in L[1:]:
        nm,r=l.split(' ',1); p,dg=split(nm.lstrip('&')); k=key.setdefault(p+dg[:1],dict(KS[INS[p][1]]))
        for i,b in enumerate(r.split('|')):
            seen={}; bad=[]
            for w in re.findall(r'\[K=\w+\]|\{\w+\}|[ud]\([^)]*\)|[A-G](?:bb|[#bnx])?\d',b):
                if w[0]=='[': k.clear(); k.update(KS[w[3:-1]]); continue
                if w[0]=='{': continue
                g=re.fullmatch(r'([A-G])(bb|[#bnx]?)(\d)',w)
                if not g:
                    a,z=w[0],w[2:-1]
                    for q in z.split('+'):
                        for j in range(4):
                            u=step(q,j if a=='u' else -j)
                            if u in seen and seen[u]!=k.get(u[0],0): bad.append(w)
                    continue
                s=g[1]+g[3]; a=AC[g[2]]
                if a is not None: seen[s]=a
                elif s in seen and seen[s]!=k.get(g[1],0): bad.append(w)
            if bad: n+=1; print(L[0].split()[0],n0+i,nm,bad,'<<',b.strip()[:150])
print(n)
