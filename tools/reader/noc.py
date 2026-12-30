# ショパン ノクターン Op.9-2: noc_src.py -> nocturne.score（1拍=4分音符、8分音符=1/2拍）
import json,zlib,sys; from noc_src import *; from collections import Counter
N0=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def midi(s): return 12*(int(s[-1])+1)+N0[s[0]]+s[1:-1].count('#')-s[1:-1].count('b')
S=104. # 8分音符の速さ。初版の指定は132だが、ふつうの演奏に合わせてゆっくり
# 強弱: (小節,8分音符の位置,強さ)。間はなめらかにつなぐ。楽譜の p pp f cresc などから
DY=[(0,0,60),(2,0,62),(2,3,70),(3,0,64),(4,0,62),(4,4,76),(4,9,60),(5,0,56),(6,0,58),(6,6,74),(7,0,62),(8,3,68),(9,0,54),(9,5.9,50),(9,6,44),(10,0,46),(10,11.9,56),(11,0,78),(12,0,66),(12,6,58),(12,11.9,72),(13,0,80),(13,2,58),(14,0,56),(14,6,74),(15,0,58),(16,3,70),(16,6,58),(17,0,52),(18,0,50),(18,9,52),(18,11.9,62),(19,0,80),(20,0,68),(20,6,60),(20,11.9,74),(21,0,82),(21,2,60),(21,9,56),(22,0,62),(22,6,78),(23,0,62),(24,0,68),(24,3,74),(24,6,64),(25,0,54),(26,0,46),(26,9,52),(27,0,50),(27,9,48),(28,3,46),(28,6,50),(29,0,50),(29,6,62),(29,11.9,62),(30,0,78),(30,6,86),(31,0,86),(31,11.9,98),(32,0,104),(32,6,98),(32,10.9,80),(32,11,56),(32,18,78),(32,21,72),(32,24,52),(32,27,40),(33,0,42),(33,11.9,38),(34,0,36),(34,6,36)]
W=[x for _,x in R]; BT=[Q(0)]
for w in W: BT.append(BT[-1]+w)
def pos(b,x): return BT[b]+Q(x).limit_denominator(100)
K=[(float(pos(b,x)),v) for b,x,v in DY]
def dyn(t):
    t=float(t); p=K[0]
    for q in K:
        if q[0]>t: return p[1]+(q[1]-p[1])*(t-p[0])/(q[0]-p[0])
        p=q
    return p[1]
out=[]; add=lambda t,d,k,v:out.append([t,d,k,max(20,min(112,round(v)))])
# 右手（旋律）
last=None; tie=None
for b,(ms,_) in enumerate(R):
    for e in ms:
        t=BT[b]+e['t']; d=e['d']; ks=[midi(n)+e['o'] for n in e['n']]
        if not ks: last=None; continue
        v=dyn(t)+(3 if e['t']%3==0 else 0); top=max(ks); v+=max(-5,min(6,(top-74)*.35))
        if b in(32,) and e['t']>=11: v=dyn(t)
        if tie: # 前からのタイ
            assert ks==[tie[2]],(b,e); tie[1]+=d; x=tie; tie=x if e['tie'] else None; last=[x]; continue
        if e['g']: # 前打音は拍の前に、ペダルで残す
            g=[midi(n)+e['o'] for n in e['g']]; h=Q(1,5) if len(g)>1 else Q(1,6)
            for x in last or []:
                if x[0]+x[1]>t-h*len(g)>x[0]: x[1]=t-h*len(g)-x[0]
            for i,k in enumerate(g): add(t-h*(len(g)-i),(h*(len(g)-i)+1 if len(g)>1 else h),k,v-14)
        if e['k']:
            u=[midi(n)+e['o'] for n in e['v']]; m=ks[0]
            if e['k']=='t': sq=[(m,d*Q(2,5))]+[(k,d*Q(3,20)) for k in (u[0],m,u[1],m)]
            elif e['k']=='m': sq=[(m,Q(1,9)),(u[0],Q(1,9)),(m,d-Q(2,9))]
            elif d<1: sq=[(m,d/5),(u[0],d/5)]*2+[(m,d/5)]
            else: sq=[(m,Q(1,4))]+[(u[0],Q(1,5)),(m,Q(1,5))]*5+[(u[0],Q(3,20)),(m,Q(3,20))]; a=[midi(n)+e['o'] for n in e['a']]; r=(d-sum(q[1] for q in sq))/len(a); sq+=[(k,r) for k in a]
            assert sum(q[1] for q in sq)==d,(b,e,sq); x=t
            for i,(k,l) in enumerate(sq): add(x,l*Q(21,20),k,v-(0 if i==0 else 9)); x+=l
            last=[out[-1]]; continue
        l=d*(Q(103,100) if d<3 else Q(99,100))
        if b==32 and e['t']==6: l=Q(6) # フェルマータの和音はペダルでしばらく残る
        if b==32 and e['t']==0: l=Q(6)
        for k in ks: add(t,l,k,v-(0 if k==top else 11))
        last=out[-len(ks):]; tie=last[-1] if e['tie'] else None
# 左手。ペダルの代わりに、3つ組の終わりまで音を残す（12小節の後半はペダルなし）
for b,(ms,w) in enumerate(L):
    for i,e in enumerate(ms):
        if not e['n']: continue
        t=BT[b]+e['t']; ks=sorted(midi(n) for n in e['n']); nop=b in(12,20) and e['t']>=6
        if b==0: continue
        end=(e['t']//3+1)*3 if b<32 else {32:Q(11) if e['t']<6 else Q(26),33:Q(12),34:e['t']+e['d']}[b]
        if b==32 and i==0: end=Q(14)
        d=(e['d'] if nop else max(end-e['t'],e['d']))*Q(99,100); q=min(dyn(t),84)
        v=q*.72+(5 if len(ks)==1 else 0)-(3 if e['t']%3==2 else 0)
        if b==32: v=74+2*i if i<8 else 66
        if b==34 and i==2: v=q-2
        for k in ks: add(t,d,k,v-(2 if len(ks)>1 and k!=ks[-1] else 0))
E8=960 # 8分音符
J=[]
seen={}
for t,d,k,v in sorted(out,key=lambda q:(q[0],-q[3])):
    if (t,k) in seen: seen[t,k][1]=max(seen[t,k][1],round(float(d)*E8)); continue # 両手が同じ音なら1つ
    x=[round(float(t)*E8),max(60,round(float(d)*E8)),'Pf',k,v]; seen[t,k]=x; J.append(x)
J.sort(key=lambda q:(q[0],q[3])); T=round(float(BT[-1])*E8)
# 速さ: (小節,位置,倍率)。ritard/rall/a tempo と、句の終わりの小さなゆるみ
RB=[(0,0,.9),(1,0,1),(4,6,.97),(5,0,1),(8,6,.95),(9,0,1),(9,9,.95),(10,0,.92),(10,3,.86),(10,6,.82),(10,9,.76),(11,0,1.06),(12,0,1.02),(12,6,.94),(12,8,.88),(12,10,.8),(13,0,.98),(14,0,1.02),(15,0,1),(16,0,.98),(16,3,.78),(16,6,.96),(17,0,1),(17,9,.95),(18,0,.92),(18,6,.88),(18,9,.84),(19,0,1.07),(20,0,1.03),(20,6,.94),(20,8,.88),(20,10,.8),(21,0,.98),(22,0,1.02),(23,0,1),(24,0,.92),(24,3,.68),(24,6,.92),(25,0,.96),(25,9,.93),(26,0,.96),(26,6,.9),(27,0,.95),(27,9,.86),(28,0,.92),(28,3,.8),(28,6,.88),(29,0,.96),(29,9,.92),(30,0,.98),(30,6,1.06),(31,0,1.12),(31,6,1.2),(32,0,1.1),(32,6,.8),(32,11,.72),(32,13,.9),(32,15,1.05),(32,21,1),(32,23,.8),(32,24,.66),(32,25,.55),(32,26,.42),(33,0,.86),(33,6,.8),(33,9,.72),(34,0,.62),(34,6,.5)]
tp=[[round(float(pos(b,x))*E8),round(S/2*f,3)] for b,x,f in RB]
me=[[round(float(BT[b])*E8),int(W[b])] for b in (0,1,32,33)]
j=dict(title='ショパン ノクターン第2番 変ホ長調 Op.9-2',ppq=1920,notes=J,tempo=tp,meter=me,ctl=[],prog=[],length=T,compound=1)
open(sys.argv[1],'wb').write(zlib.compress(json.dumps(j,ensure_ascii=False,separators=(',',':')).encode(),9))
s=sum(((tp[i+1][0] if i+1<len(tp) else T)-a)/1920*60/f for i,(a,f) in enumerate(tp)); print(len(J),'音','強さ',min(n[4] for n in J),max(n[4] for n in J),'秒',round(s),'高さ',min(n[3] for n in J),max(n[3] for n in J),'同時',max(sum(1 for m in J if m[0]<=n[0]<m[0]+m[1]) for n in J))
