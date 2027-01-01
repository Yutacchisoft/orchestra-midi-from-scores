# jush.py 作業フォルダ 出力の頭 [小節[-小節]:段 …] : 上=印刷譜(#15436)、下=打ち直し版(#757891) を並べる。指定がなければ juout.json の合わなかった所を全部（赤い丸=打ち直しの音の位置）
import sys,json,os,subprocess
from PIL import Image,ImageDraw
from ju import *
W=sys.argv[1]; J=json.load(open(W+'/'+os.environ.get('OUTJ','juout.json'))); G=J['GEO']; _im={}
SY=movs(); BX={}
t=0
for si,s in enumerate(SY):
    for j,b in enumerate(s.bars): t+=1; BX[t]=(si,s.bars[j-1] if j else s.x0,b)
def img(f,z,pdf,p):
    if not os.path.exists(f): subprocess.run([W+'/pdf2png',pdf,f.rsplit('_',1)[0],str(z),str(p)],capture_output=True)
    if f not in _im:
        if len(_im)>12: _im.clear()
        _im[f]=Image.open(f).convert('L')
    return _im[f]
def pair(a,z,nm,marks=(),up=4.2,dn=4.2,Z=1):
    g=G[str(a)]; h=G[str(z)]; p=g['p']; t,sp=g['S'][nm]; A0=img(f'{W}/hb/k_{p}.png',4,W+'/../ju_hb/a.pdf',p); sh=float(open(f'{W}/hb/d_{p}.txt').readline().split()[6]); f=A0.width/float(open(f'{W}/hb/d_{p}.txt').readline().split()[1]); d=int(sh*((g['l']+h['r'])/2-A0.width/2)); first=G.get(str(a-1),{}).get('p')!=p or G[str(a-1)]['S'].get(nm)!=g['S'][nm]
    x0=int(g['l']-(5*sp if first else 6)); y0=int(t-up*sp+d); A=A0.crop((x0,y0,int(h['r']+8),int(t+4*sp+dn*sp+d))).convert('RGB'); dr=ImageDraw.Draw(A)
    for x,po in marks: y=t+4*sp-po*sp/2+d-y0; dr.ellipse((x-x0-5,y-5,x-x0+5,y+5),outline=(255,0,0),width=2)
    si,l,_=BX[a]; r=BX[z][2]; s=SY[si]; ii=[i for i,q in enumerate(s.lab) if q.split('.')[0]==nm.split('.')[0] and q.split('.')[1] in nm.split('.')[1]]; assert ii,(nm,s.page); q=s.S[ii[0]]; q2=s.S[ii[-1]]; B0=img(f'{W}/hb/ms_{s.page}.png',4,W+'/../ju_ms/a.pdf',s.page); H=B0.height/4; s4=s.sp
    B=B0.crop((int((l-(1 if not first else 1))*4),int((H-q.t-up*s4)*4),int(r*4+6),int((H-q2.b+dn*s4)*4))); k=sp/(s4*4); B=B.resize((max(1,int(B.width*k)),int(B.height*k)))
    o=Image.new('RGB',(max(A.width,B.width)+8,A.height+B.height+16),'white'); ImageDraw.Draw(o).text((2,1),f'{a}{"" if a==z else "-"+str(z)} {nm} p{p}',fill=(0,0,200)); o.paste(A,(0,13)); o.paste(B,(0,15+A.height)); ImageDraw.Draw(o).line((0,14+A.height,o.width,14+A.height),fill=(120,120,120))
    return o if Z==1 else o.resize((int(o.width*Z),int(o.height*Z)),Image.LANCZOS)
def sheets(fn,L,WW=2300,HH=2300):
    pg=[];x=y=h=0;pl=[]
    for i in L:
        if x and x+i.width>WW: x=0;y+=h+6;h=0
        if y+i.height>HH and pl: pg.append(pl); pl=[];x=y=h=0
        pl.append((i,x,y)); x+=i.width+10; h=max(h,i.height)
    if pl: pg.append(pl)
    for k,pl in enumerate(pg):
        o=Image.new('RGB',(max(x+i.width for i,x,y in pl),max(y+i.height for i,x,y in pl)),'white')
        for i,x,y in pl: o.paste(i,(x,y))
        o.save(f'{fn}{k}.png'); print(f'{fn}{k}.png',o.size)
if __name__=='__main__':
    Z=float(os.environ.get('Z','.6')); L=[]
    if len(sys.argv)>3:
        for q in sys.argv[3:]:
            r,ps=q.split(':'); a,*z=map(int,r.split('-'))
            for p in ps.split(','):
                try: L.append(pair(a,(z or [a])[0],p,Z=Z))
                except (ValueError,KeyError,AssertionError) as e: print('絵にできない',a,p,e)
    else:
        K=defaultdict(list)
        for m in J['MS']: K[m[0],m[1]].append((m[5],m[3]))
        L=[pair(a,a,p,K[a,p],Z=Z) for a,p in sorted(K)]
    sheets(sys.argv[2],L)
