# ホルスト 惑星「木星」: MuseScore で打ち直された総譜(IMSLP #757891, OpenScore, Douglas Robb, 2018, CC0)を読む
import os,sys; os.environ['BADOK']='1'
from pms import *
import pms
from ms2 import solve,build
import copy
pms.OLDHORN=False
PG=(77,116)
TR={'Picc':12,'Fl':0,'Ob':0,'CA':-7,'Cl':-2,'BCl':-14,'Fg':0,'Cfg':-12,'Hn':-7,'Tp':0,'Tb':0,'BTb':0,'TTu':-14,'Tu':0,'Tim':0,'Glk':24,'Tri':0,'Tamb':0,'Cym':0,'BD':0,'Ha':0,'Vn1':0,'Vn2':0,'Va':0,'Vc':0,'Cb':-12}
WD=[('picc','Picc'),('fl','Fl'),('ob','Ob'),('e. h','CA'),('english','CA'),('b. cl','BCl'),('bass cl','BCl'),('cl','Cl'),('bsn','Fg'),('bassoon','Fg'),('cbsn','Cfg'),('contrabassoon','Cfg'),('hn','Hn'),('horn','Hn'),('tpt','Tp'),('trumpet','Tp'),('t. tbn','Tb'),('tenor trom','Tb'),('b. tbn','BTb'),('bass trom','BTb'),('t. tba','TTu'),('tenor tuba','TTu'),('tba','Tu'),('tuba','Tu'),('timp','Tim'),('gl','Glk'),('tri','Tri'),('trgl','Tri'),('tamb','Tamb'),('cym','Cym'),('b. d','BD'),('bass dr','BD'),('vlns. ii','Vn2'),('violins ii','Vn2'),('vlns. i','Vn1'),('violins i','Vn1'),('vla','Va'),('viola','Va'),('vc','Vc'),('violonc','Vc'),('cb','Cb'),('contrabass','Cb')]
def movs(fn='ju_ms/a.pdf'):
    M=[s for s in read_ms(P+fn) if PG[0]<=s.page<=PG[1]]
    for s in M:
        o=[]; h=0
        for l in s.lab:
            w=l.lower().strip(); m=re.search(r'\b([1-6])\b',w)
            if w in('','harp 1','harp 2'): h+=1; k,n='Ha',h
            else: k=next(v for a,v in WD if w.startswith(a)); n=int(m[1]) if m else 1
            o.append(f'{k}.{n}')
        assert len(set(o))==len(o),(s.page,o); s.lab=o
    return M
def name(l): k=l.split('.')[0]; return k,TR[k]
def meter(n): return Q(3) if 108<=n<156 or 194<=n<234 or METER3<=n<METER4 else Q(2)
METER3,METER4=348,395
def fixbar(b):
    """決まった読み方では解けない小節（どれも印刷譜を見て決めた）"""
    S=b.S; ix={l:i for i,l in enumerate(S.lab)}; ev=lambda l:sorted([e for e in b.ev[ix[l]] if not e.small],key=lambda e:e.x); N=lambda l:[e for e in ev(l) if e.kind=='n']
    def put(l,o): b.out[ix[l]]=o; b.ev[ix[l]]=[e for e in b.ev[ix[l]] if e.kind!='n' or any(e is q[0] for q in o)]; b.bad=[i for i in b.bad if i!=ix[l]]; b.fix=[i for i in b.fix if i!=ix[l]]
    if b.no in(103,343):
        for l in('Tp.1','Tp.2')[:2 if b.no==103 else 1]: e=N(l); assert len(e)==2; put(l,[(e[0],Q(0),Q(1,2)),(e[1],Q(1,2),Q(1))])
    if 234<=b.no<=250: # 2つの音を速く行き来する
        for l in('Vn1.1','Vn2.1'):
            e=N(l)
            if len(e)==2 and all(q.k=='H2' for q in e):
                for q in e: q.alt=3
                put(l,[(e[0],Q(0),Q(2)),(e[1],Q(0),Q(2))])
    if 388<=b.no<=392:
        def one(l): # 隣の段の棒が玉に触れて二重に数えられた分をまとめる
            o=[]
            for e in sorted(N(l),key=lambda e:(e.x,e.b!=Q(1,8))):
                if not o or e.x-o[-1].x>4: o.append(e)
            return o
        # 弦の10連符: 3つの段の玉と棒が重なっているので、玉を横の位置でまとめ、上から第1・第2バイオリン・ビオラに分ける
        L3=('Vn1.1','Vn2.1','Va.1'); H=sorted({id(h):h for l in L3 for e in N(l) for h in e.h}.values(),key=lambda h:h.x); G_=[]; tpl=N('Vn1.1')[0]
        for h in H:
            if G_ and h.x-G_[-1][0].x<2: G_[-1].append(h)
            else: G_.append([h])
        t0=Q(1) if b.no==388 else Q(0); assert len(G_)==(3-t0)*10 and all(len(g)==3 for g in G_),(b.no,[len(g) for g in G_])
        for j,l in enumerate(L3):
            i=ix[l]; o=[]; R4=[e for e in ev(l) if e.kind=='r']
            for k,g in enumerate(G_): h=sorted(g,key=lambda h:-h.y)[j]; h.pos=round((h.y-S.S[i].b)/(S.sp/2)); q=copy.copy(tpl); q.x=q.sx=h.x; q.h=[h]; q.art=set(); o.append((q,t0+Q(k,10),Q(1,10)))
            b.ev[i]=R4+[q for q,_,_ in o]; put(l,o)
        if b.no>388: # 第2ピッコロの低い玉が、第1フルートの棒にくっついて読まれる
            i=ix['Picc.2']; st=S.S[i]; mv=[]; F=one('Fl.1')
            for e in N('Fl.1'):
                up=[h for h in e.h if h.y>S.S[ix['Fl.1']].t+7.5*S.sp]
                if up and len(up)<len(e.h):
                    e.h=[h for h in e.h if h not in up]
                    for h in up: h.pos=round((h.y-st.b)/(S.sp/2)); mv.append((h.x,h))
            P2=[(e.x,e) for e in N('Picc.2')]
            for x,h in mv:
                q=copy.copy(F[0]); q.x=q.sx=x; q.h=[h]; b.ev[i].append(q); P2.append((x,q))
            R4=[e.x for e in ev('Picc.2') if e.kind=='r']
            P2.sort(key=lambda z:z[0]); t0=Q(sum(1 for x in R4 if x<P2[0][0])); assert len(P2) in(8,16),(b.no,len(P2)); put('Picc.2',[(e,t0+Q(k,8),Q(1,8)) for k,(x,e) in enumerate(P2)])
            t=Q(0);o=[]
            for e in sorted(F+[e for e in ev('Fl.1') if e.kind=='r'],key=lambda e:e.x): o.append((e,t,e.b)); t+=e.b
            assert t==3,(b.no,t); put('Fl.1',o)
        for a,c in(('Ha.1','Ha.2'),('Ha.3','Ha.4')): # 2段にまたがる分散和音（16分は3連）
            if b.no==390 and a=='Ha.1': # チューバの玉がハープの棒にくっついて読まれる
                e=next(e for e in N(a) if e.b==1); i=ix['Tu.1']; h=min(e.h,key=lambda h:h.y); b.ev[ix[a]].remove(e); h.pos=round((h.y-S.S[i].b)/(S.sp/2)); q=copy.copy(e); q.h=[h]; b.ev[i].append(q)
                for z in N(a): z.h=[g for g in z.h if g is not h]
                T=N('Tu.1'); assert len(T)==4; put('Tu.1',[(z,t,d) for z,t,d in zip(T,(Q(0),Q(1,2),Q(1),Q(2)),(Q(1,2),Q(1,2),Q(1),Q(1)))])
            A=sorted([(e.x,l,e) for l in(a,c) for e in N(l)],key=lambda z:z[0]); t=Q(1) if b.no==388 else Q(0); o={a:[],c:[]}
            for x,l,e in A: d=Q(1,8) if e.b==Q(1,8) else Q(1,6); o[l].append((e,t,d)); t+=d
            assert t==3,(b.no,a,t)
            for l in o: put(l,o[l])
FIX=[fixbar]
def run(M):
    B,rep=build(M,'ms')
    for b in B:
        b.len=meter(b.no); solve(b)
        for f in FIX: f(b)
    return B,rep
pms.run=run
def load():
    """奏者の番号は、段の名前に書いてある番号に合わせる（1番 → 0）"""
    M=movs(); R=perform(M,name); R.M=M; o=lambda u:(u[0],int(str(R.U[u[0]][u[1]][1])[-1])-1)
    for n in R.ev: n.uid=o(n.uid)
    d=defaultdict(list)
    for k,v in R.dyn.items(): d[o(k)]+=v
    R.dyn=d; R.hair=[(o(h[0]),)+tuple(h[1:]) for h in R.hair]; R.prog=[(t,o(u),w) for t,u,w in R.prog]
    return R
if __name__=='__main__':
    M=movs()
    B,rep=run(M); print('小節',len(B),'未解決',sum(len(b.bad) for b in B),Counter(r[2] for r in rep),'位置',sum(len(b.fix) for b in B),'2声',sum(len(getattr(b,'two',[])) for b in B),'長さ',Counter(str(b.len) for b in B))
    print('拍子の小節',[ (b.no,b.page) for s in [0] for b in B if any(g.k in('3',) and M[b.sys].S[0].b-1<g.y<M[b.sys].S[0].t+1 and b.x0-3<g.x<b.x1 for g in M[b.sys].gl)])
    for b in B:
        for i in b.bad: print(b.no,'p',b.page,M[b.sys].lab[i],b.len,' '.join(f"{'~' if e.small else ''}{e.kind}{e.k}{'*' if getattr(e,'tr',0) else ''}:{getattr(e,'d','?')}@{e.x-b.x0:.0f}" for e in b.ev[i])[:200])
