import os; from lychk import *; from clair_src import *
BS=read(os.environ.get('SCORE_DIR','.')+'/dl_clair/s.pdf'); print(Counter(n for n,_ in BS))
check(BS,order,R,L,blen)
