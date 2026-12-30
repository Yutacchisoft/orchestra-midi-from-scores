# モーツァルト「フィガロの結婚」序曲 K.492: fig.py 出力ファイル。打ち直し版(IMSLP #1077866)を読む。旧全集(#515701 の5〜18ページ)と突き合わせ済み
from figr import *
def clash(R,SH={'Cl':-2,'Hn':-4}):
    r=[]
    N='C C# D D# E F F# G G# A A# B'.split()
    L=lambda n:(n.h.let[0]+SH.get(n.part,0))%7
    for b in R.B:
        E=[n for n in R.ev if n.bar is b]; seen=set()
        for x in E:
            for y in E:
                if x.part<y.part and L(x)==L(y) and x.m%12!=y.m%12 and max(x.t,y.t)<min(x.t+x.d,y.t+y.d):
                    k=(b.no,x.part,N[x.m%12],y.part,N[y.m%12])
                    if k not in seen: seen.add(k); r.append(k+(str(x.t-b.t),str(y.t-b.t)))
    return r
if __name__=='__main__':
    R=get()
    if len(sys.argv)<2: 
        for k in clash(R)[:60]: print(k)
        print(R.log); print(sorted({w[1] for w in R.words if not w[1].isdigit()}))
        sys.exit()
    f=280; D=play(R,'ms',R.order,[(Q(0),f)],'モーツァルト 「フィガロの結婚」序曲 K.492',[])
    D['tempo']+=[(D['length']-8+i*2,f*(1-.03*(i+1))) for i in range(3)]
    J=pack(D,sys.argv[1]); N=J['notes']; print(len(N),'音',Counter(n[2] for n in N),'強さ',min(n[4] for n in N),max(n[4] for n in N),'分',round(D['length']/f,2)); print(sum(1 for n in N if n[1]/J['ppq']*60/f<.012),'短すぎ')
