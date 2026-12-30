# ビゼー「カルメン」闘牛士: 打ち直し版(IMSLP #881953)を、1885年の総譜(Choudens, IMSLP #416883 の33〜42ページ)に合わせて直す
from carr import *
STEP={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def mid(s):
    m=re.match(r'([A-G])([#b]?)(-?\d)$',s); return 12*(int(m[3])+1)+STEP[m[1]]+{'':0,'#':1,'b':-1}[m[2]]
def fix(R):
    bars={b.no:b for b in R.B}
    def put(uid,no,s,tr=0,art=('st',)):
        """s: 'はじまり:長さ:音/音 …'（実音から tr を引いた記譜音）。長さの後ろの ~ は切らない音"""
        b=bars[no]; R.ev=[n for n in R.ev if not(n.uid==uid and n.bar is b)]
        for w in s.split():
            t,d,p=w.split(':'); long=d.endswith('~'); d=Q(d.rstrip('~')); trm=0
            if p.endswith('^'): trm=1; p=p[:-1]
            for x in p.split('/'):
                m=mid(x)+tr; h=Obj(y=0,x=0,w=m-tr,nom=m-tr,let=('CDEFGAB'.index(x[0]),int(x[-1])),kk={},hasacc=False); e=Obj(h=[h],beam=[],fl=0,x=0,kind='n')
                R.ev.append(Obj(part=uid[0],uid=uid,i=0,si=b.sys,bar=b,t=b.t+Q(t),d=d,m=m,h=h,e=e,x=0,tie=None,gr=[],after=[],trl=None,art=set() if long else set(art),tr=trm,alt=0,leg=long))
    A=('Hn',0); E=('Hn',1); a=-3; e=-8; T=('Tp',0)
    for u in(A,E): R.ev=[n for n in R.ev if n.uid!=u]
    half='1/2:1/2:%s 3/2:1/2:%s'; off=lambda u,no,x,y,tr: put(u,no,half%(x,y),tr,())
    O='C5/C4'; L='G4/G3'
    for s in (1,35,101): # 主題 16小節（3回とも同じ。違う所は下で直す）
        for i in range(3): off(A,s+i,O,O,a)
        off(A,s+3,O,L,a); off(A,s+4,O,O,a); off(A,s+5,O,O,a); off(A,s+6,O,'D5',a); off(A,s+7,'E4',L,a)
        for i in range(3): off(A,s+8+i,O,O,a)
        off(A,s+11,O,L,a)
        for i in(12,13): off(A,s+i,'Bb4','Bb4',a)
        off(E,s,'C5','Bb4/G4',e); off(E,s+1,'C5','Bb4/G4',e); off(E,s+2,'C5','C5',e); off(E,s+3,'B4/G4','E5/E4' if s==1 else 'E5/G4',e)
        off(E,s+4,'D5/Bb4','C5',e); off(E,s+5,'D5/Bb4','C5',e); off(E,s+6,'D5/Bb4','D5/Bb4',e); off(E,s+7,'E5/E4','E4',e)
        off(E,s+8,'C5','Bb4/G4',e); off(E,s+9,'C5','Bb4/G4',e); off(E,s+10,'C5','C5',e); off(E,s+11,'B4/G4','E5/G4',e)
        for i in(12,13): off(E,s+i,'Eb4','Eb4',e)
    r='0:1/2:%s 1/2:1/4:%s 3/4:1/4:%s 1:1/2:%s 3/2:1/4:%s 7/4:1/4:%s'
    for s in(15,49):
        put(A,s,r%('G5/G4',L,L,L,L,L),a,()); put(A,s+1,'0:1~:G4/G3 1:1/2:C4',a,())
        put(E,s,r%((O,)*6),e,()); put(E,s+1,'0:1~:C5/C4 1:1/2:C5/C4',e,())
    put(A,35,'0:1/2:C5/C4 1/2:1/2:C5/C4 3/2:1/2:C5/C4',a,()); put(E,35,'0:1/2:C5/C4 1/2:1/2:C5 3/2:1/2:Bb4/G4',e,())
    put(A,101,'0:1/2:G4/C4 1/2:1/2:C5/C4 3/2:1/2:C5/C4',a,()); put(E,101,'0:1/2:C5 1/2:1/2:C5 3/2:1/2:Bb4/G4',e,())
    # 17〜24: 1番ホルンの長い音（2小節ずつタイ）
    for s in(17,19,21): put(A,s,'0:7/2~:E4',a); put(A,s+1,'',a)
    put(A,23,'0:2~:E4',a); put(A,24,'0:1~:D#4 1:1/2:E4',a) if False else put(A,24,'0:1~:D#4 1:1/2:%s'%'E4',a,())
    # 25〜34
    put(E,27,'0:3/2~:E5/E4 3/2:1/4:E5/E4 7/4:1/4:E5/E4',e,()); put(E,28,'0:3/2~:E5/E4',e)
    for s in(31,32,33): put(E,s,'1/2:1/4:E5/E4 3/4:1/4:E5/E4 1:1:E5/E4',e,())
    put(E,34,'1/2:1/4:E5/E4 3/4:1/4:E5/E4 1:1/2:E5/E4 3/2:1/2:C5/C4',e,()); put(A,34,'3/2:1/2:G4/G3',a,())
    # 79〜100
    q='0:1/2:%s 1:1/2:%s'; on=lambda u,no,x,y,tr: put(u,no,q%(x,y),tr)
    for s in(79,80,81,82): on(A,s,'C5','C5',a)
    on(A,83,'Bb4','Bb4',a); put(A,84,'0:1/2:C5',a)
    on(A,93,'E4/C4','E4/C4',a); on(A,94,'E4/C4','E4/C4',a); put(A,95,'0:1/2:C5/C4',a); on(A,96,'D5','D5',a)
    on(E,93,'C5','C5',e); on(E,94,'C#5','C#5',e); on(E,95,'D5/Bb4','D5/Bb4',e); on(E,96,'D5/Bb4','D5/Bb4',e)
    for u,x,y,tr in((A,L,'C5/G3',a),(E,O,O,e)):
        put(u,97,'0:1/2:'+x,tr); put(u,98,f'1/2:1/4:{x} 3/4:1/4:{x} 1:1/2:{x} 3/2:1/2:{y}',tr); put(u,99,'0:1/2:'+x,tr); put(u,100,'1:1/2:'+x,tr)
    # 終わり
    put(A,115,'1/2:1/2:Bb4 1:1/2:Bb4 3/2:1/2:Bb4',a,()); put(E,115,'1/2:1/2:Eb4 1:1/2:Eb4 3/2:1/2:Eb4',e,())
    f=' '.join(f'{Q(i,2)}:1/2:%s' for i in range(4)); put(A,116,f%(('Bb4',)*4),a,()); put(E,116,f%(('Eb4',)*4),e,())
    k='0:1/2:%s 1/2:1/4:%s 3/4:1/4:%s 1:1/3:%s 4/3:1/3:%s 5/3:1/3:%s'
    put(A,117,k%('G5/G4',L,L,L,L,L),a,()); put(E,117,k%((O,)*6),e,())
    k='0:1/3:{0} 1/3:1/3:{0} 2/3:1/3:{0} 1:1/2:{0} 3/2:1/2:{0}'; put(A,118,k.format(L),a,()); put(E,118,k.format(O),e,())
    put(A,119,'0:1/2:C5/E4 1:1/2:C5/C4',a,()); put(E,119,'0:1/2:C5',e,())
    # コルネット
    put(T,78,'1/4:1/4~:Eb4/C4 1/2:1/4~:F4/Db4 3/4:1/4~:G4/Eb4 1:1/4~:Ab4/F4 5/4:1/4~:Bb4/G4 3/2:1/4~:C5/Ab4 7/4:1/4~:Db5/Bb4',-3)
    on(T,79,'Eb5/C5','Eb5/Ab4',-3)
    for s in(80,81,82): on(T,s,'Eb5/Ab4','Eb5/Ab4',-3)
    on(T,83,'F5/Db5','G5/Db5',-3); on(T,84,'Ab5/C5','C5/Ab4',-3); on(T,93,'C5','C5/G4',-3); on(T,94,'C5/G#4','C5/G4',-3)
    for s in(105,106): off(T,s,'C5/A4','C5/Bb4',-3)
    # トロンボーン3小節目、オーボエ16小節目、ビオラ42小節目
    def ch(uid,no,t,old,new):
        c=[n for n in R.ev if n.uid==uid and n.bar.no==no and n.t-n.bar.t==Q(t) and n.m==mid(old)]; assert len(c)==1,(uid,no,t,old,len(c)); n=c[0]; n.h.w+=mid(new)-n.m; n.h.nom+=mid(new)-n.m; n.m=mid(new)
    ch(('Tb',0),3,'3/2','D4','C#4'); ch(('Ob',0),16,0,'B4','B5'); ch(('Ob',0),16,1,'A4','A5'); ch(('Va',0),42,0,'D3','C#3')
    # クラリネット2番 18・22・24小節目の Ｅ は♯（同じ小節の臨時記号が続く）
    for s in(18,22,24): ch(('Cl',0),s,1,'E4','F4')
    # 78小節目の駆け上がりのまわりで抜けている ♮
    ch(('Vc',0),77,1,'C#3','C3'); ch(('Ob',0),78,'1/4','C#5','C5'); ch(('Ob',0),78,1,'F#5','F5'); ch(('Fg',0),79,0,'C#5','C5'); ch(('Tb',0),15,1,'E3','G#3')
    # 第2バイオリン 17〜24: 第1の下のハモリ
    V=('Vn2',0); st=lambda no,s: put(V,no,s)
    for s in(17,21): st(s,'0:1/2~:A4 1/2:1/2:C#5 1:1/2:A4 3/2:1/2:G#4')
    for s in(18,22): st(s,'0:1/2~:F#4 1/2:1/4~:E#4 3/4:1/4~:D#4 1:1/2:E#4 3/2:1/2:C#4')
    for s in(19,23): st(s,'0:1/2:D#4 1/2:1/2:E#4 1:1/2:F#4 3/2:1/2:C#5')
    st(20,'0:1/2~:B4 1/2:1/4~:A4 3/4:1/4~:B4 1:1/2:G#4 3/2:1/2:C#4'); st(24,'0:1/2~:G#4 1/2:1/4~:F#4 3/4:1/4~:G#4 1:1/2:E#4')
    # 弦 27・28: 8分音符を3つに刻む（3連の16分）
    new=[]
    for n in list(R.ev):
        if n.uid[0] in('Vn1','Vn2','Va','Vc') and n.bar.no in(27,28) and n.tr:
            R.ev.remove(n)
            for j in range(3): new.append(Obj(**{**n.__dict__,'t':n.t+Q(j,6),'d':Q(1,6),'tr':0,'gr':[],'after':[]}))
    R.ev+=new
    # 強弱
    t=lambda no,x=0: bars[no].t+Q(x)
    F=[(t(93),'p'),(t(97),'f'),(t(100),'ff'),(t(115),'fff')]
    R.dyn[A]=[(t(1),'ff'),(t(17),'p'),(t(34),'ff'),(t(79),'ff')]+F; R.dyn[E]=[(t(1),'ff'),(t(27),'f'),(t(31),'p'),(t(34,'3/2'),'ff')]+F
    R.hair=[h for h in R.hair if h[0][0]!='Hn']+[(E,t(32),t(34,'3/2'),1),(A,t(93),t(97),1),(E,t(93),t(97),1)]
    R.dyn[T]+=[(t(76),'p'),(t(78),'ff')]
    for u in R.dyn:
        if u not in(A,E): R.dyn[u]=[x for x in R.dyn[u] if x[0]<t(114,1)]+[(t(115),'fff')]
    # 大太鼓の段はシンバルもいっしょ。17〜23小節はシンバルだけ
    for n in [n for n in R.ev if n.part=='BD']:
        c=Obj(**{**n.__dict__,'part':'Cym','uid':('Cym',0)}); R.ev.append(c)
        if 17<=n.bar.no<=24: R.ev.remove(n)
    R.dyn['Cym',0]=list(R.dyn['BD',0])
    return R
