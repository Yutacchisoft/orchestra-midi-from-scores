import os; from lychk import *; from et3_src import *
BS=read(os.environ.get('SCORE_DIR','.')+'/dl_et/s.pdf',{16,17,18,19}); print(Counter(n for n,_ in BS))
check(BS,order,R,L,blen)
