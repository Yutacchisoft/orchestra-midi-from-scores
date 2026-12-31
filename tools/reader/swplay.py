# 白鳥の湖 組曲を演奏データにする。swplay.py 曲の番号(1〜6) 出力ファイル。終曲は、元データでは2つ(6と7)に分かれているので続けて1曲にする
from swfix import *
import bisect
from tomidi import play,pack,LV
NAME={1:'情景',2:'ワルツ',3:'四羽の白鳥の踊り',4:'情景（オデットと王子の踊り）',5:'ハンガリーの踊り（チャールダーシュ）',6:'情景（終曲）'}
# 楽譜には「モデラート」のような言葉だけで数字は無い。ふつうの演奏の速さから決めた。[小節,小節の中の拍,1分間の拍数]。'ramp' は少しずつ変える所
ramp=lambda a,z,x,y,n:[(a+(z-a)*Q(j,n),round(x+(y-x)*(j+1)/n)) for j in range(n)]
def speed(k,bt):
    if k==1: return [(bt(1),96)]+ramp(bt(46),bt(48),96,112,8)+[(bt(70),66)]
    if k==2: return [(bt(1),196),(bt(399),110)]
    if k==3: return [(bt(1),104),(bt(38,2),64)]
    if k==4: return [(bt(1),60),(bt(8),66)]+ramp(bt(8,45),bt(9),64,36,7)+[(bt(9),46)]+ramp(bt(33),bt(34),45,34,6)+[(bt(34),60)]+ramp(bt(76),bt(78),58,38,6)+[(bt(78),45)]+ramp(bt(100),bt(101),44,36,6)+[(bt(101),42),(bt(107,1),32)]
    if k==5: return [(bt(1),76),(bt(4,2),62),(bt(4,3),40),(bt(5),92),(bt(37),152),(bt(107),84)]
    if k==6: return [(bt(1),138),(bt(39),80),(bt(54),152),(bt(96),84)]
    if k==7: return [(bt(1),66)]+ramp(bt(24),bt(26),64,52,6)+[(bt(26),44)]
def share(R): # 同じ楽器の相手にだけ強弱記号がある所、ハープの2段は、相手の記号をもらう
    U=sorted({n.uid for n in R.ev}); on=defaultdict(list)
    for n in R.ev: on[n.uid].append(n)
    if ('Ha',0) in U or ('Ha',1) in U:
        a,b=[list(R.dyn.get(('Ha',j),[])) for j in(0,1)]; m=sorted(set(a+b)); R.dyn['Ha',0]=list(m); R.dyn['Ha',1]=list(m); h={(x,y,s) for u,x,y,s in R.hair if u[0]=='Ha'}; R.hair=[q for q in R.hair if q[0][0]!='Ha']+[(('Ha',j),*q) for q in sorted(h) for j in(0,1)]
    old={u:sorted(v) for u,v in R.dyn.items()}
    for u in U:
        e=None
        for n in sorted(on[u],key=lambda n:n.t):
            if e is None or n.t-e>=6:
                own=[t for t,q in old.get(u,[]) if t<=n.t+1 and q in LV]; o=[(t,q) for v in old if v[0]==u[0] and v!=u for t,q in old[v] if t<=n.t+Q(1,2) and q in LV and (not own or t>own[-1])]
                if o: R.dyn[u].append((n.t,max(o)[1]))
            e=max(e or 0,n.t+n.d)
def data(k):
    R=fixed(k); R.T_=R.T; bt=lambda no,x=0:R.B[no-1].t+Q(x); share(R)
    if k==6: R.dyn['Tim',0]=[q for q in R.dyn['Tim',0] if q!=(bt(76),'p')] # 初版は ff だけ
    if k==1: # 弦の細かい刻みは、1秒に約13回だと鳴る音が多くなりすぎるので、約10回にする
        for n in R.ev:
            if n.tr and n.part in('Vn1','Vn2','Va','Vc') and n.tr+max(len(n.e.beam),n.e.fl)==3: n.tru=Q(1,6)
    D=play(R,None,R.order,speed(k,bt),f'チャイコフスキー 白鳥の湖 {min(k,6)} {NAME[min(k,6)]}',[])
    A={n.t for n in R.ev if n.part=='Ha' and n.arp}
    if A: # 波線の付いた和音は、下から順にはじく
        assert R.order==list(range(1,len(R.B)+1)); T=speed(k,bt); G=defaultdict(list); o=[]
        for n in D['notes']: (G[n[0]].append(n) if n[2]=='Ha' and n[0] in A else o.append(n))
        for t,L in G.items():
            q=[b for a,b in T if a<=t][-1]; u=Q(round(.045*q/60*480),480); L.sort(key=lambda n:n[3]); o+=[(t+u*j,max(d-u*j,Q(1,4)),p,m,v) for j,(_,d,p,m,v) in enumerate(L)]
        D['notes']=sorted(o,key=lambda n:(n[0],n[2],n[3]))
    dr={'Tri':81,'Cym':57,'BD':36}; D['notes']=[(t,d,'Dr' if p in dr else p,dr.get(p,m),v-(12 if p=='Tri' else 0)) for t,d,p,m,v in D['notes']]; D['ctl']=[c for c in D['ctl'] if c[0]<=D['length'] and c[1] not in dr]
    return R,D
def song(k):
    R,D=data(k)
    if k!=6: return [R],D,R.order
    R2,E=data(7); z=D['length']; add=lambda L:[(q[0]+z,*q[1:]) for q in L]
    for a in('notes','ctl','tempo','prog','meter'): D[a]=[q for q in D[a] if a!='ctl' or q[0]<z]+add(E[a])
    D['ctl']+=[(z,p,100) for p in {n[2] for n in D['notes']} if not any(c[0]==z and c[1]==p for c in D['ctl'])]; D['ctl'].sort()
    have={p for t,p,w in D['prog'] if t<=z}; D['prog']+=[(z,p,'arco') for p in have if not any(t==z and q==p for t,q,w in D['prog'])]; D['prog'].sort(); D['length']=z+E['length']
    return [R,R2],D,R.order+[96+i for i in R2.order]
if __name__=='__main__':
    import json
    k=int(sys.argv[1]); RR,D,order=song(k); J=pack(D,sys.argv[2],k==4); json.dump(order,open(sys.argv[2]+'.bars.json','w')); tp=D['tempo']; s=0
    for (a,q),z in zip(tp,[x[0] for x in tp[1:]]+[D['length']]): s+=float(z-a)*60/q
    N=J['notes']; print(k,'音',len(N),'分 %d:%02d'%divmod(int(s),60),dict(Counter(n[2] for n in N)),'強さ',min(n[4] for n in N),max(n[4] for n in N),'拍子',J['meter'][:12])
    print('  音域',{p:(min(n[3] for n in N if n[2]==p),max(n[3] for n in N if n[2]==p)) for p in sorted({n[2] for n in N})}); print('  おかしな音',[n for n in N if n[0]<0 or n[1]<20][:8],'端のタイ',[(n.bar.no,n.uid) for R in RR for n in R.ev if n.tie is not None and n.tie.t!=n.t+n.d][:8],'奏法',[(round(float(a),1),p,w) for a,p,w in D['prog']][:12])
