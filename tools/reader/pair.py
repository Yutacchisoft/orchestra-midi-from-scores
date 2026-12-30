# pair.py 楽章 印刷譜のページ 系(0-4) 小節a 小節b -> 印刷譜の系と、打ち直し版のその小節を縦に並べる
from pms import *; import subprocess; from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
def pair(k,p,q,a,z,out):
    if not __import__('os').path.exists(f'img/PE_{p}.png'): subprocess.run(['./render','../dl_ekn_print/s.pdf','img/PE','0.7',str(p)],capture_output=True)
    im=Image.open(f'img/PE_{p}.png').convert('L'); T=open(f'sc/ekn_{p}.txt').read().split('\n'); W=float(T[0].split()[1]); st=[l.split() for l in T if l.startswith('staff')][4*q:4*q+4]; f=im.width/W
    A=im.crop((0,int((float(st[0][2])-130)*f),im.width,int((float(st[3][2])+190)*f)))
    M=movements(P+'dl_ekn/s.pdf')[k-1]; B,_=run(M); R=[A]; s0=None
    for s in {b.sys for b in B if a<=b.no<=z}:
        S=M[s]; bb=[b for b in B if b.sys==s and a<=b.no<=z]; g=S.page
        if not __import__('os').path.exists(f'img/TE_{g}.png'): subprocess.run(['./render','../dl_ekn/s.pdf','img/TE','3.2',str(g)],capture_output=True)
        t=Image.open(f'img/TE_{g}.png').convert('L'); f2=t.width/595.3
        H=t.height; R.append(t.crop((int((bb[0].x0-4)*f2),int(H-(S.S[0].t+28)*f2),int((bb[-1].x1+4)*f2),int(H-(S.S[-1].b-22)*f2))))
    w=max(r.width for r in R); h=sum(r.height+12 for r in R); o=Image.new('L',(w,h),200); y=0
    for r in R: o.paste(r,(0,y)); y+=r.height+12
    o.save(out); print(out,o.size)
if __name__=='__main__':
    for i,v in enumerate(sys.argv[1:]): pair(*map(int,v.split(',')),f'img/pr{i}.png')
