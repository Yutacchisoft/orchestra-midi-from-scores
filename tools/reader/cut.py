# 印刷譜から、小節と段を切り出して並べる: cut.py 曲_楽章 倍率 並び(段の名前,…) 小節:段 …
import json,sys,subprocess,os; from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
q,Z,nm=sys.argv[1],sys.argv[2],sys.argv[3].split(','); d=q.split('_')[0]; G=json.load(open(f'sc/{q}_geo.json')); I=[]
for a in sys.argv[4:]:
    n,p=a.split(':'); pg,l,r,T,sp=G[n]; f=f'img/cut_{d}_{pg}.png'
    if not os.path.exists(f): subprocess.run(['./render',f'../dl_{d}_print/s.pdf',f'img/cut_{d}',Z,str(pg)],capture_output=True)
    im=Image.open(f).convert('L'); t=T[nm.index(p)]; c=im.crop((int(l-6.5*sp),int(t-5*sp),int(r+1.5*sp),int(t+8.5*sp))); h=230; c=c.resize((int(c.width*h/c.height),h)); o=Image.new('L',(c.width+6,h+14),255); o.paste(c,(0,14)); ImageDraw.Draw(o).text((4,1),a); I.append(o)
W=1900; x=y=0; pos=[]
for i in I:
    if x+i.width>W: x=0;y+=i.height+4
    pos.append((x,y)); x+=i.width
z=Image.new('L',(W,y+248),200)
for i,p in zip(I,pos): z.paste(i,p)
z.save('img/x.png'); print(z.size)
