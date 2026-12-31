# 決まらなかった所の切り抜きを並べる: ninsheet.py 楽章 段,…  -> ninimg/sh{k}_*.png と番号の一覧
import sys,json,os; SH='au' if os.environ.get('AUTO') else 'sh'; from PIL import Image,ImageDraw
k=int(sys.argv[1]); names=sys.argv[2].split(','); A=json.load(open(f'ninimg/arb{k}.json')); G=json.load(open(f'sc/nin_{k}_geo.json'))
staff=lambda v:{'Hn1':'Hn1','Hn2':'Hn1','Hn3':'Hn2','Hn4':'Hn2','Tp1':'Tp','Tp2':'Tp','Tb1':'Tb','Tb2':'Tb'}.get(v,v)
NB_=lambda b:names
if k==4: import nin4; NB_=nin4.names; staff=None
def st_(v,b): return nin4.staff4(v,NB_(b)) if k==4 else staff(v)
def verdict(u,v):
    a,b=u.split(),v.split(); f=lambda L:bool(L) and all(x[-1]=='○' for x in L)
    pc=lambda L:sorted((x.split(':')[0],x.split(':')[1][0],x[-2]) for x in L)
    if a and b and f(a)!=f(b):
        if (f(a) and any(x[-1]!='○' for x in b)): return 1
        if (f(b) and any(x[-1]!='○' for x in a)): return 2
    if not a and f(b): return 2
    if not b and f(a): return 1
    return 0
D={}; U=[]
for q,p,u,v in A:
    r=verdict(u,v); D[f'{q[0]} {q[1]}']=r
    if (r and os.environ.get('AUTO')) or (not r and not os.environ.get('AUTO')): U.append((q,p,u if r!=2 else u,v))
json.dump(D,open(f'ninimg/ver{k}.json','w')); print({r:list(D.values()).count(r) for r in(0,1,2)})
seen=set(); C=[]
for q,p,u,v in U:
    
    if st_(q[1],q[0])=='なし': print('段なし',q,u,v); continue
    i=NB_(q[0]).index(st_(q[1],q[0])); key=(q[0],i)
    if key in seen: continue
    seen.add(key); page,l,r,tops,sp=G[str(q[0])]; C.append((q,page,l,r,tops[i],sp,[(x[0][1],x[2],x[3]) for x in U if x[0][0]==q[0] and st_(x[0][1],q[0])==st_(q[1],q[0])]))
W=int(os.environ.get('W','1500')); im=None; n=0; L=[]
import functools
@functools.lru_cache(4)
def pg(p): return Image.open(f'ninimg/p_{p}.png').convert('L')
x=y=0; hh=0; S=[]; 
for j,(q,p,l,r,t,sp,info) in enumerate(C):
    a=pg(p); z=a.size[0]/2834 if a.size[0]!=2834 else 1; b=a.crop([int(c*z) for c in(l-1.5*sp,t-5*sp,r+1.0*sp,t+9.5*sp)]); f=.62/z; b=b.resize((int(b.size[0]*f),int(b.size[1]*f)))
    S.append((j,q,b)); print(j,q[0],p,' / '.join(f'{v} →{D[str(q[0])+" "+v]}: '+(u if D[str(q[0])+' '+v]==1 else w) for v,u,w in info)[:150] if SH=='au' else ' / '.join(f'{v} 1[{u}] 2[{w}]' for v,u,w in info)[:260])
P=[]; row=[]; w=0
for s in S:
    if w+s[2].size[0]+10>W and row: P.append(row); row=[]; w=0
    row.append(s); w+=s[2].size[0]+10
P.append(row); H=1500; y=0; sheet=0; cur=Image.new('L',(W,H),255); 
for row in P:
    h=max(s[2].size[1] for s in row)+16
    if y+h>H: cur.crop((0,0,W,y)).save(f'ninimg/{SH}{k}_{sheet}.png'); sheet+=1; cur=Image.new('L',(W,H),255); y=0
    x=0; d=ImageDraw.Draw(cur)
    for j,q,b in row: d.text((x+2,y),f'#{j} m{q[0]} {q[1]}',fill=0); cur.paste(b,(x,y+14)); x+=b.size[0]+10
    y+=h
cur.crop((0,0,W,y)).save(f'ninimg/{SH}{k}_{sheet}.png'); print('枚',sheet+1)
