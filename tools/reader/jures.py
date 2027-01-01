# jures.py 作業フォルダ : 印刷譜にだけある「棒のついた玉」を探す（打ち直し版の書き落としを見つける）
import sys; W=sys.argv[1]; OUT=sys.argv[2]; sys.argv=['jush',W,OUT]
from jush import *
R=[]
for b,nm,ex,k in J['EX']:
    g=G[str(b)]; p=g['p']
    if nm not in g['S']: continue
    t,sp=g['S'][nm]; A=img(f'{W}/hb/k_{p}.png',4,W+'/../ju_hb/a.pdf',p); dl=open(f'{W}/hb/d_{p}.txt').readline().split(); sh=float(dl[6]); px=A.load(); ok=[]
    for x,po,kd,sc in ex:
        d=int(sh*(x-A.width/2)); y=t+4*sp-po*sp/2+d; best=0
        for dx in range(int(-1*sp),int(1*sp)+1):
            X=int(x+dx)
            if not 0<=X<A.width: continue
            for sg in(1,-1):
                n=0;m=0;Y=int(y)
                while m<3 and 0<Y<A.height-1:
                    if px[X,Y]<128: n+=1;m=0
                    else: m+=1;n+=1
                    Y+=sg
                best=max(best,n-m)
        # 棒は長さ2.3〜6間で、まわりが白い
        if 2.3*sp<=best<=8*sp: ok.append((x,po,round(best/sp,1)))
    if ok: R.append((b,nm,ok,k))
if __name__=='__main__':
    print(len(R),'空の小節',sum(1 for r in R if r[3]==0)); json.dump(R,open(W+'/jures.json','w'))
    def one(b,nm,ok):
        g=G[str(b)]; p=g['p']; t,sp=g['S'][nm]; A=img(f'{W}/hb/k_{p}.png',4,W+'/../ju_hb/a.pdf',p); sh=float(open(f'{W}/hb/d_{p}.txt').readline().split()[6]); d=int(sh*((g['l']+g['r'])/2-A.width/2))
        B=A.crop((int(g['l']-6),int(t-3*sp+d),int(g['r']+8),int(t+7*sp+d))).convert('RGB'); o=Image.new('RGB',(max(B.width,110),B.height+12),'white'); o.paste(B,(0,12)); ImageDraw.Draw(o).text((1,0),f'{b} {nm}',fill=(0,0,220)); return o.resize((int(o.width*.8),int(o.height*.8)),Image.LANCZOS)
    L=[one(b,nm,ok) for b,nm,ok,k in R if k==0]; sheets(OUT,L,2000,2000); sys.exit()
    L=[pair(b,b,nm,[(x,po) for x,po,_ in ok],Z=.62) for b,nm,ok,k in R if k==0]; sheets(OUT,L)
