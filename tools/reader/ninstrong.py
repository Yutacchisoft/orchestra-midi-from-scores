# 強い候補の切り抜きに、こちらの音（記譜音の名前 b/#/n は記号つきの音だけ）を書き添えて並べる: ninstrong.py 楽章 段,… 直しの部品
import sys,json,importlib; from collections import defaultdict; from PIL import Image,ImageDraw,ImageFont
k,names,mod=int(sys.argv[1]),sys.argv[2].split(','),sys.argv[3]; OS=__import__('os').environ
if k==4: import nin4; R=importlib.import_module(mod).apply()
else: R=importlib.import_module(mod).written(k)
G=json.load(open(f'sc/nin_{k}_geo.json')); S=json.load(open(f"ninimg/{OS.get('LIST','strong')}.json"))
f=float(OS.get('F','.72')); W=1560; E=defaultdict(list); ft=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',11)
for n in R.ev: E[n.bar.no,nin4.staff4(n.v,nin4.names(n.bar.no)) if k==4 else n.part].append(n)
rows=[[]]; w=0; im_=None; P_={}
def flush(i,rows):
    H=sum(max(c.size[1] for _,_,c in r)+30 for r in rows); im=Image.new('L',(W,H),255); d=ImageDraw.Draw(im); y=0
    for r in rows:
        x=0
        for a,b,c in r: d.text((x+2,y),a,fill=0,font=ft); im.paste(c,(x,y+13)); d.text((x+2,y+13+c.size[1]),b,fill=0,font=ft); x+=max(c.size[0],int(d.textlength(b,font=ft)))+8
        y+=max(c.size[1] for _,_,c in r)+30
    im.save(f'ninimg/{__import__('os').environ.get('OUT','st')}{k}_{i}.png'); print(i,im.size)
i=0; hh=0
for b,s in S:
    p,l,r,t,sp=G[str(b)]
    if p not in P_: P_={p:Image.open(f'ninimg/p_{p}.png').convert('L')}
    y=t[(nin4.names(b) if k==4 else names).index(s)]; c=P_[p].crop((int(l-.6*sp),int(y-3.6*sp),int(r+.4*sp),int(y+7.6*sp))); c=c.resize((int(c.size[0]*f),int(c.size[1]*f)))
    q=defaultdict(set)
    for n in E[b,s]: q[n.t].add(('CDEFGAB'[n.h.let[0]]+(n.h.acc and {'#':'#','b':'b','n':'n'}.get(n.h.acc,'x') or '')+str(n.h.let[1]),n.h.let))
    txt=' '.join('/'.join(a for a,_ in sorted(z,key=lambda u:(u[1][1],u[1][0]))) for _,z in sorted(q.items()))
    if w+c.size[0]+8>W and rows[-1]: rows.append([]); w=0
    if len(rows)>10: flush(i,rows[:-1]); i+=1; rows=[[]]; w=0
    rows[-1].append((f'{b}{s}',txt,c)); w+=max(c.size[0],len(txt)*6)+8
flush(i,rows)
