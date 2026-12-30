import os
from pms import *
k=int(sys.argv[1]); R=__import__(os.environ['MOD']).written(k) if os.environ.get('MOD') else perform(movements(P+'dl_beet5/s.pdf')[k-1]); D=defaultdict(list)
for q in R.ev: D[q.bar.no,q.uid].append(q)
NN=['C','Cs','D','Eb','E','F','Fs','G','Ab','A','Bb','B']
for a in sys.argv[2:]:
    r,ps=a.split(':'); x=[int(v) for v in r.split('-')]
    for p in ps.split(','):
        for u in sorted({u for n in range(x[0],x[-1]+1) for (m,u) in D if m==n and u[0]==p}):
            print(f'{r} {u[0]}{u[1]+1}:',' | '.join(' '.join(f'{str(q.t-R.B[n-1].t)}:{NN[int(q.m)%12]}{int(q.m)//12-1}({str(q.d)})' for q in sorted(D[n,u],key=lambda q:(q.t,q.m)))or'-' for n in range(x[0],x[-1]+1)))
