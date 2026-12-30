# 改訂版(1890年ごろの総譜 IMSLP #105370)の各ページの段と小節を、読み取った総譜の小節番号に結び付ける -> tch_al.json
import json,sys,statistics
from tchd import *
from bisect import bisect
KIND='Fl1 Fl2 Ob Cl Fg Hn1 Hn2 Tp Tb BTb Tim PnR PnL Vn1 Vn2 Va Vc Cb'.split()
BOT={'G':30,'F':18,'C3':24,'C4':22}
CLF=dict(Fg=['F','C4'],BTb=['F'],Tb=['C4','C3','F'],Tim=['F'],PnR=['G','F'],PnL=['F','G'],Va=['C3','G'],Vc=['F','C4','G'],Cb=['F'])
def staves(p):
    T=open(f'sc/tch1_{p}.txt').read().split('\n'); sp=float(T[0].split()[4]); O=[]
    for i,l in enumerate(T):
        if l.startswith('staff'):
            w=l.split(); pr=lambda s:[(float(q.split(':')[0]),int(q.split(':')[1]))+tuple(float(z) for z in q.split(':')[2:]) for q in s.split()[1:]]
            O.append(Obj(p=p,t=float(w[2]),sp=float(w[3]),a=int(w[4]),b=int(w[5]),C=[tuple(map(int,q.split('-'))) for q in T[i+1].split()[1:] if q.count('-')==1],H=pr(T[i+2]),RW=pr(T[i+3])))
    return O,sp
def lines(G,sp):
    X=sorted((x+y)/2 for s in G for x,y in s.C if y-x<sp*.9); cl=[]
    for x in X:
        if cl and x-cl[-1][-1]<.45*sp: cl[-1].append(x)
        else: cl.append([x])
    bl=[]
    for c in cl:
        if len(c)>=max(2,(.62 if len(G)>4 else .7)*len(G)):
            m=sum(c)/len(c)
            if bl and m-bl[-1]<1.4*sp: bl[-1]=m
            else: bl.append(m)
    x0=statistics.median(s.a for s in G); return [b for b in bl if b>x0+6.5*sp],x0
def systems(p):
    S,sp=staves(p); 
    # 小節線の位置が合う隣どうしをまとめる
    B=[{round((x+y)/2) for x,y in s.C if y-x<sp*.9 and (x+y)/2>s.a+7*sp and (x+y)/2<s.b-3*sp} for s in S]; out=[]
    def sim(a,b):
        m=sum(1 for x in a if any(abs(x-y)<.6*sp for y in b)); return m
    cur=[0]
    for i in range(1,len(S)):
        L=lines([S[j] for j in cur],sp)[0] if len(cur)>1 else sorted(B[cur[0]]); L=[x for x in L if x<S[i].b-3*sp]
        ok=sum(1 for x in L if any(abs(x-y)<.7*sp for y in B[i]))
        gap=S[i].t-S[cur[-1]].t
        if L and ok<.6*len(L): out.append(cur); cur=[i]
        else: cur.append(i)
    out.append(cur); return [[S[j] for j in c] for c in out],sp
if __name__=='__main__':
    for p in range(3,95):
        G,sp=systems(p); print(p,[(len(g),len(lines(g,sp)[0])) for g in G],end=' ')
    print()
