# donz.py 出力 版,ページ,段,左,右[,段数] … : 段の一部を拡大（左右は0〜1）
import sys; from PIL import Image
from donr import page
o=[]
for t in sys.argv[2:]:
    w=t.split(','); d,p,s,a,b=w[0],w[1],int(w[2]),float(w[3]),float(w[4]); k=int(w[5]) if len(w)>5 else 1
    S=page(p,d); im=Image.open(f'don/{d}_{p}.png').convert('L'); x0,x1=S[s]['x0'],S[s]['x1']; W=x1-x0
    c=im.crop((int(x0+W*a),int(max(0,S[s]['y']-75)),int(x0+W*b),int(S[s+k-1]['y']+110))); z=min(2.5,1500/c.size[0]); o.append(c.resize((int(c.size[0]*z),int(c.size[1]*z)),Image.LANCZOS))
im=Image.new('L',(max(c.size[0] for c in o),sum(c.size[1]+8 for c in o)),128); y=0
for c in o: im.paste(c,(0,y)); y+=c.size[1]+8
im.save(sys.argv[1]); print(im.size)
