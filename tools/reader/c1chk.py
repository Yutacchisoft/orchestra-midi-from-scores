# 無伴奏チェロ組曲第1番の突き合わせ: SCORE_DIR=楽譜の置き場 python3 -B c1chk.py （置き場/dl_c1/s.pdf が IMSLP #320961）
import os
from solo import *; from c1_src import P,LEN
BS=read1(os.environ.get('SCORE_DIR','.')+'/dl_c1/s.pdf')
# ジーグ: 別の版の31小節は行の途中で折り返すのでつなぐ。その次の「ミ ファ♯ ド」だけの半小節は、写しにあって印刷譜に無いので比べない
i=len(BS)-6; a,b,x=BS[i:i+3]; assert [nm(m) for _,m in x[1]]==['E3','F#3','C4']
BS[i:i+3]=[(a[0],a[1]+[(p+1000,m) for p,m in b[1]])]
i=0
for n,S in P.items(): check1(BS[i:i+len(S)],S,LEN[n],n); i+=len(S)
assert i==len(BS)
