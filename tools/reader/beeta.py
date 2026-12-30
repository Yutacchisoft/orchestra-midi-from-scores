# 全小節・全パートの両方向の照合: beeta.py 楽章 → sc/beeta_<楽章>.json（怪しい小節:段, 音部, 足りない音, 余る玉）
import os,sys,json; K=sys.argv[1]
src=open('beets.py').read(); a=src.index('def TOP'); b=src.index("k=int(sys.argv[1])")
from pms import *; from PIL import Image
exec(src[a:b]); Image.MAX_IMAGE_PIXELS=None; k=int(K)
NM='Fl,Ob,Cl,Fg,Hn,Tp,Tim,Vn1,Vn2,Va,Vc,Cb'.split(',') if k<4 else 'Picc,Fl,Ob,Cl,Fg,Cfg,Hn,Tp,Tim,Tba,Tbt,Tbb,Vn1,Vn2,Va,Vc,Cb'.split(',')
G=json.load(open(f'sc/beet5_{k}_geo.json')); import importlib,subprocess; mod=os.environ.get('MOD'); R=importlib.import_module(mod).written(k) if mod else perform(movements(P+'dl_beet5/s.pdf')[k-1])
E=defaultdict(list); 
for q in R.ev: E[q.bar.no,q.part].append(q)
BOT={'G':30,'F':18,'C3':24,'C4':22}; CL=lambda n:{'Va':['C3','G'],'Tba':['C3','C4'],'Tbt':['C4','C3'],'Tbb':['F'],'Vc':['F','C4','G'],'Fg':['F','C4'],'Cfg':['F'],'Cb':['F']}.get(n,['G'])
IM={}
def pg_(p):
    if p not in IM:
        IM.clear(); f=f'img/bt_{p}.png'
        if not os.path.exists(f): subprocess.run(['./render','../dl_beet5_print/s.pdf','img/bt','4',str(p)],capture_output=True)
        IM[p]=Image.open(f).convert('L')
    return IM[p]
cur={}; out=[]; tot=mis=0; HD={}; RW_={}
def heads(p):
    if p not in HD:
        HD[p]={}; T=open(f'sc/beet5_{p}.txt').read().split('\n')
        for i,l in enumerate(T):
            if l.startswith('staff'): HD[p][float(l.split()[2])]=[(float(h.split(':')[0]),int(h.split(':')[1]),int(h.split(':')[2]),float(h.split(':')[3])) for h in T[i+2].split()[1:]]; RW_[p,float(l.split()[2])]=[(float(h.split(':')[0]),int(h.split(':')[1]),float(h.split(':')[2])) for h in T[i+3].split()[1:]]
    return HD[p]
for n in range(1,len(G)+1):
    p,l,r,T,sp=G[str(n)]; im=pg_(p); px=im.load(); W,H=im.size; ex=EXT(G,p,T[0]); first=abs(l-ex[0])<2
    for i,nm in enumerate(NM):
        if nm=='Tim': continue
        L=E.get((n,nm),[]); ln=LINE(im,(p,T[i]),T[i],sp,*ex); hs=[h for h in heads(p).get(T[i],[]) if l+.3*sp<h[0]<r-.2*sp and h[3]>.92 and -7<=h[1]<=16 and (not first or h[0]>l+(1.0)*sp)]
        # 玉の形の濃さ: 高さ e の帯を横に走査
        def band(e):
            y0=None; best=0; x=l+.5*sp
            while x<r-.4*sp:
                y=ln(x)+(8-e)*sp/2; c=t=0
                for dx in range(-int(.42*sp),int(.42*sp)+1,2):
                    for dy in range(-int(.3*sp),int(.3*sp)+1,2):
                        X,Y=int(x+dx),int(y+dy)
                        if 0<=X<W and 0<=Y<H: t+=1; c+=px[X,Y]<128
                if t and c/t>best: best=c/t
                x+=.15*sp
            return best
        if L:
            S=Counter(q.h.let[1]*7+q.h.let[0] for q in L); hol={q.h.let[1]*7+q.h.let[0]:q for q in L}; res=[]
            for c in CL(nm):
                bad=[]
                for s_ in S:
                    e=s_-BOT[c]; half=min(q.d for q in L if q.h.let[1]*7+q.h.let[0]==s_)>=2 if hasattr(L[0],'d') else False
                    ok=band(e)>(.9 if not half else 9) or any(h[1]==e for h in hs) or any(h[1]==e and l+.3*sp<h[0]<r-.2*sp for h in RW_.get((p,T[i]),[]))
                    if not ok: bad.append(e)
                sset={s_-BOT[c] for s_ in S}; ext=sorted({h[1] for h in hs if h[1] not in sset and h[3]>.95 and -3<=h[1]<=11 and not any(h2 is not h and abs(h2[0]-h[0])<.8*sp and abs(h2[1]-h[1])==1 and h2[3]>=h[3] for h2 in hs)}); res.append((len(bad)*2+len(ext)+(0 if cur.get(nm,CL(nm)[0])==c else .7),c,bad,ext))
            v=min(res); 
            if v[0]<len(S): cur[nm]=v[1]
            else: v=next(x for x in res if x[1]==cur.get(nm,CL(nm)[0]))
            tot+=len(S); mis+=len(v[2])
            if v[2] or v[3]: out.append((n,nm,v[1],v[2],v[3]))
        else:
            z=sorted({h[1] for h in hs if h[3]>.95 and -1<=h[1]<=9})
            if z: out.append((n,nm,cur.get(nm,CL(nm)[0]),[],z))
json.dump(out,open(f'sc/beeta_{k}.json','w')); print(k,'高さ',tot,'見えない',mis,'怪しい小節段',len(out),'うち見えない音あり',sum(1 for o in out if o[3]),'余りだけ',sum(1 for o in out if not o[3]),'空のはず',sum(1 for o in out if not E.get((o[0],o[1]))))
