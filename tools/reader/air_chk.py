from draw import *; from air_src import *; from collections import Counter,defaultdict
p=PDF(__import__('os').environ.get('SCORE_DIR','.')+'/dl_air/s.pdf'); pg=list(p.pages()); FR=Counter(); HALF=1.45; ACC=[]; NA=[0]; S=[]
for n in(0,1):
    G,LN,FL,CV=draw(p,pg[n]); G=[g for g in G if g[2]=='T324']
    ys=sorted({round((min(y for _,y in q)+max(y for _,y in q))/2,2) for q in FL if max(x for x,_ in q)-min(x for x,_ in q)>200},reverse=True); o=[]
    for y in ys:
        if not o or o[-1]-y>1: o.append(y)
    assert len(o)%20==0,len(o)
    V=[(q[0][0],min(y for _,y in q),max(y for _,y in q)) for q in FL if max(x for x,_ in q)-min(x for x,_ in q)<1]
    for s in range(0,len(o),20):
        st=[(o[s+i],o[s+i+4]) for i in range(0,20,5)]; bl=sorted({round(v[0],0) for v in V if any(v[2]>=t-.5 and v[1]<=b+.5 and v[2]-v[1]<18 for t,b in st) and sum(1 for w in V if abs(w[0]-v[0])<.6 and any(w[2]>=t-.6 and w[1]<=b+.6 for t,b in st))>=4})
        S.append((n,st,bl,G)); print(n,[round(t) for t,b in st],bl)
        for g in G:
            for t,b in st:
                if b-14<g[1]<t+14 and g[3] not in(0,1,2,3): FR[g[3],round((g[1]-b)/((t-b)/8)%1,2)]+=1
print(sorted(FR.items()))
print('音',{k:sum(len(b) for b in v) for k,v in PARTS.items()})
L=dict(C=0,D=1,E=2,F=3,G=4,A=5,B=6); BOT=dict(Vn1=30,Vn2=30,Va=24,Bc=18) # 一番下の線: ト音=E4, ハ音=F3, ヘ音=G2
BOT['Va']=3*7+3; BOT['Bc']=2*7+4
pos=lambda n,k:int(n[-1])*7+L[n[0]]-BOT[k]
bar=0; bad=tot=0
for n,st,bl,G in S:
    bl=[x for x in bl if x>100]; ed=[0]+bl
    for j in range(len(bl)):
        for i,k in enumerate(PARTS):
            t,b=st[i]; u=(t-b)/8; mid=(t+b)/2
            near=lambda y:b-6*u<y<t+6*u and min(range(4),key=lambda q:abs((st[q][0]+st[q][1])/2-y))==i
            g=[(g[0],g[3],(g[1]-b)/u) for g in sorted(set(G)) if ed[j]-1<g[0]<ed[j+1]-.5]
            got=[(x,round(p-1.1)) for x,c,p in g if c==5 and near(b+(p-1.1)*u)]; hf=[(x,p) for x,c,p in g if c in(17,18) and near(b+(p-1.5)*u)]
            E=PARTS[k][bar]; bk=[pos(q['n'],k) for q in E if q['d']<8 and not q['grace']]; w=[pos(q['n'],k) for q in E if q['d']>=8]; tot+=len(bk)
            gg=[p for x,p in got]
            if gg!=bk: bad+=1; print('小節',bar+1,k,'書き起こし',bk,'打ち直し版',gg)
            HD=[round(p-q,2) for (x,p),q in zip(hf,w)]
            if 0 and len(hf)!=len(w): print('  白玉',bar+1,k,w,[round(p,2) for _,p in hf],HD)
            # 臨時記号
            hd=[x for x,c,p in g if c==5 and near(b+(p-1.1)*u)]; dr=sorted((x,round(p-(3.15 if c==4 else 6.15)),'#' if c==4 else 'n') for x,c,p in g if c in(4,12) and near(b+(p-(3.15 if c==4 else 6.15))*u) and x>95 and not(j==0 and x<62))
            st_={};ex=[]
            for q in E:
                if q['grace']: continue
                o=pos(q['n'],k); f='#' if '#' in q['n'] else 'n'; cur=st_.get(o,'#' if q['n'][0] in 'FC' else 'n')
                if f!=cur and not (q['x']==0 and bar and any(z.get('tie') and z['x']+z['d']==16 and pos(z['n'],k)==o for z in PARTS[k][bar-1])): ex.append((o,f))
                st_[o]=f
            dd=[(o,f) for _,o,f in dr]; r=list(dd); miss=[]
            for q in ex:
                if q in r: r.remove(q)
                else: miss.append(q)
            NA[0]+=len(ex); 
            if miss or r: print('臨時記号',bar+1,k,'書き起こしだけ',miss,'楽譜だけ（念のための印かも）',r)
            if 0: ACC.append((bar+1,k,ac))
        bar+=1
print('黒玉',tot,'違う段',bad)
print('臨時記号',NA[0])
