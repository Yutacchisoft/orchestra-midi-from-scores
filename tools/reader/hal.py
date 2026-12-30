# ヘンデル「ハレルヤ」（メサイア第2部 終曲）: hal.py 出力ファイル
from pms import *
from ms2 import *
NM='Tp1 Tp2 Tim Vn1 Vn2 Va S A T B Bc'.split()
def names(l): return {'Tp1':('Tp',0),'Tp2':('Tp',0),'Tim':('Tim',0),'Bc':('Vc',0),'T':('T',-12)}.get(l,(l,0))
def even(s): # 歌の段は五線が小さいので、縦を伸ばしてそろえる
    st=s.S; sp=s.sp; cs=[(q.t+q.b)/2 for q in st]; r=[4*max((q.t-q.b)/4 for q in st)/(q.t-q.b) for q in st]; sp=max((q.t-q.b)/4 for q in st)
    ed=[1e4]+[(a+b)/2 for a,b in zip(cs,cs[1:])]+[-1e4]; top=0;nc=[]
    for i in range(len(st)):
        up=(ed[i]-cs[i] if i else 60)*r[i]; dn=(cs[i]-ed[i+1] if i+1<len(st) else 60)*r[i]; nc.append(top-up); top=nc[-1]-dn
    def f(y):
        i=next(i for i in range(len(st)) if y>ed[i+1] or i+1==len(st)); return nc[i]+(y-cs[i])*r[i]+1000
    for a in('gl','tx','dy'):
        for g in getattr(s,a): g.y=f(g.y); g.s=18.8 if a=='gl' else g.s
    s.V=[(v[0],f(v[1]),f(v[2]))+tuple(v[3:]) for v in s.V]; s.FL=[[(x,f(y)) for x,y in q] for q in s.FL]; s.CV=[[(x,f(y)) for x,y in q] for q in s.CV]; s.LN=[(l[0],f(l[1]),l[2],f(l[3]))+tuple(l[4:]) for l in s.LN]
    for q in st: q.t,q.b=f(q.t),f(q.b); q.__dict__.update({k:[f(y) for y in v] for k,v in q.__dict__.items() if k in('ys','L')})
    s.sp=sp
def movs():
    S=read_ms(P+'dl_hal/s.pdf')
    for s in S: s.lab=list(NM)
    s=S[-1]
    if len(s.bars)==4: s.bars.append(s.x1)
    for s in S: even(s)
    return [S]
import pms
run0=pms.run
def seq(v,t=Q(0)):
    o=[]
    for e,d in v:
        e.d=d; o.append((e,t,d)); t+=d
    return o
def run(M): # 自動で決まらない3小節: 24と72は低音の段に2声部、80は打ち直し版の入力ミス（16分2つは印刷譜では8分2つ）
    B,rep=run0(M); h,q=Q(1,2),Q(1,4)
    e=B[23].ev[10]; B[23].out[10]=seq([(e[1],Q(1)),(e[3],h)])+seq([(e[4],q),(e[5],q)]+[(x,h) for x in e[6:]],Q(3,2)); B[23].bad=[q for q in B[23].bad if q!=10]
    e=B[71].ev[10]; n=[x for x in e if x.kind=='n']; B[71].out[10]=seq([(x,h) for x in n],h); B[71].bad=[q for q in B[71].bad if q!=10]
    e=B[79].ev[0]; B[79].out[0]=seq([(e[0],Q(1)),(e[1],h),(e[2],h),(e[3],Q(3,2)),(e[4],h)]); B[79].bad=[q for q in B[79].bad if q!=0]
    if any(b.bad for b in B): print([(b.no,b.page,NM[i],[(x.kind,x.k,str(x.d),round(x.x)) for x in b.ev[i]]) for b in B for i in b.bad])
    return B,rep
pms.run=run
def get(): return perform(movs()[0],names)
def written(): # 印刷譜の書き方（テノールは実音のハ音記号）
    R=get()
    for n in R.ev:
        if n.part=='T': a=n.h.let[1]*7+n.h.let[0]-7; n.h.let=(a%7,a//7)
    return R
if __name__=='__main__':
    M=movs()[0]; print([round(b) for b in M[-1].bars],M[-1].x0,M[-1].x1,[round(b) for b in M[-1].bl])
    B,rep=run(M); print(len(B),'未解決',[(b.no,b.page,NM[i],str(sum(e.d for e in b.ev[i] if not e.small)),str(b.len)) for b in B for i in b.bad]); print(Counter(r[2] for r in rep),rep[:10]); print('短い',[(b.no,str(b.len)) for b in B if hasattr(b,'short')])
    if not any(b.bad for b in B):
        R=get(); c=Counter(n.part for n in R.ev); print({p:(k,min(n.m for n in R.ev if n.part==p),max(n.m for n in R.ev if n.part==p)) for p,k in c.items()},R.log)
