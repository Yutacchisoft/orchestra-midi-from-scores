# 半音ぶつかり: 同じ瞬間に鳴る「交互でない」音で、1人だけ半音ちがう音
from walk import *
ev,dy,nb=build(); NMS='C C# D D# E F F# G G# A A# B'.split(); E=[e for e in ev if e['p'] not in('Dr',)]; at={}
for e in E:
    for z in range(int(e['t']*2),int((e['t']+e['d'])*2)): at.setdefault(z,[]).append(e)
from collections import Counter
bad={}
for z,L in at.items():
    c={}
    for e in L: c.setdefault(e['n']%12,set()).add(e['p']+e['pl'][-1])
    for e in L:
        if e['t']*2!=z: continue
        a=e['n']%12
        if len(c[a])==1:
            for o in (a-1)%12,(a+1)%12:
                if len(c.get(o,()))>=3 and len(c.get((2*a-o)%12,()))<1: bad.setdefault((int(e['t']//18),e['pl'],e['pg']),[]).append((float(e['t']%18),NMS[a],'周り',NMS[o],len(c[o]),'l' in e['m']))
print(sum(map(len,bad.values())))
for k in sorted(bad): 
    v=bad[k]; print(k,v[:4],len(v))
