# 星条旗よ永遠なれ: 読み取った総譜 -> くり返しごとの指示どおりに並べた演奏データ。starplay.py 出力ファイル
from star import *
from tomidi import play,pack
import copy,sys
r=lambda a,b:list(range(a,b+1))
PASS=[(0,r(1,20)),(1,r(5,19)+r(21,85)),(1,r(86,109)),(1,r(110,141)),(2,r(86,109)),(2,r(110,139)+[142,143])]
CH={'EsCl':'Cl','Cl1':'Cl','Cl2':'Cl','ACl':'Cl','BCl':'Cl','EsCor':'Tp','Cor0':'Tp','Cor1':'Tp','Cor2':'Tp','Hn1':'Hn','Hn3':'Hn','BTb':'Tb','HpR':'Ha','HpL':'Ha','Bl':'Gl','Eu':'Eu'}
SCALE={'Picc':.92,'Fl':.92,'Ob':.86,'Cl':.76,'Fg':.92,'ASx':.86,'TSx':.86,'BSx':1.12,'Tp':1.14,'Hn':.97,'Tb':1.14,'Eu':1.08,'Tu':1.12,'Ha':.85,'Gl':1.0}
def tacet(p,no,t,k):
    a=no*4+t; rng=lambda x,y:x<=a<y  # (小節*4+拍)
    if p in('EsCl','EsCor','Cor0','Cor1','Tb','BTb') and rng(21*4+2,37*4+2): return True
    if p=='Cor2' and rng(22*4,38*4): return True
    if p in('Picc','Fl','Ob','EsCl','EsCor','Cor0') and rng(53*4+2,87*4): return True
    if p in('Cor1','Cor2','Tb','BTb') and rng(54*4,85*4+2): return True
    if p in('HpR','HpL') and (rng(4,20) or rng(61,64) or rng(65,68) or rng(85*4,110*4)or rng(141*4,142*4)): return True
    if p=='Picc' and rng(106*4,110*4): return True
    if k==1 and p in('Fl','Ob','EsCl','ACl','BCl','ASx','TSx','EsCor','Cor0','Cor1','Cor2','Tb','BTb','Eu') and rng(110*4,141*4+2): return True
    return False
def build():
    R=get(); by=defaultdict(list)
    for n in R.ev: by[n.bar.no].append(n)
    BB={b.no:b for b in R.B}; O=Obj(B=[],ev=[],dyn=defaultdict(list),hair=[],prog=[]); T=Q(0); maps={}; dropped=Counter()
    seq=[(k,no) for k,L in PASS for no in L]; start=[]
    pic={(n.bar.no,n.t-n.bar.t,n.m-12) for n in R.ev if n.part=='Picc'}
    for j,(k,no) in enumerate(seq):
        b=copy.copy(BB[no]); b.t=T; b.no=j+1; b.k=k; b.src=no; O.B.append(b); start.append(T)
        for n in by[no]:
            rel=n.t-n.bar.t; p=n.part
            if p=='Dr' or tacet(p,no,rel,k): continue
            if p=='Fl' and no>=110 and (no,rel,n.m) in pic and n.e.up is not False and (n.trl or no<143): dropped['フルートの段のピッコロ独奏']+=1; continue # 同じ段の上の声部は、ピッコロの段と同じ
            c=copy.copy(n); c.bar=b; c.t=T+rel; c.src=n; c.lab=p; c.art=set(n.art); c.gr=list(n.gr); c.after=[]
            if p=='Fl' and no>=110: c.trl=None
            if k==1 and p in('Cl1','Cl2') and 110<=no<=141 and (no,rel)<(141,2): c.m-=12; c.h=copy.copy(n.h); c.h.nom-=0; c.h.w-=12 # 1回目は小さい音符（1オクターブ下）
            if p=='Bl': c.m+=24; c.h=copy.copy(n.h); c.h.w+=0
            maps[j,id(n)]=c; O.ev.append(c); c.j=j; c.part=CH.get(p,p)
        T+=4
    for c in O.ev:
        x=c.src.tie; c.tie=None
        if x is not None: c.tie=maps.get((c.j,id(x))) or (maps.get((c.j+1,id(x))) if x.bar.no==c.src.bar.no+1 else None)
    # 鐘: 53小節の3拍目から入る最初の音は、打楽器の段に小さく書かれている
    j=[i for i,q in enumerate(seq) if q[1]==53][0]; g=[n for n in O.ev if n.lab=='Bl'][0]; c=copy.copy(g); c.bar=O.B[j]; c.t=start[j]+2; c.d=Q(2); c.m=75+24; c.tie=None; c.art=set(); O.ev.append(c)
    # 強弱
    uid=lambda p:(p,0)
    for i,(k,no) in enumerate(seq):
        b=BB[no]
        for u,L in R.dyn.items():
            if u[0] in('Dr','HpL'): continue
            for t,x in L:
                if b.t<=t<b.t+4 and no<110: x='mp' if x=='p' and no in(53,54) else x; O.dyn[u].append((start[i]+t-b.t,x)); u[0]=='HpR' and O.dyn[uid('HpL')].append((start[i]+t-b.t,x))
        for u,a,z,s in R.hair:
            if b.t<=a<b.t+4 and no<108 : 
                for v in ([u,uid('HpL')] if u[0]=='HpR' else [u]): O.hair.append((v,start[i]+a-b.t,start[i]+z-b.t,s))
            if b.t<=a<b.t+4 and no in(137,138,139) and k==2: O.hair.append((u,start[i]+a-b.t,start[i]+z-b.t,s))
        if no==54:
            for p in('BSx','Bl'): O.dyn[uid(p)].append((start[i],'mp'))
        if no==53: O.dyn[uid('Bl')].append((start[i],'mp'))
        if no==110:
            for p in {n.lab for n in O.ev}: O.dyn[uid(p)].append((start[i],('mf' if p=='Picc' else 'mp') if k==1 else 'ff'))
        if no==108: 
            for p in {n.lab for n in O.ev}-{'Picc','HpR','HpL','Bl'}: O.hair.append((uid(p),start[i],start[i]+8,-1 if k==1 else 1))
        if no==141:
            for p in {n.lab for n in O.ev}-{'Picc','Fl','Ob','EsCl','EsCor','Cor0','Cor1','Cor2','HpR','HpL','Bl'}: O.dyn[uid(p)].append((start[i]+2,'ff'))
    O.R=R; O.seq=seq; O.start=start; O.dropped=dropped; return O
def drums(O,qpm=240):
    """打楽器: 小太鼓38・大太鼓36・シンバル57（オーケストラ用の組）。時刻, 長さ, 鍵, 強さ"""
    R=O.R; BB={b.no:b for b in R.B}; o=[]; SN,BD,CY=38,36,57
    G=defaultdict(list); 
    for b in R.B:
        S=b.S; st=S.S[22]; sp=S.sp; sm=sorted({round(e.x,1) for e in b.ev[22] if e.kind=='n' and e.small})
        L=[]
        for e,t,d in b.out[22]:
            if e.kind!='n': continue
            for q in sorted({h.pos for h in e.h}): L.append((t,d,q,e.tr,set(e.art),e.x))
        G[b.no]=(L,sm)
    lv0={0:88,1:88}
    for i,(k,no) in enumerate(O.seq):
        L,sm=G[no]; T0=O.start[i]
        def lev(t):
            a=no*4+t
            if no<5: v=104
            elif no<13: v=90
            elif no<15: v=54
            elif no<17: v=90
            elif no<19: v=54
            elif no<20 or no==20 and t<2: v=90
            elif no==20: v=104
            elif no==21: v=80
            elif no<38: v=52
            elif no<54: v=102
            elif no<106: v=104
            elif no<108: v=100
            elif no<110: x=float(a-432)/8; v=100-46*x if k==1 else 100+12*x
            else: v=58 if k==1 else 106
            for h0,h1,s in((5,6,1),(9,10,1),(12,13,1),(26,27,1),(28,29.75,-1),(42,43,1),(44,45.75,-1)):
                if h0*4<=a<h1*4: v+=s*10*float(a-h0*4)/float((h1-h0)*4)
            return v
        if 54<=no<=85 or no==53 and False: continue # トリオの太鼓は [tacet]
        snare=sorted((q for q in L if q[2]==7 and not(no==53 and q[0]==2)),key=lambda q:q[0]); xs=[q[5] for q in snare]
        for t,d,p,tr,art,x in snare:
            v=lev(t)+(12 if art&{'acc','marc'} else 0)
            g=[z for z in sm if z<x and not any(z<y<x for y in xs)]
            for w,z in enumerate(reversed(g)): o.append((T0+t-Q(1,10)*(w+1),Q(9,100),SN,v-22)) # 前打ち
            if tr:
                u=Q(1,4) if 60/qpm/8<.03 and False else Q(1,6); n=int(d/u)
                for m in range(n): o.append((T0+t+u*m,u*Q(9,10),SN,lev(t+u*m)+(12 if art&{'acc','marc'} and m==0 else 0)-(8 if m else 0)-(3 if m%2 else 0)))
            else: o.append((T0+t,d*Q(9,10),SN,v))
        cym_with_bd=(no<22 or 38<=no<54 or no in(88,89,92,93) or no>=110 and k==2) # シンバルは大太鼓と一緒に打つ習慣。22-37小節は [- Cyms.]
        bd=sorted((q for q in L if q[2]==3),key=lambda q:q[0])
        for t,d,p,tr,art,x in bd:
            if no==109 and k==1: continue # [2nd X]
            sfz=no in(38,45,46) and t==2 or no in(138,139) and k==2 and t==0
            v=lev(t)+(10 if art&{'acc','marc'} else 0)+(16 if sfz else 0)
            o.append((T0+t,Q(1),BD,v)); 
            if cym_with_bd: o.append((T0+t,Q(1),CY,v*(.95 if sfz or no in(88,89,92,93,143) else .62)))
        for t,d,p,tr,art,x in L:
            if p in(0,-2) and not(no in(38,45,46,138,139)): o.append((T0+t,d,CY,104 if d>1 or p==-2 else 92))
    D={}
    for t,d,k,v in o: 
        q=(max(t,Q(0)),k); v=max(12,min(124,round(v))); D[q]=(max(d,D.get(q,(0,0))[0]),max(v,D.get(q,(0,0))[1]))
    return [(t,d,'Dr',k,v) for (t,k),(d,v) in sorted(D.items())]
def data():
    O=build(); f=240; i=[j for j,q in enumerate(O.seq) if q==(2,109)][0]; a=O.start[i]
    tempo=[(Q(0),f),(a+1,f*.95),(a+2,f*.9),(a+3,f*.85),(a+4,f)]
    D=play(O,'ms',[b.no for b in O.B],tempo,'スーザ 星条旗よ永遠なれ',[])
    D['notes']=sorted([(t,d,p,k,max(12,min(124,round(v*SCALE.get(p,1))))) for t,d,p,k,v in D['notes']]+drums(O),key=lambda n:(n[0],n[2],n[3])); return O,D
if __name__=='__main__':
    O,D=data(); J=pack(D,sys.argv[1]); N=J['notes']; print(len(N),'音',Counter(n[2] for n in N),'小節',len(O.B),'分',round(float(D['length'])/240,2),dict(O.dropped)); print('短い',sum(1 for n in N if n[1]/1920/4<.012),'tempo',D['tempo'],'ctl',len(D['ctl'])); print({p:(min(n[4] for n in N if n[2]==p),max(n[4] for n in N if n[2]==p),min(n[3] for n in N if n[2]==p),max(n[3] for n in N if n[2]==p)) for p in dict.fromkeys(n[2] for n in N)})
