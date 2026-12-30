# 打ち直し版の音を、段ごと・小節ごとに文字で出す。くり返し部分どうしの違いも出す
from carr import *
N='C C# D D# E F F# G G# A A# B'.split()
def nm(m): return N[m%12]+str(m//12-1)
def bars(R):
    d=defaultdict(lambda:defaultdict(list))
    for n in R.ev: d[n.uid][n.bar.no].append((n.t-n.bar.t,n.m,n.d))
    return d
def show(L):
    g=defaultdict(list)
    for t,m,d in sorted(set(L)): g[t].append(m)
    return ' '.join(f"{float(t):g}:"+'/'.join(nm(m) for m in v) for t,v in sorted(g.items()))
if __name__=='__main__':
    R=get(); D=bars(R); 
    if sys.argv[1]=='cmp':
        for u in sorted(D):
            for a,b,w in ((1,35,16),(1,101,14),(35,101,14),(55,79,8),(25,29,2),(17,21,3)):
                for i in range(w):
                    x,y=D[u][a+i],D[u][b+i]
                    if show(x)!=show(y) : print(u,a+i,show(x),'|',b+i,show(y))
    else:
        for u in sys.argv[1].split(','):
            p=(u[:-1],int(u[-1]))
            for b in range(int(sys.argv[2]),int(sys.argv[3])+1):
                if D[p][b]: print(u,b,show(D[p][b]))
