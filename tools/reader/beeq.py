# 並び順での照合: 小節・段ごとに、印刷の玉を左から並べ、データの和音の列と突き合わせる（置き換わっている所だけ出す）
import os,sys,json; K=sys.argv[1]
from pms import *; import importlib; k=int(K)
NM='Fl,Ob,Cl,Fg,Hn,Tp,Tim,Vn1,Vn2,Va,Vc,Cb'.split(',') if k<4 else 'Picc,Fl,Ob,Cl,Fg,Cfg,Hn,Tp,Tim,Tba,Tbt,Tbb,Vn1,Vn2,Va,Vc,Cb'.split(',')
G=json.load(open(f'sc/beet5_{k}_geo.json')); mod=os.environ.get('MOD'); R=importlib.import_module(mod).written(k) if mod else perform(movements(P+'dl_beet5/s.pdf')[k-1])
E=defaultdict(lambda:defaultdict(set))
for q in R.ev: E[q.bar.no,q.part][q.t-q.bar.t].add(q.h.let[1]*7+q.h.let[0])
BOT={'G':30,'F':18,'C3':24,'C4':22}; CL=lambda n:{'Va':['C3','G'],'Tba':['C3','C4'],'Tbt':['C4','C3'],'Tbb':['F'],'Vc':['F','C4','G'],'Fg':['F','C4'],'Cfg':['F'],'Cb':['F']}.get(n,['G'])
HD={}
def heads(p):
    if p not in HD:
        HD[p]={}; T=open(f'sc/beet5_{p}.txt').read().split('\n')
        for i,l in enumerate(T):
            if l.startswith('staff'): HD[p][float(l.split()[2])]=([(float(h.split(':')[0]),int(h.split(':')[1]),float(h.split(':')[3])) for h in T[i+2].split()[1:]],[(float(h.split(':')[0]),int(h.split(':')[1]),float(h.split(':')[2])) for h in T[i+3].split()[1:]])
    return HD[p]
out=[]; nok=0; cur={}
for n in range(1,len(G)+1):
    p,l,r,T,sp=G[str(n)]
    for i,nm in enumerate(NM):
        D=E.get((n,nm)); 
        if nm=='Tim' or not D or T[i] not in heads(p): continue
        H,RW=heads(p)[T[i]]; ts=sorted(D); best=None
        for c in CL(nm):
            S=[{s-BOT[c] for s in D[t]} for t in ts]; al=set().union(*S); lo,hi=min(al)-3,max(al)+3
            h=sorted(q for q in H if l+.5*sp<q[0]<r-.3*sp and q[2]>.9 and lo<=q[1]<=hi); cl=[]
            for q in h:
                if cl and q[0]-cl[-1][0]<.9*sp: cl[-1][1].add(q[1])
                else: cl.append((q[0],{q[1]}))
            # 編集距離
            A,B=len(S),len(cl); C=[[0]*(B+1) for _ in range(A+1)]; Bk={}
            def m(a,b):
                x=cl[b][0]; near={q[1] for q in RW if abs(q[0]-x)<.8*sp}|cl[b][1]; g=len(S[a]&near)/len(S[a]); return 0 if g==1 else .9-.3*g if g else 1.0
            for a in range(A+1):
                for b in range(B+1):
                    if a==b==0: continue
                    o=[]
                    if a and b: o.append((C[a-1][b-1]+m(a-1,b-1),0))
                    if a: o.append((C[a-1][b]+.75,1))
                    if b: o.append((C[a][b-1]+.6,2))
                    C[a][b],Bk[a,b]=min(o)
            a,b=A,B; sub=[]
            while a or b:
                z=Bk[a,b]
                if z==0:
                    v=m(a-1,b-1)
                    if v: sub.append((str(ts[a-1]),sorted(S[a-1]),sorted(cl[b-1][1])))
                    a-=1;b-=1
                elif z==1: a-=1
                else: b-=1
            q=(C[A][B]+(0 if cur.get(nm,CL(nm)[0])==c else .3),c,sub[::-1],A,B)
            if best is None or q[0]<best[0]: best=q
        if best[0]<.6*best[3]: cur[nm]=best[1]
        if best[2]: out.append((n,nm,best[1],best[2],best[3],best[4]))
        else: nok+=1
json.dump(out,open(f'sc/beeq_{k}.json','w')); print(k,'合う',nok,'置き換わり',len(out),'うち数が同じ',sum(1 for o in out if o[4]==o[5]))
