# 「モルダウ」: 打ち直した総譜の入力ちがいを、オイレンブルク版(IMSLP #48503)の印刷に合わせて直す。音は書かれた高さの名前で指す
from mo import *
import copy
from swfix import F,name,par,r
def fixed(R=None):
    R=R or load(); f=F(R); mv=f.mv; h=Q(1,2)
    def octv(p,a,z,v,t0=0,t1=99,u=None): # a小節の t0 から z小節の t1 の手前まで、v 半音動かす
        A=[n for n in R.ev if n.part==p and a<=n.bar.no<=z and not(n.bar.no==a and n.t-n.bar.t<t0) and not(n.bar.no==z and n.t-n.bar.t>=t1)]
        if not A: f.bad.append(('オクターブ',p,a,z))
        for n in A: n.m+=v; n.h=copy.copy(n.h); n.h.w+=v
        f.log.append((a,p,'オクターブ',len(A)))
    def tm(lab,b,L): # 時刻と長さの付け直し: [(元の時刻,新しい時刻,長さ)…]
        S=[(n,Q(t1),Q(d)) for t0,t1,d in L for n in f.L(lab,b,t0)]
        if len({n.t for n,_,_ in S})!=len(L): f.bad.append(('時刻',b,lab))
        for n,t,d in S: n.t=n.bar.t+t; n.d=d
        f.log.append((b,lab,'拍',len(S)))
    H3=[(0,0,Q(3,2)),(1,Q(3,2),1),(2,Q(5,2),h)]
    for b in(79,343,347,348): tm('Vn11',b,H3)
    tm('Cl1',346,H3); tm('BTb1',287,H3); tm('Tb1',228,[(0,0,h),(h,Q(3,4),Q(1,4)),(1,1,2),(3,3,1)]); tm('Vn11',231,[(2,3,1)])
    for n in f.L('Vn11',231,0,'D#5'): n.d=Q(3)
    mv('Fl1',8,'C6:A5',Q(3,2)); mv('Fl1',9,'G4:E4',Q(3,2)); mv('Fl1',10,'A5:F#5',Q(3,2)); mv('Fl1',13,'E5:C#5',Q(3,2))
    mv('Ob1',56,'Gb4:G4'); mv('Fl1',57,'A5:C6',Q(5,2)); mv('Vn21',57,'A3:B3',0); mv('Vn21',105,'A3:B3',0)
    mv('Ha2',202,'E3:Eb3 Gb3:G3',[1,Q(5,4),Q(9,4),h*5]); mv('Ha2',[213,217],'A3:Ab3 Cb4:C4',[2,Q(9,4)])
    mv('Cl1',207,'C5:D5',Q(10,3)); mv('Cl1',207,'F4:A4',Q(11,3)); mv('Cl1',209,'Eb5:F5 G4:D5',3); mv('Cl1',209,'C5:D5',Q(10,3))
    mv('Fl1',237,'F#5:E5',Q(9,4)); mv('Cl1',238,'G3:A3',Q(5,4)); mv('Fg1',241,'C4:E4',Q(3,2)); mv('Vc1',280,'E#2:C#2',0)
    mv('Tb1',294,'D#4:C#4',Q(3,2)); mv('Tb1',303,'A3:G3',1); mv('Vn11',296,'Cb5:C#5',2); mv('Vn11',308,'Bb5:B5',Q(5,2)); mv('Vn11',309,'E6:E#6',2)
    mv('Vn11',332,'C6:C#6',Q(8,3)); mv('Va1',332,'D4:D#4',Q(5,3)); mv('BTb1',357,'A2:A#2',0)
    f.rm(f.L('Vn21',350,Q(3,2),'B5')); f.rm(f.L('Picc1',398,0,'G#5'))
    for n in f.L('Tim1',336,1): n.t=n.bar.t; n.d=Q(3,2); n.tr=max(n.tr,3); q=f.add(n,name(n),Q(3,2),h); q.tr=0
    n=f.L('Fl1',341,0,'F#5')
    if n: f.add(n[0],'D#5'); 
    else: f.bad.append('341')
    octv('Fl',88,89,12); octv('Vn1',324,324,-12,0,1); octv('Fl',94,95,12); octv('Fl',102,103,12); octv('Vn1',297,299,12); octv('Fl',303,306,-12,Q(3,2)); octv('Fl',358,358,12,Q(3,2),2)
    # ♯・♭・♮の照合で見つかったもの
    mv('Ha1',77,'Cb4:C4',0); mv('Cl1',149,'F#4:F4',[1,Q(3,2)]); mv('Ob1',264,'G4:G#4',0); mv('Fl1 Ob1',317,'D5:D#5',[0,Q(3,2)]); mv('Ha1',342,'E5:E#5 D#5:D5',Q(3,2)); mv('Ob1',346,'D#6:D6')
    mv('Vn11',295,'B#4:A#4',Q(11,4)); mv('Ob1',320,'B4:D#5',Q(5,2)); mv('Ob1',295,'F4:A4',Q(5,2)); f.rm(f.L('Fl1',347,0,'A3'))
    # 同じ形の小節どうしの比較で見つかったもの（294小節の第2バイオリンは印刷にも♯が無いが、291小節と同じ和音なので♯を補う）
    mv('Vn11',289,'C#5:C5',Q(11,4)); mv('Fl1',294,'G4:G#4',0); mv('Fl1',217,'Db5:C5',Q(5,2)); mv('Va1',282,'C3:C#3',0); mv('Hn1',255,'F4:G4',Q(3,2)); mv('Vc1',255,'C4:C#4',Q(5,2)); mv('Vn21',294,'G4:G#4',Q(3,2))
    mv('Vc1',280,'E#2:E2',[h,Q(5,2)]); mv('Ha2',357,'A2:A#2 A3:A#3',0)
    # 印刷にも♯が無いが、同時に鳴るほかの楽器がみな♯なので補う
    mv('Fl1',287,'C5:C#5',Q(3,2)); mv('Fl1',310,'G5:G#5',[0,Q(3,2)])
    for l in('Fl1','Ob1','Cl1'): # 印刷にあるタイ
        for n in f.L(l,346,0): n.tie=next(q for q in f.L(l,346,Q(3,2)) if q.m==n.m); n.art.discard('st')
    for n in R.ev: # 印刷では、チェロ1の波の形は刻まず、なめらかに弾く
        if n.part=='Vc' and 333<=n.bar.no<=358: n.tr=0
        if n.part in('Picc','Fl','Ob','Cl','Vn1') and 333<=n.bar.no<=358: n.art.discard('st') # 印刷に無い点
    return R,f
if __name__=='__main__':
    R,f=fixed(); print('直した所',len(f.log)); print('合わない指定',f.bad)
    for a in((210,'Ha'),(213,'Ha'),(237,'Fl'),(341,'Fl'),(324,'Vn1'),(336,'Tim'),(303,'Fl'),(202,'Ha')): print(a,[(str(n.t-n.bar.t),n.m,name(n)) for n in sorted(R.ev,key=lambda n:(n.t,-n.m)) if n.bar.no==a[0] and n.part==a[1]])
