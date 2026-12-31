# 書き起こし（Breitkopf 版）と、Gál 版を機械が読んだ玉の見比べ
import sys
from collections import Counter
from donp import parse,BOT,walk
G=[['Fl2'],['Fl1'],['Ob'],['Cl1','Cl2'],['Fg'],['H12'],['H34'],['Tp1','Tp2'],['Tb'],['Pk'],['Sz'],['Ha'],['Hb'],['Vn1'],['Vn2'],['Va'],['Vc'],['Kb']]
W={}; KEYCH=set()
for pg,n0,bl,rows in parse():
    for row in rows:
        for nm,vs in row:
            for i,(c0,N,D) in enumerate(vs):
                s=W.setdefault(n0+i,{}).setdefault(row[0][0],set())
                for c,n in walk((c0,N,D)):
                    for p,_ in n[2]: s.add(p-BOT[c])
def page(pg):
    S=[]
    for l in open(f'sc/dog_{pg}.txt'):
        w=l.split()
        if w and w[0]=='staff': S.append(dict(h=[]))
        elif w and w[0]=='cols': S[-1]['c']=[tuple(map(int,x.split('-'))) for x in w[1:]]
        elif w and w[0]=='heads': S[-1]['h']=[(int(a),int(b),int(c),float(d)) for a,b,c,d in (x.split(':') for x in w[1:])]
    return S
def bars(S,f):
    C=Counter(round((a+b)/2/12) for s in S for a,b in s.get('c',[])); Z=[]
    for x in sorted(12*k for k in C if C[k]+C.get(k+1,0)+C.get(k-1,0)>=f*len(S)):
        if not Z or x-Z[-1]>45: Z.append(x)
        else: Z[-1]=x
    return Z
def sc(want,h): 
    g={q for _,q,_,c in h if c>.9}; return 2*len(want&g)-len(want-g)-.2*len(g-want)
def one(pg):
    S=page(pg); best=None; c0=1+(pg-1)*424/38; tot=[0,0]; O=[]
    for f in (.6,.5,.4):
        Z=bars(S,f); 
        if len(Z)<4: continue
        for d0 in (0,1,2):
            z=Z[d0:]; n=len(z)-1
            for s in range(max(1,int(c0)-45),min(int(c0)+55,425)):
                m=min(n,425-s); 
                if m<3: continue
                # 段の対応
                T=[[sum(sc(set().union(*(W[s+i].get(q,set()) for q in g)),[x for x in st['h'] if z[i]+4<x[0]<z[i+1]-4]) for i in range(m)) for g in G] for st in S]
                D={(-1,-1):(0,[])}
                B=[[0]*(len(G)+1) for _ in range(len(S)+1)]; K={}
                for a in range(len(S)):
                    for b in range(len(G)):
                        c=[(B[a][b+1],0),(B[a+1][b],1),(B[a][b]+T[a][b]+.01,2)]; B[a+1][b+1],K[a,b]=max(c)
                v=B[-1][-1]/1
                if best is None or v>best[0]: best=(v,s,m,z,K,Z)
    v,s,m,z,K,Z=best; a,b=len(S)-1,len(G)-1; mp=[]
    while a>=0 and b>=0:
        k=K[a,b]
        if k==2: mp.append((a,b)); a-=1; b-=1
        elif k==0: a-=1
        else: b-=1
    O.append(f'Gál {pg}頁 小節 {s}〜{s+m-1} 段{len(S)} 対応{len(mp)} 点{v:.0f}')
    for a,b in reversed(mp):
        o=[]
        for i in range(m):
            w=set().union(*(W[s+i].get(q,set()) for q in G[b])); h=[x for x in S[a]['h'] if z[i]+4<x[0]<z[i+1]-4]
            g={x[1] for x in h if x[3]>.6}; g9={x[1] for x in h if x[3]>.955}
            ms=[p for p in sorted(w) if p not in g and p<14 and p>-7]; ex=[p for p in sorted(g9) if p not in w and -6<=p<=13 and not any(abs(p-q)<=1 for q in w)]
            tot[0]+=len(w); tot[1]+=len(ms)
            if ms or ex: o.append(f'{s+i}:'+(f'無{ms}' if ms else '')+(f'余{ex}' if ex else ''))
        if o: O.append('   '+'+'.join(G[b])+' '+' '.join(o))
    return O,tot

if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(6) as p: R=p.map(one,range(1,39),chunksize=1)
    for O,t in R: print('\n'.join(O))
    print(sum(t[0] for _,t in R),sum(t[1] for _,t in R))
