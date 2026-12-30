# 鳴っている音の途中で音量が急に変わる所を探す（音の出始めと同時なら正常）
import json,zlib,sys
from collections import defaultdict
SH={**{'S%d'%i:'CA' for i in range(1,6)}}
def bars(J):
    q=J['ppq'];o=[];m=J['meter']+[[J['length'],0]]
    for (a,l),(z,_) in zip(m,m[1:]):
        while a<z: o.append(a); a+=l*q//2
    return o
def jumps(fn):
    J=json.loads(zlib.decompress(open(fn,'rb').read())); q=J['ppq']; B=bars(J); R=[]
    N=defaultdict(list); C=defaultdict(list)
    for t,d,p,k,v in J['notes']: N[SH.get(p,p)].append((t,t+d,k,v))
    for t,p,v in J['ctl']: C[SH.get(p,p)].append((t,v))
    import bisect
    def tm(t):
        x=[b for a,b in J['tempo'] if a<=t]; return (x or [120])[-1]
    for p,L in C.items():
        cur=100; L.sort()
        for t,v in L:
            if v!=cur:
                r=max(v,1)/max(cur,1); r=max(r,1/r)
                if r>1.12:
                    s=[n for n in N[p] if n[0]<t-q*.01 and n[1]>t+q*.01]
                    if s: b=bisect.bisect(B,t); R.append((b,round((t-B[b-1])/q+1,2),p,cur,v,len(s)))
            cur=v
    return sorted(R),len(J['ctl'])
if __name__=='__main__':
    bad=0
    for f in sys.argv[1:]:
        R,n=jumps(f); bad+=len(R); print(f.split('/')[-1],'音量指示',n,'途中で急に変わる所',len(R)); print('  ',R[:40])
    sys.exit(bad>0)
