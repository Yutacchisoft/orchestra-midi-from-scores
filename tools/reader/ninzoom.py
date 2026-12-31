# 大きな切り抜き: ninzoom.py 楽章 段の並び 出力 小節:段 …  五線の高さがわかるよう、正しい五線の位置に色の線は引かず、そのまま大きくする
import sys,json; from PIL import Image,ImageDraw
k,names,out=int(sys.argv[1]),sys.argv[2].split(','),sys.argv[3]; G=json.load(open(f'sc/nin_{k}_geo.json')); f=float(__import__('os').environ.get('F','1.0')); W=1560
if k==4: import nin4
S=[]
for q in sys.argv[4:]:
    b,s=q.split(':'); p,l,r,t,sp=G[b]; a=Image.open(f'ninimg/p_{p}.png').convert('L'); y=t[(nin4.names(int(b)) if k==4 else names).index(s)]; c=a.crop((int(l-sp),int(y-4.5*sp),int(r+.6*sp),int(y+8.5*sp))); S.append((q,c.resize((int(c.size[0]*f),int(c.size[1]*f)))))
rows=[[]]; w=0
for s in S:
    if w+s[1].size[0]+8>W and rows[-1]: rows.append([]); w=0
    rows[-1].append(s); w+=s[1].size[0]+8
H=sum(max(s[1].size[1] for s in r)+16 for r in rows); im=Image.new('L',(W,H),255); d=ImageDraw.Draw(im); y=0
for r in rows:
    x=0
    for q,c in r: d.text((x+2,y),q,fill=0); im.paste(c,(x,y+14)); x+=c.size[0]+8
    y+=max(s[1].size[1] for s in r)+16
im.save(out); print(im.size)
