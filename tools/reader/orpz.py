# 段の一部を大きく見る: orpz.py ページ 段(0から) 左 右(0〜1の割合) [段の数] … を4つ組で。1枚にまとめて orpimg/zz.png
import sys; from PIL import Image
A=sys.argv[1:]; out=[]
for t in A:
    p,s,x0,x1=t.split(',')[:4]; k=int((t.split(',')+['1'])[4]) if t.count(',')>3 else 1; s=int(s)
    a=Image.open(f'orpimg/q_{p}.png').convert('L'); T=open(f'sc/orp_{p}.txt').read().split('\n'); f=a.size[0]/int(T[0].split()[1]); L=[l.split() for l in T if l.startswith('staff')]
    y0=float(L[s][2])*f; y1=float(L[s+k-1][2])*f; X0=int(L[s][4])*f; X1=int(L[s][5])*f; W=X1-X0
    c=a.crop((int(X0+W*float(x0)),int(max(0,y0-65)),int(X0+W*float(x1)),int(y1+110))); z=min(3,1500/c.size[0]); out.append(c.resize((int(c.size[0]*z),int(c.size[1]*z)),Image.LANCZOS))
H=sum(o.size[1]+8 for o in out); im=Image.new('L',(max(o.size[0] for o in out),H),128); y=0
for o in out: im.paste(o,(0,y)); y+=o.size[1]+8
im.save('orpimg/zz.png'); print(im.size)
