# 第九 第1楽章: もとの版(#929852)に、別の版(#929853)と違う所を印刷譜(#516486)で決めた結果を当てる
import json,copy,os
from nin1 import *
from hunfix import Fix
Q_=lambda x:Q(x); q4,q8,H,T3=Q(1,4),Q(1,8),Q(1,2),Q(3,8)
N_={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def mm(s): # 'Eb3' -> 51
    return 12*(int(s[-1])+1)+N_[s[0]]+(-1 if 'b' in s[1:-1] else 1 if '#' in s else 0)
def rd(v): # 声部ごとに番号が分かれるようにして読む（変ロ調のホルンは3・4番）
    dvo.MV=0; M=mov(v,1)
    for s in M:
        for i,l in enumerate(s.lab):
            if ninpart(l)[0]=='Hn' and '♭' in l and re.findall(r'\d',l)[:1] in(['1'],['2']): s.lab[i]=re.sub(r'\d',lambda m:str(int(m[0])+2),l,count=1)
    R=perform(M,ninpart); R.M=M
    for n in R.ev: n.v=voice(M[n.si].lab[n.i])
    R.uid={n.v:n.uid for n in R.ev}; assert len(set(R.uid.values()))==len(R.uid)==21-1,(len(R.uid),R.uid); return R
AUTO=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ninver1.json')))   # 玉の位置から自動で決まった所（全部 目でも見た）
EYE={1:'''15Cb- 16Vc 16Vn2 18Cb 51Hn2 52Fl2 58Fg1 65Fg2 82Va 113Vc 115Cl2 158Hn4 192Vc 199Fg2 203Fg1 203Fg2 235Ob2 237Va 248Tim 263Ob1 264Ob1 295Cl1 298Cl1 298Cl2 300Tim 300Tp 317Fg2
 329Tp2 360Vn2 362Vc 373Vc 408Fg2 416Fg1 417Fg1 417Fg2 423Cl1 425Hn1 427Tim 430Cl2 436Fg1 449Cl1 449Fl1 462Cl1 462Cl2 462Va 462Vn2 497Cl1 497Cl2 507Fg2 524Tim 533Hn4 545Tp2 442Hn1 453Tp1 453Tp2''',
 2:'''15Cb 15Va 16Cb 27Fl1 27Fl2 52Fg2 55Va 57Va 70Fg1 99Ob2 107Hn3 107Hn4 115Va 116Va 137Cl2 141Ob2 147Hn3 147Hn4 148Hn3 148Hn4 149Hn3 149Hn4 153Hn3 153Hn4 154Hn3 154Hn4 174Cb 179Vn1 187Fl1 188Ob2 191Va 191Vn2 195Cl1 195Cl2 203Cl1 208Fg1 208Fg2 208Tim
 225Vn2 235Cl1 235Cl2 264Vc 274Vn2 277Hn1 277Hn2 282Fl1 287Fl1 296Vc 297Ob2 312Fg1 312Fg2 315Cb 315Vc 329Hn2 341Fg1 344Tim 362Vn1 375Fl1 382Cl1 382Cl2 385Hn1 385Hn2 386Hn1 386Hn2 396Fl1 423Fg2 434Vn1 435Cb 435Vc 446Cl2 446Fg1 447Cb 447Vc
 465Fl1 465Fl2 465Ob1 465Ob2 468Cb 509Ob2 510Ob2 511Ob2 512Ob2 511Fl1 512Fl1 516Cl2 516Tim 540Cb 540Va 540Vn2 543Cb
 128Va 129Va 291Fl1 292Fl1 293Fl1 294Fl1 295Fl1 296Fl1 297Fl1 295Ob2'''}
SK=[(0,H),(H,T3),(Q(7,8),q8),(Q(1),H),(Q(3,2),T3),(Q(15,8),q8)]
def ch(*L): return [(Q(t),Q(d),[mm(x) for x in p.split('+')],a) for t,d,p,a in L]
def six(p,z): return [(1,Q(1,6),p,()),(Q(7,6),Q(1,6),p,()),(Q(4,3),Q(1,6),p,()),(Q(3,2),q4,p,()),(Q(15,8),q8,z,())]
def tune(T,P): return ch(*[(t,d,p,()) for (t,d),p in zip(T,P.split())])
def custom(): # 2つの版の両方とも印刷譜と違う所。(小節, 声部): 印刷譜どおりの中身
    S16=[(Q(i,4),q4) for i in range(8)]
    C={(191,v):tune(SK,'Eb3 A2 A2 D3 D3 D3') for v in('Fg1','Fg2','Vc')}
    C[191,'Cb']=tune(SK,'Eb2 A1 A1 D2 D2 D2')
    for v in('Ob1','Ob2'): C[298,v]=tune(S16,'G5 Bb5 A5 G5 E5 G5 F5 E5')
    C[195,'Fg1']=tune(S16,'Eb4 G4 F4 Eb4 Eb4 G4 F4 Eb4'); C[195,'Fg2']=tune(S16,'C4 Eb4 D4 C4 C4 C4 C4 C4')
    C[173,'Cb']=tune([(Q(15,8),q8)],'A2'); C[543,'Vn1']=ch((0,1,'D4+D5',()))+tune([(1+Q(i,8),q8) for i in range(1,8)],'D5 E5 F5 G5 A5 B5 C#6')
    return C
def apply(log=None):
    R,S=rd(1),rd(2); F=Fix(R); X=json.load(open(os.environ.get('SCORE_ARB','ninimg/arb1.json'))) if log else None
    W={tuple(k.split(' ')):v for k,v in AUTO.items()}; W={(int(b),v):z for (b,v),z in W.items()}
    eye={}
    for z,L in EYE.items():
        for w in L.split():
            if w[-1]=='-': continue
            b,v=re.match(r'(\d+)(\w+)$',w).groups()
            for q in(['Tp1','Tp2'] if v=='Tp' else [v]): assert (int(b),q) not in eye,w; eye[int(b),q]=z
    C=custom()
    left=sorted(k for k,z in W.items() if not z and k not in eye and k not in C and k not in [(50,'Vc'),(50,'Vn2')])
    if [k for k in left if k not in((137,'Hn4'),(188,'Vc'))]: print('決めていない所',left)
    W.update(eye)
    def g(R,b,v): return sorted((n for n in R.ev if n.bar.no==b and n.v==v),key=lambda n:(n.t,n.m))
    def take(b,v): # 別の版の中身に置きかえる
        a,z=g(R,b,v),g(S,b,v); F.bars.add(b); F.n+=1
        if [n.t for n in a]==[n.t for n in z] and [n.d for n in a]==[n.d for n in z]:
            for n,m in zip(a,z): F.setm(n,m.m) if n.m!=m.m else None
            return
        o=defaultdict(list)
        for n in z: o[n.t-n.bar.t,n.d].append(n)
        put(b,v,[(t,d,[n.m for n in L],L[0].art) for (t,d),L in sorted(o.items())],[(t,L[0]) for (t,d),L in sorted(o.items())])
    def put(b,v,E,like=()):
        u=R.uid[v]; F.drop(b,u); N=F.add(b,u,E); lk=dict(like)
        for n in N:
            n.v=v; m=lk.get(n.t-n.bar.t)
            if m: n.tr,n.alt,n.leg,n.gr,n.after,n.trl=m.tr,m.alt,m.leg,list(m.gr),list(m.after),m.trl
        return N
    for (b,v),z in sorted(W.items()):
        if (b,v) in C or b==50 and v in('Vc','Vn2'): continue
        if z==2: take(b,v)
    for (b,v),E in C.items():
        old={n.t-n.bar.t:n for n in g(R,b,v)}; put(b,v,E,old.items())
    for v,p,z in(('Vc','D3+D4','Bb3'),('Vn2','D4+D5','Bb5')): # 50小節: 6連の刻み
        N=put(50,v,ch((0,1,p,()),*six(p,z)))
        for n in N:
            if n.t==n.bar.t: n.tr=2
    for n in g(R,137,'Hn4'):
        if n.t==n.bar.t: F.setm(n,mm('F3'))
    for n in g(R,137,'Cl1'): # 2つの版ともミ。印刷譜は133小節と同じ形のソ（実音ファ）
        if n.t-n.bar.t==H: F.setm(n,mm('F4'))
    F.bars.add(137); F.n+=1
    for v,m in(('Tp1','A4'),('Tp2','A3')): # 2つの版ともド。印刷譜は前の小節・ティンパニと同じ
        for n in g(R,248,v): F.setm(n,mm(m))
    F.bars.add(248); F.n+=1
    # 長さ: 印刷譜で決めた所（別の版が正しかった所）
    def dur(b,V,T,d):
        for v in V.split():
            L=[n for n in g(R,b,v) if n.t-n.bar.t==T]; assert L,(b,v,T)
            for n in L: n.d=Q(d)
        F.bars.add(b); F.n+=1
    dur(29,'Hn2',0,H); dur(146,'Fl1 Fl2',Q(3,2),q4); dur(182,'Hn1 Hn2',0,H); dur(184,'Hn1 Hn2',0,H); dur(195,'Ob1',1,q4)
    for x in(224,225,227): dur(x,'Tp1 Tp2',0,1)
    dur(244,'Hn3 Hn4',0,1); dur(270,'Cl2',1,H); dur(337,'Fg2',0,1); dur(356,'Vn2',0,q4)
    take(326,'Va'); take(326,'Vn2')
    # 強弱: 印刷譜にあって、もとの版に無いもの
    def dy(b,V,t,k,old=None):
        for v in V.split(): F.dyn(b,R.uid[v],Q(t),k,old)
    for t in(0,1): dy(70,'Fg1 Fg2',t,'sf')
    dy(98,'Fl2',0,'p'); dy(142,'Ob1',q4,'p'); dy(145,'Cl1',q4,None,'p'); dy(145,'Fg2',q4,'p')
    dy(190,'Cb Va Vc',0,'sf'); dy(191,'Fl1 Fl2',1,'sf'); dy(192,'Hn3 Hn4',0,'p'); dy(206,'Fg1 Fg2',0,None,'sf'); dy(207,'Fg1 Fg2',0,'sf','sf')
    dy(223,'Tp2',Q(3,2),'f'); dy(224,'Cb',Q(3,2),'sf'); dy(225,'Cb',Q(3,2),'sf'); dy(231,'Va',Q(3,2),'sf'); dy(237,'Ob1 Ob2',Q(3,2),'sf'); dy(238,'Ob1 Ob2 Hn3 Hn4 Vn2',H,'sf')
    dy(274,'Cl1 Fl1',Q(5,4),'pp'); dy(297,'Va',1,'f'); dy(305,'Fg1 Fg2',0,'ff'); dy(329,'Cb',0,'sf'); dy(333,'Fg2',0,'sf'); dy(357,'Hn1',H,'p'); dy(362,'Hn3 Hn4',H,'sf'); dy(412,'Ob2',q4,'p'); dy(418,'Cl1 Cl2',1,'ff')
    # トリル: 付いている声部を印刷譜で決めた
    TR={147:'Fl2 Ob1 Cl1',149:'Fg1 Fg2 Vn1 Vn2 Va Vc',516:'Ob1',520:'Ob1 Cl1',522:'Fl1 Ob1 Fg1',524:'Fl1 Ob1 Cl1',526:'Fl1 Ob1 Cl1',544:'Tim'}
    for b,V in TR.items():
        for n in R.ev:
            if n.bar.no==b: n.trl=None
        for v in V.split():
            L=[n for n in g(R,b,v) if n.t-n.bar.t==(Q(3,2) if v=='Tim' else 1)]; assert L,(b,v)
            for n in L: n.trl=('tr',None)
        F.bars.add(b); F.n+=1
    for n in g(R,149,'Cb'): n.gr=[]
    for b in(147,149):
        for v in TR[b].split(): assert any(n.gr for n in g(R,b,v)),(b,v)
    # 刻みの細かさ: 付点四分音符に斜線で1拍ぶん = 1拍に6つ。326小節は32分音符
    for n in R.ev:
        if n.tr and n.d==1 and n.e.dots and n.bar.no!=188 or n.bar.no==50 and n.tr: n.tru=Q(1,6)
        if n.bar.no==326 and n.tr==2: n.tru=q8
    from nintie import ties
    ties(R,'''8Hn2@0 9Hn2@0 37Cl2@0 37Hn2@0 46Cl2@0 46Hn2@0 47Fl2@0 83Hn4@3/2 99Hn2@7/4 113Vn1@0 120Hn4@1/2 131Fl1@3/4 133Cb@3/2 133Cl1@3/2 133Hn3@3/2 133Hn4@3/2 133Vc@3/2 138Cl2@7/4 144Fg1@3/4 162Hn2@0 166Hn2@0 177Hn4@0
 185Fg1@3/2 187Ob2@0 188Tp1@1 188Tp2@1 189Tp1@1 189Tp2@1 194Cl1@1 194Cl2@1 194Fg1@1 194Fg2@1 203Hn4@3/2 203Ob2@0 206Fg1@1/2 206Fg2@1/2 312Hn1@3/4 312Hn2@3/4 321Hn3@0 321Hn4@0
 504Hn1@1/4 504Hn1@3/4 504Hn1@5/4 504Hn2@1/4 504Hn2@3/4 533Tp1@0 533Tp2@0''',
     '136Cl2@3/2 194Ob1@1 244Ob2@3/2 400Hn2@7/4 406Ob1@3/2 407Ob1@1/4 418Hn1@1 418Hn2@1 455Ob2@7/4 462Tim@1/4 462Tim@3/4 462Tim@5/4 462Tim@7/4 505Ob2@1')
    R.F=F; R.g=g; R.S2=S; return R
def written(k=1): # 印刷譜との重ね合わせ用（cmpp.py の MOD=ninfix1）
    R=apply()
    for n in R.ev: n.part=staff(n.v)
    return R
if __name__=='__main__':
    R=apply(True); S=R.S2; print('直した所',R.F.n,'小節',len(R.F.bars),'音',len(R.ev))
    # 長さの違い: 始まりと高さが同じなのに長さが違う音
    A={(n.bar.no,n.v,n.t-n.bar.t,n.m):n for n in R.ev}; Z={(n.bar.no,n.v,n.t-n.bar.t,n.m):n for n in S.ev}
    D=defaultdict(list); O=defaultdict(list)
    for k in sorted(set(A)&set(Z)):
        if A[k].d!=Z[k].d: D[k[:2]].append(f'{k[2]}:{A[k].d}/{Z[k].d}')
    print('長さの違い',len(D)); [print(' ',k,' '.join(x)) for k,x in D.items()]
    # 小節をはみ出す・声部の中で重なる音
    for b in R.B:
        for v in R.uid:
            L=R.g(R,b.no,v)
            for n in L:
                if n.t+n.d>b.t+b.len: print('はみ出し',b.no,v,n.t-b.t,n.d)
            on=sorted({n.t for n in L})
            for t,t2 in zip(on,on[1:]):
                x=max(n.t+n.d for n in L if n.t==t)
                if x>t2: O[b.no,v].append((str(t-b.t),str(x-t2)))
    print('重なり',{k:x for k,x in O.items()})
