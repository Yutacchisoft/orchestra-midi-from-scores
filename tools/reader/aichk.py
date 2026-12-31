# 打ち直し版(#286677)を機械で読み、書き起こし ai_src.py と小節ごとに突き合わせる
import os; from lychk import *; from ai_src import R,L,order,ln
if __name__=='__main__':
    BS=read(os.environ.get('SCORE_DIR','.')+'/li_th/a.pdf')
    print('書き起こしの音',sum(len(e['n']) for S in(R,L) for b in order for v in S[b].split('|') for e in bar(v.replace('!',' '),ln(b),b)))
    check(BS,order,R,L,ln,show=400)
