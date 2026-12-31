# 書き起こし(entp.py)と、機械で読んだ打ち直し版(ent.py)の音を1つずつ突き合わせる
import ent,entp; from piano import bar; from fractions import Fraction as Q; from collections import defaultdict
R=ent.load(); A=defaultdict(set); T={id(n.tie) for n in R.ev if n.tie is not None}
for n in R.ev: A[n.bar.no,n.part].add((n.t-n.bar.t,n.m))
bad=0
for b in range(1,93):
    for p,S in(('RH',entp.R),('LH',entp.L)):
        B={(e['t'],k) for t in S[b].split('|') for e in bar(t.replace('!',' '),Q(2),b) for k in e['n']}
        a=A[b,p]
        if a!=B: bad+=1; print(b,p,'打ち直しだけ',sorted((float(x),k) for x,k in a-B),'書き起こしだけ',sorted((float(x),k) for x,k in B-a))
print('違う段',bad)
