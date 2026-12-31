# 全部の段を上下に並べる: 上=印刷譜 下=打ち直し版（小節の幅を印刷譜に合わせる）
import hunsh,hun,json,os,subprocess,functools
from hunsh import *
M=hun.movs(); G=json.load(open('sc/hun_1_geo.json')); BX=boxes(M); W=1560
def ren(pdf,pre,z,pp):
    pp=[p for p in sorted(pp) if not os.path.exists(f'{pre}_{p}.png')]; Q_=[subprocess.Popen(['./render',pdf,pre,str(z)]+list(map(str,c)),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL) for c in[pp[i::4] for i in range(4)] if c]; [p.wait() for p in Q_]
ren(P+'dl_hun/s.pdf','hunimg/s/n',4,range(2,13)); ren(P+'dl_hun_print/s.pdf','hunimg/s/o',3,range(1,12))
im=functools.lru_cache(40)(lambda f:Image.open(f).convert('L'))
for pg in range(1,12):
    NS=[n for n in range(1,105) if G[str(n)][0]==pg]; o=im(f'hunimg/s/o_{pg}.png'); k=o.size[0]/float(open(f'sc/hun_{pg}.txt').readline().split()[1]); a0=G[str(NS[0])][1]; a1=G[str(NS[-1])][2]; T,sp=G[str(NS[0])][3:]; z=W/(a1-a0+2*sp); R_=[]
    for j,p in enumerate(NM):
        hh=int(13*sp*z); up=o.crop((int((a0-sp)*k),int((T[j]-4.5*sp)*k),int((a1+sp)*k),int((T[j]+8.5*sp)*k))).resize((W,hh)); dn=Image.new('L',(W,hh),255)
        for n in NS:
            s,l,r=BX[n]
            if p not in names(s): continue
            i=names(s).index(p); q=s.S[i]; a=im(f'hunimg/s/n_{s.page}.png'); H=a.size[1]; x0=int((G[str(n)][1]-a0+sp)*z); x1=int((G[str(n)][2]-a0+sp)*z); h2=int(hh)
            dn.paste(a.crop((int(l*4),int(H-(q.t+4.5*s.sp)*4),int(r*4+2),int(H-(q.b-4.5*s.sp)*4))).resize((x1-x0,h2)),(x0,0))
        c=Image.new('L',(W+34,2*hh+4),255); c.paste(up,(34,0)); c.paste(dn,(34,hh)); d=ImageDraw.Draw(c); d.text((2,hh-6),p,fill=0); d.line((0,2*hh+2,W+34,2*hh+2),fill=0,width=2)
        for n in NS: d.text((36+int((G[str(n)][1]-a0+sp)*z),hh-4),str(n),fill=0)
        R_.append(c)
    for h,(a,b) in enumerate(((0,6),(6,12),(12,18))):
        L=R_[a:b]; O=Image.new('L',(W+34,sum(c.size[1] for c in L)),255); y=0
        for c in L: O.paste(c,(0,y)); y+=c.size[1]
        O.save(f'hunimg/all_{pg}_{"abc"[h]}.png')
    print(pg,NS[0],NS[-1],O.size)
