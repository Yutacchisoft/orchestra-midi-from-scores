# 打ち直し版(#800939、22〜24ページ)を機械で読み、書き起こし rai_src.py と小節ごとに突き合わせる
import os; from lychk import *; from rai_src import R,L,order,ln
BS=read(os.environ.get('SCORE_DIR','.')+'/ra_ks/a.pdf',range(22,25))
from piano import bar
print('書き起こしの音',sum(len(e['n']) for S in(R,L) for b in order for v in S[b].split('|') for e in bar(v.replace('!',' '),4,b)))
check(BS,order,R,L,ln,show=200)
