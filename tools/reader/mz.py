# モーツァルト 交響曲第40番: 総譜2つ（A=IMSLP #955212 Babcock、G=IMSLP #25866 Gory）を読む
import os
from pms import *
import pms
P=os.environ.get('SCORE_DIR',P.rstrip('/')).rstrip('/')+'/'
FN={'A':P+'dl_moz40/s.pdf','G':P+'dl_moz40g/s.pdf'}; START={'A':{1:1,19:2,29:3,33:4},'G':{2:1,59:2,92:3,103:4}}
GN={11:'Ob Cl Fl ObV1 Fg HnB HnG Vn1 Vn2 Va Bs'.split(),10:'Ob Cl Fl ObV1 Fg HnB Vn1 Vn2 Va Bs'.split()}
AN=['Fl','Ob','Cl','Fg','HnB','HnG','Vn1','Vn2','Va','Vc','Cb']
_c={}
def movs(v):
    if v in _c: return _c[v]
    S=read_ms(FN[v]); R={k:[] for k in(1,2,3,4)}; k=0
    for s in S:
        if s.ui==0: k=START[v].get(s.page,k)
        n=GN[len(s.S)] if v=='G' else AN; assert len(n)==len(s.S),(v,s.page,len(s.S)); s.lab=[f'{k} {x}' for x in n]
        R[k].append(s)
    _c[v]=R; return R
def solve2(b): # 全音符2つの間の太い線 = 2つの音を8分音符で交互にひく
    for i,e in enumerate(b.ev):
        if len(e)==2 and all(x.kind=='n' and x.k=='H1' for x in e) and abs(e[0].x-e[1].x)>1.5*b.S.sp:
            for x in e: x.d=x.b=Q(2); x.wt=True
    solve(b)
def run2(M):
    B,rep=build(M,'ms')
    for b in B:
        for e in b.ev: # くり返し記号の点を、最後の8分休符の付点と読みちがえた所
            if len(B)==125 and b.no in(53,125) and e and e[-1].kind=='r' and e[-1].k=='R8': e[-1].d=Q(1,2)
        pickup(b)
        if len(B)==125 and b.no in(53,125): b.len=Q(5,2)
        solve2(b)
    return B,rep
pms.run=run2
def nameA(l): k,n=l.split(); return n,(-12 if n=='Cb' else 0)
def nameG(l): k,n=l.split(); return n,{'Cl':-2,'HnG':-5,'HnB':{'1':1,'2':-9,'3':-5,'4':1}[k]}.get(n,0)
def rd(v,k):
    R=perform(movs(v)[k],nameA if v=='A' else nameG); R.M=movs(v)[k]; ex=[]
    for n in R.ev: n.v=n.part
    for n in R.ev: # 交互の書き方を、実際にひく8分音符へ
        if getattr(n.e,'wt',False) or n.alt: n.trem=(1 if n.alt else 1)
    return R
def flat(R): # {(小節,パート):{時刻:音の集まり}}
    D=defaultdict(lambda:defaultdict(set)); W=defaultdict(list)
    for n in R.ev:
        if getattr(n,'trem',0): W[n.bar.no,n.part].append(n); continue
        if n.tr and not n.trl: # 棒の斜め線 = 同じ音のきざみ
            u=Q(1,2**n.tr)
            for j in range(int(n.d/u)): D[n.bar.no,n.part][n.t-n.bar.t+j*u].add(n.m)
            continue
        D[n.bar.no,n.part][n.t-n.bar.t].add(n.m)
    for k,L in W.items():
        ts=sorted({n.t-n.bar.t for n in L}); 
        for a,b in zip(ts[::2],ts[1::2]):
            u=Q(1,2); N=int((b-a)*2/u)
            for j in range(N):
                for n in L:
                    if n.t-n.bar.t==(b if j%2 else a): D[k][a+j*u].add(n.m)
    return D
if __name__=='__main__':
    T=lambda d:' '.join(f'{t}:{"/".join(map(str,sorted(c)))}' for t,c in sorted(d.items()))
    os.environ['BADOK']='1'; k=int(sys.argv[1]); a=flat(__import__('mzfix').fixed(k) if os.environ.get('FIXED') else rd('A',k)); R=rd('G',k); b=flat(R); n=t=0
    if k in(1,4): b={q:({t:{74 if m==73 else 62 if m==61 else m for m in c} for t,c in d.items()} if q[1]=='HnB' else d) for q,d in b.items()} # #25866 はこのホルンの段だけ3度ずれて書かれている
    else:
        for no in range(1,len(R.B)+1):
            z=a.pop((no,'HnG'),{})
            for t_,c in z.items(): a[no,'HnB'][t_]|=c
    if len(sys.argv)<3:
        for v in'AG': 
            r=defaultdict(list)
            for q in rd(v,k).ev: r[q.part].append(q.m)
            print(v,{p:(min(x),max(x),len(x)) for p,x in r.items()})
    P_=['Fl','Ob','Cl','Fg','HnB','HnG','Vn1','Vn2','Va','Vc','Cb']
    for no in range(1,len(R.B)+1):
        for p in P_:
            x=a.get((no,p),{}); y={t:set(c) for t,c in b.get((no,{'Vc':'Bs','Cb':'Bs'}.get(p,p)),{}).items()}
            if p=='Cb': y={t:{m-12 for m in c} for t,c in y.items()}
            if p in('Fl','ObV1','Vn1'): t+=0
            t+=sum(map(len,x.values()))
            if {q:frozenset(c) for q,c in x.items()}!={q:frozenset(c) for q,c in y.items()}:
                n+=1; print(k,no,p,'|A',T({q:c for q,c in x.items() if c!=y.get(q)}),'|G',T({q:c for q,c in y.items() if c!=x.get(q)}))
    print('違う小節',n,'音',t)
