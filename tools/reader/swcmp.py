# 「白鳥の湖」: 元データの全部の音を、1900年の初版(IMSLP #247444)の印刷から機械で拾った玉の高さと突き合わせる
# 段の並び(どの奏者の段か)と、時刻と横位置の対応は、いちばん多く合うように決める。 swcmp.py 作業フォルダ(sys.pkl と sw/d_ページ.txt)
import sys,pickle,json,os
from sw import *
from swfix import fixed
BOT={'G':30,'F':18,'C3':24,'C4':22}
CLF={'Va':['C3','G'],'Vc':['F','C4','G'],'VcS':['F','C4','G'],'Fg':['F','C4'],'Cb':['F','C4'],'Hn':['G','F'],'Tb':['C3','C4','F'],'Ha':['G','F']}
GR=[('Picc',(0,)),('Fl',(0,)),('Fl',(1,)),('Fl',(0,1)),('Ob',(0,)),('Ob',(1,)),('Ob',(0,1)),('Cl',(0,)),('Cl',(1,)),('Cl',(0,1)),('Fg',(0,)),('Fg',(1,)),('Fg',(0,1)),('Hn',(0,)),('Hn',(1,)),('Hn',(0,1)),('Hn',(2,)),('Hn',(3,)),('Hn',(2,3)),('Tp',(0,)),('Tp',(1,)),('Tp',(0,1)),('Tp',(2,)),('Tp',(3,)),('Tp',(2,3)),
    ('Tb',(0,1)),('Tb',(2,)),('Tb',(3,)),('Tb',(2,3)),('Tim',(0,)),('Tri',(0,)),('PC',()),('Ha',(0,)),('Ha',(1,)),('So',(0,)),('VcS',(0,)),('Vn1',(0,)),('Vn2',(0,)),('Va',(0,)),('Vc',(0,)),('Cb',(0,)),('VcCb',())]
def scanpage(W,p):
    T=open(f'{W}/sw/d_{p}.txt').read().split('\n'); sp=float(T[0].split()[4]); St=[]
    for i,l in enumerate(T):
        if not l.startswith('staff'): continue
        w=l.split(); f=lambda q:q.split(':')
        St.append(Obj(t=float(w[2]),sp=float(w[3]),a=int(w[4]),b=int(w[5]),C=[tuple(map(int,q.split('-'))) for q in T[i+1].split()[1:] if q.count('-')==1],H=[(float(f(q)[0]),int(f(q)[1]),int(f(q)[2]),float(f(q)[3])) for q in T[i+2].split()[1:]],RW=[(float(f(q)[0]),int(f(q)[1]),float(f(q)[2])) for q in T[i+3].split()[1:]]))
    return sp,sorted(St,key=lambda s:s.t)
WW='Picc1 Fl1 Fl2 Ob12 Cl12 Fg12 Hn12 Hn34 Tp12 Tp34 Tb12 Tb34 Tim1 '; ST5=' Vn11 Vn21 Va1 Vc1 Cb1'
FULL={(1,18):'Fl1 Fl2 Ob12 Cl12 Fg12 Hn12 Hn34 Tp12 Tb12 Tb34 Tim1 Ha1 Ha2'+ST5,(2,23):'Picc1 Fl1 Fl2 Ob1 Ob2 Cl1 Cl2 Fg1 Fg2 Hn12 Hn34 Tp12 Tp34 Tb12 Tb34 Tim1 Tri1 PC'+ST5,(3,18):WW+ST5,(4,20):WW+'Ha1 Ha2'+ST5,(4,22):WW+'Ha1 Ha2 So1 VcS1'+ST5,(5,20):WW+'Tri1 PC'+ST5,(6,19):WW+'PC'+ST5,(7,22):WW+'PC Tri1 Ha1 Ha2'+ST5} # 全部の楽器がそろった段の並び（初版の各曲の最初のページから）
CUT={22:[9,8],83:[6,10],52:[9,10],50:[10,10],88:[11,11]}
FIXN={(26,0):137,(67,0):5,(87,1):47,(83,1):26,(92,0):70,(92,1):73,(54,0):1,(66,0):1,(2,0):1,(14,0):1,(79,0):1,(99,0):1,(49,0):1}
def fit(x0,C,E,sp): # E=打ち直しから見こんだ位置, C=(段の数,位置) の候補
    n=len(E); best={-1:(0,[],0)}
    for e in E:
        nb={}
        for j,(c,pa,dr) in best.items():
            for m in range(j+1,len(C)):
                w=abs(C[m][1]-e-dr)/sp
                if w<9:
                    v=c+w-C[m][0]*3
                    if m not in nb or v<nb[m][0]: nb[m]=(v,pa+[C[m][1]],.6*(C[m][1]-e)+.4*dr)
            v=c+9
            if j not in nb or v<nb[j][0]: nb[j]=(v,pa+[e+dr],dr)
        best=nb
    return min(best.values(),key=lambda t:t[0])[1]
def systems(W):
    S=[]; seen=Counter()
    for s in pickle.load(open(W+'/sys.pkl','rb')):
        if s['n']==1 and s['bars']==0 or s['p']==56: continue
        if s['p']==64: s['k']=4
        if s['p']==65: s['k']=4
        if s['num'] or not S or S[-1]['p']!=s['p'] or s['p']==83 and seen[83]==1: 
            i=seen[s['p']]; seen[s['p']]+=1; s['no']=FIXN.get((s['p'],i)) or int(s['num']); S.append(s)
        else: S[-1]['n']+=s['n']; S[-1]['lab']+=s['lab']
    return S
def main(W):
    R={k:fixed(k,False) for k in range(1,8)}; S=systems(W); EV={}
    for k,r in R.items():
        d=defaultdict(list)
        for n in r.ev:
            if getattr(n,'exp',False): continue
            d[n.part,n.uid[1],n.bar.no].append((n.t-n.bar.t,n.h.let[1]*7+n.h.let[0]-7*n.h.shift,n))
        EV[k]=d
    LAST={k:len(r.B) for k,r in R.items()}; tot=Counter();hit=Counter();MS=[];EX=[];HX=[];LAY=[];GEO={}
    bypage=defaultdict(list)
    for s in S: bypage[s['p']].append(s)
    AN=json.load(open(W+'/swfix.json')) if os.path.exists(W+'/swfix.json') else {}
    for p in sorted(bypage):
        sp,St=scanpage(W,p); SS=bypage[p]; allS=S
        # ページの中の系の切れ目: いちばん段の数が合う所。段の数は打ち直しと同じ(打楽器だけ違う)
        need=[s['n'] for s in SS]
        if len(SS)==1: cuts=[len(St)]
        elif sum(need)==len(St): cuts=need
        else:
            cuts=CUT.get(p) or AN.get('cut',{}).get(str(p))
            if not cuts: print('系の切れ目が分からない',p,len(St),need); continue
        j=0
        for s,c in zip(SS,cuts):
            G=St[j:j+c]; j+=c; k=s['k']; i=allS.index(s); nx=allS[i+1] if i+1<len(allS) else None; n0=s['no']; n1=nx['no'] if nx and nx['k']==k else (8 if p==55 else LAST[k]+1); nb=n1-n0
            if p==55 and s is SS[-1]: n1=8; nb=n1-n0
            x0=min(g.a for g in G); X=sorted((x+y)/2 for g in G for x,y in g.C if y-x<sp*1.1); cl=[]
            for x in X:
                if cl and x-cl[-1][-1]<.45*sp: cl[-1].append(x)
                else: cl.append([x])
            C=[(len(c)/len(G),sum(c)/len(c)) for c in cl if sum(c)/len(c)>x0+6*sp]; xr=statistics_med([g.b for g in G]); bl=[]
            for w,x in C:
                if w<.6: continue
                if bl and x-bl[-1]<1.8*sp: bl[-1]=x
                else: bl.append(x)
            q=AN.get('bl',{}).get(f'{p},{SS.index(s)}')
            if q: bl=q
            if len(bl)==nb+1 and (bl[0]<x0+15*sp or p in(2,14,49,54,79,99)): bl=bl[1:]
            if len(bl)!=nb and s['bl']: # 打ち直しの小節線の並びを手がかりに選ぶ
                z=s['bl'][-1]; b=s['bl']; h0=max(x for w,x in C if w>.5); C2=[c for c in C if c[0]>=.25]; a0=(min(x for w,x in C if w>.5) if p in(2,14,49,54,66,79,99) else x0); q_=fit(x0,C2,[a0+(x-s['x0'])/(z-s['x0'])*(h0-a0) for x in b][-nb:],sp); print('  小節線の決め直し',p,SS.index(s),len(bl),'->',[round(x) for x in q_]); bl=q_
            if len(bl)!=nb: print('小節線',k,p,'系',SS.index(s),'小節',n0,'要る',nb,'ある',len(bl),[round(x) for x in bl]); continue
            ed=[x0+5*sp]+bl
            # 段ごと・組ごとの合い具合
            def exp(g,no):
                pt,us=g; o=[]
                if pt=='PC': return []
                if pt=='VcCb': return exp(('Vc',(0,)),no)
                for u in us: o+=EV[k].get((pt,u,no),[])
                return o
            def rate(g,st): # (合った数, 書かれた数)
                pt=g[0]; m=t=0
                for q in range(nb):
                    L=exp(g,n0+q); P={h[1] for h in st.RW if ed[q]-.3*sp<h[0]<ed[q+1]}; 
                    if not L:
                        m+=.0; 
                        z=len({h[1] for h in st.H if ed[q]+1*sp<h[0]<ed[q+1]-.5*sp and h[3]>.96 and h[1] not in(4,5,6)}); m-=.5*min(z,3); continue
                    e={a for _,a,_ in L}; t+=len(e); m+=max(sum(1 for a in e if a-BOT[c] in P) for c in CLF.get(pt if pt!='VcCb' else 'Vc',['G' if pt in('Picc','Fl','Ob','Cl','Tp','So','Vn1','Vn2') else 'F']))
                return m,t
            N=len(G); has=lambda g:sum(len({a for _,a,_ in exp(g,n0+q)}) for q in range(nb))
            RT=[[rate(g,st) for g in GR] for st in G]
            solo={('Fl',2):0}
            # 上から順に組を割り当てる。使った奏者は一度だけ。取り残した奏者の音の数だけ損
            import functools
            U=[{(g[0],u) for u in g[1]} if g[0] not in('VcCb',) else {('Vc',0),('Cb',0)} for g in GR]
            order=[]; 
            for g in GR:
                for u in g[1]:
                    if (g[0],u) not in order: order.append((g[0],u))
            H={u:sum(len({a for _,a,_ in EV[k].get((u[0],u[1],n0+q),[])}) for q in range(nb)) for u in order}
            best={(0,frozenset()):(0,[])}; PC='PC'
            st_=[(0.0,[],-1,frozenset())]
            for i_ in range(N):
                nw={}
                for sc,pa,g_,used in st_:
                    for gi in range(g_+1,len(GR)):
                        if U[gi]&used: continue
                        m,t=RT[i_][gi]; 
                        if GR[gi][0] in('PC','Tri','Tim','Cym'): v=-.4 if GR[gi][0]!='Tim' else (m if t else -.1)
                        else: v=2*m-1.0*t if t else m-.05
                        v-=.01*(len(GR[gi][1])==1 and GR[gi][0] in('Fl','Ob','Cl','Fg','Hn','Tp'))
                        us=used|U[gi]; key=(gi,us); e=(sc+v,pa+[gi],gi,us)
                        if key not in nw or nw[key][0]<e[0]: nw[key]=e
                st_=sorted(nw.values(),key=lambda e:-e[0])[:400]
            F_=FULL.get((k,N)) if len(SS)==1 else None
            if F_: lay=[next(g for g in GR if g[0]+''.join(str(u+1) for u in g[1])==w) for w in F_.split()]; lost=[]; fin=(0,)
            else:
                if not st_: print('段を割り当てられない',p,N,[max(range(len(GR)),key=lambda g:RT[i_][g][0]) for i_ in range(N)]); continue
                fin=max(st_,key=lambda e:e[0]-sum(v for u,v in H.items() if u not in e[3] and u[0] not in('Tri','Cym','BD')))
                lay=[GR[g] for g in fin[1]]; lost=[(u,v) for u,v in H.items() if v and u not in fin[3] and u[0] not in('Tri','Cym','BD')]
            LAY.append((k,p,n0,nb,[g[0]+''.join(str(u+1) for u in g[1]) for g in lay],lost,round(fin[0])))
            for q in range(nb): GEO[f'{k},{n0+q}']=dict(p=p,sp=sp,l=ed[q],r=ed[q+1],S={g[0]+''.join(str(u+1) for u in g[1]):(st.t,st.sp) for g,st in zip(lay,G)})
            for q in range(nb):
                no=n0+q; l,r=ed[q],ed[q+1]; E=[(g,st,exp(g,no)) for g,st in zip(lay,G) if g[0] not in('Tri','PC')]
                # 音部記号と、オクターブ記号のずれを段ごとに選ぶ
                info=[]
                for g,st,L in E:
                    e={a for _,a,_ in L}; P={h[1] for h in st.RW if l-.3*sp<h[0]<r}; pt=g[0]
                    cs=[(sum(1 for a in e if a-BOT[c]+o in P)-(.6 if o else 0)-.01*ci,c,o) for ci,c in enumerate(CLF.get('Vc' if pt=='VcCb' else pt,['G' if pt in('Picc','Fl','Ob','Cl','Tp','So','Vn1','Vn2') else 'F'])) for o in (0,-7,7)]; info.append(max(cs)[1:] if e else ('G',0))
                TT=sorted({t for _,_,L in E for t,_,_ in L}); XS=sorted({round(h[0]/3)*3 for g,st,L in E for h in st.RW if l+.3*sp<h[0]<r-.2*sp and h[2]>.8})
                if TT and XS:
                    nT=len(TT); sc=[[0]*len(XS) for _ in TT]; blen=R[k].B[no-1].len
                    for (g,st,L),(c,o) in zip(E,info):
                        D=defaultdict(set)
                        for t,a,_ in L: D[t].add(a-BOT[c]+o)
                        RW=[h for h in st.RW if l-.3*sp<h[0]<r]
                        for ti,t in enumerate(TT):
                            if t not in D: continue
                            for h in RW:
                                if h[1] in D[t]:
                                    for xi,x in enumerate(XS):
                                        if abs(x-h[0])<.75*sp: sc[ti][xi]+=(1-abs(x-h[0])/(1.5*sp))*h[2]/len(D[t])
                    pv=[(sc[0][x]-.002*abs(XS[x]-l-2*sp)/sp,[x]) for x in range(len(XS))]
                    for ti in range(1,nT):
                        nw=[];bi=None
                        ptr=0; bst=(-1e9,None)
                        for xi,x in enumerate(XS):
                            while ptr<len(XS) and XS[ptr]<=x-.8*sp:
                                if pv[ptr][0]>bst[0]: bst=pv[ptr]
                                ptr+=1
                            f=float(TT[ti]/blen)*(r-l)+l
                            nw.append((bst[0]+sc[ti][xi]-.03*abs(x-f)/sp/ max(1,(r-l)/sp/12),(bst[1] or [])+[xi]) if bst[1] is not None else (-1e9,None))
                        pv=nw
                    b_=max(pv,key=lambda e:e[0]); XT={t:XS[x] for t,x in zip(TT,b_[1])} if b_[1] else {}
                else: XT={}
                for (g,st,L),(c,o) in zip(E,info):
                    nm=g[0]+''.join(str(u+1) for u in g[1]); use=[]
                    for t,a in sorted({(t,a) for t,a,_ in L}):
                        x=XT.get(t); po=a-BOT[c]+o; tot[k]+=1; ok=x is not None and [h for h in st.RW if h[1]==po and abs(h[0]-x)<1.5*sp]
                        if ok: hit[k]+=1; use.append((min(ok,key=lambda h:abs(h[0]-x))[0],po)); HX.append((k,no,nm,p,str(t),po,round(use[-1][0])))
                        else:
                            near=sorted({h[1] for h in st.H if x is not None and abs(h[0]-x)<1.2*sp and h[3]>.93 and 0<abs(h[1]-po)<=7}); MS.append((k,no,nm,p,str(t),po,near,round(x or 0),sorted(a_-BOT[c]+o for t_,a_ in {(t_,a_) for t_,a_,_ in L} if t_==t),sorted({(h[1],round(h[2],2)) for h in st.RW if x is not None and abs(h[0]-x)<1.3*sp and h[2]>.8}),c+str(o)))
                    ex=[h for h in st.H if l+.8*sp<h[0]<r-.5*sp and h[3]>.955 and h[2] in(1,2) and -7<=h[1]<=16 and not any(abs(h[0]-u)<1.4*sp and abs(h[1]-q_)<=1 for u,q_ in use)]
                    if ex: EX.append((k,no,nm,p,[(round(h[0]),h[1],h[2],h[3]) for h in ex],len(L)))
    for l in LAY: print('段',l[0],'p%d'%l[1],l[2],'+%d'%l[3],l[6],' '.join(l[4]),'★取り残し' if l[5] else '',l[5] or '')
    print({k:(tot[k],round(hit[k]/tot[k],4)) for k in tot},'見つからない',len(MS),'余り',len(EX)); json.dump(dict(MS=MS,EX=EX,HX=HX,GEO=GEO,LAY=LAY),open(W+'/swout.json','w'))
def statistics_med(L): return sorted(L)[len(L)//2]
if __name__=='__main__': main(sys.argv[1])
