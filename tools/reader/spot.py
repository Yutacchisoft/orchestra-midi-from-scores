# 指定した小節・段を絵にして縦に並べる: spot.py 曲 楽章 出力.png [小節:段 …]（省略すると未解決すべて、最大12か所）
from ms2 import *; import subprocess,os,re
from PIL import Image,ImageDraw
def spot(d,k,out,L=None,Z=3,pad=9,show=True):
    fn=P+f'dl_{d}/s.pdf'; M=movements(fn)[k-1]; B,rep=run(M); n={b.no:b for b in B}
    L=L or [(b.no,i) for b in B for i in b.bad][:12]; pg=sorted({n[a].page for a,_ in L}); t=out[:-4]+'_p'
    subprocess.run(['./render',fn,t,str(Z)]+[str(p) for p in pg],stdout=subprocess.DEVNULL); I=[]
    for a,i in L:
        b=n[a]; S=b.S; s=S.S[i]; sp=S.sp; im=Image.open(f'{t}_{b.page}.png').convert('L'); H=im.size[1]/Z
        c=im.crop([int(v*Z) for v in(b.x0-12*sp,H-s.t-pad*sp,b.x1+2*sp,H-s.b+pad*sp)]); q=Image.new('L',(c.size[0],c.size[1]+14),200); q.paste(c,(0,14)); ImageDraw.Draw(q).text((3,1),f'm{a} s{i} p{b.page} len{b.len}',0); I.append(q)
        if show: print(a,i,S.lab[i],[(e.kind,getattr(e,'k',''),str(getattr(e,'d','?')),round(e.x),{True:'U',False:'D',None:'-'}[e.up],'小' if e.small else '',round(getattr(e,'ry',0),1)) for e in b.ev[i]])
    W=1500; x=y=h=0; z=Image.new('L',(W,4000),255)
    for q in I:
        if x+q.size[0]>W: x=0;y+=h+4;h=0
        z.paste(q,(x,y)); x+=q.size[0]+6; h=max(h,q.size[1])
    z.crop((0,0,W,y+h)).save(out)
    for p in pg: os.remove(f'{t}_{p}.png')
if __name__=='__main__': spot(sys.argv[1],int(sys.argv[2]),sys.argv[3],[tuple(map(int,q.split(':'))) for q in sys.argv[4:]])
