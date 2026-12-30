# 印刷譜(空の段が省かれる)の段を、打ち直し版と照らして楽器と小節に割り当てる: seap.py 曲 -> sc/seaN_geo.json {楽章:{小節:{段:[ページ,左,右,上,間隔]}}}
import os; os.environ['BADOK']='1'
from sea import *; from cmpp import BOT; import itertools,json
from functools import lru_cache
PT=['So','Vn1','Vn2','Va','Vc']; CLF={'So':['G'],'Vn1':['G','F'],'Vn2':['G','F'],'Va':['C3'],'Vc':['F','C4']}
def staves(i,a,z):
    out=[]
    for p in range(a,z+1):
        T=open(f'sc/sea{i}_{p}.txt').read().split('\n')
        for j,l in enumerate(T):
            if l.startswith('staff'):
                w=l.split(); C=[(int(q.split('-')[0])+int(q.split('-')[1]))/2 for q in T[j+1].split()[1:] if q.count('-')==1]
                R=[(float(q.split(':')[0]),int(q.split(':')[1])) for q in T[j+3].split()[1:]]; out.append(Obj(p=p,t=float(w[2]),sp=float(w[3]),a=int(w[4]),b=int(w[5]),C=C,R=R))
    return out
def main(i):
    n={1:33,2:35,3:33,4:33}[i]; St=staves(i,3,n); M=[]; # 楽章をつないで通し番号
    for k in (1,2,3):
        R=get('a',i,k)
        for b in R.B: M.append((k,b.no,defaultdict(set)))
        ix={(k_,b_):q for k_,b_,q in M}
        for x in R.ev: ix[k,x.bar.no][x.part].add(x.h.let[1]*7+x.h.let[0])
    N=len(M); sys.setrecursionlimit(9999)
    def bars(G):
        sp=G[0].sp; X=sorted(x for s in G for x in s.C); cl=[]
        for x in X:
            if cl and x-cl[-1][-1]<.6*sp: cl[-1].append(x)
            else: cl.append([x])
        x0=min(s.a for s in G); q=[sum(c)/len(c) for c in cl if len(c)>=.75*len(G) and c[0]>x0+7*sp]; r=[]
        for x in q:
            if r and x-r[-1]<2*sp: r[-1]=x
            else: r.append(x)
        e=max(s.b for s in G)
        if not r or e-r[-1]>4*sp: r.append(e)
        return [x0+6*sp]+r
    cache={}
    def cell(j,l,r,m,p):
        k=(j,round(l),round(r),m,p)
        if k in cache: return cache[k]
        s=St[j]; h={q for x,q in s.R if l-.3*s.sp<x<r-.2*s.sp}; e=M[m][2].get(p,set())
        cache[k]=(max(sum(1 for q in e if q-BOT[c] in h) for c in CLF[p])-.5*len(e) if e else (.6 if not h else -.25*min(len(h),6))); return cache[k]
    @lru_cache(None)
    def go(j,m):
        if j>=len(St): return (-3*(N-m),None)
        best=(go(j+1,m)[0]-6,('skip',)) # 段の見落とし・余分
        for g in (2,3,4,5):
            G=St[j:j+g]
            if len(G)<g or any(s.p!=G[0].p for s in G) or m>=N: continue
            E=bars(G); w=len(E)-1
            if m+w>N: continue
            if any(M[q][0]!=M[m][0] for q in range(m,m+w)): continue
            for P_ in itertools.combinations(PT,g):
                if P_[0]!='So' : continue
                v=sum(cell(j+a,E[b],E[b+1],m+b,p) for a,p in enumerate(P_) for b in range(w))-sum(2 for b in range(w) for p in PT if p not in P_ and M[m+b][2].get(p))
                x=go(j+g,m+w)[0]+v
                if x>best[0]: best=(x,(g,P_,E,w))
        # 小節線の見落とし・余分のため、1小節ずれも許す
        for d in (-1,1):
            if 0<=m+d<=N and not getattr(go,'busy',0):
                go.busy=1; 
                go.busy=0
        return best
    out={1:{},2:{},3:{}}; j=m=0; sk=0; tot=0
    while j<len(St):
        v,a=go(j,m)
        if a is None: break
        if a[0]=='skip': j+=1; sk+=1; continue
        g,P_,E,w=a
        for b in range(w):
            k,no,_=M[m+b]; out[k][no]={p:[St[j+q].p,E[b],E[b+1],St[j+q].t,St[j+q].sp] for q,p in enumerate(P_)}
        j+=g; m+=w
    print(i,'得点',round(go(0,0)[0]),'小節',m,'/',N,'飛ばした段',sk,'/',len(St)); json.dump(out,open(f'sc/sea{i}_geo.json','w'))
if __name__=='__main__': main(int(sys.argv[1]))
