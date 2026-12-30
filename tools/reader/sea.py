# ヴィヴァルディ「四季」: A版 IMSLP #05238 #11098 #11099 #11100 (Mutopia)、B版 #43710〜#43713 (H. Sawano)。sea.py 曲 楽章 で違いを見る
from pms import *
def names(l):
    l=l.strip().lower()
    for a,b in (('violino principale','So'),('violin solo','So'),('vn.solo','So'),('violino primo','Vn1'),('violino secondo','Vn2'),('violin ii','Vn2'),('vn. ii','Vn2'),('violin i','Vn1'),('vn. i','Vn1'),('alto','Va'),('va.','Va'),('viola','Va'),('organo','Vc'),('violoncello','Vc'),('vc.','Vc'),('d.b.','Cb'),('double','Cb')):
        if l.startswith(a): return (b,0)
    raise Exception(l)
def get(v,i,k): return perform(movements(P+f'dl_se{v}{i}/s.pdf')[k-1],names)
def cells(R,off=0):
    D=defaultdict(dict)
    for n in sorted(R.ev,key=lambda n:n.t):
        D[n.bar.no+off,n.part].setdefault(n.t-n.bar.t,set()).add(n.m)
    return D
if __name__=='__main__':
    i,k=map(int,sys.argv[1:3]); A=get('a',i,k); B=get('b',i,k); a=cells(A); b=cells(B); NN='ド ド♯ レ ミ♭ ミ ファ ファ♯ ソ ソ♯ ラ シ♭ シ'.split()
    print('小節',len(A.B),len(B.B),'音',len(A.ev),len(B.ev),A.log.most_common(6),B.log.most_common(6)); w=0; f=lambda d:' '.join(f"{t}:{'/'.join(str(m) for m in sorted(s))}" for t,s in d)
    for q in sorted(set(a)|set(b)):
        if q[1]=='Cb': continue
        x,y=a.get(q,{}),b.get(q,{})
        if x!=y: w+=1; T=sorted(set(x)|set(y)); print(q,'A',f((t,x[t]) for t in T if t in x and x.get(t)!=y.get(t)),'| B',f((t,y[t]) for t in T if t in y and x.get(t)!=y.get(t)))
    print('違う所',w,'/',len(set(a)|set(b)))
