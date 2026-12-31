# 打ち直し版(#950681、3〜11ページ)を機械で読み、書き起こし ero_src.py と小節ごとに突き合わせる
# 打ち直し版は 81〜100 をくり返し記号で書いているので、101〜119 は譜面に1回しか出てこない
import os; from lychk import *; from ero_src import R,L,order,ln
BS=read(os.environ.get('SCORE_DIR','.')+'/ei_cn/a.pdf',range(3,12))
from piano import bar
bars=list(range(1,103))+list(range(120,182))
print('書き起こしの音',sum(len(e['n']) for S in(R,L) for b in order for v in S[b].split('|') for e in bar(v.replace('!',' '),3,b)))
check(BS,bars,R,L,ln,show=200)
