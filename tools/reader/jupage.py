# jupage.py 作業フォルダ 出力の頭 頁… : 印刷譜の頁に、読み取った強弱(赤)・くさびとcresc./dim.(青)・奏法(緑)を重ねる。印のない記号が書き落とし
import sys; W,OUT=sys.argv[1:3]; PGS=[int(x) for x in sys.argv[3:]]; sys.argv=['jush',W,OUT]
from jush import *
from jufix import fixed
from PIL import ImageFont
def main(data=None):
    R=data or fixed()[0]; FT=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',26)
    def at(u,t):
        b=next((b for b in reversed(R.B) if b.t<=t+Q(1,8)),R.B[0]); g=G.get(str(b.no)); nm=next((q for q in g['S'] if q.split('.')[0]==u[0] and str(u[1]+1) in q.split('.')[1]),None)
        x=float((t-b.t)/b.len); z=[h[4] for h in J['HX'] if h[0]==b.no and h[1]==nm and abs(float(Q(h[2]))-x*float(b.len))<.13]; return g['p'],nm,(z[0] if z else g['l']+(g['r']-g['l'])*(.06+.94*x)),g
    im={p:img(f'{W}/hb/k_{p}.png',4,W+'/../ju_hb/a.pdf',p).convert('RGB') for p in PGS}; seen=set()
    def put(u,t,s,col,dy):
        p,nm,x,g=at(u,t)
        if p not in im or nm is None or (p,nm,round(x/12),s) in seen: return
        seen.add((p,nm,round(x/12),s)); T,sp=g['S'][nm]; ImageDraw.Draw(im[p]).text((x-2*sp,T+dy*sp),s,fill=col,font=FT)
    for u,L in R.dyn.items():
        for t,k in L: put(u,t,k,(230,0,0),-2.1)
    for h in R.hair: put(h[0],h[1],'<' if h[3]>0 else '>',(0,60,255),-2.1) if isinstance(h[3],(int,float,Q)) else put(h[0],h[1],str(h[3]),(0,60,255),-2.1)
    for t,u,k in R.prog: put(u,t,k,(0,150,0),1.2)
    for p in PGS: o=im[p].resize((int(im[p].width*.72),int(im[p].height*.72)),Image.LANCZOS); o.save(f'{OUT}{p}.png')
if __name__=='__main__': main()
