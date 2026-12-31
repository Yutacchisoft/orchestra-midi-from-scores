# スメタナ モルダウ: Sibelius で打ち直された総譜(IMSLP #370170, Moris Haim, 2015)を読む
import os,sys; os.environ['BADOK']='1'
from pms import *
import pms
from ms2 import solve,build
pms.OLDHORN=False
VCB={32,52,53,56,57,58,59,60,*range(71,87),100} # いちばん下の段が「チェロ2とコントラバス」の頁（印刷譜の段の名前で確認）
PT={'Picc':12,'Fl':0,'Ob':0,'Fg':0,'Tb':0,'BTb':0,'Tim':0,'Tri':0,'BD':0,'Ha':0,'Vn1':0,'Vn2':0,'Va':0,'Vc':0,'Cb':-12}
def lab(s):
    """段の名前を (パート 奏者) にそろえる。移調は印刷譜の表示で決めた"""
    p=s.page; m=int(s.num or 1); L=[re.sub(r'[^\w. {]','',l).strip() for l in s.lab]; o=[]; c=Counter()
    for i,l in enumerate(L):
        w=l.lower()
        if l in('','{'): k='Ha'
        elif w.startswith('picc'): k='Picc'
        elif w.startswith('fl'): k='Fl'
        elif w.startswith('ob'): k='Ob'
        elif w.startswith('cl'): k='Cl'
        elif w.startswith(('bsn','bassoon')): k='Fg'
        elif 'hn' in w or 'horn' in w: k='Hn' if not(p==59 and c['Hn']==2) else 'Tp'
        elif 'tpt' in w or 'trumpet' in w: k='Tp'
        elif w.startswith(('b. tbn','bass tromb')): k='BTb'
        elif w.startswith(('tbn','tenor')): k='Tb'
        elif w.startswith('timp'): k='Tim'
        elif w.startswith('tri'): k='Tri'
        elif w.startswith(('b. d','bass dr')): k='BD'
        elif w in('vln. ii','violin ii'): k='Vn2'
        elif w in('vln. i','violin i'): k='Vn1'
        elif w.startswith(('vla','viola')): k='Va'
        elif w.startswith(('vc','violonc')): k='Vc'
        elif w.startswith('cb'): k='Cb'
        else: raise SystemExit('知らない段 '+repr(l))
        c[k]+=1; o.append(f'{k}.{c[k]}')
    if o[-1].startswith(('Vc','Cb')) : o[-1]='VC.2' if p in VCB else 'Cb.1' if p<41 or p>41 and not 42<=p<=49 else o[-1]
    return o
def tran(l,p,m):
    k=l.split('.')[0]
    if k=='VC': return 'Vc',0
    if k=='Cl': return k,0 if m<172 or 240<=m<330 else -2 if m<240 else -3
    if k=='Hn': return k,-12 if m<187 or 237<=m<333 else -8 if m>=333 else -9 if l=='Hn.1' else -7
    if k=='Tp': return k,0 if m<229 else 4
    return k,PT[k]
def movs(fn='mo_ha/a.pdf'):
    M=read_ms(P+fn)
    for s in M: # オクターブ記号: OpusSpecial の「“」と、その右の横線
        for t in s.tx:
            if t.f=='OpusSpecialStd' and '“' in t.t:
                L=[l for l in s.LN if abs(l[1]-l[3])<.05 and 0<min(l[0],l[2])-t.x<14 and -1<l[1]-t.y<7]
                if L: l=L[0]; s.gl.append(Obj(k='8va',x=t.x-2,y=l[1],s=14.17,c=0))
                else: print('横線のない8',s.page,round(t.x),round(t.y))
    for s in M: s.lab0=s.lab; s.m0=int(s.num or 1); s.lab=[f'{l} {s.page} {s.m0}' for l in lab(s)]
    return M
def name(l): a,p,m=l.split(); return tran(a,int(p),int(m))
def half(E): # 6/8 で、1拍半ずつの前半・後半がそれぞれ2・4・7・8個などに等分されている小節
    n=len(E); u=[e.b for e in E]
    if any(e.kind!='n' for e in E): return None
    cut=[k for k in range(1,n) if u[k]!=u[k-1]]
    k=cut[0] if len(cut)==1 else n//2 if not cut and n in(4,8,14) else None
    if k is None: return None
    o=[]
    for t,g in((Q(0),E[:k]),(Q(3,2),E[k:])):
        d=Q(3,2)/len(g); o+=[(e,t+j*d,d) for j,e in enumerate(g)]
    return o
def fixbar(b,L):
    """決まった読み方では解けない小節（どれも印刷譜を見て決めた）"""
    S=b.S; ix={l.split('(')[0].split()[0]:i for i,l in enumerate(S.lab)}; ev=lambda l:sorted([e for e in b.ev[ix[l]] if not e.small],key=lambda e:e.x); N=lambda l:[e for e in ev(l) if e.kind=='n']
    def put(l,o): b.out[ix[l]]=o; b.bad=[i for i in b.bad if i!=ix[l]]; b.fix=[i for i in b.fix if i!=ix[l]]
    if b.no in(95,96,97): e=N('Va.1'); put('Va.1',[(e[0],Q(0),Q(3,2)),(e[1],Q(0),Q(3,2)),(e[2],Q(3,2),Q(3,2)),(e[3],Q(3,2),Q(3,2))]); b.pair=ix['Va.1'] # 2つの音を速く行き来する
    if b.no==150: put('Cl.1',[(e,t,e.d) for e,t in zip(N('Cl.1'),(Q(0),Q(0),Q(1,4),Q(1,2),Q(1,2),Q(1),Q(3,2)))])
    if b.no in(190,194,198,202,210,213,217): # ハープ: 2段にまたがる分散和音
        A=sorted([(e.x,l,e) for l in('Ha.1','Ha.2') for e in N(l)],key=lambda z:z[0]); o={'Ha.1':[],'Ha.2':[]}; t=Q(0)
        if b.no<200:
            for x,l,e in A:
                if e.b==1: o[l].append((e,Q(0),Q(1)))
            t=Q(2)
        if b.no in(213,217): # 左手の「8分の3連」のあと、右手の16分が2拍めから
            for k,(x,l,e) in enumerate([q for q in A if q[1]=='Ha.2'][:3]): o[l].append((e,Q(k,3),Q(1,3))); A=[q for q in A if q[2] is not e]
            t=Q(1)
        for x,l,e in A:
            if e.b==1: continue
            o[l].append((e,t,Q(1,4))); t+=Q(1,4)
        assert t==4,(b.no,t)
        for l in o: put(l,o[l])
    if b.no==374: e=N('Vn2.1'); put('Vn2.1',[(e[0],Q(0),Q(3,4)),(e[1],Q(3,4),Q(3,4))]+[(x,Q(3+j,2),Q(1,2)) for j,x in enumerate(e[2:])])
    if b.no==359: e=N('Vn2.1'); put('Vn2.1',[(e[0],Q(0),Q(3,2))]+[(x,Q(3,2)+j*Q(3,14),Q(3,14)) for j,x in enumerate(e[1:])])
    if b.no==145:
        X=[]
        for e in N('Fl.1'):
            if not X or e.x-X[-1][0].x>.9*S.sp: X.append([e])
            else: X[-1].append(e)
        assert len(X)==8; put('Fl.1',[(e,Q(j,4),Q(1,4)) for j,q in enumerate(X) for e in q])
    if b.no==286: # 嬰ハの玉が、下の声部の棒にくっついて読まれる
        e=N('Ob.1'); e[0].h=[h for h in e[0].h if h.pos==5]; put('Ob.1',[(e[1],Q(0),Q(3))]+[(q,t,d) for q,t,d in zip([e[0]]+e[2:],(Q(0),Q(1),Q(3,2),Q(5,2)),(Q(1),Q(1,2),Q(1),Q(1,2)))])
    if 187<=b.no<=217: # クラリネットの分散和音: 上の声部「4分・3連・4分・3連」、下の声部「3連・4分・3連・4分」
        e=N('Cl.1'); T3=Q(1,3); U=[Q(0)]+[1+T3*k for k in range(3)]+[Q(2)]+[3+T3*k for k in range(3)]; L_=[T3*k for k in range(3)]+[Q(1)]+[2+T3*k for k in range(3)]+[Q(3)]
        a=[q for q in e if q.up]; c=[q for q in e if not q.up]
        if len(a)==len(c)==8: put('Cl.1',[(q,t,Q(1) if k in(0,4) else T3) for k,(q,t) in enumerate(zip(a,U))]+[(q,t,Q(1) if k in(3,7) else T3) for k,(q,t) in enumerate(zip(c,L_))])
        else: print('クラリネットの形が違う',b.no,len(a),len(c))
    if b.no==332: # 16分2つ＋3連符5組
        for l in('Vn1.1','Vn2.1'):
            e=N(l)
            if len(e)!=17: print('332',l,len(e)); continue
            T6=[Q(0),Q(1,4)]+[Q(1,2)+Q(k,6) for k in range(15)]; put(l,[(q,t,Q(1,4) if k<2 else Q(1,6)) for k,(q,t) in enumerate(zip(e,T6))])
    if b.no==231:
        o=[];t=Q(0)
        for e in N('Fl.1'):
            if e.b==Q(1,2): o.append((e,Q(1) if t<2 else Q(2),Q(1,2)))
            else: o.append((e,t,Q(1,4))); t+=Q(1,4)
        assert t==4; put('Fl.1',o)
def run(M): # 拍子: 6/8 → 118小節から 2/4 → 181小節から 4/4 → 239小節から 6/8（印刷譜で確認）
    B,rep=build(M,'ms')
    for b in B:
        b.len=Q(3 if b.no<118 or b.no>=239 else 2 if b.no<181 else 4)
        L=[l.split('(')[0].split()[0] for l in b.S.lab]
        if b.no in(288,290,292,294): next(e for e in b.ev[L.index('Cl.1')] if e.k=='H2').d=Q(3) # 付点が2つの音で共有されている
        if b.no in(308,310): next(e for e in b.ev[L.index('Fl.1')] if e.kind=='n').d=Q(3,2)
        if b.no==302: # 5つめの音だけ小さい字で打たれている
            for e in b.ev[L.index('VC.2')]:
                if e.small: e.small=False; e.b=e.d=Q(1,2); e.alt=0
        solve(b)
        if b.len==3:
            for i in sorted(set(b.bad+b.fix)):
                E=sorted([e for e in b.ev[i] if not e.small],key=lambda e:e.x); o=half(E)
                if o: b.out[i]=o; b.bad=[j for j in b.bad if j!=i]; b.fix=[j for j in b.fix if j!=i]
        fixbar(b,L)
    # 玉から離れた点は、付点ではなく「短く切る」印
    for r in list(rep):
        if r[2]!='点': continue
        p,x,y=r[0],r[3],r[4]; c=[(abs(e.x+.5*b.S.sp-x)*2+min(abs(h.y-y) for h in e.h),id(e),e,b.S.sp) for b in B if b.page==p for ev in b.ev for e in ev if e.kind=='n' and not e.small]
        d,_,e,sp=min(c)
        if d<4.5*sp: e.art.add('st'); rep.remove(r)
    return B,rep
pms.run=run
def load():
    M=movs()
    for s in M: s.lab=[l.split()[0]+'('+' '.join(l.split()[1:])+')' for l in s.lab]
    nm=lambda l: tran(l.split('(')[0],*map(int,l[l.index('(')+1:-1].split()))
    R=perform(M,nm); R.M=M; K={}
    for n in sorted(R.ev,key=lambda n:-n.d): # 同じ玉が2つの棒を持つ所の重なりを、長いほうだけにする
        k=(n.part,n.uid,n.t,n.m)
        if k not in K: K[k]=n
        elif K[k].tie is None: K[k].tie=n.tie
    keep={id(n) for n in K.values()}; R.dup=len(R.ev)-len(K); R.ev=[n for n in R.ev if id(n) in keep]
    for n in R.ev:
        if n.tie is not None and id(n.tie) not in keep: n.tie=K[n.tie.part,n.tie.uid,n.tie.t,n.tie.m]
    return R
if __name__=='__main__' and sys.argv[1:]==['load']:
    R=load(); r=defaultdict(list)
    for n in R.ev: r[n.part].append(n.m)
    print('小節',len(R.B),'音',len(R.ev),dict(R.log)); print({p:(min(v),max(v),len(v)) for p,v in r.items()}); print(R.U)
elif __name__=='__main__':
    M=movs(); B,rep=pms.run(M); print('小節',len(B),'未解決',sum(len(b.bad) for b in B),Counter(r[2] for r in rep),'位置',sum(len(b.fix) for b in B),'2声',sum(len(getattr(b,'two',[])) for b in B)); print('位置',[(b.no,[M[b.sys].lab[i].split()[0] for i in b.fix]) for b in B if b.fix],rep); print('長さ',[(b.no,str(b.len)) for a,b in zip([None]+B,B) if a is None or a.len!=b.len])
    for b in B:
        for i in b.bad: print(b.no,'p',b.page,M[b.sys].lab[i].split()[0],b.len,' '.join(f"{'~' if e.small else ''}{e.kind}{e.k}{'*' if getattr(e,'tr',0) else ''}:{getattr(e,'d','?')}@{e.x-b.x0:.0f}" for e in b.ev[i])[:230])
