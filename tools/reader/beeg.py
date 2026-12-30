# beeta の結果を段の帯で並べる: beeg.py 楽章 出力の頭 [miss|empty|小節-小節:段 …] 連続する小節は1本の帯に。赤=データの音 青=印刷に見えない音
import os,sys,json; K=sys.argv[1]
src=open('beets.py').read(); a=src.index('def TOP'); b=src.index("k=int(sys.argv[1])")
from pms import *; from PIL import Image,ImageDraw,ImageFont
exec(src[a:b]); k=int(K); import importlib,subprocess
NM='Fl,Ob,Cl,Fg,Hn,Tp,Tim,Vn1,Vn2,Va,Vc,Cb'.split(',') if k<4 else 'Picc,Fl,Ob,Cl,Fg,Cfg,Hn,Tp,Tim,Tba,Tbt,Tbb,Vn1,Vn2,Va,Vc,Cb'.split(',')
G=json.load(open(f'sc/beet5_{k}_geo.json')); mod=os.environ.get('MOD'); R=importlib.import_module(mod).written(k) if mod else perform(movements(P+'dl_beet5/s.pdf')[k-1])
E=defaultdict(list); A=defaultdict(list)
for q in R.ev: E[q.bar.no,q.part].append(q); A[q.bar.no].append(q)
BOT={'G':30,'F':18,'C3':24,'C4':22}; O={(o[0],o[1]):o for o in json.load(open(f'sc/beeta_{k}.json'))}; w=sys.argv[3]
if w=='q':
    J=json.load(open(f'sc/beeq_{k}.json')); S={(a[0],a[1]) for a in J if any(not set(x[1])&set(x[2]) for x in a[3]) or a[4]==a[5] and any(len(x[1])==len(x[2]) for x in a[3])}
elif w in('miss','empty'): S={q for q,o in O.items() if (o[3] if w=='miss' else not E.get(q))}
else:
    S=set()
    for a_ in sys.argv[3:]:
        r_,p_=a_.split(':'); x_=[int(v) for v in r_.split('-')]; S|={(n,q) for n in range(x_[0],x_[-1]+1) for q in p_.split(',')}
QC={(a[0],a[1]):a[2] for a in json.load(open(f'sc/beeq_{k}.json'))}
DC={'Fg':'F','Cfg':'F','Vc':'F','Cb':'F','Tbb':'F','Va':'C3','Tba':'C3','Tbt':'C4'}; runs=[]
for p in NM:
    N=sorted(n for n,q in S if q==p)
    for n in N:
        if runs and runs[-1][0]==p and runs[-1][2]==n-1 and G[str(n)][0]==G[str(n-1)][0] and G[str(n)][3][0]==G[str(n-1)][3][0]: runs[-1][2]=n
        else: runs.append([p,n,n])
runs.sort(key=lambda r:(r[1],NM.index(r[0]))); IM={}; I=[]; sc=float(os.environ.get('SZ','8')); ft=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',12)
for p,a,b in runs:
    pg,l,_,T,sp=G[str(a)]; r=G[str(b)][2]; f=f'img/bt_{pg}.png'
    if pg not in IM:
        if not os.path.exists(f): subprocess.run(['./render','../dl_beet5_print/s.pdf','img/bt','4',str(pg)],capture_output=True)
        IM.clear(); IM[pg]=Image.open(f).convert('L')
    g_=IM[pg]; t=T[NM.index(p)]; ln=LINE(g_,(pg,t),t,sp,*EXT(G,pg,T[0])); x0,y0,x1,y1=int(l-.5*sp),int(ln((l+r)/2)-4.5*sp),int(r+.5*sp),int(ln((l+r)/2)+8.5*sp)
    m=g_.crop((x0,y0,x1,y1)).convert('RGB'); s=sc/sp; m=m.resize((int(m.width*s),int(m.height*s)),Image.BOX); o=Image.new('RGB',(max(m.width,70)+6,m.height+14),(255,255,255)); o.paste(m,(0,14)); D=ImageDraw.Draw(o); D.text((1,0),f'{a}'+(f'-{b}' if b>a else '')+f' {p}',(0,0,200),font=ft)
    for n in range(a,b+1):
        L=E.get((n,p),[]); 
        if not L: continue
        _,l2,r2,_,_=G[str(n)]; ob=O.get((n,p)); c=ob[2] if ob else QC.get((n,p)) or DC.get(p,'G'); lo=min(q.x for q in A[n]); hi=L[0].bar.x1; first=abs(l2-EXT(G,pg,T[0])[0])<2; u=l2+(1.8 if not first else 1.8)*sp
        for q in L:
            e=q.h.let[1]*7+q.h.let[0]-BOT[c]; x=u+(q.x-lo)/max(hi-lo,1)*(r2-u); y=ln(x)+(8-e)*sp/2; X,Y=(x-x0)*s,(y-y0)*s+14; col=(0,90,255) if ob and e in ob[3] else (255,0,0); D.ellipse((X-2.5,Y-2.5,X+2.5,Y+2.5),fill=col)
    I.append(o)
W=1950; HM=1500; x=y=pgn=0; h=I[0].height; z=Image.new('RGB',(W,HM),(210,210,210)); files=[]
def flush():
    global pgn; z.crop((0,0,W,min(HM,y+h))).save(f'{sys.argv[2]}{pgn}.png'); files.append(pgn); pgn+=1
for i in I:
    if x+i.width>W and x: x=0; y+=h+3
    if y+h>HM: flush(); z=Image.new('RGB',(W,HM),(210,210,210)); y=0
    z.paste(i,(x,y)); x+=i.width+3
flush(); print(k,'帯',len(I),'枚',len(files))
