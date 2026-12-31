# 検査: 拍ごとに、鳴っている音の名前を集め、1人だけが違う音を出している所を並べる
from prom import *; import collections
NM='C Db D Eb E F Gb G Ab A Bb B'.split(); V=notes()
for b in range(1,25):
    for x2 in range(METER[b-1]*2):
        t=T0[b-1]+Q(x2,2); c=collections.defaultdict(list)
        for n in V:
            if n[0]<=t<n[0]+n[1]: c[n[4]%12].append(n[2])
        if not any(n[0]==t for n in V): continue
        lone={k:v for k,v in c.items() if len(v)==1 and len(c)>1}
        print(b,float(Q(x2,2)+1),' '.join(NM[k] for k in sorted(c)),'   ひとりだけ: '+' '.join(NM[k]+'='+v[0] for k,v in lone.items()) if lone else '')
