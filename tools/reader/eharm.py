from elgar import *
E,D,P,nb=build(); NMS='C C# D D# E F F# G G# A A# B'.split(); tot=0
for b in range(1,276):
    L=[dict(t=t,d=d,n=n,m=m,w=me[0]+('' if me[1]==0 else "'"),pg=pg) for t,d,n,m,p,dg,me,pg in E.get(b,[]) if p not in('GC','Tri','Dr','Sch') and m!='g']; at={}
    for e in L:
        for z in range(max(0,int(e['t']*2)),int((e['t']+e['d'])*2)): at.setdefault(z,[]).append(e)
    seen=set()
    for z in sorted(at):
        c={}
        for e in at[z]: c.setdefault(e['n']%12,set()).add(e['w'])
        for e in at[z]:
            a=e['n']%12
            if e['t']*2!=z or e['w'][:2]=='Ha' and 'l' in e['m']: continue
            for o in((a-1)%12,(a+1)%12):
                if len(c[a])<=2 and len(c.get(o,()))>=3 and (e['w'],a,o) not in seen:
                    seen.add((e['w'],a,o)); tot+=1; print(e['pg'],b,e['w'],float(e['t']),NMS[a],sorted(c[a]),'周り',NMS[o],sorted(c[o])[:7])
print(tot)
