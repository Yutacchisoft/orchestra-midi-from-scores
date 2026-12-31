# 打ち直し版(#926973、1〜9ページ)を機械で読み、書き起こし fan_src.py と小節ごとに突き合わせる
import os; from lychk import *; from fan_src import R,L,order,ln
BS=read(os.environ.get('SCORE_DIR','.')+'/fi_vk/a.pdf',range(1,10))
check(BS,order,R,L,ln,show=90)
