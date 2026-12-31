# 打ち直し版(#01599)を機械で読み、書き起こし gym_src.py と小節ごとに突き合わせる
import os,lychk; from lychk import *; from gym_src import R,L,order,ln
if __name__=='__main__':
    lychk.KG=10; BS=read(os.environ.get('SCORE_DIR','.')+'/gy_go/a.pdf',(2,3,4,5))
    print('書き起こしの音',sum(len(e['n']) for S in(R,L) for b in order for v in S[b].split('|') for e in bar(v.replace('!',' '),3,b)))
    check(BS,order,R,L,ln,show=400)
