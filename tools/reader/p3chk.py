# 無伴奏バイオリンのパルティータ第3番の突き合わせ: SCORE_DIR=楽譜の置き場 python3 -B p3chk.py （置き場/dl_p3_ick/s.pdf が IMSLP #739687）
import os
from solo import *; from p3_src import P,LEN
BS=read1(os.environ.get('SCORE_DIR','.')+'/dl_p3_ick/s.pdf',pages=range(38,45),clef0=30,nkey=6,tex=True,join=True)
i=0
for n,S in P.items():
    if n=='p3c': S={b:s for b,s in S.items() if b=='u' or b<93} # この版は最後の主題を書かず D.C.
    check1(BS[i:i+len(S)],S,LEN[n],n); i+=len(S)
print(i,len(BS))
