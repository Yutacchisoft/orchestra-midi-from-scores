# 印刷譜(scan の結果)と、読み取った総譜を小節ごとに比べる: cmpp.py 曲 楽章 最初のページ 最後のページ 段の並び(例 Fl,Ob,Cl,Fg,Hn,Tp,Tim,Vn1,Vn2,Va,Vc,Cb)
from pms import *
BOT={'G':30,'F':18,'C3':24,'C4':22,'C1':28}
import os; SC=os.environ.get('SC','sc')
DEF={'Va':'C3','Vc':'F','Cb':'F','Fg':'F','Cfg':'F','Tb':'F','BTb':'F','A':'C3','T':'C4','B':'F','Tba':'C3','Tbt':'C4','Tbb':'F','Tu':'F'}
CL=lambda nm:CL_(re.sub(r'(?<=Fl|Ob|Cl|Fg|Hn|Tp)\d$','',nm))
import re
CL_=lambda nm:{'Va':['C3','G'],'Vc':['F','C4','G'],'Fg':['F','C4'],'Cb':['F'],'Cfg':['F'],'Hn':['G','F'],'Tb':['C3','C4','F'],'BTb':['F'],'A':['C3','G'],'T':['C4','G'],'Bc':['F'],'S':['G','C1'],**({'S':['C1'],'sS':['C1'],'A':['C3'],'sA':['C3'],'T':['C4'],'sT':['C4'],'T1':['C4'],'T2':['C4'],'Bs':['F'],'sBs':['F'],'Tb1':['C3','C4'],'Tb2':['C4','C3']} if 'LAYN' in os.environ else {})}.get(nm,[DEF.get(nm,'G')])
def load(d,a,z,ns):
    out=[]
    for p in range(a,z+1):
        T=open(f'{SC}/{d}_{p}.txt').read().split('\n'); sp=float(T[0].split()[4]); St=[]
        for i,l in enumerate(T):
            if l.startswith('staff'):
                w=l.split(); C=[tuple(map(int,q.split('-'))) for q in T[i+1].split()[1:] if q.count('-')==1]; H=[(float(q.split(':')[0]),int(q.split(':')[1]),int(q.split(':')[2]),float(q.split(':')[3])) for q in T[i+2].split()[1:]]
                RW=[(float(q.split(':')[0]),int(q.split(':')[1]),float(q.split(':')[2])) for q in T[i+3].split()[1:]]; St.append(Obj(RW=RW,t=float(w[2]),sp=float(w[3]),a=int(w[4]),b=int(w[5]),C=C,H=H))
        k=0
        while k+ns<=len(St):
            G=St[k:k+ns]; k+=ns; X=sorted((x+y)/2 for s in G for x,y in s.C if y-x<sp*1.1); cl=[]
            for x in X:
                if cl and x-cl[-1][-1]<.45*sp: cl[-1].append(x)
                else: cl.append([x])
            bl=[]
            for c in cl:
                if len(c)>=(.66*ns if ns>5 else ns):
                    m=sum(c)/len(c)
                    if bl and m-bl[-1]<1.6*sp: bl[-1]=m
                    else: bl.append(m)
            x0=min(s.a for s in G); bl=[b for b in bl if b>x0+7*sp]; out.append(Obj(page=p,G=G,bl=bl,sp=sp,x0=x0,left=len(St)-k))
        if len(St)%ns: print('段の数が合わない',p,len(St))
    return out
if __name__=='__main__':
    d,k,a,z=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); names=sys.argv[5].split(','); fix=dict(tuple(map(int,q.split('='))) for q in sys.argv[6:]) # fix: 系の番号=小節数の補正
    SY=load(d,a,z,len(names)); r_=os.environ.get('SYR'); SY=[x for q in r_.split(',') for x in SY[slice(*map(int,q.split(':')))]] if r_ else SY; W_=__import__('importlib').import_module(os.environ['MOD']).written if os.environ.get('MOD') else None; R=((W_(k) if W_.__code__.co_argcount else W_()) if os.environ.get('MOD') else perform(movements(P+f'dl_{d}/s.pdf')[k-1])); N=len(R.B); LO=int(os.environ.get('LO','1')); N=int(os.environ.get('HI',N)); n=LO; bad=[]
    E=defaultdict(list); clef={}
    for q in R.ev:
        p=q.part; p='Fg' if p=='Cfg' and 'Cfg' not in names else p; E[q.bar.no,p].append(q)
    ES={k_:{t.h.let[1]*7+t.h.let[0] for t in v} for k_,v in E.items()}
    def hp(s,ed): return [[{h[1] for h in s.G[i].RW if ed[j]-.3*s.sp<h[0]<ed[j+1]-.2*s.sp} for i in range(len(names))] for j in range(len(ed)-1)]
    def sm(HP,n0):
        t=m=0
        for j,r in enumerate(HP):
            for i,nm in enumerate(names):
                e=ES.get((n0+j,nm))
                if e and nm!='Tim': t+=len(e); m+=max(sum(1 for q in e if q-BOT[c] in r[i]) for c in CL(nm))
        return m/max(t,1)
    for p_,b_ in (__import__('json').load(open(os.environ['BL'])) if os.environ.get('BL') else {}).items(): # 目で読んだ小節線
        for s in SY:
            if s.page==int(p_): s.bl=[float(x) for x in b_]
    st=[];n=LO
    for s in SY: # 系の始まりの小節番号
        HP=hp(s,[s.x0+6*s.sp]+s.bl); g=st[-1]+len(SY[len(st)-1].bl) if st else LO; c=[(sm(HP,g+o)-.01*abs(o),g+o) for o in range(-3,4) if g+o>=(st[-1]+1 if st else 0)]; st.append(max(c)[1])
    if os.environ.get('DP'): # 系の始まりの小節番号を、曲全体でいちばん合うように決める（見つけた小節線の数から変えるほど損）
        best={LO:(0,[])}
        def refit(s,g,w): # 小節線を w 本に増減して、いちばん合う一致率
            L=[s.bl]
            for _ in range(abs(w-len(s.bl))):
                q=[]
                for bl in L:
                    if w>len(s.bl): q+=[bl[:j]+[(bl[j-1] if j else s.x0+6*s.sp)+(bl[j]-(bl[j-1] if j else s.x0+6*s.sp))*f]+bl[j:] for j in range(len(bl)) for f in(.35,.5,.65) if bl[j]-(bl[j-1] if j else s.x0+6*s.sp)>5*s.sp]
                    else: q+=[bl[:j]+bl[j+1:] for j in range(len(bl)-1)]
                L=sorted(q,key=lambda bl:-sm(hp(s,[s.x0+6*s.sp]+bl),g))[:3]
                if not L: return 0
            return sm(hp(s,[s.x0+6*s.sp]+L[0]),g)
        FX_=dict(tuple(map(int,q.split('='))) for q in os.environ.get('ST','').split(',') if q)
        for si_,s in enumerate(SY):
            if si_ in FX_: best={g:t for g,t in best.items() if g==FX_[si_]}; assert best,('ST に合う道がない',si_)
            HP=hp(s,[s.x0+6*s.sp]+s.bl); nb={}; c0=len(s.bl); V={g:sm(HP,g) for g in best}; ok_=max(V.values())>=.93 and si_+1<len(SY) and si_+1 not in FX_
            for g,(v_,path) in best.items():
                for w in ([c0] if ok_ else range(max(1,c0-3),c0+3)):
                    e=v_+((V[g] if w==c0 else refit(s,g,w))-.03*abs(w-c0))*w
                    if g+w<=N+1 and (g+w not in nb or nb[g+w][0]<e): nb[g+w]=(e,path+[g])
            m_=max(e for e,_ in nb.values()); best=dict(sorted(nb.items(),key=lambda t:-t[1][0])[:5])
        st=best[N+1][1]
    for q in os.environ.get('ST','').split(','):
        if q: st[int(q.split('=')[0])]=int(q.split('=')[1])
    st[0]=LO; st.append(N+1); bad_=0
    for i,s in enumerate(SY):
        w=st[i+1]-st[i]; L=[s.bl]
        for _ in range(abs(w-len(s.bl))):
            q=[]
            for bl in L:
                if w>len(s.bl):
                    for j in range(len(bl)):
                        l=bl[j-1] if j else s.x0+6*s.sp
                        if bl[j]-l>5*s.sp: q+=[bl[:j]+[l+(bl[j]-l)*f]+bl[j:] for f in(.35,.5,.65)]
                else: q+=[bl[:j]+bl[j+1:] for j in range(len(bl)-1)]
            L=sorted(q,key=lambda bl:-sm(hp(s,[s.x0+6*s.sp]+bl),st[i]))[:12]
        if L[0]!=s.bl: print('  系',i,'p',s.page,'小節',st[i],'線',len(s.bl),'->',w)
        s.bl=L[0] if L else s.bl
        if i==0 and s.bl[0]-s.x0<9*s.sp: s.x0=s.bl[0]-5.5*s.sp
    print('系',len(SY),'小節',sum(len(s.bl) for s in SY),'/',N-LO+1,'一致',[round(sm(hp(s,[s.x0+6*s.sp]+s.bl),n0),2) for s,n0 in zip(SY,st)])
    if sum(len(s.bl) for s in SY)!=N-LO+1: sys.exit()
    RT=defaultdict(Counter); MS=[]; tot=ok=trem=0; E_all=defaultdict(list)
    for q in R.ev: E_all[q.bar.no].append(q)
    def FIRST(s,i,l,r): return [h for h in s.G[i].H if l+.8*s.sp<h[0]<r-.5*s.sp and h[3]>.93 and h[2]==1][:1] if names[i]!='Tim' else []
    import json; GEO={};n_=LO
    for s in SY:
        e_=[s.x0+6*s.sp]+s.bl
        for j in range(len(s.bl)): GEO[n_]=(s.page,e_[j],e_[j+1],[g.t for g in s.G],s.sp); n_+=1
    json.dump(GEO,open(f'sc/{d}_{k}_geo'+os.environ.get('TAG','')+'.json','w'))
    for si,s in enumerate(SY):
        x=s.x0+6*s.sp; ed=[x]+s.bl
        for j in range(len(s.bl)):
            for i,nm in enumerate(names):
                if nm in('Tim','BD','Cym','Tri','CB'): continue
                H=[h for h in s.G[i].H if ed[j]-.3*s.sp<h[0]<ed[j+1]-.2*s.sp]; L=E.get((n,nm),[]); 
                if not L: continue
                exp=Counter((lambda t:t[1]*7+t[0])(q.h.let[::1]) for q in L)
                P_={h[1] for h in s.G[i].RW if ed[j]-.3*s.sp<h[0]<ed[j+1]-.2*s.sp}; cur=clef.get(nm,(CL(nm)[0],0)); best=max(((sum(1 for e in exp if e-BOT[c]+o in P_)-(0 if (c,o)==cur else .6)-(.5 if o else 0)-(.2 if c!=CL(nm)[0] else 0),(c,o)) for c in CL(nm) for o in(0,7,-7)),key=lambda q:q[0]); c0,o0=best[1]
                if len(exp)>1 and best[0]>=1.5: clef[nm]=best[1]
                w=ed[j+1]-ed[j]; used=set(); ex={}
                for q in L:
                    b_=q.bar; lo=min([n_.x for n_ in E_all[n]]+[b_.x1]); f0=(q.x-lo)/max(b_.x1-lo,1); ex.setdefault((q.h.let[1]*7+q.h.let[0]-BOT[c0]+o0,round(f0,2)),[]).append(q)
                lo=min([h[0] for i2 in range(len(names)) for h in FIRST(s,i2,ed[j],ed[j+1])] or [ed[j]+s.sp]); fr=lambda h:(h[0]-lo)/max(ed[j+1]-lo,1)
                miss=[]
                for (e,f0) in ex:
                    tot+=1; c=[h for h in s.G[i].RW if h[1]==e and abs(fr(h)-f0)<.16]
                    RT[(e<-2)*1+(e<-5)+(e>10)*3+(e>13)][bool(c)]+=1
                    if not c and any(e2==e and f2<f0 for e2,f2 in ex) and any(h[1]==e and -.1<fr(h)<f0 for h in s.G[i].RW): trem+=1; continue # 同じ音のくり返しの略記
                    if c: ok+=1; used.update(h for h in H if any(abs(h[0]-g[0])<.7*s.sp and abs(h[1]-e)<=1 for g in c))
                    else: miss.append((e,f0))
                exs={e for e,_ in ex}
                for e,f0 in miss: # 同じ横位置に、楽譜にない高さの玉が印刷されているか
                    c=[h for h in s.G[i].RW if h[2]>.88 and abs(fr(h)-f0)<.045 and 0<abs(h[1]-e)<=5 and h[1] not in {e2 for e2,f2 in ex if abs(f2-f0)<.13}]
                    MS.append((n,nm,s.page,round(f0,2),e,sorted({h[1] for h in c}),si))
                for e,f0 in miss:
                    c=[h for h in H if h not in used and h[3]>.93 and 0<abs(h[1]-e)<=4 and abs(fr(h)-f0)<.09 and not any(g is not h and abs(g[1]-h[1])<=1 and abs(g[0]-h[0])<1.35*s.sp for g in H) and -8<=h[1]<=16]
                    if c: h=min(c,key=lambda h:abs(fr(h)-f0)+.02*abs(h[1]-e)); bad.append((n,nm,s.page,round(ed[j]),round(ed[j+1]),round(s.G[i].t),round(s.sp,1),c0,o0,e,h[1],round(h[0]),h[2],h[3],round(f0,2),round(fr(h),2),str(ex[(e,f0)][0].t-ex[(e,f0)][0].bar.t),[f'{q.part}{q.uid[1]+1}' for q in ex[(e,f0)]]))
            n+=1
    import json; json.dump(MS,open(f'sc/{d}_{k}_ms'+os.environ.get('TAG','')+'.json','w')); json.dump(bad,open(f'sc/{d}_{k}_bad'+os.environ.get('TAG','')+'.json','w')); print({('五線内','下','もっと下','上','もっと上')[k_]:round(v[True]/sum(v.values()),3) for k_,v in sorted(RT.items())}); print('略記',trem,end=' '); print('玉',tot,'一致',ok,f'{ok/tot:.3f}','置き換わりの候補',len(bad))
    for b in bad[:int(os.environ.get("NB",60))]: print('  ',b)
