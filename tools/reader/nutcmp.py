# くるみ割り: 打ち直した総譜の n ページと、初版の印刷(IMSLP #03208)の n+4 ページは割り付けが同じ。段と小節を対応させ、玉の高さを比べる
from nut import *
import json
def scanpage(p):
    T=open(f'{P}score/sc/nut_{p}.txt').read().split('\n') if os.path.exists(f'{P}score/sc/nut_{p}.txt') else open(f'sc/nut_{p}.txt').read().split('\n'); sp=float(T[0].split()[4]); St=[]
    for i,l in enumerate(T):
        if not l.startswith('staff'): continue
        w=l.split(); f=lambda q:q.split(':')
        St.append(Obj(t=float(w[2]),sp=float(w[3]),a=int(w[4]),b=int(w[5]),C=[tuple(map(int,q.split('-'))) for q in T[i+1].split()[1:] if q.count('-')==1],H=[(float(f(q)[0]),int(f(q)[1]),int(f(q)[2]),float(f(q)[3])) for q in T[i+2].split()[1:]],RW=[(float(f(q)[0]),int(f(q)[1]),float(f(q)[2])) for q in T[i+3].split()[1:]]))
    return sp,St
def barlines(G,sp,n):
    X=sorted((x+y)/2 for s in G for x,y in s.C if y-x<sp*1.1); cl=[]
    for x in X:
        if cl and x-cl[-1][-1]<.45*sp: cl[-1].append(x)
        else: cl.append([x])
    x0=min(s.a for s in G); C=[(len(c),sum(c)/len(c)) for c in cl if sum(c)/len(c)>x0+6*sp]; bl=[]
    for c,x in C:
        if c<.6*len(G): continue
        if bl and x-bl[-1]<1.6*sp: bl[-1]=x
        else: bl.append(x)
    return x0,bl
def fit(x0,C,E,sp): # E=打ち直しから見こんだ位置, C=(段の数,位置) の候補
    n=len(E); best={-1:(0,[],0)}
    for e in E:
        nb={}
        for j,(c,pa,dr) in best.items():
            for m in range(j+1,len(C)):
                w=abs(C[m][1]-e-dr)/sp
                if w<7:
                    v=c+w-C[m][0]*3
                    if m not in nb or v<nb[m][0]: nb[m]=(v,pa+[C[m][1]],.6*(C[m][1]-e)+.4*dr)
            v=c+9
            if j not in nb or v<nb[j][0]: nb[j]=(v,pa+[e+dr],dr)
        best=nb
    return min(best.values(),key=lambda t:t[0])[1]
def cands(G,sp):
    X=sorted((x+y)/2 for s in G for x,y in s.C if y-x<sp*1.1); cl=[]
    for x in X:
        if cl and x-cl[-1][-1]<.45*sp: cl[-1].append(x)
        else: cl.append([x])
    x0=min(s.a for s in G); return [(len(c)/len(G),sum(c)/len(c)) for c in cl if sum(c)/len(c)>x0+6*sp and len(c)>=.3*len(G)]
if __name__=='__main__':
    PG=defaultdict(list)
    from nut import rd
    for k in range(1,9):
        load(k)
        for si,s in enumerate(movs()[k]): PG[s.page].append((k,si,s))
    bad=0; GEO={}; PS={}
    for pg in sorted(PG):
        sp,St=scanpage(pg+4); need=sum(len(s.S) for _,_,s in PG[pg]); j=0
        if pg==96 and len(St)==20: del St[18]
        if len(St)!=need: print('段の数',pg,'印刷',pg+4,len(St),'要る',need,[round(x.t) for x in St]); bad+=1; continue
        for k,si,s in PG[pg]:
            G=St[j:j+len(s.S)]; j+=len(s.S); x0,bl=barlines(G,sp,len(s.bars)); 
            if len(bl)!=len(s.bars):
                f0=G[0].b-x0 if pg!=27 else 0; ends=[x for x in bl if x>.9*G[0].b] ; r_=max(bl) if bl and max(bl)>G[0].b-4*sp else sorted(g.b for g in G)[len(G)//2]
                q=fit(x0,cands(G,sp),[(x-s.x0)/(s.bars[-1]-s.x0)*(r_-x0)+x0 for x in s.bars],sp); q={46:[1002,1218,1433,1646,1875,2146,2440]}.get(pg,q); print('決め直し',pg,k,si,len(bl),'->',[round(x) for x in q]); bl=q
            if len(bl)!=len(s.bars): print('小節線',pg,k,si,len(bl),len(s.bars),[round(x) for x in bl],[round((x-s.x0)/(s.x1-s.x0)*(G[0].b-x0)+x0) for x in s.bars])
            else: PS[k,si]=G; GEO[f'{k},{si}']=dict(p=pg+4,sp=sp,x0=x0,bl=bl,S=[(g.t,g.sp) for g in G])
    # 玉の突き合わせ
    TOT=Counter();HIT=Counter();MS=[];XS=[];EX=[];CH=[]
    for k in range(1,9):
        R=rd(k); W=defaultdict(list)
        for n in R.ev: W[n.bar.no,n.si,n.i].append(n)
        for (b,si,i),L in sorted(W.items()):
            g=GEO.get(f'{k},{si}'); s=R.M[si]
            if not g or s.lab[i].split('_')[0] in('Tri','Cym','Tam'): continue
            sp=g['sp']; B=L[0].bar; j=[x for x in R.B if x.sys==si].index(B); l=g['bl'][j-1] if j else g['x0']; r=g['bl'][j]; RW=[h for h in PS[k,si][i].RW if l-.3*sp<h[0]<r+.1*sp]; H=[h for h in PS[k,si][i].H if l-.3*sp<h[0]<r+.1*sp and h[3]>.93]
            exp=sorted({(round((n.h.x-B.x0)/(B.x1-B.x0),3),n.h.pos) for n in L}); lo=exp[0][0]; hi=max(e[0] for e in exp)
            # 打ち直しの横位置と印刷の横位置を、一次式で合わせる(小節の始まりは印刷によって調号などでずれる)
            best=(-1,0,1)
            for a_ in range(-12,26,2):
                for c_ in(.8,.87,.94,1,1.07,1.14):
                    v=sum(1 for f,q in exp if any(h[1]==q and abs((h[0]-l)/(r-l)-(a_/100+c_*f))<.035 for h in RW))-.004*abs(a_)-.5*abs(c_-1)
                    if v>best[0]: best=(v,a_/100,c_)
            _,a_,c_=best; used=[];miss=[]
            for f,q in exp:
                x=l+(a_+c_*f)*(r-l); c=[h for h in RW if h[1]==q and abs(h[0]-x)<max(.05*(r-l),1.3*sp)]; TOT[k]+=1
                if c: HIT[k]+=1; used.append((min(c,key=lambda h:abs(h[0]-x))[0],q))
                else: miss.append((f,q,x))
            extra=[h for h in H if h[2] in(1,2) and not any(abs(h[0]-u)<1.5*sp and abs(h[1]-q)<=1 for u,q in used) and -8<=h[1]<=16]
            CH+=[(k,b,s.lab[i],s.page,h[1],q,round(h[0])) for h in H for u,q in used if h[2]==1 and h[3]>.965 and abs(h[0]-u)<.35*sp and 2<=abs(h[1]-q)<=7 and -6<=h[1]<=14 and not any(abs(h[0]-u2)<1.5*sp and abs(h[1]-q2)<=1 for u2,q2 in used)]
            EX.append((k,b,s.lab[i],s.page,len([h for h in extra if h[3]>.96 and h[2]==1 and not any(abs(h[0]-x)<1.6*sp for f,q,x in miss)]),len(exp)))
            for f,q,x in miss:
                near=[h for h in extra if abs(h[0]-x)<1.6*sp and 0<abs(h[1]-q)<=5]
                (XS if near else MS).append((k,b,s.lab[i],s.page,q,[h[1] for h in near],round(x)))
    for k in range(1,9): # 打ち直しで休みの小節に、印刷では玉がある所
        R=rd(k); has={(n.bar.no,n.si,n.i) for n in R.ev}
        for B in R.B:
            g=GEO[f'{k},{B.sys}']; j=[x for x in R.B if x.sys==B.sys].index(B); l=g['bl'][j-1] if j else g['x0']+7*g['sp']; r=g['bl'][j]
            for i,G in enumerate(PS[k,B.sys]):
                if (B.no,B.sys,i) in has: continue
                n_=len([h for h in G.H if l+.6*g['sp']<h[0]<r-.6*g['sp'] and h[3]>.96 and h[2]==1 and -1<=h[1]<=9 and h[1] not in(5,6)]); 
                if n_>=1: EX.append((k,B.no,R.M[B.sys].lab[i],R.M[B.sys].page,n_,0))
    json.dump(CH,open('nut/ch.json','w')); json.dump(EX,open('nut/extra.json','w'))
    print({k:(TOT[k],round(HIT[k]/TOT[k],3)) for k in TOT}); print('別の高さに玉がある',len(XS),'玉が見つからない',len(MS)); json.dump(dict(XS=XS,MS=MS),open('nut/miss.json','w')); print('別の高さ 小節・段の数',len({x[:3] for x in XS}),'見つからない 小節・段の数',len({x[:3] for x in MS}))
    json.dump(GEO,open('nut/geo.json','w')); print('合った系',len(GEO),'/',sum(len(v) for v in PG.values()))
