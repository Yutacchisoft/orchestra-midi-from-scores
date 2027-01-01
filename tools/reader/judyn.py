# judyn.py 作業フォルダ 出力の頭 : 打ち直し版の強弱記号を、印刷譜の同じ場所の切り抜きと並べる
import sys; W,OUT=sys.argv[1:3]; sys.argv=['jush',W,OUT]
from jush import *
from jufix import fixed
def items():
    R,f=fixed(); I=defaultdict(list)
    for u,L in R.dyn.items():
        for t,k in L:
            b=next(b for b in reversed(R.B) if b.t<=t+Q(1,8)); g=G.get(str(b.no))
            if not g: continue
            nm=next((q for q in g['S'] if q.split('.')[0]==u[0] and str(u[1]+1) in q.split('.')[1]),None)
            I[b.no,nm,round(float((t-b.t)/b.len),2),k].append(u)
    return R,I
if __name__=='__main__':
    R,I=items(); L=[]; print(len(I),[k for k in I if k[1] is None][:20])
    for (b,nm,x,k),us in sorted(I.items(),key=lambda z:(z[0][0],list(G[str(z[0][0])]['S']).index(z[0][1]) if z[0][1] else 99,z[0][2])):
        if nm is None: continue
        g=G[str(b)]; p=g['p']; t,sp=g['S'][nm]; A=img(f'{W}/hb/k_{p}.png',4,W+'/../ju_hb/a.pdf',p); sh=float(open(f'{W}/hb/d_{p}.txt').readline().split()[6])
        X=[z[4] for z in J['HX'] if z[0]==b and z[1]==nm and abs(float(Q(z[2]))-x*float(R.B[b-1].len))<.13]; xx=X[0] if X else g['l']+2*sp+(g['r']-g['l']-2*sp)*x
        d=int(sh*(xx-A.width/2)); c=A.crop((int(xx-4*sp),int(t-3.2*sp+d),int(xx+4.5*sp),int(t+8*sp+d))).convert('RGB'); c=c.resize((int(c.width*.72),int(c.height*.72)),Image.LANCZOS)
        o=Image.new('RGB',(max(c.width,70),c.height+12),'white'); o.paste(c,(0,12)); ImageDraw.Draw(o).text((1,0),f'{b}{nm} {k}',fill=(200,0,0)); L.append(o)
    sheets(OUT,L,1950,1950)
