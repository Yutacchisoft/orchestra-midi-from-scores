# 第九 第4楽章: もとの版(#929852)に、別の版(#929853)と違う所を印刷譜(#516486)で決めた結果(ninver4.json)を当てる
import sys
from ninarbk import *
from nintie import ties
def L(s): return [(Q(t),Q(d),[mm(x) for x in p.split('+')],'') for t,d,p in (w.split(':') for w in s.split())]
# 2つの版とも印刷譜と違う所
CUS={(31,'Cl2'):'0:1:A3 1:1:E4',(255,'Cl1'):'0:1:Gb5 1:1:E5 2:1:A4 3:1/2:B4 7/2:1/2:G4',(411,'Tp2'):'3/2:1:F4 5/2:1/2:F4',(419,'Fg2'):'0:3/2:Eb3 3/2:1:E3',(422,'Tp2'):'0:1:F4 3/2:1:F4 5/2:1/2:F4',(832,'Fg1'):'0:1:B3 1:1:G3 2:3/2:G3 7/2:1/2:G3',(833,'Fg1'):'0:1:G3 1:1:E3 2:1:E4',(832,'Fg2'):'0:1:B2 1:1:G2 2:3/2:G2 7/2:1/2:G2',(833,'Fg2'):'0:1:G2 1:1:E2 2:1:E3'}
# 2つの版で違うつなぎ（タイ）を印刷譜で決めたもの。ON はつなぐ、OFF はつながない
ON='''317Cl1@3 317Cl2@3 317Fl1@3 317Fl2@3 383Hn3@3/2 383Hn4@3/2 421Cl1@3/2 421Cl2@3/2 518Fg2@3/2 519Fg2@3/2 624Fg1@2 624Fg2@2 624Vc@11/2 632Fg2@4 633Fg2@0
 673Fl1@5 673Fl2@5 673Ob1@5 673Ob2@5 722Hn2@3 728Tp1@0 728Tp2@0 756Hn1@3 756Hn2@3 868Tp1@0 868Tp2@0 939Tp2@0'''
OFF='''175Cl2@2 175Fg2@2 175Fl2@2 175Ob2@2 183Cl2@2 183Fg2@2 183Fl2@2 183Ob2@2 207Hn2@2 267Hn2@0 765Tim@3 765Va@0 765Vn2@0 879Hn2@2 879Hn4@2'''
W_='Picc Fl1 Fl2 Ob1 Ob2 Cl1 Cl2 Fg1 Fg2'; ST='Vn1 Vn2 Va Vc'; CHO='S A T1 Bs'; H=Q(3,2)
# 強弱の記号を印刷譜のとおりにする: 小節,声部,拍,記号,置きかえる記号（記号が None なら外す）
DY=[(89,'Hn1 Hn2 Tim',1,'f',None),(89,'Cb',1,'sf',None),(92,'Hn1 Hn2 Tim',0,'ff',None),(93,'Cb',0,'p',None),(103,'Vc',0,None,'sf'),(105,'Cb',0,'p',None),(105,'Vc',0,'p','fp'),(113,'Cb',0,'p',None),(113,'Vc',0,'p','fp'),
 (118,'Fg1',0,None,'fp'),(125,'Fg1',0,None,'fp'),(129,'Cb Va Vc Fg1',0,'p','fp'),(137,'Cb',0,'p',None),(137,'Fg1 Va Vc',0,'p','fp'),(147,'Fg1',0,None,'fp'),(153,'Cb Va Vc Vn1 Vn2',0,'p','fp'),
 (291,'Vn1 Vn2 Cb Va Vc',1,'mf','ff'),(313,'Va',3,'f',None),(314,'Vn1 Vn2',1,'f',None),(314,'Va Vc',0,'f',None),(320,'Bs',2,'sf',None),
 (402,W_.replace('Fl1 Fl2 ','')+' Hn3 Hn4 BD Cym Tri',0,'mf',None),(407,ST,0,'mf',None),(412,W_.replace('Fl1 Fl2 ','')+' Hn3 Hn4 BD Cym Tri',0,'f',None),(416,ST,H,'f',None),(416,'Cb',H,'f','mf'),(442,'Vn2',0,None,'sf'),
 (532,'Hn1 Hn2',0,'p',None),(609,'S',0,'sf','f'),(665,'A',3,'f',None),(685,'Tp1',0,'f',None),(715,'Vn1',3,'sf',None),(719,'Fl1 Fl2 Ob1 Ob2',3,'f',None),(721,'Vc',3,'f',None),(722,'Vc',0,'f',None),
 (723,'Fg1',3,'f',None),(725,'Fg1',0,'f',None),(725,'Fg1',3,'f',None),(726,'Fg1',0,'f',None),(726,'Fg1',3,'f',None),(729,'BTb',0,'f',None),(729,'BTb',3,'f',None),(741,'Fg1',1,'p',None),(750,'Cb Vc',0,'f',None),(752,'Cb Vc',0,'p','p'),
 (780,'Fg1',0,'pp',None),(785,'Cb Vc',0,'pp',None),(838,'sS sA sT sBs',0,'mf',None)]
# だんだん強く(1)・弱く(-1)の足りない所: 声部,始まりの小節,拍,終わりの小節,拍,向き
HA=[('Cb',104,1,105,0,1),('Cb',112,1,113,0,1),('Cb',128,1,129,0,1),('Cb',136,1,137,0,1),('sBs',255,2,255,3,-1),('Fg1',741,1,744,5,1)]+[(v,*x) for v in('sS','sA','sT','sBs') for x in((836,2,838,0,1),(843,1,844,1,1),(844,1,845,0,-1))]
# 短く切る点を、別の版（＝印刷譜）のとおりにする所
ST2='2Tp1 2Tp2 19Tp1 19Tp2 49Fg1 49Fg2 202Cfg 325Vn2 395Hn3 395Hn4 396Hn3 396Hn4 408Vn2 422Cl1 422Cl2 422Hn3 422Hn4 422Ob1 422Ob2 422Picc 434Vn2 605Fg1 605Fg2 607Cb 607Vc 607Cfg 610Vn1 611Cb 611Cfg 611Vc 631Cl1 631Cl2 631Fg1 631Fg2 631Va 631Vc 889Cb 889Fl1 889Fl2 889Picc 889Vc 889Vn1 889Vn2'
def marks(X):
    R,S=X.R,X.S; at=lambda b,t:R.B[b-1].t+Q(t)
    for b,V,t,k,old in DY: X.dy(b,V,t,k,old)
    solo={R.uid[v] for v in('sS','sA','sT','sBs')}; n=len(R.hair)
    R.hair=[h for h in R.hair if not(h[0] in solo and at(836,0)<=h[1]<at(846,0))]; assert len(R.hair)<n
    for v,b,t,b2,t2,d in HA: R.hair.append((R.uid[v],at(b,t),at(b2,t2),d))
    for w in ST2.split():
        b,v=re.match(r'(\d+)(\w+)$',w).groups(); b=int(b); o={(n.t-n.bar.t,n.m):n.art for n in X.g(S,b,v)}
        for n in X.g(R,b,v):
            q=o.get((n.t-n.bar.t,n.m))
            if q is not None: n.art=(set(n.art)-{'st'})|({'st'}&set(q))
def apply():
    X=Arb(4,'ninver4.json',{},{q:L(s) for q,s in CUS.items()}); R=X.R; S=X.S
    X.dur(507,'Cl1 Cl2',Q(3,2),1); X.retie()
    # 836小節の独唱: 2通りの歌い方が重ねて印刷されている。長い音のほうを外して、つないだ細かい音のほうにする
    k={id(n) for n in R.ev if n.bar.no==836 and n.v in('sS','sA','sT','sBs') and n.t-n.bar.t==1 and n.d==1}; assert len(k)==4; R.ev=[n for n in R.ev if id(n) not in k]
    for v in('sS','sA','sT','sBs'):
        a,=[n for n in X.g(R,836,v) if n.t==n.bar.t]; a.tie=next(n for n in X.g(R,836,v) if n.t==a.t+1 and n.m==a.m)
    for n in X.g(R,815,'S'): # 飾りの音の3つめは嬰ニ
        if n.gr: assert n.gr[2][1]==(74,); n.gr[2]=(n.gr[2][0],(75,))
    ties(R,ON,OFF); marks(X); R.X=X; return R
def written(k=4):
    from nin4 import staff4
    R=apply(); N=os.environ['LAYN'].split(',')
    for n in R.ev: n.part=staff4(n.v,N)
    return R
if __name__=='__main__':
    R=apply(); X=R.X; print('直した所',X.F.n,'小節',len(X.F.bars),'音',len(R.ev)); print(len(X.tied[1]),X.tied[0]); X.durdiff(); X.check()
    f=lambda R:{(n.bar.no,n.v,n.t-n.bar.t,n.m):(n.tie is not None,tuple(tuple(sorted(g[1])) for g in n.gr),n.trl) for n in R.ev}; a,b=f(R),f(X.S)
    z=[(q,a.get(q),b.get(q)) for q in sorted(set(a)|set(b)) if a.get(q)!=b.get(q)]; W=json.load(open(os.path.join(HERE,'ninver4.json')))
    z=[x for x in z if f'{x[0][0]} {x[0][1]}' not in W or W[f'{x[0][0]} {x[0][1]}']==2]; print('残る違い',len(z)); [print('  ',*x[0],x[1],x[2]) for x in z]
