# 「木星」: 打ち直し版の全部の音を、初版の印刷譜(IMSLP #15436)から機械で拾った玉の高さと突き合わせる
# （ページも小節の区切りも同じ。印刷では2〜3人が1つの段にまとめて書かれ、休みの段も省かれていない）  jucmp.py 作業フォルダ → 作業フォルダ/juout.json
import sys,json,os
from ju import *
from swcmp import scanpage,fit,CLF,BOT
CLF['Tb']=['T','F']; CLF['BTb']=['F']; CLF['Va']=['C3','G']; CLF['Vc']=['F','T','G']; CLF['Fg']=['F','T']; CLF['Cfg']=CLF['Tu']=CLF['Cb']=['F']; BOT['T']=3*7+1 # テノール記号（いちばん下の線が D3）
Q_='Picc.12 Fl.12 Ob.123 CA.1 Cl.123 BCl.1 Fg.123 Cfg.1 Hn.12 Hn.34 Hn.56 Tp.12 Tp.34 Tb.12 BTb.1 TTu.1 Tu.1 Tim.1 Tim.2 '.split(); ST='Vn1.1 Vn2.1 Va.1 Vc.1 Cb.1'.split(); H2=['Ha.13','Ha.24']; w=str.split; WW=w('Picc.12 Fl.12 Ob.123 CA.1 Cl.123')
LAY={1:[Q_+['Glk.1']+H2+ST],5:[w('Picc.12 Fl.12 Ob.123 Cl.123 Fg.123 Hn.12 Hn.34 Tp.12')+ST,w('Picc.12 Fl.12 Ob.123 Cl.123 Fg.123 Cfg.1 Hn.12 Hn.34 Hn.56 Tp.12')+ST],
 6:[WW+w('Fg.123 Hn.12 Hn.34 Hn.56 Tp.12')+ST,w('Picc.12 Fl.12 Cl.123 Tp.12 Tp.34')+ST],10:[w('Picc.12 Fl.12 Ob.123 BCl.1 Fg.123')+ST,WW+w('BCl.1 Fg.123 Tp.12 Tp.34')+ST],
 18:[w('Cl.123 BCl.1 Fg.123 Cfg.1 Hn.12 Hn.34 Hn.56 Tim.1 Tim.2')+ST,WW+w('BCl.1 Fg.123 Cfg.1')+ST],19:[w('Picc.12 Fl.12 Ob.123 CA.1 BCl.1 Fg.123 Tim.1 Tim.2')+ST,w('Cl.123 BCl.1 Fg.123 Cfg.1 Hn.12 Hn.34 Hn.56 Tim.1 Tim.2')+H2+ST],
 23:[WW+ST,WW+w('BCl.1 Fg.123 Cfg.1')+ST],27:[w('Ob.123 Cl.123 Fg.123 Hn.12 Hn.34 Tp.12')+ST,WW+w('Fg.123 Hn.12 Hn.34 Tp.12')+ST],32:[w('Fl.12 Ob.123 CA.1 Fg.123 Cfg.1')+ST,WW+w('Fg.123 Cfg.1 Hn.12 Tp.12 Glk.1')+ST],
 37:[Q_+['Glk.1']+w('Ha.1 Ha.2 Ha.3 Ha.4')+ST],38:[Q_+w('Ha.1 Ha.2 Ha.3 Ha.4')+ST]}
for p_ in(20,21,22): LAY[p_]=[Q_+H2+ST]
for p_ in(8,9,15,16,30,31,33,35,36,39,40): LAY[p_]=[Q_+['Glk.1']+ST]
BADSTAFF={6:[16],38:[26]} # ページの中で、五線ではないものを五線と見た所
BARS={(1,0):[992,1238,1494,1760,2019,2283],(21,0):[557,718,904,1077,1233,1400,1559,1724,1883,2045,2209],(22,0):[627,778,941,1117,1261,1419,1580,1756,1914,2095,2292],(39,0):[795,1545,1757,1919,2089,2265]} # 目で見て決めた小節線
def layout(p): return LAY.get(p,[Q_+ST])
def cols(St,sp,x0):
    X=sorted((x+y)/2 for g in St for x,y in g.C if y-x<sp*1.1); cl=[]
    for x in X:
        if cl and x-cl[-1][-1]<.45*sp: cl[-1].append(x)
        else: cl.append([x])
    return [(len(c)/len(St),sum(c)/len(c)) for c in cl if sum(c)/len(c)>x0+4*sp]
def main(W,R=None,out='juout.json'):
    R=R or load(); M=R.M; EV=defaultdict(list)
    SK={}
    for si,s in enumerate(M):
        lay=layout(s.page-76)[s.ui]; SK[si]=lay
        for i,l in enumerate(s.lab):
            if s.S[i].n!=5: continue
            k,n_=l.split('.'); s.key_=getattr(s,'key_',{}); s.key_[i]=next((q for q in lay if q.split('.')[0]==k and n_ in q.split('.')[1]),None)
            if s.key_[i] is None and not all(b.out[i]=='rep' or all(e.kind!='n' for e in b.ev[i]) for b in R.B if b.sys==si): print('印刷に無い段',s.page,l)
    for n in R.ev:
        if n.part in('Tri','Tamb','Cym','BD') or getattr(n,'exp',False): continue
        EV[n.si,M[n.si].key_[n.i],n.bar.no].append((n.t-n.bar.t,n.h.let[1]*7+n.h.let[0],n))
    tot=Counter();hit=Counter();MS=[];EX=[];HX=[];GEO={};OCT=[]; import shutil
    os.makedirs(W+'/sw',exist_ok=True); off=defaultdict(int)
    for si,s in enumerate(M):
        p=s.page-76
        T=open(f'{W}/hb/d_{p}.txt').read(); bk=f'{W}/sw/d_{900+p}.txt'; open(bk,'w').write(T); sp,St=scanpage(W,900+p)
        F=SK[si]; St=[q for q in St if q.b-q.a>.7*max(z.b-z.a for z in St)]
        if p in BADSTAFF: St=[q for j,q in enumerate(St) if j not in BADSTAFF[p]]
        G=St[off[p]:off[p]+len(F)]; off[p]+=len(F)
        if len(G)!=len(F): print('段の数',p,len(G),len(F)); continue
        bs=[b for b in R.B if b.sys==si]; nb=len(bs); x0=sorted(g.a for g in G)[len(G)//4]; xr=sorted(g.b for g in G)[len(G)//2]
        C=cols(G,sp,x0); bl=[]
        for th in(.9,.7,.5): # 音部記号と調号のあたりは除く
            bl=[]
            for w,x in C:
                if w<th or x<x0+8*sp: continue
                if bl and x-bl[-1]<1.8*sp: bl[-1]=x
                else: bl.append(x)
            if len(bl)==nb: break
        if (p,s.ui) in BARS: bl=BARS[p,s.ui]
        if len(bl)!=nb:
            C2=[c for c in C if c[0]>=.3]; h0=max(x for w,x in C2); z=bs[-1].x1; a=[x0+(b.x1-s.x0)/(z-s.x0)*(h0-x0) for b in bs]; q=fit(x0,C2,a,sp); print('小節線の決め直し',p,s.ui,len(bl),'->',[round(x) for x in q],nb); print('   候補',[(round(w,2),round(x)) for w,x in C if w>.45],round(x0),round(sp,1)); bl=q
        ed=[x0+5*sp]+bl
        for q,b in enumerate(bs):
            GEO[b.no]=dict(p=p,sp=sp,l=ed[q],r=ed[q+1],S={i:(st.t,st.sp) for i,st in zip(F,G)})
            l,r=ed[q],ed[q+1]; E=[(i,st,EV.get((si,i,b.no),[])) for i,st in zip(F,G)]; info=[]
            for i,st,L in E:
                pt=name0(i); e={a for _,a,_ in L}; P_={h[1] for h in st.RW if l-.3*sp<h[0]<r}
                cs=[(sum(1 for a in e if a-BOT[c]+o in P_)-(.6 if o else 0)-.01*ci,c,o) for ci,c in enumerate(CLF.get({'VC':'Vc'}.get(pt,pt),['F' if pt=='Tim' else 'G'])) for o in (0,-7,7)]; info.append(max(cs)[1:] if e else ('G',0))
            OCT+=[(b.no,i,c_[1],c_[0]) for (i,_,L),c_ in zip(E,info) if L and c_[1]]
            TT=sorted({t for _,_,L in E for t,_,_ in L}); XS=sorted({round(h[0]/3)*3 for i,st,L in E for h in st.RW if l+.3*sp<h[0]<r-.2*sp and h[2]>.8}); XT={}
            if TT and XS:
                sc=[[0]*len(XS) for _ in TT]
                for (i,st,L),(c,o) in zip(E,info):
                    D=defaultdict(set)
                    for t,a,_ in L: D[t].add(a-BOT[c]+o)
                    RW=[h for h in st.RW if l-.3*sp<h[0]<r]
                    for ti,t in enumerate(TT):
                        for h in RW:
                            if h[1] in D.get(t,()):
                                for xi,x in enumerate(XS):
                                    if abs(x-h[0])<.75*sp: sc[ti][xi]+=(1-abs(x-h[0])/(1.5*sp))*h[2]/len(D[t])
                pv=[(sc[0][x]-.002*abs(XS[x]-l-2*sp)/sp,[x]) for x in range(len(XS))]
                for ti in range(1,len(TT)):
                    nw=[];ptr=0;bst=(-1e9,None); gap=.8*sp if TT[ti]-TT[ti-1]>=Q(1,4) else .35*sp
                    for xi,x in enumerate(XS):
                        while ptr<len(XS) and XS[ptr]<=x-gap:
                            if pv[ptr][0]>bst[0]: bst=pv[ptr]
                            ptr+=1
                        f=float(TT[ti]/b.len)*(r-l)+l; nw.append((bst[0]+sc[ti][xi]-.03*abs(x-f)/sp/max(1,(r-l)/sp/12),bst[1]+[xi]) if bst[1] is not None else (-1e9,None))
                    pv=nw
                b_=max(pv,key=lambda e:e[0]); XT={t:XS[x] for t,x in zip(TT,b_[1])} if b_[1] else {}
            for (i,st,L),(c,o) in zip(E,info):
                nm=i; use=[]; V=sorted({(t,a) for t,a,_ in L})
                for t,a in V:
                    x=XT.get(t); po=a-BOT[c]+o; tot[nm]+=1; ok=x is not None and [h for h in st.RW if h[1]==po and abs(h[0]-x)<1.5*sp]
                    if ok: hit[nm]+=1; use.append((min(ok,key=lambda h:abs(h[0]-x))[0],po)); HX.append((b.no,nm,str(t),po,round(use[-1][0])))
                    else: MS.append((b.no,nm,str(t),po,sorted({h[1] for h in st.H if x is not None and abs(h[0]-x)<1.2*sp and h[3]>.93 and 0<abs(h[1]-po)<=7}),round(x or 0)))
                ex=[h for h in st.H if l+.8*sp<h[0]<r-.5*sp and h[3]>.955 and h[2] in(1,2) and -7<=h[1]<=16 and not any(abs(h[0]-u)<1.4*sp and abs(h[1]-z)<=1 for u,z in use)]
                if ex: EX.append((b.no,nm,[(round(h[0]),h[1],h[2],h[3]) for h in ex],len(L)))
    print('オクターブ',OCT)
    print({k:(tot[k],round(hit[k]/tot[k],3)) for k in tot}); print('全部',sum(tot.values()),round(sum(hit.values())/sum(tot.values()),4),'見つからない',len(MS),'余り',len(EX)); json.dump(dict(MS=MS,EX=EX,HX=HX,GEO=GEO),open(W+'/'+out,'w')); return R
def name0(l): return l.split('(')[0].split()[0].split('.')[0]
def tosw(W): # swver/swall/swacc と同じ形にして 作業フォルダ/juw に置く
    J=json.load(open(W+'/juout.json')); G=J['GEO']; o=W+'/juw'; os.makedirs(o+'/sw',exist_ok=True); p_=lambda b:G[str(b)]['p']
    json.dump(dict(HX=[[1,b,nm,p_(b),t,po,x] for b,nm,t,po,x in J['HX']],MS=[[1,b,nm,p_(b),t,po,near,x] for b,nm,t,po,near,x in J['MS']],GEO={'1,'+k:v for k,v in G.items()}),open(o+'/swout.json','w'))
    for p in {v['p'] for v in G.values()}:
        for a,b in((f'{W}/hb/k_{p}.png',f'{o}/sw/kd_{p}.png'),(f'{W}/hb/d_{p}.txt',f'{o}/sw/d_{p}.txt')):
            if not os.path.lexists(b): os.symlink(a,b)
if __name__=='__main__':
    from jufix import fixed
    R,f=fixed(); print('指定ちがい',f.bad); main(sys.argv[1],R); tosw(sys.argv[1])
