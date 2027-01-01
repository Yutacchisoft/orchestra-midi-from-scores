# 「木星」: 打ち直した総譜の入力ちがいを、初版(IMSLP #15436)の印刷に合わせて直す。音は書かれた高さの名前で指す
from ju import *
import copy
from swfix import F,name,par,r
def fixed(R=None):
    R=R or load(); f=F(R); mv=f.mv; h=Q(1,2)
    def octv(lab,a,z,v,t0=0,t1=99): # a小節の t0 から z小節の t1 の手前まで、v 半音動かす
        A=[n for b in r(a,z) for n in f.L(lab,b) if not(b==a and n.t-n.bar.t<t0) and not(b==z and n.t-n.bar.t>=t1)]
        if not A: f.bad.append(('オクターブ',lab,a,z))
        for n in A: q=name(n); f.put(n,q[:-1]+str(int(q[-1])+v//12))
        f.log.append((a,lab,'オクターブ',len(A)))
    def untie(lab,b):
        for n in f.L(lab,b): n.tie=None
    # 1オクターブちがい
    octv('BCl1',20,21,-12,1); octv('Tu1',64,64,-12); octv('Cl1',124,128,-12,0,Q(11,4)); octv('Cb1',132,139,-12); octv('Tu1',160,163,-12); octv('Cb1',172,173,12); octv('Tu1',383,383,12)
    mv('Cl1',128,'E4:E5',Q(11,4)) if f.L('Cl1',128,Q(11,4),'E4') else None
    # 音ちがい
    mv('Va1',[33,279],'D4:C4',h); mv('Fg2',44,'F3:E#3',1)
    for l in('Vc1','Cb1'): untie(l,46); f.rm(f.L(l,47,0)); mv(l,47,'A#2:B2',1)
    mv('Hn5',55,'B4:G4'); mv('Hn6',55,'E4:B3'); mv('Tp3',64,'G4:B4',Q(3,2))
    mv('Hn12',126,'D5:F#5'); mv('Hn34',126,'A4:D5'); mv('Hn56',126,'F#4:A4'); mv('Hn2',128,'D5:F#5'); mv('Hn3',128,'A4:D5')
    for u,w in((3,'D5'),(4,'A4'),(5,'A4')): q=f.add(f.L('Hn3',128)[0],w); q.uid=('Hn',u); q.v=(q.uid,'1')
    for l,w in(('Cl1','D6 G5 B5 G5 D5'),('Cl2','B5 D5 G5 D5 B4'),('Cl3','G5 B4 D5 B4 G4')): # 131小節の2拍めからは、16分音符4つでなく8分音符2つで、形もちがう
        K=[n for n in f.L(l,131) if n.t-n.bar.t>=1]; z=K[0]; T=[(1,h),(Q(3,2),h),(2,Q(1,3)),(Q(7,3),Q(1,3)),(Q(8,3),Q(1,3))]
        A=[f.add(z,x,t,d) for x,(t,d) in zip(w.split(),T)]; f.rm(K)
    for l in('BTb1','Cfg1','Fg123'): mv(l,151,'F2:D2'); mv(l,155,'F2:D2 F3:D3')
    mv('BCl1',151,'G3:E3'); mv('BCl1',155,'G3:E3 G4:E4'); f.rm(f.L('BTb1',152,1)); mv('Tim1',154,'A2:B2'); mv('Tim2',r(164,169),'B2:G2')
    mv('Cb1',[172,173],'C4:G3',1); mv('CA1',183,'C5:A4',0); mv('Hn4',[207,223],'F4:Bb4',2); mv('Hn4',212,'F3:A3',2)
    mv('Tp4',228,'C4:D4',2); mv('Tp1',230,'C5:Eb5',0); mv('Tp2',230,'Ab4:C5',0)
    for b in(269,270,271): f.rm(f.L('Tim2',b,None,'G2'))
    mv('Va1',292,'Eb4:A3 D4:A3'); mv('Va1',293,'C4:D4 F3:G3'); mv('Vc1 Cb1',[333,334,335],'G2:A2'); mv('Vn21',367,'Bb3:G3'); mv('Vc1',[375,379,383,387],'F3:D3')
    mv('Tb2',76,'C3:B2',Q(3,2)); mv('Vc1',[111,115],'C3:A2 F2:D2'); mv('Hn3',123,'D5:E5',0); mv('Hn4',123,'D5:E5',0); mv('Va1',[127,131],'C4:A3 F3:D3')
    f.rm(f.L('Vn21',167,0,'B4'))
    untie('Hn123456',392) # 393小節のホルンは、前からのばすのでなく、新しい和音へ動く
    mv('Hn1',393,'F4:Eb4'); mv('Hn4',393,'A4:C5'); mv('Hn5',393,'D4:Eb4'); mv('Hn6',393,'A3:C4'); mv('Hn2',393,'C4:C4'); mv('Hn3',393,'C5:C5')
    def new(lab,src,b,w,t,d,tr=None): # 打ち直し版に無い（または読み取りでとなりの段に取られた）音を足す。src=手本にする同じ段の音の小節
        z=f.L(lab,src)[0]; q=f.add(z,w,0,d); B=R.B[b-1]; q.bar=B; q.t=B.t+Q(t); q.art=set(); q.gr=[]; q.after=[]; q.leg=False; q.tie=None; q.alt=0
        if tr is not None: q.tr=tr
        return q
    for l in('Ob1','Ob2','Ob3'): new(l,41,42,'E#5',0,2).art={'ten'}
    new('BTb1',395,409,'C3',0,1).art={'acc'}
    for b,t,d in((269,1,1),(270,0,2),(271,0,2)): new('Vn11',268,b,'E7',t,d,3)
    new('Vn11',231,232,'G6',0,h); f.rm(f.L('Ha4',232,0,'G3'))
    f.rm([n for n in f.L('Fg1',98) if n.h.pos>=17])
    for t,w in((0,'A3'),(h,'B3'),(1,'A3')): new('BCl1',97,98,w,t,h).art={'st'}
    f.rm([n for n in f.L('Ha3',199,2) if n.d==h])
    for w in('Eb1','Eb2'): new('Ha2',199,199,w,2,h)
    for l in('Tp1','Tp2'): f.L(l,103,h)[0].d=Q(3,2)
    for n in f.L('BCl1',316):
        n.d=Q(1,7) if n.t-n.bar.t<1 else Q(1,8)
    TR={p:Counter(n.m-n.h.nom for n in R.ev if n.part==p).most_common(1)[0][0] for p in{n.part for n in R.ev}}
    for n in R.ev: # 前の小節からのタイだと思って♯がついたままの音
        if n.part=='Hn' and n.bar.no==393: n.m=n.h.nom+TR['Hn']
    for u in sorted({n.uid for n in R.ev if n.part in('Tp','Tb','BTb','Tu','TTu')}): # 160→161小節: スタッカートの点の上から出ているタイ
        a=[n for n in R.ev if n.uid==u and n.bar.no==160][-1]; b=next(n for n in R.ev if n.uid==u and n.bar.no==161 and n.t==n.bar.t); assert a.h.let==b.h.let; b.m=a.m; a.tie=b; a.leg=False; a.art.discard('st')
    R.TR=TR
    return R,f
if __name__=='__main__':
    R,f=fixed(); print('直した所',len(f.log)); print('合わない指定',f.bad)
