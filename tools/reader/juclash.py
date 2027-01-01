# moclash.py : 同時に鳴る楽器どうしで、半音だけ食い違う所を出す
from jufix import *
R=fixed()[0]; tr={'Hn':0,'Cl':0,'Tp':0}
P=[n for n in R.ev if n.part not in('BD','Tri','Tim','Cym','Tamb')]
by=defaultdict(list)
for n in P: by[n.bar.no].append(n)
out={}
for b,L in sorted(by.items()):
    for n in L:
        # 半音ちがいが重なり、その音の側に味方が少ない
        ov=[q for q in L if q is not n and q.t<n.t+n.d and q.t+q.d>n.t]
        near=[q for q in ov if (q.m-n.m)%12 in(1,11) and abs(q.t-n.t)<Q(1,100)]
        same=[q for q in ov if (q.m-n.m)%12==0 and q.part!=n.part]
        if len({q.part for q in near})>=2 and not same: out[b,n.part,str(n.t-n.bar.t)]=(n.m,name(n),sorted({(q.part,q.m%12) for q in near}))
print(len(out))
for k,v in out.items(): print(k,v)
