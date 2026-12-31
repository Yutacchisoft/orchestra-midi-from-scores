# 天国と地獄 序曲: orp_src.py（書き起こし）-> 演奏データ。 orpplay.py 出力ファイル
import json,zlib,sys,re
from collections import Counter
from fractions import Fraction as Q
from orpp import parse
U=480 # 16分音符1つ
VEL=dict(pp=52,p=62,f=87,ff=100)
BAL=dict(Fl=-5,Ob=-6,Cl=-7,Fg=-3,Hn=-1,Tp=-1,Tb=1,Tim=-4,Dr=-8,Ha=0,So=6,Vn1=-1,Vn2=-4,Va=-2,Vc=0,Cb=-1)
# 演奏する順番（くり返しと1番・2番カッコ）
SEQ=list(range(0,190))+list(range(182,188))+[190,191]+list(range(192,200))+list(range(192,199))+list(range(200,224))+list(range(208,223))+list(range(224,263))+list(range(247,261))+list(range(263,275))+list(range(271,292))
# 打楽器。初版の総譜にはトライアングルの4小節（174〜177）だけがあり、残りはパート譜（IMSLP #50054、ad lib.）による。S=小太鼓 s=前打音つき R=連打 B=大太鼓 b=大太鼓の連打 T=トライアングル
def perc():
    D={}
    def add(bars,t):
        for b in bars:
            x=Q(0)
            for w in t.split():
                if w=='|': x=Q(0); continue
                g=re.fullmatch(r'([SsRBbTr])([\d.]+)',w); d=Q(g[2])
                if g[1]!='r': D.setdefault(b,[]).append((x,d,g[1]))
                x+=d
    r=range
    add(r(17,21),'T4'); add([25],'r8 R8 | r8 B8'); add([26,28],'R16 | B4'); add([27,29],'R16 | r8 B4 B4'); add([30],'R16 | B4 B4 B4 B4'); add([31],'R16 | B4'); add([32],'S4')
    add(r(99,107),'R8'); add([99,101,103],'B4'); add([105],'B8'); add([106],'B4 B4'); add([107],'S2 | B2')
    add([133,137,141],'r6 S2 S2 S2 | r6 B2 B2 B2'); add([134,138],'S4 | B4'); add([142],'R12 | B4'); add(r(143,147),'R12'); add([147,148],'r2 S2 S2 r2 S2 S2 | B6 B6'); add([149],'S2 | B2')
    add(r(151,157),'R12 | B12'); add([157],'R6 | B6')
    add(r(174,178),'r4 T4'); add([179],'T4'); add([180,181],'T4 T4'); add([182,183,185,186,187,189,191,225,226,228,229,230,233,234,236],'T2'); add([184,188,190,227,231,232,235],'T2 r2 T2')
    add([194,198],'S2 S2 S2 S2 | B4 B4'); add([195,199],'S2 S2 R4 | B4 B4'); add(r(200,204),'R8 | B4 B4'); add([204],'S4 | B4')
    add(list(r(208,223))+list(r(247,263)),'r2 s2 r2 s2 | B2 r2 B2'); add([223],'S2 | B2'); add([224],'S2 r2 S2 | B2 r2 B2')
    add(r(241,244),'R8 | B4'); add(r(244,247),'R8 | B4 B4'); add(r(263,271),'R8 | B4 B4'); add(r(271,275),'S4 S4 | B4 B4'); add([275],'R8 | B4'); add(r(276,283),'R8')
    add([283,284],'S3 S1 S3 S1 | B4 B4'); add(r(285,289),'S4 | B4'); add([289,290],'R8 | b8'); add([291],'S4 | B4')
    return D
PDY={17:'f',25:'f',30:'f',99:'f',133:'f',142:'f',151:'ff',174:'p',182:'p',194:'f',200:'f',208:'f',225:'p',241:'p',247:'ff',275:'ff'}
PCR={241:6} # だんだん強く
# 速さ（四分音符=4単位 が1分間にいくつか）
TEMPO={0:138,33:126,34:112,35:104,36:104,37:80,46:74,47:62,48:56,59:53,61:58,72:55,74:55,78:47,79:56,80:152,106:140,107:112,108:104,109:112,110:86,116:80,117:70,118:86,128:77,129:58,130:126,149:112,150:88,151:84,156:78,157:60,158:84,163:80,164:66,165:60,166:152,182:160,275:164,289:152}
# のばす所 (小節,そこから,どこまで,何倍ゆっくり)
HOLD=[(35,4*0+0,8,1.7),(35,17,23,1.4),(35,32,38,1.4),(35,44,56,1.3),(36,0,8,1.5),(36,28,34,1.4),(36,44,56,1.4),(36,58,70,1.3),(47,6,12,1.3),(60,0,8,1.0),(60,12,16,1.5),(73,8,12,1.7),(79,19,24,2.2),(107,0,8,1.5),(107,15,24,1.4),(108,0,8,1.4),(108,16,24,1.4),(109,0,8,1.2),(109,26,34,1.6),(109,50,70,.72),(109,70,78,.9),(109,78,90,1.5),(117,8,12,1.8),(129,8,10,1.2),(129,10,Q(23,2),2.2),(150,8,12,1.3),(157,6,10,1.2),(157,10,12,2.2),(165,0,12,1.3),(291,0,8,1.6)]
# トリルの相手（半音いくつ上か）
TR={(35,'Cl1'):2,(36,'Cl1'):1,(73,'Cl1'):1,(108,'Vs'):1}
def inst(nm):
    for a,b in (('Fl',['Fl']),('Ob',['Ob']),('Cl',['Cl']),('Fg',['Fg']),('Ha',['Ha']),('Hb',['Ha']),('H',['Hn']),('Tp',['Tp']),('Tb',['Tb']),('Pk',['Tim']),('Vn1',['Vn1']),('Vn2',['Vn2']),('Vs',['So']),('Va',['Va']),('Vc',['Vc']),('Bs',['Vc','Cb']),('Cb',['Cb'])):
        if nm.startswith(a): return b
def table():
    """小節番号 -> [(段名,同じ段の主な名,音,印)], 小節の長さ"""
    M={}; L={}
    for pg,n0,bl,rows in parse():
        for i,l in enumerate(bl):
            L[n0+i]=l; M[n0+i]=[(nm,row[0][0],vs[i][1],vs[i][2]) for row in rows for nm,vs in row]
    return M,L
def marks(M,T):
    """段名 -> [(時刻,印)]  声部（&）は主な段の印も受けつぐ"""
    D={}
    for k,b in enumerate(SEQ):
        for nm,main,N,d in M[b]:
            for x,w in d: D.setdefault(nm,[]).append((T[k]+x,w)) if nm!=main else [D.setdefault(q,[]).append((T[k]+x,w)) for q in {nm}|{a for a,c,_,_ in M[b] if c==main and not any(u in VEL for _,u in next(z for n2,_,_,z in M[b] if n2==a))}]
    return D
def fam(nm): return {'Ob1':'Ob','Ob2':'Ob','Cl1':'Cl','Cl2':'Cl','Vn1a':'Vn1','Vn1b':'Vn1','Vn2a':'Vn2','Vn2b':'Vn2','Va1':'Va','Va2':'Va'}.get(nm,nm)
def lerp(r,t): return r[1]+(r[3]-r[1])*float(min(1,max(0,Q(t-r[0])/r[2])))
def curve(L):
    """印のならび -> 時刻ごとの強さを返す関数"""
    P=[(Q(-1),66.,None)] # (始まり, 強さ, 変化(長さ,行き先))
    L=sorted(set(L),key=lambda z:(z[0],z[1] in('<','>','<>','cresc')))
    def at(t):
        c=[p for p in P if p[0]<=t][-1]; return c[1] if not c[2] else lerp((c[0],c[1],c[2][0],c[2][1]),t)
    for i,(t,w) in enumerate(L):
        nx=next(((a,u) for a,u in L[i+1:] if a>t and u in list(VEL)+['cresc','<','>','<>']),None)
        if w in VEL: P.append((t,float(VEL[w]),None))
        elif w=='solo': P.append((t,max(80.,at(t)),None))
        elif w in('cresc','<','>'):
            b=at(t); up=w!='>'; ln=min(nx[0]-t,Q(64 if w=='cresc' else 16)) if nx else Q(12); tg=VEL[nx[1]] if nx and nx[1] in VEL and nx[0]-t<=64 and (VEL[nx[1]]>b)==up else b+(18 if w=='cresc' else 9 if up else -9); P.append((t,b,(max(ln,Q(1)),max(38.,min(104.,tg)))))
        elif w=='<>':
            b=at(t); P+=[(t,b,(Q(6),b+16)),(t+6,b+16,(Q(6),b)),(t+12,b,None)]
        P.sort(key=lambda p:p[0])
    return at
def build():
    M,L=table(); T=[]; x=Q(0)
    for b in SEQ: T.append(x); x+=L[b]
    end=x; D={}
    for q,l in marks(M,T).items(): D.setdefault(q,[]).extend(l)
    # 段の名前が途中で変わる（Ob -> Ob1 など）ので、同じ楽器の強弱をつなぐ
    F={}
    for q,l in D.items(): F.setdefault(fam(q),[]).extend(l)
    for q in list(D): D[q]=sorted(D[q]+[z for z in F[fam(q)] if not any(abs(z[0]-y[0])<16 for y in D[q])],key=lambda z:z[0])
    for a in ('Bs','Vc','Cb'): # 低い弦は、段がまとまったり分かれたりする
        D[a]=sorted(set(D.get(a,[])+[z for o in ('Bs','Vc','Cb') if o!=a for z in D.get(o,[]) if z[1]!='solo' and not any(abs(z[0]-y[0])<16 for y in D.get(a,[]))]),key=lambda z:z[0])
    return M,L,T,end,D
def step(q): # 連打の1つの長さ（16分音符いくつ分か）。1つがだいたい 0.055〜0.08秒
    s=15/q # 16分音符の秒
    return min((Q(1,4),Q(1,3),Q(1,2),Q(1)),key=lambda k:abs(float(k)*s-.062))
def play():
    M,L,T,end,D=build(); C={q:curve(l) for q,l in D.items()}; dflt=curve([]); N=[]; G={}; lost=[]; prog=[]; state={}
    q0=lambda b:[v for k,v in sorted(TEMPO.items()) if k<=b][-1]
    def lev(nm,t): return (C.get(nm) or dflt)(t)
    solo=lambda b,x,nm:nm=='Vc2' or nm=='Vc' and 49<=b<=61 and (b<61 or x<8)
    pz={}
    for k,b in enumerate(SEQ):
        t0=T[k]; loc=[]
        if b==36: pz.clear() # はじくのは35小節まで。弓に戻す印は無いが、次の場面は弓で弾く
        for nm,main,NN,d in M[b]:
            if nm=='Vs' and 101<=b<=106: continue # 第1バイオリンと同じ音
            if nm=='Pk' and 174<=b<=177: continue # ティンパニの段に書かれているが、パート譜ではトライアングル
            for i in inst(nm):
                sh=-12 if (nm=='Bs' and i=='Cb') else 0
                P=[(x,w) for x,w in d if w in('pizz','arco')]
                for x,dd,pp,m,gr in [n if len(n)==5 else n+([],) for n in NN]:
                    if m.startswith('clef'): continue
                    st=pz.get((nm,i),'arco')
                    for px,w in P:
                        if px<=x: st=w
                    tgt='So' if i=='Vc' and solo(b,x,nm) else i
                    if nm=='Va2' and st=='pizz': tgt='Tb' # 指ではじくビオラは、同じ時に弓で弾くビオラと音色が違うので、この場面で休んでいるトロンボーンのチャンネルを借りる
                    for s,n in pp:
                        n+=sh
                        if tgt=='Cb' and n<28: n+=12
                        loc.append((t0+x,dd,tgt,n,m,nm,b,[g for y in gr for g in [z[1]+sh for z in y]] if (s,n-sh)==max(pp) or 1 and n==max(z[1]+sh for z in pp) else [],st))
                for px,w in P:
                    pz[nm,i]=w
        for e in loc: G.setdefault((e[2],e[3]),[]).append(e)
    for i in {a for a,_ in G}: # 弓と指はじきの切りかえは、実際に鳴る音から決める
        z=sorted({(e[0],e[8]) for (a,_),E in G.items() if a==i for e in E}); cur='arco'
        assert len({t for t,_ in z})==len(z),('同じ時に弓と指はじき',i,[a for a,c in zip(z,z[1:]) if a[0]==c[0]][:3])
        for t,w in z:
            if w!=cur: prog.append((t,i,w)); cur=w
    for (i,n),E in G.items():
        E.sort(key=lambda e:(e[0],-e[1])); used=set(); at={}
        for e in E: at.setdefault(e[0],[]).append(e)
        for e in E:
            if id(e) in used: continue
            t,d,x=e[0],e[1],e; m=e[4]; run=[e]
            while '^' in x[4]:
                y=[z for z in at.get(x[0]+x[1],[]) if fam(z[5])[:2]==fam(x[5])[:2]]
                if not y: lost.append((x[6],x[5],n)); break
                for z in y: used.add(id(z))
                x=max(y,key=lambda z:('^' in z[4],z[1])); d+=x[1]; run.append(x)
            nm,b=e[5],e[6]; base=lambda tt:lev(nm,tt)+BAL[i]+(3 if n<0 else 0)
            v=base(t)+(8 if '>' in m else 0)
            k=re.search(r'%([\d./]+)',m)
            if i=='Tim' and 't' in m:
                s=step(q0(b)); c=int(d/s)
                for j in range(c): N.append((t+s*j,s,i,n,base(t+s*j)-(7 if j%2 else 2)))
                continue
            if 't' in m:
                up=TR[b,nm]; s=Q(1,2) if q0(b)>90 else Q(1,3); c=int(d/s); c-=1-c%2
                for j in range(c): N.append((t+s*j,s if j<c-1 else d-s*j,i,n+(up if j%2 else 0),v-(3 if j%2 else 0)))
                continue
            if k and Q(k[1])<d:
                s=Q(k[1]); c=int(d/s)
                for j in range(c): N.append((t+s*j,s*Q(97,100),i,n,base(t+s*j)-(5 if j%2 else 1 if j else -2)))
                continue
            g=min(d*Q(1,2),Q(2)) if "'" in m and d>=2 else d*Q(6,10) if "'" in m else d*Q(97,100)
            gr=e[7]
            if gr: # 装飾音は拍の少し前に
                s=min(Q(1,2),Q(q0(b),150)*Q(1,2)); w=len(gr)
                for j,p in enumerate(gr): N.append((max(Q(0),t-s*(w-j)),s*Q(95,100),i,p,v-9))
            strong=t-T[SEQ.index(b)] if 0 else 0
            N.append((t,g,i,n,v+(2 if (e[0]*1)%4==0 else 0)-(3 if 'l' in m and (t*2)%2 else 0)))
    # 打楽器
    PC=perc(); lv=66
    for k,b in enumerate(SEQ):
        if b in PDY: lv=VEL[PDY[b]]; b0=b
        for x,d,w in PC.get(b,[]):
            t=T[k]+x; v=lv+BAL['Dr']+(5*(b-241) if 241<=b<=246 else -4*(b-29) if 30<=b<=32 else 0)
            if w in 'Rb':
                s=step(q0(b)); c=int(d/s)
                for j in range(c): N.append((t+s*j,s,'Dr',38 if w=='R' else 36,v-(12 if j%2 else 8)-(0 if w=='R' else 4)))
            else:
                if w=='s': N.append((t-Q(3,10),Q(1,4),'Dr',38,v-22))
                N.append((t,min(d,Q(2)),'Dr',{'S':38,'s':38,'B':36,'T':81}[w],v+{'B':4,'T':2}.get(w,0)))
    # 同じ時刻・同じ音は1つに
    H={}
    for t,d,i,n,v in N:
        a=round(t*U),i,n; o=H.get(a); H[a]=(max(d,o[0]),max(v,o[1])) if o else (d,v)
    out=sorted([t,max(50,round(d*U)),i,n,max(22,min(116,round(v)))] for (t,i,n),(d,v) in H.items())
    prog=sorted({(round(t*U),i,w) for t,i,w in prog}); pp=[]; cur={}
    for t,i,w in prog:
        if cur.get(i,'arco')!=w: pp.append([t,i,w]); cur[i]=w
    # 速さ
    tp={}
    for k,b in enumerate(SEQ):
        q=q0(b); tp[T[k]]=q; f=[(Q(a),Q(c),z) for bb,a,c,z in HOLD if bb==b]
        for a,c,z in f:
            tp[T[k]+a]=round(q/z,1)
        for a,c,z in f:
            if c<L[b]: tp.setdefault(T[k]+c,q)
    tempo=[]
    for t,q in sorted(tp.items()):
        if not tempo or tempo[-1][1]!=q: tempo.append([round(t*U),q])
    me=[]
    for k,b in enumerate(SEQ):
        n=L[b]/2
        z=max(1,int(n)) if n.denominator==1 else 1
        if not me or me[-1][1]!=z: me.append([round(T[k]*U),z])
    return out,tempo,me,pp,end,lost,T
if __name__=='__main__':
    N,tp,me,pp,end,lost,T=play(); s=0
    for (a,q),z in zip(tp,[x[0] for x in tp[1:]]+[int(end*U)]): s+=(z-a)/U/4*60/q
    j=dict(ppq=U*4,title='オッフェンバック（ビンダー編） 天国と地獄 序曲',notes=N,tempo=tp,meter=me,ctl=[],prog=pp,length=int(end*U))
    open(sys.argv[1],'wb').write(zlib.compress(json.dumps(j,ensure_ascii=False,separators=(',',':')).encode(),9))
    print('独奏の楽器の切りかえ（四分音符）',float(T[SEQ.index(101)]/4)); print('小節',len(SEQ),'音',len(N),'分 %d:%02d'%divmod(int(s),60),Counter(n[2] for n in N)); print('相手のないタイ',len(lost),sorted(set(lost))[:60]); print('はじく',[(max(b for b,t in zip(SEQ,T) if t*U<=a),i,w) for a,i,w in pp]); print('拍子',me)
    print({i:(min(n[3] for n in N if n[2]==i),max(n[3] for n in N if n[2]==i),min(n[4] for n in N if n[2]==i),max(n[4] for n in N if n[2]==i)) for i in BAL})
