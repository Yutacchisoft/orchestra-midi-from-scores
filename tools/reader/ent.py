# ジョプリン ジ・エンターテイナー: 打ち直しの総譜(IMSLP #534942)を読む。上の段=RH、下の段=LH
import os,sys; os.environ['BADOK']='1'
from pms import *
import pms
def movs():
    M=read_ms(P+'dl_ent/s.pdf')
    for s in M: s.lab=['RH','LH']
    return M
def load(k=1): R=perform(movs(),lambda l:(l,0)); return R
written=load
if __name__=='__main__':
    R=load(); print('小節',len(R.B),'未解決',[(b.no,b.bad) for b in R.B if b.bad],'音',len(R.ev),dict(R.log)); print('長さ',[(b.no,str(b.len)) for b in R.B if b.len!=2]); print('反復',R.rep,R.order); print('言葉',sorted({(next((b.no for b in R.B if b.t<=t<b.t+b.len),0),w) for t,w,y in R.words}))
    NN='C C# D Eb E F F# G Ab A Bb B'.split(); nm=lambda m:NN[m%12]+str(m//12-1)
    tied={id(n.tie) for n in R.ev if n.tie is not None}
    for b in R.B:
        for p in('RH','LH'):
            D=defaultdict(list)
            for n in R.ev:
                if n.bar is b and n.part==p: D[n.t-b.t,n.d].append(('~' if id(n) in tied else '')+nm(n.m))
            print(b.no,b.page if hasattr(b,'page') else '',p,' '.join(f'{float(t):g}[{float(d):g}]'+'+'.join(v) for (t,d),v in sorted(D.items())))
    print(R.dyn)
