# nutsh.py 出力 曲:小節[-小節]:段[,段] … : 上=初版の印刷、下=打ち直し を並べる
import json,sys,subprocess
from nut import *
from PIL import Image,ImageDraw
GEO=json.load(open('nut/geo.json')); Z=3; _b={}; _im={}
def page(kind,p,z):
    f=f'nut/{kind}{z}_{p}.png'
    if not os.path.exists(f): subprocess.run(['./render',P+('dl_nut/s.pdf' if kind=='S' else 'dl_nut_print/s.pdf'),f'nut/{kind}{z}',str(z),str(p)],capture_output=True)
    if f not in _im: _im[f]=Image.open(f).convert('L')
    return _im[f]
def pair(k,a,z,p,up=5,dn=5):
    M=load(k)
    if k not in _b: _b[k]=run(M)[0]
    B=_b[k]; b=B[a-1]; si=b.sys; s=M[si]; bs=[x for x in B if x.sys==si]; ja=bs.index(b); jz=min(z-b.no+ja,len(bs)-1); i=[q for q,l in enumerate(s.lab) if l==p]
    if not i: return None
    i=i[0]; g=GEO[f'{k},{si}']; im=page('S',b.page,Z); H=im.height; st=s.S[i]
    A=im.crop((int((bs[ja].x0-(12 if ja==0 else 1))*Z),int(H-(st.t+up*s.sp)*Z),int(bs[jz].x1*Z)+6,int(H-(st.b-dn*s.sp)*Z)))
    q=page('I',g['p'],4); t,sp=g['S'][i]; l=g['bl'][ja-1] if ja else g['x0']; r=g['bl'][jz]; C=q.crop((int(l-4),int(t-up*sp),int(r+8),int(t+4*sp+dn*sp)))
    f=A.width/max(C.width,1); f=max(.55,min(1.1,(4*s.sp*Z)/(4*sp))); C=C.resize((int(C.width*f),int(C.height*f)))
    o=Image.new('L',(max(A.width,C.width)+6,A.height+C.height+22),255); d=ImageDraw.Draw(o); d.text((3,3),f'{k}:{a}-{bs[jz].no} {p} p{b.page}',fill=0); o.paste(C,(0,16)); d.line((0,17+C.height,o.width,17+C.height),fill=120); o.paste(A,(0,20+C.height)); return o
def sheet(fn,L,W=2000):
    x=y=h=0; pl=[]
    for im in L:
        if im is None: continue
        if x and x+im.width>W: x=0; y+=h+6; h=0
        pl.append((im,x,y)); x+=im.width+14; h=max(h,im.height)
    o=Image.new('L',(max([W]+[x+i.width for i,x,y in pl]),y+h),255)
    for im,x,y in pl: o.paste(im,(x,y))
    o.save(fn); print(o.size)
if len(sys.argv)>1 and sys.argv[0].endswith("nutsh.py"):
    L=[]
    for q in sys.argv[2:]:
        k,r,p=q.split(':'); a,*z=r.split('-')
        for v in p.split(','): L.append(pair(int(k),int(a),int(z[0]) if z else int(a),v))
    sheet(sys.argv[1],L)
