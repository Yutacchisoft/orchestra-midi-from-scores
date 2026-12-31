# 打ち直し版(#949059)を機械で読み、書き起こし pat_src.py と小節ごとに突き合わせる
import os,sys; import pathread; from lychk import *; import pat_src as S
BS=read(os.environ.get('SCORE_DIR','.')+'/pat_lm/a.pdf',range(2,20))
if __name__=='__main__':
    w=sys.argv[1] if len(sys.argv)>1 else '1'
    if w=='1': check(BS[:311],[b for b in range(1,312)],S.m1.R,S.m1.L,lambda b:4)
    if w=='2': check(BS[311:384],list(range(1,74)),S.m2.R,S.m2.L,lambda b:2)
    if w=='3': check(BS[384:],sorted(S.m3.R),S.m3.R,S.m3.L,S.len3)
    if w[0]=='p': a=int(w[1:]); print([nm(m)+'RL'[h] for x,m,h,s in BS[a][1]])
