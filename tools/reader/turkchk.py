import os; from lychk import *; from turk_src import *
BS=read(os.environ.get('SCORE_DIR','.')+'/dl_turk/s.pdf',(12,13,14)); print(Counter(n for n,_ in BS))
check(BS,print_order,R,L,blen)
