import sys; from nin1 import *; K=int(sys.argv[1]) if len(sys.argv)>1 else 1
for v in(1,2):
    R=rd(v,K); u={x:k for k,x in R.uid.items()}; no=lambda t:next((f'{b.no}+{float(t-b.t):.2f}' for b in R.B if b.t<=t<b.t+b.len),'終')
    W=defaultdict(set)
    for t,w,y in R.words:
        if re.search(r'[a-z]{3}',w.lower()) and not re.search(r'cresc|dim|vln|vla|timp|hn\.|cl\.|bsn|beeth|openscore|imslp|vc|cb|ob\.|fl\.',w.lower()): W[w].add(no(t))
    print('版',v,{w:sorted(x,key=lambda z:float(z.split('+')[0]) if z!='終' else 999)[:14] for w,x in W.items()})
    print(' 奏法',sorted({(no(t),u[a],k) for t,a,k in R.prog},key=lambda z:float(z[0].split('+')[0]))); print(' フェルマータ',sorted({no(t) for t,_,_ in R.fer}))
    print(' 装飾',[(n.bar.no,n.v,n.trl) for n in R.ev if n.trl][:40]); print(' 小さい音',sorted({(n.bar.no,n.v,len(n.gr),len(n.after)) for n in R.ev if n.gr or n.after}))
    print(' 刻み',Counter(n.tr for n in R.ev)); H=sorted({(no(a),no(b),'<' if s>0 else '>') for q,a,b,s in R.hair if u.get(q) in('Vn1','Cb','Hn3','Ob1')},key=lambda z:float(z[0].split('+')[0]))
    print(' 増減',' '.join(f'{c}{a}~{b}' for a,b,c in H))
