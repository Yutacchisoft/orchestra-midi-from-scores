# くるみ割り: 打ち直した総譜の入力ちがいを、初版(IMSLP #03208)の印刷に合わせて直す。高さは五線の一番下の線を0とした段の数
from nut import *
import copy
class F:
    def __init__(s,R): s.R=R; s.log=[]
    def L(s,lab,b,t=None,pos=None): return [n for n in s.R.ev if n.bar.no==b and s.R.M[n.si].lab[n.i]==lab and (t is None or n.t-n.bar.t==Q(t)) and (pos is None or n.h.pos==pos)]
    def pitch(s,n,pos,acc):
        S=s.R.M[n.si]; c=[c for c in S.clef[n.i] if c[0]<n.h.x][-1]; l,o=letter(c,pos); return l,o,12*(o+1)+STP[l]+(AC[acc] if acc else dict((a,AC[k]) for a,k in S.key[n.i]).get(l,0))
    def mv(s,lab,b,old,new,acc=None,t=None,n_=None,why=''):
        A=s.L(lab,b,t,old); assert A and (n_ is None or len(A)==n_),('直す音が見つからない',lab,b,t,old,len(A)); seen={}
        for n in A:
            l,o,m=s.pitch(n,new,acc); n.m+=m-n.h.nom; h=copy.copy(n.h); h.w=n.h.w+m-n.h.nom; h.m=n.m; h.nom=m; h.pos=new; h.let=(l,o); n.h=h
        s.log.append((b,lab,len(A)))
    def add(s,lab,b,t,pos,new,acc=None):
        n=s.L(lab,b,t,pos)[0]; q=copy.copy(n); q.gr=[]; q.after=[]; q.tie=None; q.art=set(n.art); l,o,m=s.pitch(n,new,acc); q.m=n.m+m-n.h.nom; q.h=copy.copy(n.h); q.h.pos=new; q.h.nom=m; q.h.let=(l,o); q.h.y=n.h.y-1; s.R.ev.append(q); s.log.append((b,lab,'足す'))
    def rm(s,A): ids={id(n) for n in A}; s.R.ev=[n for n in s.R.ev if id(n) not in ids]; [setattr(n,'tie',None) for n in s.R.ev if n.tie is not None and id(n.tie) in ids]
def fixed(k):
    R=rd(k); f=F(R); mv=f.mv
    if k==1:
        for b in range(114,118): # 第2フルートは1オクターブ下
            for p in sorted({n.h.pos for n in f.L('Fl_2',b)}): 
                A=f.L('Fl_2',b,None,p); [setattr(n,'m',n.m-12) for n in A]
            f.log.append((b,'Fl_2','8度下'))
        mv('Hn_2',166,9,8); mv('Hn_2',167,9,7); mv('Fg_2',182,12,7); mv('Va_1',182,12,5); mv('Va_1',182,10,3)
    if k==2:
        A=f.L('Fg_2',7)+f.L('Fg_2',31); [setattr(n,'tie',None) for n in A]
        for b in(7,31): T=sorted({n.t-n.bar.t for n in f.L('Fg_2',b,None,9)}); mv('Fg_2',b,9,8,t=T[0]); mv('Fg_2',b,9,7,t=T[1])
        mv('Cl_2',40,7,5,t=1); mv('Cl_2',40,6,4,t=2) # 74小節のバストロンボーンは、初版だけソ。同じ形の7か所とファゴットはミなので、打ち直し版のミのまま
        for lab in sorted({R.M[n.si].lab[n.i] for n in R.ev if n.bar.no==25}): # 27小節の後ろ半分は紙の外にはみ出している。初版では25小節と同じ音
            if lab.split('_')[0] not in('Cl','Hn','Tp'): continue
            f.rm(f.L(lab,27)); d=R.B[26].t-R.B[24].t; Y=f.L(lab,25); i27=[i for i,l in enumerate(R.M[R.B[26].sys].lab) if l==lab][0]
            for n in Y: q=copy.copy(n); q.t=n.t+d; q.bar=R.B[26]; q.tie=None; q.si=R.B[26].sys; q.i=i27; R.ev.append(q)
            f.log.append((27,lab,'足す'))
    if k==3: [mv('Vn1_1',b,1,8,t=T) for b in(37,45) for T in sorted({n.t-n.bar.t for n in f.L('Vn1_1',b,None,1)})]
    if k==4:
        for b in(37,45): mv('Hn_34',b,6,3); mv('Hn_34',b,5,2,'#')
        for b in(81,82,83): p=f.L('Vc_1',b,1)[0].h.pos; mv('Vc_1',b,p+1,p,t=Q(3,2))
        mv('Vn2_1',24,2,0)
    if k==7:
        for b in(19,20,21):
            for T in sorted({n.t-n.bar.t for n in f.L('Fl_12',b)}):
                ps=sorted(n.h.pos for n in f.L('Fl_12',b,T)); 
                if len(ps)==2 and ps[1]-ps[0]==1: mv('Fl_12',b,ps[1],ps[0]-1,t=T,n_=1)
        for b in(29,37,64,72): mv('Fl_3',b,6,5)
        [setattr(n,'d',Q(1,2)) for n in f.L('Fl_12',37,1) if n.h.pos==min(q.h.pos for q in f.L('Fl_12',37,1))]; f.log.append((37,'Fl_12','長さ'))
        A=f.L('Va_1',8,Q(3,2)); assert A; [setattr(n,'t',n.bar.t+1) for n in A]; f.log.append((8,'Va_1','時刻'))
    if k==8:
        mv('Cl_12',245,6,5,t=2); mv('Cl_12',245,5,3,t=Q(5,2))
        for p in('Fl_1','Fl_2'): mv(p,245,4,3,t=2); mv(p,245,3,1,t=Q(5,2))
        mv('Cl_12',342,10,12); mv('Cl_12',342,8,10)
        for b in(145,161): mv('Fg_12',b,2,9)
        mv('Fl_2',350,15,13); mv('Fl_2',351,16,13); mv('Fl_2',351,17,14); mv('Ha_1',169,2,0)
        for b in(177,193): mv('Hn_34',b,0,-2,'#')
        mv('Hn_34',320,7,5,'#',t=2); mv('Hn_34',320,0,-2,'#',t=2); mv('Hn_34',321,7,5,'#',t=0); mv('Hn_34',321,0,-2,'#',t=0); mv('Hn_34',321,-1,3)
        f.rm(f.L('Hn_34',324,2)+f.L('Hn_34',325,0)); f.log.append((324,'Hn_34','消す'))
        for b in(85,137): mv('Va_1',b,9,8,t=0); mv('Va_1',b,2,1,t=0)
        mv('Va_1',273,9,8,t=0); f.add('Va_1',273,0,8,1)
        for p in('Vn1_1','Vn2_1'): mv(p,252,6,6)
    R.fixlog=f.log; return R
if __name__=='__main__':
    NN='C Cs D Eb E F Fs G Ab A Bb B'.split()
    for k in map(int,sys.argv[1:]): R=fixed(k); print(k,len(R.fixlog),R.fixlog)
