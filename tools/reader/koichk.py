# 打ち直し版(#879634、3〜6ページ)を機械で読み、書き起こし koi_src.py と小節ごとに突き合わせる
import os; from lychk import *; from koi_src import R,L,order,ln
BS=read(os.environ.get('SCORE_DIR','.')+'/w64_ks/a.pdf',range(3,7))
if __name__=='__main__': check(BS,order,R,L,ln,show=90)
