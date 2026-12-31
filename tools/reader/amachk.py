# 打ち直し版(#129874)を機械で読み、書き起こし ama_src.py と小節ごとに突き合わせる
import os; from lychk import *; from ama_src import R,L,order,ln
if __name__=='__main__':
    BS=read(os.environ.get('SCORE_DIR','.')+'/am_go/a.pdf')
    print('書き起こしの音',sum(len(e['n']) for S in(R,L) for b in order for v in S[b].split('|') for e in bar(v.replace('!',' '),3,b)))
    check(BS,order,R,L,ln,show=400)
