# 打ち直し版(#763454、60〜65ページ)を機械で読み、書き起こし rev_src.py と小節ごとに突き合わせる
import os; from lychk import *; from rev_src import R,L
BS=read(os.environ.get('SCORE_DIR','.')+'/rev_ks/a.pdf',range(60,66))
check(BS,list(range(1,85)),R,L,lambda b:4,show=90)
