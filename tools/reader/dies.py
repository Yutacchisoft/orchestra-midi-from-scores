# モーツァルト レクイエム「怒りの日」: dies.py 出力.score。打ち直し版 IMSLP #533400 (Mutopia, M. Norbäck)。旧全集 #89746 の20〜25ページで突き合わせ
from pms import *
def names(l):
    l=l.strip().lower()
    for a,b in (('cor',('Cl',-7)),('fag',('Fg',0)),('tro',('Tp',2)),('tim',('Tim',0)),('violino ii',('Vn2',0)),('violino i',('Vn1',0)),('vo. ii',('Vn2',0)),('vo. i',('Vn1',0)),('va',('Va',0)),('viola',('Va',0)),('s',('S',0)),('a',('A',0)),('b',('B',0)),('org',('Vc',0)),('t',('T',-12))):
        if l.startswith(a): return b
    raise Exception(l)
def get():
    R=perform(movements(P+'dl_dies/s.pdf')[0],names)
    x=[n for n in R.ev if n.bar.no==15 and n.part=='Vc' and n.t-n.bar.t==Q(7,2)]; assert len(x)==1 and x[0].m==55; x[0].m=56 # 印刷譜ではソ♯
    return R
def written():
    R=get()
    for n in R.ev:
        if n.part=='T': a=n.h.let[1]*7+n.h.let[0]-7; n.h.let=(a%7,a//7)
    return R
def make(out):
    from tomidi import play,pack
    R=get(); f=152; at=lambda b,x=0:R.B[b-1].t+x
    D=play(R,'ms',R.order,[(Q(0),f)],'モーツァルト レクイエム K.626より 怒りの日',[])
    bal=dict(S=10,A=8,T=8,B=9,Cl=-4,Fg=-6,Tp=-8,Tim=-8,Vn1=-6,Vn2=-10,Va=-10,Vc=-8)
    N=[(a,d,p,m,max(20,min(118,v+bal[p]))) for a,d,p,m,v in D['notes']]
    N+=[(a,d,'Cb',m-12 if m-12>=28 else m,max(20,v-6)) for a,d,p,m,v in N if p=='Vc' and not (tenor(R,a))]
    N+=[(a,d,'Tb',m,max(20,v-22)) for a,d,p,m,v in N if p in('A','T','B')] # トロンボーン3本は合唱のアルト・テノール・バスに重なる
    g={}
    for a,d,p,m,v in N: k=(a,p,m); g[k]=max(g.get(k,(0,0)),(d,v))
    D['notes']=sorted([(a,d,p,m,v) for (a,p,m),(d,v) in g.items()],key=lambda n:(n[0],n[2],n[3])); D['ctl']=[]
    L=D['length']; D['tempo']+=[(L-4,f*.94),(L-2,f*.82)]
    J=pack(D,out); N=J['notes']; print(len(N),'音',Counter(n[2] for n in N),'強さ',min(n[4] for n in N),max(n[4] for n in N))
def tenor(R,a): # 低音の段がテノール記号の所はチェロだけ（印刷譜の Bassi. まで）
    return any(R.B[b-1].t+x<=a<R.B[c-1].t+y for b,x,c,y in TEN)
TEN=[(42,2,44,2),(46,2,48,2)]
if len(sys.argv)>1 and sys.argv[1].endswith('.score'): make(sys.argv[1]); sys.exit()
if __name__=='__main__':
    R=get(); c=Counter(n.part for n in R.ev); print({p:(k,min(n.m for n in R.ev if n.part==p),max(n.m for n in R.ev if n.part==p)) for p,k in c.items()},R.log); print(sorted({w[1] for w in R.words if not w[1].isdigit() and len(w[1])<30}))
    import fig; print(fig.clash(R,{'Cl':-4,'Tp':1})); print('震え',Counter((n.part,n.tr) for n in R.ev if n.tr)); print('強弱',{u:[(int(t//4)+1,str(t%4),k) for t,k in sorted(v)] for u,v in R.dyn.items()})
    print('低音の記号',[(n.bar.no,str(n.t-n.bar.t),n.h.p,n.m) for n in R.ev if n.part=='Vc' and n.bar.no in range(39,52) and n.m>57] if hasattr(R.ev[0].h,'p') else '')
