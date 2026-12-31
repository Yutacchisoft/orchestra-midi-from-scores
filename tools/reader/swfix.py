# 「白鳥の湖」: 打ち直した総譜の入力ちがいを、1900年の初版(IMSLP #247444)の印刷に合わせて直す。音は書かれた高さの名前で指す
from sw import *
import copy
AL={'':0,'#':1,'b':-1,'x':2,'bb':-2}; RA={v:k for k,v in AL.items()}
def par(s): l=LET.index(s[0]); o=int(s[-1]); return l,o,12*(o+1)+STP[l]+AL[s[1:-1]]
def name(n): l,o=n.h.let; return LET[l]+RA.get(n.h.nom-12*(o+1)-STP[l],'!')+str(o)
class F:
    def __init__(s,R): s.R=R; s.log=[]; s.bad=[]
    def L(s,lab,b,t=None,old=None):
        m=re.match(r'([A-Z][A-Za-z]*(?:n(?=\d))?)(\d+)$',lab); 
        if lab[:2] in('Vn',) : p,us=lab[:3],[int(c)-1 for c in lab[3:]]
        else: p,us=re.match(r'([A-Za-z]+)(\d+)',lab).groups(); us=[int(c)-1 for c in us]
        ts=None if t is None else [Q(x) for x in (t if isinstance(t,(list,tuple)) else [t])]; B=s.R.B[b-1]
        return [n for n in s.R.ev if n.part==p and n.uid[1] in us and n.bar is B and (ts is None or n.t-B.t in ts) and (old is None or name(n)==old)]
    def put(s,n,new): l,o,m=par(new); h=copy.copy(n.h); n.m+=m-h.nom; h.nom=h.w=m; h.let=(l,o); h.m=n.m; h.y=m; n.h=h
    def mv(s,lab,bs,ch,t=None): # ch='元:先 元:先' を同時に動かす
        for b in ([bs] if isinstance(bs,int) else bs):
            for l in lab.split():
                ch_=[c.split(':') for c in ch.split()]; A=[(n,z) for a,z in ch_ for n in s.L(l,b,t,a)]
                for a,z in ch_:
                    if not s.L(l,b,t,a): s.bad.append((b,l,t,a,sorted({(str(n.t-n.bar.t),name(n)) for n in s.L(l,b,t)})))
                for n,z in A: s.put(n,z)
                s.log.append((b,l,len(A)))
    def rm(s,A):
        if not A: s.bad.append('消す音が無い')
        ids={id(n) for n in A}; s.R.ev=[n for n in s.R.ev if id(n) not in ids]; [setattr(n,'tie',None) for n in s.R.ev if n.tie is not None and id(n.tie) in ids]; s.log.append((A[0].bar.no,A[0].part,'消す')) if A else 0
    def add(s,n,new,t=None,d=None):
        q=copy.copy(n); q.gr=[]; q.after=[]; q.tie=None; q.art=set(n.art); s.put(q,new)
        if t is not None: q.t=n.bar.t+Q(t); q.x=float(Q(t))
        if d is not None: q.d=Q(d)
        s.R.ev.append(q); return q
    def seq(s,b,L,part='Ha',low=60): # L=[(時刻,1音の長さ,'音 音 …')]: ハープや独奏の速い音の列を、印刷のとおりに入れ替える
        O=s.L(part+('12' if part=='Ha' else '1'),b); z=O[0]; a0=min(Q(t) for t,_,_ in L); a1=max(Q(t)+Q(d)*len(w.split()) for t,d,w in L); K=[n for n in O if a0<=n.t-n.bar.t<a1]; s.rm(K)
        for t,d,w in L:
            for i,x in enumerate(w.split()):
                q=s.add(K[0],x,Q(t)+Q(d)*i,d); q.h.shift=0
                if part=='Ha': q.uid=('Ha',0 if q.m>=low else 1); q.v=(q.uid,'1')
        s.log.append((b,part,'入れ替え'))
r=lambda a,b:list(range(a,b+1))
def fixed(k,strict=True):
    R=load(k); f=F(R); mv=f.mv; h=Q(1,2)
    if k==1:
        mv('Ha1',10,'F#4:E4',[Q(2,3),Q(8,3)]); mv('Ha2',10,'A2:G2',2); mv('Fg1',22,'C#4:D4',0); mv('Tp1',44,'C#5:C5'); mv('Ha2',26,'C#3:B2',0); mv('Hn34',42,'B4:D5',2)
    if k==2:
        mv('Tp12',7,'E4:G4 G4:B4',1); mv('Tp12',7,'G4:B4 B4:D5',2); mv('Cb1',9,'F#3:D3',0)
        mv('Tb12',[51,52,169,170],'F#4:E4 B3:G#3'); mv('Tb34',[51,52,169,170],'G#3:D3'); mv('Hn12',55,'B4:A4',[1,2])
        for b in r(54,60)+r(172,178): # トライアングルの音が、ティンパニの段に入っている
            z=[n for n in R.ev if n.part=='Tri' and n.bar.no==53][0]; A=f.L('Tim1',b); f.rm(A); q=copy.copy(z); q.bar=R.B[b-1]; q.t=q.bar.t; q.d=Q(1); R.ev.append(q)
        mv('Fg1',[59,60,177,178],'F#3:D3'); mv('Tb12',[67,68,185,186],'D4:E4'); mv('Tp34',[69,187],'F5:C5'); mv('Cl12',106,'A5:B5',Q(3,2)); mv('Cl12',106,'B5:C6',2)
        mv('Vn21',[115,116],'C#5:D5'); mv('Ob1',[128,136],'C#5:F#5'); mv('Hn34',131,'A4:G#4',1); mv('Picc1',131,'E5:D5',Q(3,2)); mv('Picc1',131,'D5:C#5',2); mv('Picc1',131,'C#5:A4',Q(5,2))
        mv('Vc1 Cb1',[139,145,147,161,163],'G#2:A2'); mv('Cb1',[203,238,246],'D3:F3'); mv('Vc1 Cb1',211,'D3:F3')
        for b in(211,212,247): f.rm(f.L('Cl2',b))
        mv('Vn21',220,'A3:Bb3',[1,2]); mv('Ob2',[259,294],'E4:F4'); mv('Vn21',[259,294],'E4:F4',[1,2]); mv('Cl12',268,'Ab5:C6'); mv('Hn34',273,'E4:D4',[1,2]); mv('Cl1',274,'Db4:C4'); mv('Vn21',304,'F4:G4',1)
        mv('Cb1',316,'F3:A3'); mv('Vc1',316,'F3:A3'); f.rm(f.L('Vc1',316,None,'C4')); mv('Ob2',334,'B4:C#5',Q(5,2)); mv('Ob1',[337,339],'F#6:D6'); mv('Fl2',339,'F#6:D6'); mv('Tp12',345,'Bb4:Cb5',[0,2])
        mv('Cb1 Vc1 Fg1',357,'C#4:B3',1); mv('Fg2 Tb34',357,'C#3:B2',1); mv('Vc1 Cb1',358,'D4:C#4',0); mv('Vc1 Cb1',358,'C#4:B3',2); mv('Vc1 Cb1',360,'C#4:D4',2); mv('Tb34',360,'C#3:D3',2)
        mv('Va1',364,'E4:C#4 A4:G#4'); mv('Vn21',[367,368],'A6:E6'); mv('Vn21',[369,370],'A6:F6'); mv('Cl1',374,'C6:A5',1); mv('Cb1',388,'A2:A3',2); mv('Tb34',392,'E2:E3 C#2:C#3')
        mv('Picc1',80,'G5:G#5',2); mv('Fl1',80,'G6:G#6',2); mv('Picc1',121,'E6:E#6',Q(5,2)); mv('Fl2',301,'C6:C#6') # ここからは、音の高さは同じで♯や♭がちがう所
    if k==3:
        mv('Fl2',8,'D6:C#6',1); mv('Fl2',[9,33],'G#5:A5',0); mv('Vn11',[13,21],'F#5:G#5',Q(5,2)); mv('Vn21',[13,21],'F#4:E4',Q(7,2)); mv('Vn21',[15,23],'B3:C#4 E4:F#4',3); mv('Vn21',24,'E4:F#4',[0,h]); mv('Vn11',25,'E4:F#4',h); mv('Vn21',38,'A4:C#5',h)
    if k==4:
        f.rm([n for n in f.L('Ha12',2) if n.t-n.bar.t<2 and n is not f.L('Ha12',2)[0]]); f.seq(2,[(Q(1,5),Q(9,100),'E2 G2 B2 E3 G3 B3 E4 G4 B4 E5 G5 E5 B4 G4 E4 B3 G3 E3 B2 G2')]); mv('Ha12',4,'A5:Ab5 F3:Gb3')
        mv('Cl1',[98,99,101],'Gx4:F#4'); mv('Cl1',100,'F!4:E#4')
        mv('Va1',35,'Db3:Eb3',2); mv('Vc1',35,'Db2:Eb2',2); mv('Va1',47,'E4:D4',Q(5,2)); mv('Vn21',47,'E4:D4',2); mv('Vc1 Cb1',[49,50,51,52,53],'E#3:F#3',0); mv('Va1',54,'C#4:D#4'); mv('Vn21',54,'C#4:D#4'); mv('So1',54,'Db6:D#6 F6:F#6')
        mv('Vn21',55,'D#4:E4 F#4:G#4'); mv('Va1',55,'A3:B3 D#4:E4'); mv('Fl1',59,'F6:D6'); mv('Cl12',63,'F4:A4',[x for x in {n.t-n.bar.t for n in f.L('Cl12',63)} if x>=Q(3,2)]); mv('Vc1 Cb1',65,'D3:C#3')
        mv('So1',47,'Bb5:B5'); mv('Fl1',58,'C6:C#6',[x for x in {n.t-n.bar.t for n in f.L('Fl1',58)} if x>=Q(3,2)])
        f.seq(70,[(h,Q(1,9),'B4 C#5 D#5 E5 F#5 G#5 A#5 B5 C#6')],'So'); mv('So1',70,'F#6:D#6',Q(3,2)); f.seq(70,[(2,Q(1,9),'D#5 E5 F#5 G#5 A#5 B5 C#6 D#6 E6')],'So')
        mv('Cb1',90,'Eb3:Gb3'); mv('Cb1',93,'Eb3:Eb4',Q(3,2))
    if k==5:
        mv('Vn21',[1,2],'C#5:A4 B4:G#4 A4:F#4',[1,Q(5,4),Q(3,2),2]); mv('Ob1',4,'F#5:E5',[Q(5,2),3]); mv('Va1',4,'F#4:E4',[Q(5,2),3])
        mv('Vc1 Cb1 Fg1',[13,15],'F3:D3',0); mv('Fg2',[13,15],'F2:D2',0); mv('Vc1',[14,16],'D4:C4',2); mv('Vn21',[18,20],'E4:D4',1); f.rm(f.L('Tim1',54,1))
        for b in(78,79,80): mv('Ob12',b,'E5:D5 C#5:B4'); mv('Fg12',b,'G#3:E3 G#2:E2'); mv('Tp12',b,'G5:F5 E5:D5'); mv('Tp34',b,'B4:A4 G#4:F#4'); mv('Tb12',b,'E4:D4 C#4:B3'); mv('Tb34',b,'G#3:E3 G#2:E2'); mv('Vc1 Cb1',b,'G#3:E3')
        for b in r(81,95):
            mv('Hn3',b,'D#5:B4',1)
            if f.L('Hn4',b,1,'D#5'): mv('Hn4',b,'D#5:B3',1)
        mv('Va1',106,'A3:E4'); mv('Va1',107,'F#3:A3')
    if k==6:
        mv('Vc1',24,'Db4:Eb4',[Q(9,4),Q(5,2)]); mv('Vn21',38,'C5:Bb4 Ab5:F5',3); f.add(f.L('Vn21',38,3)[0],'D4'); mv('Va1',38,'Ab3:D4 Eb4:Bb4',3); f.rm(f.L('Va1',38,3,'C5')); mv('Hn12',45,'E4:F#4',2)
        mv('Cl12',r(61,64),'A4:A#4 G#4:G4'); mv('Va1',81,'G3:F#3',[x for x in {n.t-n.bar.t for n in f.L('Va1',81)} if x>=3])
        for b in(86,88,90): mv('Cl2',b,'F#3:F3',[Q(x,3) for x in range(9)])
        for b in(87,89): mv('Cl1',b,'F#4:F4',[0,Q(2,3)])
        for b in(86,88): mv('Cl1',b,'Db4:D4',Q(7,3))
        mv('Cl1',89,'F#4:G4',Q(10,3)); mv('Fg1',43,'A#3:C#4',0)
        T=[Q(x,3) for x in(0,1,2)]; mv('Ob1',90,'F#5:B4 E#5:A#4',T); mv('Ob2',90,'A4:D#4 G#4:D#4',T)
        mv('Tim1',34,'Eb3:E3'); mv('Hn12',[35,36],'Eb5:E5 Gb4:G4'); mv('Hn34',35,'Eb4:E4'); mv('Hn34',36,'Bb4:C5 Eb4:E4'); mv('Tp34',[35,36],'Gb4:G4'); mv('Tp4',38,'Ab4:A4',3)
        # 初版では調号の無いクラリネット・ホルン・トランペットに、打ち直しで調号が付いて、余分な♯が付いた所
        mv('Cl12',55,'C#4:C4',[0,2,Q(9,4)]); mv('Cl12',55,'F#4:F4',Q(7,2)); mv('Tp1',63,'F#5:G5'); mv('Tp4',65,'C4:B3'); mv('Hn1',[68,83],'F#5:F5'); mv('Hn4',68,'F#4:F4'); mv('Tp3',83,'F#4:F4'); mv('Cl1',91,'F#4:F4',[0,Q(2,3)]); mv('Cl2',[94,95],'F#4:F4'); mv('Tp1',[94,95],'F#5:F5')
        mv('Tb1',[90,91],'E#3:B3') # 音部記号の取り違え
    if k==7: mv('Hn1234',12,'G#5:G5',0); mv('Hn34',4,'F#4:G4'); mv('Vn11',[18,19,20],'D#5:B4')
    for n in R.ev:
        if n.tie is not None and n.tie.m!=n.m: n.tie=None; f.log.append((n.bar.no,n.part,'タイを外す'))
    if strict: assert not f.bad,f.bad
    else: [print('★',k,x) for x in f.bad]
    R.ev.sort(key=lambda n:(n.t,n.part,n.uid,n.m)); R.fixlog=f.log; return R
if __name__=='__main__':
    for k in map(int,sys.argv[1:] or range(1,8)): R=fixed(k,False); print(k,len(R.fixlog),[x for x in R.fixlog if isinstance(x[2],str) or x[2]>2])
