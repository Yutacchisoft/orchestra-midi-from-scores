# 打ち直し版(#899986)を機械で読み、書き起こし tra_src.py と小節ごとに突き合わせる
import os; from lychk import *; from tra_src import R,L,ONE,ln
if __name__=='__main__':
    BS=read(os.environ.get('SCORE_DIR','.')+'/tr_sh/a.pdf',(3,))
    print('書き起こしの音',sum(len(e['n']) for S in(R,L) for b in ONE for v in S[b].split('|') for e in bar(v.replace('!',' '),ln(b),b)))
    check(BS,ONE,R,L,ln,show=400)
