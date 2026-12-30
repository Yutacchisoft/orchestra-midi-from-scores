# ベートーベン 交響曲第5番「運命」。打ち直し版を読み、印刷譜（旧全集 Breitkopf & Härtel, B.5）と違う所は印刷譜に直す
# written(楽章): 印刷譜のとおりに直した譜面。make(楽章,出力先)で演奏データにする
from pms import *; import copy,re
L7='CDEFGAB'; SEM=[0,2,4,5,7,9,11]
def pn(s): # 'Eb4' -> (音の高さ, 段の番号)
    a=re.fullmatch(r'([A-G])([b#n]?)(-?\d)',s); i=L7.index(a[1]); o=int(a[3]); return 12*(o+1)+SEM[i]+{'b':-1,'#':1}.get(a[2],0),7*o+i
def TR(k,p): return {'Picc':-7,'Cb':7,'Cfg':7}.get(p,{1:{'Cl':1,'Hn':5},2:{'Cl':1,'Hn':7},3:{'Cl':1,'Hn':5},4:{'Hn':7}}[k].get(p,0))
# 小節, 'パート番号,…', '拍:音:長さ …'（~ は次へつなぐ、- は休み）
T3='1/2:{0}:1/2 1:{0}:1/2 3/2:{0}:1/2'
F1=[(81,'Vc1',T3.format('Eb3')),(82,'Vc1','0:Ab3:1'),(81,'Cb1',T3.format('Eb2')),(82,'Cb1','0:Ab2:1'),
 (110,'Fg2','0:Eb3:1/2 '+T3.format('G4')),
 (113,'Cl1','0:Bb4:2~'),(113,'Cl2','0:Bb3:2~'),(114,'Cl1','0:Bb4:1/2 '+T3.format('G5')),(114,'Cl2','0:Bb3:1/2 '+T3.format('G5')),
 (115,'Cl1','0:Eb5:1/2 '+T3.format('Bb5')),(115,'Cl2','0:Eb5:1/2 '+T3.format('Bb4')),(116,'Cl1','0:G5:1/2 '+T3.format('Eb5')),(116,'Cl2','0:G4:1/2 '+T3.format('Eb4')),
 (117,'Cl1','0:Bb4:2~'),(117,'Cl2','0:Bb3:2~'),(118,'Cl1','0:Bb4:1'),(118,'Cl2','0:Bb3:1'),(119,'Cl1',T3.format('D5')),(119,'Cl2',T3.format('F4')),
 (120,'Cl1','0:Eb5:1'),(120,'Cl2','0:G4:1'),(121,'Cl1',T3.format('F5')),(121,'Cl2',T3.format('D5')),(122,'Cl1','0:Eb5:1'),(122,'Cl2','0:G4:1'),
 (125,'Cl1,Cl2',T3.format('Bb4')),(126,'Cl1,Cl2','0:G4:2~'),(127,'Cl1,Cl2','0:G4:2~'),(128,'Cl1,Cl2','0:G4:2'),
 (139,'Cl2','0:G4:2'),(141,'Cl2','0:G4:2'),(186,'Vc1','0:F#2:1 1:D2:1'),(469,'Fg2','0:C3:1'),
 (409,'Vc1','0:C4:1 1:D4:1'),(411,'Va1','0:Ab3:1 1:Bb3:1'),(402,'Vn11,Vn21','0:Ab5:1/2 1/2:G5:1/2 1:Ab5:1/2 3/2:G5:1/2')]
F1+=[(n,'Cb1','-') for n in range(484,491)]+[(n,'Vc1','0:C2:2~ 0:G2:2~') for n in range(484,490)]+[(490,'Vc1','0:C2:2~ 0:G2:2~'),(491,'Vc1','0:C2:1/2 0:G2:1/2 '+T3.format('G2')),(491,'Cb1',T3.format('G1')),(502,'Cb1','0:C2:1')]
F2=[(9,'Fg1,Fg2','1:Ab3:3/8 11/8:C4:1/8'),(10,'Fg1,Fg2','0:Eb4:3/2'),(11,'Fg1,Fg2','0:C4:1/2 1:Ab4:3/8 11/8:Ab4:1/8'),
 (70,'Va1','1:Db3:1/6 7/6:C3:1/6 4/3:Db3:1/6'),(205,'Vn21','0:C4:1/2 1:Bb3:1/6 7/6:Ab3:1/6 4/3:Bb3:1/6'),(206,'Vn21','0:Ab3:1/4 1/4:Eb4:1/4 3/4:Eb4:1/4 5/4:Eb4:1/4'),
 (217,'Vc1','0:Ab3:1/6 1/6:C4:1/6 1/3:Eb4:1/6 1/2:Ab3:1/2 1:Eb3:1/2'),(218,'Vc1','0:Ab3:1/2 2/3:Ab2:1/6 5/6:C3:1/6 1:Eb3:1/6 7/6:Ab3:1/6 4/3:C4:1/6'),
 (230,'Fg1','1:Eb3:1/4 5/4:Ab3:1/4'),(231,'Fg1','0:C4:1/2 1/2:C4:1/4 3/4:Bb3:1/4 1:Ab3:3/8 11/8:C4:1/8'),(231,'Fg2','0:Ab3:1/2 1/2:Ab3:1/4 3/4:Eb3:1/4 1:C3:3/8 11/8:Ab3:1/8'),
 (232,'Fg1','0:Eb4:1 1:Ab3:1/4 5/4:C4:1/4'),(232,'Fg2','0:C4:1 1:C3:1/4 5/4:Ab3:1/4'),(233,'Fg1','0:Eb4:1/2 1/2:Eb4:1/4 3/4:Db4:1/4 1:C4:3/8 11/8:Eb4:1/8'),(233,'Fg2','0:C4:1/2 1/2:C4:1/4 3/4:Bb3:1/4 1:Ab3:3/8 11/8:C4:1/8')]
F2+=[(n,p,f'0:{m}:3/2'+('~' if n<237 else '')) for n in range(234,238) for p,m in(('Fg1','Eb4'),('Fg2','Ab3'))]+[(n,p,f'0:{m}:1/2 1/2:{m}:1/2 1:{m}:1/2') for n in(238,239) for p,m in(('Fg1','Eb4'),('Fg2','Ab3'))]
F3=[(263,'Vn21','0:C4:1 0:Eb4:1')]
H4='0:{0}:1/3 1/3:{1}:1/3 2/3:{1}:1/3 1:{1}:1/3 4/3:{1}:1/3 5/3:{1}:1/3 2:{1}:1/3 7/3:{1}:1/3 8/3:{1}:1/3 3:B3:1/3 10/3:C4:1/3 11/3:D4:1/3'
F4=[(6,'Fl1','0:E6:2 2:E6:1/2 5/2:C5:1/2 3:D5:1/2 7/2:E5:1/2'),(6,'Fl2','0:C6:2 2:C6:1/2 5/2:C5:1/2 3:D5:1/2 7/2:E5:1/2')]
F4+=[(n,'Hn2','0:C3:3 3:C3:3/4 15/4:C3:1/4') for n in(12,220)]+[(n,'Tp2','0:C4:3 3:C4:3/4 15/4:C4:1/4') for n in(12,220)]
F4+=[(40,'Tp1,Tp2','0:D5:4'),(41,'Tp1,Tp2','0:D5:2~ 2:D5:1/2 5/2:D5:1 7/2:D5:1/2~'),(42,'Tp1,Tp2','0:D5:1/2 1/2:D5:1 3/2:D5:1/2 2:D5:1/2 5/2:D5:1/2 3:E5:1/2 7/2:E5:1/2'),(43,'Tp1,Tp2','0:D5:1/2'),
 (46,'Vn21',H4.format('B3','D4')),(62,'Vn21','0:A4:1'),(273,'Vn21','0:D4:1'),(80,'Vn21','0:Ab5:4~'),(81,'Vn21','0:Ab5:4'),
 (87,'Picc1','0:B5:1/2 1/2:G5:1/2 1:D6:1/2 3/2:B5:1/2 2:F6:1/2 5/2:D6:1/2 3:F6:1/2 7/2:F6:1/2'),
 (128,'Hn1','1:F4:1/3 4/3:F4:1/3 5/3:F4:1/3 2:F4:1'),(131,'Tp1','1:G4:1/3 4/3:G4:1/3 5/3:G4:1/3 2:G4:1'),(131,'Tp2','1:G3:1/3 4/3:G3:1/3 5/3:G3:1/3 2:G3:1'),
 (151,'Vc1','0:G3:1/2 1/2:D3:1/2 1:B2:1/2 3/2:D3:1/2 2:G3:1/2 5/2:D3:1/2 3:B2:1/2 7/2:D3:1/2'),(151,'Cb1','0:G2:1/2 1/2:D2:1/2 1:B1:1/2 3/2:D2:1/2 2:G2:1/2 5/2:D2:1/2 3:B1:1/2 7/2:D2:1/2'),
 (223,'Ob1','0:G5:1/2 1/2:F5:1/2 1:F5:1/2 7/4:F5:1/4 2:F5:1/2 5/2:E5:1/2 3:E5:1/2 15/4:E5:1/4'),(223,'Ob2','0:E5:1/2 1/2:D5:1/2 1:D5:1/2 7/4:D5:1/4 2:D5:1/2 5/2:C5:1/2 3:C5:1/2 15/4:C5:1/4'),
 (233,'Fg1,Fg2','0:G3:1/2 1/2:C4:1/2 1:B3:1/2 3/2:A3:1/2 2:G3:1/2 5/2:F3:1/2 3:E3:1/2 7/2:D3:1/2'),
 (243,'Ob1','0:G5:1'),(243,'Ob2','0:E5:1'),(244,'Ob1','0:A5:1'),(244,'Ob2','0:F5:1'),(245,'Ob1','0:A5:1'),(245,'Ob2','0:F5:1'),
 (263,'Hn2','1:G3:1/3 4/3:G3:1/3 5/3:G3:1/3 2:C4:1'),(263,'Tp1','1:G4:1/3 4/3:G4:1/3 5/3:G4:1/3 2:C5:1'),(263,'Tp2','1:G3:1/3 4/3:G3:1/3 5/3:G3:1/3 2:C4:1'),
 (301,'Fg1','1:B3:1/3 4/3:C4:1/3 5/3:D4:1/3 3:C4:1/3 10/3:D4:1/3 11/3:E4:1/3'),(301,'Ob1','1:B4:1/3 4/3:C5:1/3 5/3:D5:1/3 3:C5:1/3 10/3:D5:1/3 11/3:E5:1/3'),
 (302,'Tp1','0:G4:1'),(302,'Tp2','0:G3:1'),(304,'Tp1','0:G4:1 3:C4:1'),(304,'Tp2','0:G3:1 3:C4:1'),(326,'Vn21','1:D4:1 3:D4:1'),(368,'Tp1,Tp2','0:C4:1'),(370,'Tp1,Tp2','0:C4:1'),(380,'Vn11','0:G5:1 2:G5:1')]
F4+=[(n,'Vn11','0:E4:3 3:D4:1') for n in(368,370)]+[(n,'Vn11','0:C4:1 1:B3:1 2:B3:1 3:B3:1') for n in(369,371)]
def tup(t,ns,d): # t拍目から d 拍ずつ
    return ' '.join(f'{Q(t)+i*Q(d)}:{m}:{Q(d)}' for i,m in enumerate(ns.split()))
F1+=[(109,'Vn11','0:Bb3:1/2 1/2:Bb4:1/2 1:Bb5:1/2 3/2:Bb5:1/2'),(166,'Vn11','1/2:G5:1/2 1:Bb5:1/2 3/2:C6:1/2')]
F2+=[(190,'Vn11','0:An5:3/8 3/8:F5:1/8 1/2:Bb5:3/4 5/4:Db6:1/4'),(190,'Vn21','0:An4:3/8 3/8:F4:1/8 1/2:Bb4:3/4 5/4:Db5:1/4')]
F3+=[(129,'Vc1','0:C3:2 2:Bb2:1'),(129,'Cb1','0:C2:2 2:Bb1:1')]
F4+=[(6,'Fg2','0:C3:2 2:C3:1/2 5/2:C4:1/2 3:B3:1/2 7/2:Bb3:1/2'),(222,'Hn2','0:G2:1 1:G2:2 3:C3:3/4 15/4:C3:1/4'),(222,'Tp2','0:G3:1 1:G3:2 3:C4:3/4 15/4:C4:1/4'),
 (226,'Fg2','0:G2:1 1:G3:1 2:C4:1 3:C4:1'),(233,'Cl1,Cl2',tup(0,'G4 C5 B4 A4 G4 F4 E4 D4','1/2')),(27,'Hn2','0:G3:3 3:G3:3/4 15/4:E3:1/4'),(31,'Hn2','0:D4:3 3:C4:3/4 15/4:G3:1/4'),
 (150,'Vn11,Vn21',tup(0,'D5 B4 G4 B4 B4 G4 D4 G4','1/2')),(150,'Va1',tup(0,'D4 B3 G3 B3 B3 G3 D3 G3','1/2')),(151,'Va1',tup(0,'G3 D4 B3 D4 G4 D4 B3 D4','1/2')),
 (150,'Vc1',tup(0,'D3 B2 G2 B3 B3 G3 D3 G3','1/2')),(150,'Cb1',tup(0,'D2 B1 G1 B2 B2 G2 D2 G2','1/2')),
 (43,'Fl1','0:D6:1/2 1/2:D6:1/2 1:C#6:1/2 3/2:G6:1/2 2:F#6:1/2'),(92,'Vn11','0:E5:1 0:E6:1 '+tup(1,'C#5 D5 E5','1/3')+' 2:F#5:1 '+tup(3,'F#5 G#5 A5','1/3')),
 (117,'Vc1','0:C3:3 '+tup(3,'Bb3 Ab3 Gb3','1/3')),(118,'Vc1','0:F3:1 '+tup(1,'Ab3 Gb3 F3','1/3')+' 2:Eb3:1 '+tup(3,'Gb3 F3 Eb3','1/3')),
 (334,'Vn21','0:F4:3 3:C5:1'),(349,'Va1','0:F3:3 3:G3:1'),(85,'Ob1,Ob2',tup(0,'B4 G4 D5 B4 G5 D5 B5 G5','1/2'))]
# 和音の中で1パートだけぶつかる所を印刷譜で確かめて直した分
F1+=[(479,'Cl1','0:Eb5:2')]
F2+=[(80,'Cb1','0:G1:1/4 1/4:C2:1/8 3/8:En2:1/8 1/2:G2:1/2 1:G1:1/2'),(151,'Fg2','0:En3:1 1:En3:3/8 11/8:D3:1/8'),(176,'Fg1','0:Bb3:3/4 3/4:Cb4:1/4 1:Ab3:1/4 5/4:Cb4:1/4'),(189,'Fg1,Fg2','0:G3:3/8 3/8:Bb3:1/8 1/2:En3:3/8 7/8:G3:1/8 1:C4:1/2')]
F3+=[(33,'Vn21','0:Gb5:3'),(91,'Vn11','0:G5:3~'),(92,'Vn11','0:G5:2 2:Ab5:1')]
F4+=[(50,'Va1','0:D4:1/3 '+tup(Q(1,3),'B3 B3 B3 B3 B3','1/3')+' 2:B3:1 3:D4:1'),(108,'Cl1','0:F5:3 3:F5:1'),(143,'Vn11','0:Ab5:2 2:Ab5:2'),(328,'Cl1','0:B4:1 1:G4:1 2:D5:1 3:C5:3/4 15/4:B4:1/4'),(335,'Tp1','0:G4:1 2:C4:1'),(381,'Cl2','0:E4:1 2:F4:1')]
F4+=[(n,'Vn21','0:C5:2 0:E5:2 2:C5:2 2:E5:2') for n in(248,249,251)]
F1+=[(58,'Vn21','0:Bb3:1 0:F4:1 0:Bb4:1'),(83,'Cl2','0:C5:2~'),(161,'Fg1','1/2:F#3:1/2 1:An3:1/2 3/2:Bb3:1/2'),(203,'Va1','0:Ab3:2'),(204,'Cl1','0:C5:2'),(378,'Cb1','0:En2:2'),(379,'Cb1','0:En2:2'),(448,'Ob2','0:G4:1 1:G4:1'),(449,'Ob2','0:G4:2')]
F2+=[(88,'Vn11','1:Bb4:3/8 11/8:C5:1/8'),(120,'Ob1','0:F5:1/4 1/4:C6:1/4 1/2:C6:1/4 3/4:C6:1/4 1:Bb5:1/4 5/4:Bb5:1/4')]
F3+=[(52,'Ob1','0:C6:2 2:Bb5:1'),(53,'Ob1','0:An5:2'),(77,'Va1','0:Eb4:3 0:G4:3'),(189,'Tp1','0:D5:3'),(302,'Fg1','0:G3:1 2:Bn3:1'),(306,'Fg1','0:G3:1 2:Bn3:1'),(304,'Vn11','0:Bn4:1 1:C5:1 2:D5:1')]
F4+=[(317,'Va1','0:G3:1 0:D4:1 0:B4:1'),(414,'Cl1','0:E5:1')]
SPLIT={(388,'0'):['Tbt','Tbb']}
FIX={1:F1,2:F2,3:F3,4:F4}
def cut(R,dead):
    dead={id(n) for n in dead}; R.ev=[n for n in R.ev if id(n) not in dead]
    for n in R.ev:
        if n.tie is not None and id(n.tie) in dead: n.tie=None
def shift(R,uid,src): # src の小節の中身を1つ前の小節へ
    B={b.no:b for b in R.B}
    for a in src:
        cut(R,[n for n in R.ev if n.uid==uid and n.bar.no==a-1])
        for n in R.ev:
            if n.uid==uid and n.bar.no==a: n.t+=B[a-1].t-B[a].t; n.x+=B[a-1].x0-B[a].x0 if hasattr(n,'x') else 0; n.bar=B[a-1]
def written(k):
    R=perform(movements(P+'dl_beet5/s.pdf')[k-1]); B={b.no:b for b in R.B}; R.done=[]; tie=[]
    if k==1:
        for u,s in ((('Va',0),range(399,412)),(('Vc',0),range(399,410)),(('Vn1',0),(401,402)),(('Vn2',0),(401,402)),(('Tp',0),(400,404)),(('Tp',1),(400,404)),(('Tim',0),(400,404)),(('Cb',0),(400,404))): shift(R,u,s)
    if k==4: # 3本のトロンボーンは1段にまとめて打ってあるので、上からアルト・テナー・バスに分ける
        D={}; end=dict(Tba=0,Tbt=0,Tbb=0)
        for n in R.ev:
            if n.uid[0]=='Tb': D.setdefault(n.t,[]).append(n)
        for t,v in sorted(D.items()):
            f=[p for p in end if end[p]<=t]; v.sort(key=lambda n:-n.m); f=SPLIT.get((v[0].bar.no,str(t-v[0].bar.t)),f)[-len(v):] if len(v)==1 else SPLIT.get((v[0].bar.no,str(t-v[0].bar.t)),f)[:len(v)]
            assert len(f)==len(v),(v[0].bar.no,f)
            for n,p in zip(v,f): n.uid=(p,0); n.part=p; end[p]=t+n.d
    for no,ps,sp in FIX[k]:
        for p in ps.split(','):
            a=re.fullmatch(r'(Vn1|Vn2|[A-Za-z]+)(\d)',p); uid=(a[1],int(a[2])-1); b=B[no]; old=sorted([n for n in R.ev if n.uid==uid and n.bar.no==no],key=lambda n:(n.t,n.m)); new=[]
            for w in ([] if sp=='-' else sp.split()):
                t,m,d=w.split(':'); tl=d.endswith('~'); new.append((Q(t),*pn(m),Q(d.rstrip('~')),tl))
            new.sort(key=lambda q:(q[0],q[1])); R.done.append((no,p))
            if [(n.t-b.t,n.d) for n in old]==[(q[0],q[3]) for q in new]:
                same=[n.m for n in old]==[q[1] for q in new] and not any(q[4] for q in new)
                if same: print('  もう同じ',k,no,p); continue
                for n,q in zip(old,new): n.h=copy.copy(n.h); n.m=q[1]; z=q[2]+TR(k,uid[0]); n.h.let=(z%7,z//7)
                nn=old
            else:
                like=old or sorted([n for n in R.ev if n.uid==uid],key=lambda n:abs(n.bar.no-no))[:1]; cut(R,old); nn=[]
                for q in new:
                    n=copy.copy(min(like,key=lambda n:abs(n.t-b.t-q[0]))); n.h=copy.copy(n.h); n.m=q[1]; z=q[2]+TR(k,uid[0]); n.h.let=(z%7,z//7); n.t=b.t+q[0]; n.d=q[3]; n.tie=None; n.trl=None; n.gr=[]; n.after=[]; n.tr=0; n.alt=None; n.bar=b; n.x=b.x0+(b.x1-b.x0)*(.1+.85*float(q[0]/b.len)); nn.append(n); R.ev.append(n)
                    if not old: n.art=set(); n.leg=False
            for n,q in zip(nn,new): n.tie=None; tie+=[(n,q)] if q[4] else []
    for n,q in tie:
        z=[y for y in R.ev if y.uid==n.uid and y.m==n.m and y.t==n.t+n.d]; assert len(z)==1,(k,n.bar.no,n.uid,n.m,len(z)); n.tie=z[0]
    for n in R.ev:
        if n.tie is not None and (n.tie.m!=n.m or n.tie.t!=n.t+n.d): print('  タイを外す',k,n.bar.no,n.uid,n.m,n.tie.m); n.tie=None
    R.ev.sort(key=lambda n:n.t); return R
TT=['','1 アレグロ・コン・ブリオ','2 アンダンテ・コン・モート','3 スケルツォ','4 アレグロ']
# 速さ (小節, 拍, 4分音符の数/分)。ベートーベンの指定した速さ（2分=108、8分=92、付点2分=96、2分=84 …）。フェルマータの小節は遅くして伸ばす
def hold(bars,base,sec,beats=2): return [x for b in bars for x in ((b,0,beats*60/sec[b]),(b+1,0,base))]
S1={2:1.9,5:2.4,24:2.2,128:2.0,249:1.9,252:2.7,479:1.9,482:2.7}
TP={1:[(1,0,216),(21,1,28),(22,0,216),(268,0,72),(269,0,216)]+hold(S1,216,S1),
 2:[(1,0,46),(124,0,30),(125,0,46),(206,0,58),(219,0,46)],
 3:[(1,0,288),(8,0,230),(9,0,85),(9,2,288),(18,0,230),(19,0,85),(20,0,288),(52,0,230),(53,0,85),(53,2,288),(246,0,230),(247,0,85),(247,2,288),(256,0,230),(257,0,85),(258,0,288)],
 4:[(1,0,168),(155,0,288),(209,0,168)]+[(355+i,0,168+(i+1)*18) for i in range(9)]+[(364,0,448),(446,0,80)]}
r=lambda a,b:list(range(a,b+1))
ORD={4:r(1,86)+r(2,84)+r(87,446)} # 85・86が1番かっこ、87からが2番かっこ
def make(k,out):
    from tomidi import play,pack
    R=written(k); B={b.no:b for b in R.B}
    if k==1: # 268小節 オーボエの独奏（小さい音符で書かれた自由な節）。この小節だけ10拍に広げる
        b=B[268]; h=[n for n in R.ev if n.uid==('Ob',0) and n.bar is b]; assert len(h)==1 and [q[1][0] for q in sorted(h[0].after)]==[77,75,74,75,74,72,74,77,75,74]; h=h[0]; h.after=[]; t=Q(0); m0=h.m
        e=b.t+b.len; mv=lambda t:t+8 if t>=e else t; b.len=Q(10); c=[q for q in R.B if q.no>268]
        for q in c: q.t+=8
        for n in R.ev: n.t=mv(n.t)
        R.dyn={u:[(mv(t),v) for t,v in L] for u,L in R.dyn.items()}; R.hair=[(q[0],mv(q[1]),mv(q[2]))+tuple(q[3:]) for q in R.hair]; R.prog=[(mv(q[0]),)+tuple(q[1:]) for q in R.prog]
        for n in R.ev:
            if n.bar is b and n is not h: n.d=Q(3,5) # ほかの楽器は短く切って待つ
        for i,(m,d) in enumerate(zip([79,77,75,74,75,74,72,74,77,75,74],[Q(5,2),1,1,2,Q(1,4),Q(1,4),Q(1,4),Q(1,4),Q(3,4),Q(3,4),1])):
            n=h if i==0 else copy.copy(h); n.m=m; n.t=b.t+t; n.d=Q(d); n.leg=True; n.tie=None; n.art=set(); t+=d
            if i: R.ev.append(n)
        assert t==10
    if k==4: # 強弱と松葉はトロンボーンの1段に書いてあるので3本に配る
        for p in ('Tba','Tbt','Tbb'): R.dyn[p,0]=list(R.dyn['Tb',0]); R.hair+=[(((p,0),)+tuple(q[1:])) for q in R.hair if q[0]==('Tb',0)]
        for n in R.ev:
            if n.part[:2]=='Tb': n.part='Tb'
    tp=sorted({B[b].t+Q(x):q for b,x,q in TP[k]}.items()); order=ORD.get(k,R.order)
    D=play(R,'ms',order,tp,'ベートーベン 交響曲第5番「運命」 '+TT[k],[]); J=pack(D,out+f'/fate{k}.score'); N=J['notes']
    T=D['tempo']+[(D['length'],0)]; sec=sum(float(y[0]-x[0])*60/x[1] for x,y in zip(T,T[1:])); print(k,len(N),'音',Counter(n[2] for n in N),'強さ',min(n[4] for n in N),max(n[4] for n in N),'小節',len(order),'時間',f'{int(sec//60)}:{int(sec%60):02d}','直した所',len(R.done))
    return R,D
if __name__=='__main__':
    for k in 1,2,3,4: make(k,sys.argv[1])
