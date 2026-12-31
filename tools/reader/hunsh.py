# 見比べの絵: hunsh.py 出力の頭 [小節:段 ...]  左=打ち直し版 右=印刷譜
import sys,json,os,subprocess,functools
from PIL import Image,ImageDraw
import hun
from hun import *
NM='Picc,Fl,Fl2,Ob,Cl,Cl2,Fg,Hn,Hn3,Tp,Tb,BTb,Tim,Vn1,Vn2,Va,Vc,Cb'.split(',')
def names(s):
    o=[];C=Counter()
    for l in s.lab:
        p=hunpart(l)[0]; C[p]+=1; o.append({'Fl':'Fl2','Cl':'Cl2','Hn':'Hn3'}[p] if p in('Fl','Cl','Hn') and C[p]==2 else p)
    return o
def boxes(M):
    BX={};n=0
    for s in M:
        L=s.S[0].x0
        for x in s.bars: n+=1; BX[n]=(s,L,x); L=x
    return BX
if __name__=='__main__':
    out=sys.argv[1]; M=hun.movs(); G=json.load(open('sc/hun_1_geo.json')); BX=boxes(M)
    J=lambda f:{(q[0],q[1]) for q in json.load(open(f'sc/hun_1_{f}.json'))}
    W=[(int(a.split(':')[0]),a.split(':')[1]) for a in sys.argv[2:]] or sorted(J('bad')|{(q[0],q[1]) for q in json.load(open('sc/hun_1_ms.json')) if q[5]},key=lambda z:(z[0],NM.index(z[1])))
    os.makedirs('hunimg/s',exist_ok=True)
    def ren(pdf,pre,z,pp):
        pp=[p for p in sorted(pp) if not os.path.exists(f'{pre}_{p}.png')]; Q_=[subprocess.Popen(['./render',pdf,pre,str(z)]+list(map(str,c)),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL) for c in[pp[i::4] for i in range(4)] if c]; [p.wait() for p in Q_]
    ren(P+'dl_hun/s.pdf','hunimg/s/n',4,{BX[n][0].page for n,_ in W})
    from PIL import Image as I
    ren(P+'dl_hun_print/s.pdf','hunimg/s/o',3,{G[str(n)][0] for n,_ in W})
    im=functools.lru_cache(40)(lambda f:Image.open(f).convert('L')); C=[]
    for n,p in W:
        s,l,r=BX[n]; i=names(s).index(p); a=im(f'hunimg/s/n_{s.page}.png'); q=s.S[i]; H=a.size[1]; A=a.crop((int(l*4-6),int(H-(q.t+5*s.sp)*4),int(r*4+6),int(H-(q.b-5*s.sp)*4)))
        pg,x0,x1,T,sp=G[str(n)]; o=im(f'hunimg/s/o_{pg}.png'); W0=float(open(f'sc/hun_{pg}.txt').readline().split()[1]); k=o.size[0]/W0; j=NM.index(p); B=o.crop((int((x0-20)*k),int((T[j]-5*sp)*k),int((x1+16)*k),int((T[j]+9*sp)*k)))
        h=170; A=A.resize((min(340,int(A.size[0]*h/A.size[1])),h)); B=B.resize((min(340,int(B.size[0]*h/B.size[1])),h)); c=Image.new('L',(700,h+16),255); c.paste(A,(0,16)); c.paste(B,(350,16)); d=ImageDraw.Draw(c); d.text((2,2),f'{n} {p}',fill=0); d.line((345,0,345,h+16),fill=0); d.rectangle((0,0,699,h+15),outline=120); C.append(c)
    for k in range(0,len(C),20):
        L=C[k:k+20]; o=Image.new('L',(1400,186*((len(L)+1)//2)),255)
        for j,c in enumerate(L): o.paste(c,(700*(j%2),186*(j//2)))
        o.save(f'{out}{k//20}.png')
    print(len(C),W)
