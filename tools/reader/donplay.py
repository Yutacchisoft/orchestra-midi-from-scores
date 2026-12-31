# 美しく青きドナウ: don_src.py（書き起こし）-> 演奏データ。 donplay.py 出力ファイル
import json,zlib,sys,re
from collections import Counter
from fractions import Fraction as Q
from donp import parse
U=480 # 16分音符1つ
VEL=dict(ppp=45,pp=52,p=62,mp=68,mf=75,f=87,ff=100)
BAL=dict(Picc=-9,Fl=-4,Ob=-6,Cl=-5,Fg=-3,Hn=-6,Tp=-5,Tb=-2,Tim=-4,Dr=-6,Ha=2,Vn1=3,Vn2=-4,Va=-2,Vc=1,Cb=-1)
# 演奏する順番（くり返し、1番・2番カッコ、ダルセーニョ。合唱が無いので、楽譜の注のとおり2番カッコとダルセーニョも省かない。最後は短い終わり方ではなく、長いコーダへ進む）
r=lambda a,b:list(range(a,b+1))
SEQ=r(1,44)+r(45,93)+r(78,92)+r(94,97)+r(45,92)+[98]+[99]+r(100,115)+r(100,114)+[116]+r(118,133)+r(100,114)+[117]+[134]+r(135,150)+r(135,149)+[151]+r(152,167)+r(152,166)+[168]+r(135,149)+[151]+r(152,166)+[169]+r(170,173)+r(174,189)+r(174,185)+r(190,193)+r(194,209)+r(194,208)+[210]+r(174,185)+r(190,193)+r(194,208)+[211]+r(212,222)+r(223,238)+r(223,234)+r(239,242)+r(243,274)+r(223,234)+r(239,242)+r(243,272)+r(275,276)+r(277,424)
TROMB=set(r(60,61)+r(101,111)+r(297,307)+r(368,369)) # トロンボーンだけ（チューバは休み）。ほかは2人で吹く
# 速さ（四分音符=4単位 が1分間にいくつか）
TEMPO={1:66,13:63,15:66,23:150,30:156,36:160,40:146,42:116,43:96,45:132,49:156,53:168,61:176,78:174,94:170,99:168,118:158,134:150,152:184,170:146,174:148,178:158,190:150,192:138,194:182,212:146,216:138,220:126,222:120,223:140,225:158,239:172,243:186,275:176,277:160,279:174,308:178,316:168,325:140,327:120,328:138,330:156,341:166,346:178,350:150,351:126,353:120,354:140,357:164,362:172,370:180,382:172,384:150,385:126,398:122,402:116,410:106,413:92,414:138,415:158,416:172,417:182,418:188,422:180,423:160}
# のばす所 (小節,そこから,どこまで,何倍ゆっくり)
HOLD=[(22,6,12,1.5),(44,0,12,1.9),(97,8,12,1.3),(193,4,12,1.3),(222,0,12,1.3),(413,8,12,1.3),(424,0,12,2.1)]
# トリルの相手（半音いくつ上か）
TR={95:2,96:2,191:2,322:1,323:1,341:2,396:1,397:1,404:2,408:2,412:1,413:1}
PIC=lambda b:23<=b<=169 or 194<=b<=327 # 2番フルートがピッコロに持ちかえる所
def inst(nm,b):
    if nm=='Fl2' and PIC(b): return ['Picc']
    for a,c in (('Fl','Fl'),('Ob','Ob'),('Cl','Cl'),('Fg','Fg'),('H1','Hn'),('H3','Hn'),('Ha','Ha'),('Hb','Ha'),('Tp','Tp'),('Tb','Tb'),('Tu','Tb'),('Pk','Tim'),('Sz','Dr'),('GT','Dr'),('Tri','Dr'),('Vn1','Vn1'),('Vn2','Vn2'),('Va','Va'),('Vc','Vc'),('Kb','Cb')):
        if nm.startswith(a): return [c]
KEY={'Sz':38,'GT':36,'Tri':81}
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
def fam(nm): return {'Tri':'Sz','GT':'Sz','Tu':'Tb','Hb':'Ha'}.get(nm,nm)
def lerp(r,t): return r[1]+(r[3]-r[1])*float(min(1,max(0,Q(t-r[0])/r[2])))
def curve(L):
    """印のならび -> 時刻ごとの強さを返す関数"""
    P=[(Q(-1),66.,None)] # (始まり, 強さ, 変化(長さ,行き先))
    L=sorted(set(L),key=lambda z:(z[0],2 if z[1] in('<','>','<>','cresc','dim') else z[1]=='solo',z[1]))
    def at(t):
        c=[p for p in P if p[0]<=t][-1]; return c[1] if not c[2] else lerp((c[0],c[1],c[2][0],c[2][1]),t)
    for i,(t,w) in enumerate(L):
        nx=next(((a,u) for a,u in L[i+1:] if a>t and u in list(VEL)+['cresc','dim','<','>','<>']),None)
        if w in VEL: P.append((t,float(VEL[w]),None))
        elif w=='solo': P.append((t,max(80.,at(t)),None))
        elif w in('cresc','<','>','dim'):
            b=at(t); up=w not in('>','dim'); ln=min(nx[0]-t,Q(48 if w in('cresc','dim') else 16)) if nx else Q(12); tg=VEL[nx[1]] if nx and nx[1] in VEL and nx[0]-t<=48 and (VEL[nx[1]]>b)==up else b+(12 if w=='cresc' else -10 if w=='dim' else 9 if up else -9); P.append((t,b,(max(ln,Q(1)),max(38.,min(104.,tg)))))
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
    return M,L,T,end,D
def step(q): # 連打の1つの長さ（16分音符いくつ分か）。1つがだいたい 0.055〜0.08秒
    s=15/q # 16分音符の秒
    return min((Q(1,4),Q(1,3),Q(1,2),Q(1)),key=lambda k:abs(float(k)*s-.062))
def play():
    M,L,T,end,D=build(); C={q:curve(l) for q,l in D.items()}; dflt=curve([]); N=[]; G={}; lost=[]; prog=[]; state={}
    q0=lambda b:[v for k,v in sorted(TEMPO.items()) if k<=b][-1]
    def lev(nm,t): return (C.get(nm) or dflt)(t)
    pz={}
    PZ={}; st={}
    for b in sorted(M): # 弓と指はじきは、印刷の順番でたどる（もどって弾く時も、その場所の弾き方になる）
        PZ[b]=dict(st)
        for nm,main,NN,d in M[b]:
            for x,w in d:
                if w in('pizz','arco'): st[nm,inst(nm,b)[0]]=w
    for k,b in enumerate(SEQ):
        t0=T[k]; loc=[]; pz=dict(PZ[b])
        for nm,main,NN,d in M[b]:
            fz={x for x,w in d if w=='fz'}
            for i in inst(nm,b):
                sh=0
                P=[(x,w) for x,w in d if w in('pizz','arco')]
                for x,dd,pp,m,gr in [n if len(n)==5 else n+([],) for n in NN]:
                    if m.startswith('clef'): continue
                    st=pz.get((nm,i),'arco')
                    for px,w in P:
                        if px<=x: st=w
                    tgt=i
                    if x in fz: m+='>'
                    if nm=='Tb' and b not in TROMB: m+='2'
                    if i=='Dr': pp=[(s,KEY[nm]) for s,_ in pp]; gr=[[(0,38)] for _ in gr]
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
            v=base(t)+(8 if '>' in m else 0)+(3 if '2' in re.sub(r'%[\d./]+','',m) else 0)
            k=re.search(r'%([\d./]+)',m)
            if i in('Tim','Dr') and 't' in m:
                s=step(q0(b)); c=int(d/s)
                for j in range(c): N.append((t+s*j,s,i,n,base(t+s*j)-(7 if j%2 else 2)-(5 if i=='Dr' else 0)))
                continue
            if 't' in m:
                up=TR[b]; s=Q(1,2) if q0(b)>90 else Q(1,3); c=int(d/s); c-=1-c%2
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
                for j,p in enumerate(gr): N.append((max(Q(0),t-s*(w-j)),s*Q(95,100),i,p,v-(20 if i=='Dr' else 9)))
            strong=t-T[SEQ.index(b)] if 0 else 0
            N.append((t,g,i,n,v+(2 if (e[0]*1)%4==0 else 0)-(3 if 'l' in m and (t*2)%2 else 0)))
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
        if not me or me[-1][1]!=z or b==23: me.append([round(T[k]*U),z])
    return out,tempo,me,pp,end,lost,T
if __name__=='__main__':
    N,tp,me,pp,end,lost,T=play(); s=0
    for (a,q),z in zip(tp,[x[0] for x in tp[1:]]+[int(end*U)]): s+=(z-a)/U/4*60/q
    j=dict(ppq=U*4,title='ヨハン・シュトラウス2世 美しく青きドナウ',notes=N,tempo=tp,meter=me,ctl=[],prog=pp,length=int(end*U))
    open(sys.argv[1],'wb').write(zlib.compress(json.dumps(j,ensure_ascii=False,separators=(',',':')).encode(),9))
    print('小節',len(SEQ),'音',len(N),'分 %d:%02d'%divmod(int(s),60),Counter(n[2] for n in N)); print('相手のないタイ',len(lost),sorted(set(lost))[:60]); print('はじく',[(max(b for b,t in zip(SEQ,T) if t*U<=a),i,w) for a,i,w in pp]); print('拍子',me)
    print({i:(min(n[3] for n in N if n[2]==i),max(n[3] for n in N if n[2]==i),min(n[4] for n in N if n[2]==i),max(n[4] for n in N if n[2]==i)) for i in BAL})
