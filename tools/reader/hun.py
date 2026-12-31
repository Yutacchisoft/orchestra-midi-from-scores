# ブラームス ハンガリー舞曲第5番（シュメリング編）: Sibelius で打ち直された総譜(IMSLP #203696)を読む
import os,sys; os.environ['BADOK']='1'
from pms import *
import pms
from ms2 import solve,build
pms.OLDHORN=False
PT=[(r'Picc','Picc',12),(r'Fl','Fl',0),(r'(2 )?Ob','Ob',0),(r'(\d\. )?Kl','Cl',-2),(r'(2 )?Fa?g','Fg',0),(r'.*H(n|orn)','Hn',-7),(r'.*Tr(p|ompet)','Tp',-2),(r'.*3\. Pos','BTb',0),(r'.*Pos','Tb',0),(r'(Pk|Pauken)','Tim',0),(r'Tri?a?n?g','Tri',0),(r'Gr','BD',0),(r'Be','Cym',0),(r'V(iolin)?e?l?\.? ?(ine )?II','Vn2',0),(r'V(iolin)?e?l?\.? ?I','Vn1',0),(r'(Vla|Viola)','Va',0),(r'(Vc|Violonc)','Vc',0),(r'(Kb|Kontra)','Cb',-12)]
def hunpart(l):
    l=l.strip('\x80\x81 ')
    for r,p,t in PT:
        if re.match(r,re.sub(r'^\d\. (?=Fl)','',l)): return p,t
    raise SystemExit('知らない段 '+repr(l))
def movs():
    M=read_ms(P+'dl_hun/s.pdf')
    for s in M:
        s.lab=[l.strip('\x80\x81 ') for l in s.lab]; k=[i for i,l in enumerate(s.lab) if l=='Pos.']
        if len(k)==2: s.lab[k[1]]='3. Pos.'
        c=Counter(); L=[] # どのページでも段の名前をそろえる（1番と2番を別の奏者として扱う）
        for l in s.lab:
            p=hunpart(l)[0]; c[p]+=1; L.append({'Fl':f'{c[p]}. Fl.','Cl':f'{c[p]}. Kl.','Hn':f'{2*c[p]-1}. Hn.','BTb':'3. Pos.','Tb':'Pos.','Ob':'Ob.','Fg':'Fg.','Tp':'Trp.','Picc':'Picc.','Tim':'Pk.'}.get(p,l))
        s.lab=L
        if s.page==7: q=[b for b in s.bars if 205<b<220]; assert len(q)==1; s.bars.remove(q[0]); s.bl=[b for b in s.bl if b!=q[0]] # 反復の太い線が2本ある所
    return M
def load():
    M=movs(); R=perform(M,hunpart); R.M=M; R.grace=[]
    for si,s in enumerate(M): # 斜め線つきの小さい音は1つの字で描かれている
        for g in s.gl:
            if g.k!='grace': continue
            i=min(range(len(s.S)),key=lambda i:abs((s.S[i].t+s.S[i].b)/2-g.y)); q=s.S[i]
            L=[n for n in R.ev if n.si==si and n.i==i and 0<n.x-g.x<6*s.sp]; x=min(n.x for n in L); N=[n for n in L if n.x-x<1]
            R.grace.append((s.page,s.lab[i],N[0].bar.no,round((g.y-q.b)/s.sp*2,2),[(n.m,n.uid) for n in N]))
    return R
def written(k=1): # 印刷譜の18段に合わせた名前
    R=load(); C=Counter()
    for n in R.ev:
        l=R.M[n.si].lab[n.i]; g=[i for i,x in enumerate(R.M[n.si].lab) if hunpart(x)[0]==n.part]; j=g.index(n.i)
        n.part={'Fl':['Fl','Fl2'],'Cl':['Cl','Cl2'],'Hn':['Hn','Hn3']}.get(n.part,[n.part]*3)[j]
        if n.part in('BD','Cym'): n.part='Tri'
    return R
if __name__=='__main__' and sys.argv[1:]==['load']:
    R=load(); r=defaultdict(list)
    for n in R.ev: r[n.part].append(n.m)
    print('小節',len(R.B),'未解決',[(b.no,R.M[b.sys].lab[i]) for b in R.B for i in b.bad],'音',len(R.ev),dict(R.log)); print({p:(min(v),max(v),len(v)) for p,v in r.items()}); print('反復',R.rep,R.order); print(*R.grace,sep='\n'); print('フェルマータ',[(float(t),) for t,_,_ in R.fer]); print('言葉',sorted({(next((b.no for b in R.B if b.t<=t<b.t+b.len),0),w) for t,w,y in R.words}))
    print('変わった長さ',[(b.no,str(b.len)) for b in R.B if b.len!=2]); print('連符',Counter(str(n.d) for n in R.ev))
elif __name__=='__main__':
    M=movs()
    for s in M: print(s.page,len(s.S),len(s.bars),[round(x) for x in s.bars],round(s.x1),Counter(g.k for g in s.gl).most_common(30))
    B,rep=pms.run(M); print('小節',len(B),'反復',rep)
    for b in B:
        for i in b.bad: print(b.no,'p',b.page,M[b.sys].lab[i],b.len,' '.join(f"{e.kind}{e.k}{'*' if getattr(e,'tr',0) else ''}:{getattr(e,'d','?')}" for e in b.ev[i])[:200])
