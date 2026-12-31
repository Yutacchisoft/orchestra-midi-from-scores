# 第九で共通: つなぐ音（タイ）を印刷譜のとおりにする。L は '小節声部@始まり' の並び
import re
from fractions import Fraction as Q
def ties(R,on='',off=''):
    c=0; I={}
    for n in R.ev: I.setdefault((n.bar.no,n.v,n.t-n.bar.t),[]).append(n)
    def get(w): b,v,t=re.match(r'(\d+)(\w+)@(\S+)$',w).groups(); L=I.get((int(b),v,Q(t))); assert L,w; return L
    for w in off.split():
        for n in get(w): n.tie=None
        c+=1
    for w in on.split():
        w,_,m=w.partition(':'); k=0
        for n in get(w):
            z=next((x for x in R.ev if x.v==n.v and x.m==n.m and x.t==n.t+n.d),None)
            if z is not None and (not m or int(m)==n.m): n.tie=z; k+=1
        assert k,('つなぐ先がない',w); c+=1
    bad=[(n.bar.no,n.v,n.t-n.bar.t) for n in R.ev if n.tie is not None and (n.tie.m!=n.m or n.tie.t!=n.t+n.d)]; assert not bad,bad
    return c
