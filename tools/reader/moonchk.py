import sys; from lychk import *; from moon_src import *
P=os.environ.get('SCORE_DIR','.')+'/'; BS=read(P+'dl_moon/s.pdf'); print(len(BS),Counter(n for n,_ in BS))
check(BS[:69],range(1,70),R1,L1,lambda b:4)
check(BS[69:133],[0]+list(range(1,17))+[100]+list(range(17,37))+[101]+list(range(37,45))+[102]+list(range(45,61)),R2,L2,len2)
print([(i,len(N)) for i,(n,N) in enumerate(BS[69:140])])
print([(i+1,len(N)) for i,(n,N) in enumerate(BS[133:]) if len(N)<9])
check(BS[133:133+len(R3)],sorted(R3),R3,L3,len3)
