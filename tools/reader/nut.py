# チャイコフスキー 組曲「くるみ割り人形」: LilyPond で打ち直された総譜(IMSLP #263374, Daniel Rosen)を読む
import os,sys; os.environ['BADOK']='1'
from pms import *
import pms
P=os.environ.get('SCORE_DIR',P.rstrip('/')).rstrip('/')+'/'
START={1:1,22:2,46:3,53:4,63:5,70:6,76:7,85:8}
_m={}
def movs():
    if not _m:
        k=0
        for s in read_ms(P+'dl_nut/s.pdf'):
            if s.ui==0: k=START.get(s.page,k)
            _m.setdefault(k,[]).append(s)
    return _m
STR6='Vn1_1 Vn1_2 Vn2_1 Vn2_2 Va_1 Va_2'.split()
def canon(k,l,s):
    w=re.sub(r'\s+',' ',l).replace('.','').strip(); m=re.findall(r'\b(I{1,3}|IV)\b',w); m=[x for x in m]; n=''.join({'I':'1','II':'2','III':'3','IV':'4'}[x] for x in m)
    lo=w.lower()
    if w.startswith('ClarinetIinB'): return 'Cl_1'
    if w.startswith('ClarinetIIinB'): return 'Cl_2'
    for a,p in (('bassclar','BCl'),('bass cl','BCl'),('bass tb','BTb'),('bass trom','BTb'),('bassoon','Fg'),('bsn','Fg'),('english','CA'),('eng','CA'),('fl','Fl'),('picc','Picc'),('ob','Ob'),('cl','Cl'),('ho','Hn'),('hn','Hn'),('cor','Hn'),('tpt','Tp'),('trump','Tp'),('ten','Tb'),('cym','Cym'),('triang','Tri'),('tamb','Tam'),('timp','Tim'),('glock','Glk'),('violin','Vn'),('vln','Vn'),('viola','Va'),('vla','Va'),('cell','Vc'),('contra','Cb'),('cb','Cb')):
        if lo.startswith(a):
            if p=='Vn': return 'Vn'+n[0]+'_1'
            return p+'_'+(n if p in('Fl','Ob','Cl','Fg','Hn') else '1')
    raise SystemExit(('段',k,l))
def names(k,s):
    L=s.lab; n=len(L)
    if k==1:
        q=[canon(k,l,s) for l in L if l and 'divisi' not in l and not l.startswith('Vln')]; m=n-len(q)
        return q+{6:STR6,2:STR6[:2],4:STR6[2:],5:['Vn1_1','Vn1_2','Vn2_1','Va_1','Va_2']}[m]
    o=[];j=0
    for l in L:
        if l in('','(or Piano)'): j+=1; o.append(('Cel_' if k==3 else 'Ha_')+str(j))
        else: o.append(canon(k,l,s))
    return o
def trans(k):
    T=dict(Fl=0,Picc=12,Ob=0,CA=-7,Cl=-2 if k in(1,5,6) else -3,BCl=-14,Fg=0,Hn=-7,Tp=-3,Tb=0,BTb=0,Tim=0,Cel=12,Ha=0,Glk=12,Cb=-12)
    return lambda l:(l.split('_')[0],T.get(l.split('_')[0],0))
LEN={1:Q(2),2:Q(4),3:Q(2),4:Q(2),5:Q(3,2),6:Q(4),7:Q(2),8:Q(3)}; CADENZA={} # 拍子。CADENZA=拍子どおりでない小節
def g(*a): # 長さの分数と個数の並び
    o=[]
    for x in a: o+= [Q(x[0])]*x[1] if isinstance(x,tuple) else [Q(x)]
    return o
TR=g(('1/2',2),('1/3',3),('1/2',4)); S4=('1/4',4); W=('1/16',8)
GRID={(3,21):g(S4,S4),(3,25):g(S4,S4),(3,22):g(('1/4',6),'1/2'),(3,26):g(('1/4',6),'1/2'),(3,29):g(('1/4',6),'1/2'),(3,30):g(('1/4',6),'1/2'),(3,31):g(S4,S4),(3,32):g(S4,'1/2',W),(3,33):g(W,W,W,W),(3,34):g(W,W,W,W),
 (3,35):g(('1/12',6),W,('1/12',6),W),(3,36):g(W,W,W,'1/2'),(8,3):g(S4,S4,('1/6',6)),(8,4):g(S4,S4,('1/6',6)),(8,7):g(S4,S4,('1/8',4),('1/6',3)),(8,8):g(S4,S4,('1/8',4),('1/6',3)),(8,19):g(S4,S4,S4),(8,21):g(S4,S4,S4),(8,27):g(S4,S4,S4),(8,28):g(S4,S4,('1/12',12)),(8,29):g('1/2','1/2',1,1),(8,157):g('1/2','1/2',1,1)}
ONE={(2,17,'Tp_1'):TR,(4,56,'Fl_23'):g(('1/2',3),('1/6',3)),(7,9,'Fl_12'):g(S4,S4),(7,33,'Fl_12'):g(S4,S4),(7,68,'Fl_12'):g(S4,S4),(7,34,'Fl_12'):g(S4,'1/2',('1/8',4)),(7,69,'Fl_12'):g(S4,'1/2',('1/8',4))}
for _b in(49,51,57,59,73,75,81,83): ONE[2,_b,'BTb_1']=TR
for _b in(85,137,273): ONE[8,_b,'Vn2_1']=ONE[8,_b,'Va_1']=g(('1/2',6))
for _b in(86,274): ONE[8,_b,'Tb_1']=[Q(3)]
def bycol(b,I,G,tol,tag): # 音符を左から列にまとめ、列ごとの長さを決まった並びで割り当てる
    L=sorted([(e.x,i,e) for i in I for e in b.ev[i] if not e.small and not(e.kind=='r' and e.k=='R1')],key=lambda z:z[0]); C=[]
    for x,i,e in L:
        if C and x-C[-1][0][0]<tol*b.S.sp: C[-1].append((x,i,e))
        else: C.append([(x,i,e)])
    if len(C)!=len(G): print('列の数',tag,len(C),len(G),[round(c[0][0]) for c in C]); return
    t=Q(0); o={i:[] for i in I}
    for c,d in zip(C,G):
        for x,i,e in c: e.d=d; o[i].append((e,t,d))
        t+=d
    assert t==b.len,(tag,t,b.len)
    for i in I:
        b.out[i]=o[i]
        if i in b.bad: b.bad.remove(i)
def grids(k,B,M):
    for b in B:
        lab=M[b.sys].lab
        if (k,b.no) in GRID: bycol(b,[i for i,l in enumerate(lab) if l[:3] in('Cel','Ha_')],GRID[k,b.no],{(8,4):.6,(8,8):.6,(8,19):1.7,(8,21):1.7}.get((k,b.no),.9),(k,b.no))
        for i,l in enumerate(lab):
            if (k,b.no,l) in ONE: bycol(b,[i],ONE[k,b.no,l],1.6,(k,b.no,l))
def run3(M):
    k=next(k for k,m in movs().items() if m is M); B,rep=build(M,'ms')
    for s in M: s.kch=[[] for _ in s.S] # 8曲とも途中で調号は変わらない（ナチュラルの並びを調号の変化と読みちがえるのを防ぐ）
    for b in B: b.len=CADENZA.get((k,b.no),LEN[k]); solve(b)
    grids(k,B,M)
    return B,[r for r in rep if r[2]!='点']
pms.run=run=run3
def load(k):
    M=movs()[k]
    for s in M:
        if not getattr(s,'done',0):
            s.lab=names(k,s); s.done=1
            if s.page==27: s.bars.append(s.x1); s.bl.append(s.x1) # 小節が紙の外へはみ出している
    return M
def cross(R): # ハープとチェレスタの、2つの段にまたがる和音: 玉をいちばん近い段の音として読み直す
    c_=0
    for n in R.ev:
        if n.part not in('Ha','Cel'): continue
        s=R.M[n.si]; a=[i for i,l in enumerate(s.lab) if l.split('_')[0]==n.part]; h=n.h; hs=s.sp/2; q=(h.y-s.S[n.i].b)/hs
        if abs(q-h.pos)<1.2 and -10<=h.pos<=18: continue
        i=min(a,key=lambda i:max(s.S[i].b-h.y,h.y-s.S[i].t)); pos=round((h.y-s.S[i].b)/hs); cl=[c for c in s.clef[i] if c[0]<h.x][-1]; l,o=letter(cl,pos)
        ks=s.key[i]
        for bx,nk in s.kch[i]:
            if bx<=n.bar.x0+1: ks=nk
        m=12*(o+1)+STP[l]+(AC[h.acc] if h.acc else dict((x,AC[y]) for x,y in ks).get(l,0))+(12 if n.part=='Cel' else 0); n.m=h.m=m; h.pos=pos; h.let=(l,o); c_+=1
    R.log['またがる玉']=c_
def rd(k):
    R=perform(load(k),trans(k)); R.M=load(k); cross(R); return R
if __name__=='__main__' and sys.argv[1:2]==['rng']:
    for k in map(int,sys.argv[2:]):
        R=rd(k); r=defaultdict(list)
        for n in R.ev: r[n.part].append(n.m)
        print('==',k,'小節',len(R.B),'音',len(R.ev),{p:(min(v),max(v),len(v)) for p,v in r.items()}); print('  ',dict(R.log)); print('   反復',R.rep,'フェルマータ',sorted({str(t) for t,_,_ in R.fer})); print('   言葉',sorted({(float(t),w) for t,w,y in R.words if len(w)>2 and not re.match(r'(pizz|arco|cresc|dim|\d)',w)})[:60]); print('   音色',R.prog)
if __name__=='__main__' and sys.argv[1:2]==['sol']:
    for k in map(int,sys.argv[2:]):
        M=load(k); B,rep=run(M); print('==',k,'小節',len(B),'反復',rep,'長さ',Counter(str(b.len) for b in B),'解けない',sum(len(b.bad) for b in B))
        for b in B:
            for i in b.bad: print(' ',b.no,'p',b.page,M[b.sys].lab[i],b.len,' '.join(f"{e.kind}{e.k}{'*' if getattr(e,'small',0) else ''}:{getattr(e,'d','?')}" for e in b.ev[i])[:230])
if __name__=='__main__' and sys.argv[1:]==['lab']:
    for k,M in movs().items():
        d={}
        for s in M: d.setdefault(tuple(s.lab),[]).append(f'{s.page}.{s.ui}')
        print('==',k)
        for l,p in d.items(): print(len(l),p,' | '.join(l))
