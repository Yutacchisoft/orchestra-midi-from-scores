# チャイコフスキー ピアノ協奏曲第1番 第1楽章: 総譜（IMSLP #930777）を読む
import ms; ms.EXACT=30
from ms2 import *
def get(): return movements(P+'dl_tch1/s.pdf')[0]
if __name__=='__main__':
    M=get(); t=0
    for s in M:
        if s.num not in('',str(t+1)): print('番号違い',s.page,s.ui,s.num,t+1,len(s.bars),len(s.S))
        t+=len(s.bars)
    print('小節',t); B,rep=run(M)
    print('音のある段',sum(1 for b in B for o in b.out if o not in([],'rep')),'未解決',sum(len(b.bad) for b in B),'位置',sum(len(b.fix) for b in B),'2声',sum(len(getattr(b,'two',[])) for b in B),'短い',[(b.no,str(b.len)) for b in B if hasattr(b,'short')])
    print('拍子',[(b.no,str(b.len)) for a,b in zip([None]+B,B) if a is None or a.len!=b.len])
    print(Counter(r[2] for r in rep)); print([(b.no,b.page,i,M[b.sys].lab[i],str(sum(e.d for e in b.ev[i] if not e.small)),str(b.len)) for b in B for i in b.bad])
