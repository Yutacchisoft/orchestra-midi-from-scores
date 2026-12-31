# 第九 第2楽章: もとの版(#929852)に、別の版(#929853)と違う所を印刷譜(#516486)で決めた結果を当てる
import sys
from ninarbk import *
from nintie import ties
EYE={1:'''58Va 59Va 60Va 61Va 62Va 63Va 88Fl2 312Cl2 312Fg2 335Fl2 346Tim 352Tim 403Tim 507Cl1 507Cl2 613Va 619Va 638Fl2 653Ob1 654Ob1 673Cl1
 849Hn4 857Va 858Cl2 858Fg2 858Va 859Va 889Fl2 892Tim 896Cb 898Tim 936Tim 937Tim''',
 2:'''48Fg2 64Fl1 69Cl1 71Cl1 144Hn1 144Hn2 146Hn2 147Hn1 147Hn2 147Hn4 212Va 310Va 316Fg1 317Va 324Hn1 324Hn2 489Fg1 516BTb 526Va 526Vc 638Ob2 663Vn2 664Vn2 701Ob1 716Cb 716Vc 777Ob2 778Ob2
 857Vn1 858Vn1 859Vn1 875Tp 925Va'''}
def custom():
    return {(496,'BTb'):[(Q(0),Q(1),[mm('F#3')],()),(Q(2),Q(1),[mm('D3')],()),(Q(3),Q(1),[mm('C3')],())],(350,'Cb'):[(Q(0),Q(1),[mm('C1')],())],
     (71,'Va'):[(Q(0),Q(1),[mm('G3'),mm('F4'),mm('D5')],())]}
def apply():
    X=Arb(2,'ninver2.json',EYE,custom()); more(X); dyns(X); R=X.R; R.X=X
    ties(R,'307Cl2@0 307Ob2@0 310Hn1@0 316Fg2@0 427Cl2@0 427Ob2@0 488Fg1@2 489Fg1@3 515BTb@0 663Vn2@0 663Vn2@2 664Vn2@0:55 857Fg1@0 869Ob1@0 924Va@2','637Ob2@0 856Fg1@0'); return R
def more(X):
    R=X.R
    for v in('Hn3','Hn4'): # 108小節の2つ目の音: 2つの版ともソ。印刷譜はくり返し(654小節)と同じレ
        for n in X.g(R,108,v):
            if n.t-n.bar.t==1: X.F.setm(n,mm('C4'))
    X.F.bars.add(108); X.F.n+=1
    for n in X.g(R,452,'Ob2'): X.F.setm(n,mm('F#5' if n.t==n.bar.t else 'E5')) # 2つの版ともレ・ド♯。印刷譜は451小節から続けて第1オーボエと同じ音
    X.F.bars.add(452); X.F.n+=1
    X.dur(84,'Va',2,1); X.dur(161,'Vc Cb',2,1)
    for b in(198,201,204,208): X.dur(b,'Tim',2,1)
    for b in(117,118,663,664): # 同じ高さの四分音符と付点二分音符が重なっている所は長いほうだけ
        L=X.g(R,b,'Vn2'); k={id(n) for n in L if any(m is not n and m.t==n.t and m.m==n.m and m.d>n.d for m in L)}; R.ev=[n for n in R.ev if id(n) not in k]
def dyns(X): # 強弱: 印刷譜にあって、もとの版に無いもの・違うもの
    for b,V,t,k in((62,'Tp1 Tp2',0,'f'),(143,'Hn1',0,'pp'),(145,'Hn4',0,'pp'),(183,'Fg2',2,'p'),(234,'Fg1',1,'pp'),(238,'Vn2',0,'pp'),(249,'Hn3 Hn4',0,'pp'),(251,'Hn3 Hn4',0,'pp'),(295,'Cb',0,'f'),(306,'Fg2 Hn2',0,'p'),
        (367,'Hn1 Hn2',0,'f'),(375,'Vn1',0,'f'),(388,'Vn2',0,'pp'),(677,'Hn1 Hn2',0,'f'),(718,'Fl1 Ob1 Ob2 Cl1 Cl2',0,'f'),(730,'Fg2',0,'p'),(769,'Hn1 Hn2',0,'pp'),(852,'Fg2',0,'p'),(854,'Ob1 Cl1 Fg1',0,'p'),
        (913,'Vn1',0,'f'),(920,'Cb',0,'f'),(940,'Vn1 Vn2 Va Vc Cb',0,'f'),(948,'Cl1 Fg1 Hn1 Hn2',0,'pp')): X.dy(b,V,t,k)
    X.dy(486,'Cl1 Fg1 Fg2 Hn2 Ob1',2,'p','fp')
    X.dy(531,'BTb Tb Va Vc Vn1 Vn2',0,'f','ff')
def written(k=2):
    R=apply()
    for n in R.ev: n.part=staff(n.v)
    return R
if __name__=='__main__':
    R=apply(); X=R.X; print('直した所',X.F.n,'小節',len(X.F.bars),'音',len(R.ev)); X.durdiff(); X.check()
    D=defaultdict(dict); N=['C','Db','D','Eb','E','F','Gb','G','Ab','A','Bb','B']; nm=lambda m:N[m%12]+str(m//12-1)
    for n in R.ev: D[n.bar.no,n.v][n.t-n.bar.t,n.m]=n.d
    f=lambda x:' '.join(f'{t}:{nm(m)}' for t,m in sorted(x))
    for b in range(1,388): # くり返して書いてある部分どうしの違い
        for v in R.uid:
            x,y=D.get((b,v),{}),D.get((b+546,v),{})
            if x!=y: print(b,b+546,v,'|',f(set(x)-set(y)),'|',f(set(y)-set(x)),'' if set(x)!=set(y) else '長さ')
