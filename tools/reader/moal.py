# 打ち直し版は同じ時刻の音が縦にそろっている。段どうしで横位置と時刻の順番が食い違う小節を出す
from mo import *
def main(R):
    by=defaultdict(list)
    for n in R.ev:
        if not n.gr or 1: by[n.bar.no].append(n)
    k=0
    for no,L in sorted(by.items()):
        T=defaultdict(list)
        for n in L: T[n.t-n.bar.t].append(n)
        md={t:sorted(n.x for n in q)[len(q)//2] for t,q in T.items()}; bad=set()
        for n in L:
            t=n.t-n.bar.t
            for u,q in T.items():
                if u==t: continue
                c=[m for m in q if m.part!=n.part]
                d=[m for m in c if (m.x-n.x)*(1 if u>t else -1)<(3 if n.bar.S.sp>0 else 3)]
                if len(d)>=max(1,len(c)*.5) and c: bad.add((n.part,str(t),str(u),len(d),len(c)))
        if bad:
            k+=1; C=Counter(p for p,*_ in bad); print(no,dict(C.most_common(5)),sorted(bad)[:3])
    print('食い違う小節',k)
if __name__=='__main__':
    import sys; main(load())
