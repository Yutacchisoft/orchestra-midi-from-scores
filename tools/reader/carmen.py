# ビゼー「カルメン」前奏曲（闘牛士）: carmen.py 出力ファイル
from carfix import *
from fig import clash
from cdump import bars,show
if __name__=='__main__':
    R=fix(get()); 
    if sys.argv[1]=='clash':
        for k in clash(R): print(k)
        sys.exit()
    if sys.argv[1]=='cmp':
        D=bars(R)
        for u in sorted(D):
            for a,b,w in ((1,35,16),(1,101,14),(55,79,8),(17,21,3)):
                for i in range(w):
                    x,y=show(D[u][a+i]),show(D[u][b+i])
                    if x!=y: print(u,a+i,x,'|',b+i,y)
        sys.exit()
    o=list(range(1,17))+list(range(1,120)); D=play(R,'ms',o,[(Q(0),116)],'ビゼー 「カルメン」前奏曲（闘牛士）',[])
    J=pack(D,sys.argv[1]); N=J['notes']; print(len(N),'音',Counter(n[2] for n in N),'強さ',min(n[4] for n in N),max(n[4] for n in N),'分',round(D['length']/116,2)); print(sum(1 for n in N if n[1]/J['ppq']*60/116<.012),'短すぎ',J['prog'])
