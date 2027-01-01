import os
# MuseScore で打ち直された総譜(SMuFL の記号番号つき) -> notes.build が読む形
from omr import *
import statistics,re
from collections import Counter,defaultdict
SM={0xe050:'G',0xe052:'G8b',0xe053:'G8a',0xe064:'F8b',0xe065:'F8a',0xe062:'F',0xe05c:'C',0xe069:'perc',0xe08a:'c',0xe08b:'cut',0xe0a2:'H1',0xe0a3:'H2',0xe0a4:'H4',0xe1e7:'dot',0xe240:'fl1',0xe241:'fl1',0xe242:'fl2',0xe243:'fl2',0xe244:'fl3',0xe245:'fl3',0xe246:'fl4',0xe247:'fl4',
 0xe260:'b',0xe261:'n',0xe262:'#',0xe263:'x',0xe264:'bb',0xe267:'n',0xe268:'n',0xe4a0:'acc',0xe4a1:'acc',0xe4a2:'st',0xe4a3:'st',0xe4a4:'ten',0xe4a5:'ten',0xe4a6:'wed',0xe4a7:'wed',0xe4a8:'wed',0xe4a9:'wed',0xe4ac:'marc',0xe4ad:'marc',0xe4b0:'acst',0xe4b1:'acst',0xe4b2:'tenst',0xe4b3:'tenst',0xe4b4:'tenac',0xe4b5:'tenac',
 0xe4c0:'fer',0xe4c1:'fer',0xe4e3:'R1',0xe4e4:'R2',0xe4e5:'R4',0xe4e6:'R8',0xe4e7:'R16',0xe4e8:'R32',0xe4f4:'R1',0xe4f5:'R2',0xe566:'tr',0xe56c:'mor',0xe56d:'mor',0xe5e5:'arp',0xeaa4:'wav',0xe044:'rep',0xe500:'%',0xe501:'%%',0xe510:'8va',0xe511:'8va',0xe512:'8va',0xe51c:'8vb'}
for i in range(10): SM[0xe080+i]=str(i)
SM.update({0xe07a:'G',0xe07b:'C',0xe07c:'F',0xf472:'G',0xf473:'C',0xf474:'F',0xe220:'trem1',0xe221:'trem2',0xe222:'trem3',0xe883:'t3',0xe886:'t6'}) # 字で書かれたトレモロと連符
SM.update({0xf4be:'H4',0xf4bd:'H2',0xf4bc:'H1',0xe567:'turn'}) # Dorico の Bravura
# MuseScore 2 の MScore（番号が共通の決まりになる前のもの）
M2={0x32:'2',0xe09a:'c',0xe100:'R1',0xe101:'R2',0xe102:'R1',0xe103:'R2',0xe107:'R4',0xe109:'R8',0xe10a:'R16',0xe10e:'#',0xe113:'n',0xe114:'b',0xe11a:'bb',0xe127:'dot',0xe12b:'H1',0xe12c:'H2',0xe12d:'H4',0xe171:'tr',0xe17f:'wav',0xe190:'fl1',0xe194:'fl1',0xe191:'fl2',0xe197:'fl2',0xe19a:'C',0xe19c:'F',0xe19e:'G',0xe4a0:'acc',0xe4a1:'acc',0xe4a2:'st',0xe4a3:'st',0xe4a4:'ten',0xe4a5:'ten'}
M23={**M2,**{0x30+i:str(i) for i in range(10)},0xe1a0:'perc',0xe17a:'brk'} # MuseScore 2.3 の MScore
DY={0x520:'p',0x521:'m',0x522:'f',0x524:'s',0x525:'z',0x529:'pppp',0x52a:'ppp',0x52b:'pp',0x52c:'mp',0x52d:'mf',0x52f:'ff',0x530:'fff',0x531:'ffff',0x534:'fp',0x535:'fz',0x536:'sf',0x537:'sfp',0x539:'sfz',0x53b:'sffz'}
MUS=('Leland','Bravura','Emmentaler','MScore','Edwin')
# Finale の Maestro（文字は Mac の並びを Latin-1 で読んだもの）
MA={'&':'G','?':'F','B':'C','c':'c','C':'cut','#':'#','b':'b','n':'n','Ü':'x','∑':'R1','·':'R1','î':'R2','Î':'R4','ä':'R8','Å':'R16','w':'H1','ú':'H2','Ï':'H4','J':'fl1','j':'fl1','Ù':'tr','>':'acc','-':'ten','U':'fer','~':'wav','≈':'R16','R':'fl2','r':'fl2','!':'trem1','¾':'trem3','N':'n','A':'b','a':'#','I':'tr','i':'tr','é':'tr','^':'marc'}
MD={'p':'p','f':'f','π':'pp','Ä':'ff','ê':'fp','F':'mf','P':'mp','S':'sf','Z':'fz'}
# LilyPond の記号名
EM={'clefs.G':'G','clefs.F':'F','clefs.C':'C','clefs.G_change':'G','clefs.F_change':'F','clefs.C_change':'C','accidentals.sharp':'#','accidentals.natural':'n','accidentals.flat':'b','accidentals.doublesharp':'x','accidentals.flatflat':'bb','noteheads.s0':'H1','noteheads.s1':'H2','noteheads.s2':'H4','dots.dot':'dot','rests.0':'R1','rests.1':'R2','rests.1o':'R2','rests.0o':'R1','rests.2':'R4','rests.3':'R8','rests.4':'R16','rests.5':'R32','scripts.trill':'tr','scripts.staccato':'st','scripts.ufermata':'fer','scripts.dfermata':'fer','scripts.sforzato':'acc','timesig.C44':'c','timesig.C22':'cut','flags.u3':'fl1','flags.d3':'fl1','flags.u4':'fl2','flags.d4':'fl2','flags.u5':'fl3','flags.d5':'fl3','scripts.ustaccatissimo':'wed','scripts.dstaccatissimo':'wed'}
# capella の PriMus
PM={'!':'G','"':'F','#':'C','˝':'#','E':'c','0':'H4','/':'H2','.':'H1','2':'R1','3':'R2','4':'R4','5':'R8','Z':'dot','{':'fl1','\n':'fl1','\x0f':'fl2','\x10':'fl2','½':'tr','\x14':'n','É':'wed','Ê':'wed'}
# Sibelius の Opus（字体, 文字）
OP={'&':'G','?':'F','B':'C','C':'cut','c':'c','#':'#','b':'b','n':'n','∑':'R1','Ó':'R2','Œ':'R4','‰':'R8','≈':'R16','w':'H1','˙':'H2','œ':'H4','¿':'H4','O':'H2','J':'fl1','j':'fl1','^':'marc','v':'marc','>':'acc','-':'ten','.':'.','Ÿ':'tr','~':'wav','U':'fer','/':'perc'}
OS={'™':'rdot','æ':'trem3','—':'H1','~':'H1x','e':'H4','E':'H2','%':'H1','?':'gsl'}
OT={'f':'f','p':'p','m':'m','s':'s','z':'z'}
# 字の番号が振り直された Opus（0x80 から）を、もとの字にもどす
O8=dict(zip(range(128,153),'24&b∑?S>/BœJ#˙‰jŒÓ≈^nRrUv')); O8S={130:'™',131:'T',132:'g',133:'g'}; O8T={102:'f',109:'m',112:'p',115:'s'}
def opus8(G):
    o=[]
    for g in G:
        c=ord(g[5][0]) if g[5] else g[3]; c=g[3] if isinstance(g[3],int) else c
        t={'Opus':('OpusStd',O8),'OpusSpecial':('OpusSpecialStd',O8S),'OpusText':('OpusTextStd',O8T)}.get(g[2])
        if t and c in t[1]: g=(g[0],g[1],t[0],g[3],g[4],t[1][c])+tuple(g[6:])
        elif g[2]=='OpusText' and 48<=c<58: g=(g[0],g[1],'OpusSpecialStd',g[3],g[4],'t'+chr(c))
        o.append(g)
    return o
OP.update({'S':'st','2':'2','4':'4','R':'fl2','r':'fl2'}); OS.update({'T':'trem1','g':'grace','t5':'t5'})
def rects(FL,LN): # 細い長方形で描かれた線を、線に直す
    o=[]
    for f in FL:
        X=[q[0] for q in f];Y=[q[1] for q in f]; w=max(X)-min(X); h=max(Y)-min(Y); ax=len({(round(a,1),round(b,1)) for a,b in f})==4 and len({round(a,1) for a in X})==2 and len({round(a,1) for a in Y})==2
        if ax and h<.9 and w>2: y=(max(Y)+min(Y))/2; LN.append((min(X),y,max(X),y,.36 if w>14 else .6))
        elif ax and w<.9 and h>2: x=(max(X)+min(X))/2; LN.append((x,min(Y),x,max(Y),.6))
        else: o.append(f)
    return o
def bundle(LN,FL): # 細い線を束ねて太い線を描く印刷用ドライバの絵を、1本の線と連桁の四角に戻す
    o=[];run=[]
    def end():
        if not run: return
        a,b=run[0],run[-1]; w=max(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5,((b[2]-a[2])**2+(b[3]-a[3])**2)**.5); hor=abs(a[2]-a[0])>=abs(a[3]-a[1])
        if w>1.2 and hor: FL.append([(a[0],a[1]),(a[2],a[3]),(b[2],b[3]),(b[0],b[1])])
        else: o.append(((a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2,(a[3]+b[3])/2,round(max(w,.02),2)))
    for l in LN:
        if run and all(abs((l[i]-run[-1][i])-(l[i+2]-run[-1][i+2]))<.03 for i in(0,1)) and abs(l[0]-run[-1][0])+abs(l[1]-run[-1][1])<.2: run.append(l)
        else: end(); run=[l]
    end(); return o,FL
def barrects(FL,LN): # 古い LilyPond は小節線だけ長方形で描く
    o=[]
    for f in FL:
        X=[q[0] for q in f];Y=[q[1] for q in f]; w=max(X)-min(X); h=max(Y)-min(Y)
        if .5<w<1.3 and h>7 and len(f) in(4,5): x=(max(X)+min(X))/2; LN.append((x,min(Y),x,max(Y),w))
        else: o.append(f)
    return o
def words(G,fonts,gap=1.3):
    T=sorted([g for g in G if fonts(g[2])],key=lambda g:(-round(g[1]*2),g[0])); o=[];cur=None
    for g in T:
        c=g[5] or ''
        if cur and abs(cur.y-g[1])<.5 and 0<=g[0]-cur.x1<g[4]*gap and abs(cur.s-g[4])<.1 and cur.f==g[2]: cur.t+=c; cur.x1=g[0]
        else: cur=Obj(x=g[0],y=g[1],t=c,x1=g[0],s=g[4],f=g[2]); o.append(cur)
    for w in o: w.t=w.t.replace('\t',' ').replace('\xa0',' ').strip()
    return [w for w in o if w.t]
EXACT=0 # この段数までの系では、五線の端から端までぴったりの線だけを小節線とみる
_W={}
def wide(p,pg): # MaestroWide の足し文字: ページごとに符号が変わるので、字の幅で見分ける（319=1小節休み、343=16分休符）
    if (id(p),pg) not in _W: _W[id(p),pg]={chr(c):{319.0:'·',343.0:'Å'}[v] for nm,two,w,dw,u in __import__('draw').Fonts(p,pg).f.values() if nm=='MaestroWide' and min(w)==33 and len(w)<12 for c,v in w.items() if v in(319.0,343.0)}
    return _W[id(p),pg]
MA.setdefault('t',MA['?']) # 下に8の付いた低音記号（1オクターブ下げるのは使う側で）
def read_ms(fn,pages=None):
    # 読み取り結果を道具の版ごとに保存しておき、二度目からは速く読む
    import pickle,hashlib,os
    if pages: return read_ms0(fn,pages)
    d=os.path.dirname(os.path.abspath(__file__)); h=hashlib.md5(b''.join(open(os.path.join(d,q),'rb').read() for q in('ms.py','draw.py','pdf.py'))+open(fn,'rb').read()).hexdigest()
    c=os.path.join(d,'cache_'+h+'.pkl')
    if os.path.exists(c): return [Obj(**{**k,'S':[Obj(**q) for q in k['S']],**{a:[Obj(**q) for q in k[a]] for a in('gl','tx','dy')}}) for k in pickle.load(open(c,'rb'))]
    out=read_ms0(fn); pickle.dump([{**vars(k),'S':[vars(q) for q in k.S],**{a:[vars(q) for q in getattr(k,a)] for a in('gl','tx','dy')}} for k in out],open(c,'wb')); return out
def read_ms0(fn,pages=None):
    p=PDF(fn); out=[]
    for pn,pg in enumerate(p.pages(),1):
        if pages and pn not in pages: continue
        G,LN,FL,CV=draw(p,pg); G=[tuple(g[:2])+('Maestro',)+tuple(g[3:5])+(wide(p,pg).get(g[5],g[5]),)+tuple(g[6:]) if g[2]=='MaestroWide' else g for g in G]; o8=any(g[2]=='Opus' for g in G); G=opus8(G) if o8 else G; CV=CV+[[min(f),max(f)] for f in FL if len(f)>20] if o8 else CV; FL=[f for f in FL if len(f)<=20] if o8 else FL; pm=any(g[2].startswith('PriMus') for g in G); FL=rects(FL,LN) if pm else barrects(FL,LN) if any((g[5] or ' ')[0]=='@' for g in G) else FL; mus=lambda f:f.startswith(('PriMus','Maestro','FinaleMaestro','Leland','Bravura','MScore','Emmentaler')) and 'Text' not in f
        gl=[];dy=[]
        S0_=[]
        if sum(1 for l in LN if l[4]<.05)>.8*len(LN)>500: LN,FL=bundle(LN,FL); S0_=[0]*10
        if any(g[2]=='Maestro' and g[5]=='œ' for g in G): # 文字の番号が Mac の並びでなく字の名前で入っている Finale
            G=[tuple(g[:5])+(g[5].encode('mac_roman').decode('latin1'),)+tuple(g[6:]) if g[2]=='Maestro' and g[5] and ord(g[5])>127 else g for g in G]
        fd=sorted((g for g in G if (g[2].startswith('feta-alphabet') and g[4]>17 or g[2]=='Maestro' and g[4]>12) and (g[5] or '') in '12345689' and g[5]),key=lambda g:(round(g[1]),g[0])) # 古い LilyPond の拍子の数字
        while fd:
            g=fd.pop(0); k=g[5]; x=g[0]
            if fd and abs(fd[0][1]-g[1])<1 and 0<fd[0][0]-g[0]<8: h=fd.pop(0); k+=h[5]; x=(x+h[0])/2
            gl.append(Obj(k=k,x=x,y=g[1],s=g[4],c=0))
        m23=any(g[2]=='MScore' and g[5]=='\ue12d' for g in G)
        for g in G:
            c=ord(g[5][0]) if g[5] else 0
            if g[5] and g[5][0]=='@':
                if g[5][1:] in EM: gl.append(Obj(k=EM[g[5][1:]],x=g[0],y=g[1],s=g[4],c=c))
                continue
            if g[2]=='OpusStd' and g[5] in OP:
                k=OP[g[5]]
                if k=='.': q=g[4]/4; k='st' if any(h[2] in('OpusStd','OpusSpecialStd') and h[5] in tuple('œ˙w¿OeE%') and h[4]>g[4]*.8 and abs(h[0]+.45*q-g[0]-.2*q)<.5*q and .8*q<abs(h[1]-g[1]) for h in G) and not any(h[2]=='OpusStd' and h[5] in tuple('œ˙w') and .9*q<g[0]-h[0]<2.6*q and abs(h[1]-g[1])<.65*q for h in G) else 'dot'
                gl.append(Obj(k=k,x=g[0],y=g[1],s=g[4],c=0)); continue
            if g[2]=='OpusSpecialStd':
                if g[5]=='™': # 付点と反復記号の点は同じ字
                    q=g[4]/4; near_=any((h[2]=='OpusStd' and h[5] in tuple('œ˙w¿OŒ‰Ó') or h[2]=='OpusSpecialStd' and h[5] in tuple('eE%')) and .5*q<g[0]-h[0]<3.4*q and abs(h[1]-g[1])<.75*q for h in G)
                    gl.append(Obj(k='dot' if near_ else 'rdot',x=g[0],y=g[1],s=g[4],c=0)); continue
                if g[5] in OS: gl.append(Obj(k=OS[g[5]],x=g[0],y=g[1],s=g[4],c=0,cue=g[5] in 'eE%'))
                continue
            if g[2]=='OpusTextStd':
                if g[5] in OT: dy.append(Obj(k=OT[g[5]],x=g[0],y=g[1],s=g[4]))
                continue
            if g[2].startswith('PriMus'):
                if g[5] in PM: gl.append(Obj(k=PM[g[5]],x=g[0],y=g[1],s=g[4],c=c))
                continue
            if g[2].startswith('Emmentaler') and (g[5] or '')in('f','p','m','s','z','r'): dy.append(Obj(k=g[5],x=g[0],y=g[1],s=g[4])); continue
            if g[2] in('Maestro','MaestroPercussion'):
                if g[5] in MA and (g[5]!='~'): gl.append(Obj(k=MA[g[5]],x=g[0],y=g[1],s=g[4],c=c)); g[5] in 'Iié' and gl.append(Obj(k={'I':'#','i':'b','é':'n'}[g[5]],x=g[0]+.3*g[4]/4,y=g[1]+1.6*g[4]/4,s=g[4],c=c))
                elif g[5] in MD: dy.append(Obj(k=MD[g[5]],x=g[0],y=g[1],s=g[4]))
                elif g[5]=='.': # 付点とスタッカートは同じ字なので、玉との位置で分ける
                    q=g[4]/4; st_=any(h[2]=='Maestro' and h[5] in('Ï','ú','w') and abs(h[0]+.45*q-g[0])<.42*q and .8*q<abs(h[1]-g[1])<3.2*q for h in G); gl.append(Obj(k='st' if st_ else 'dot',x=g[0],y=g[1],s=g[4],c=c))
                continue
            if 0xe510<=c<=0xe51f and c!=0xe51a and c!=0xe51b and ('Text' in g[2] or not mus(g[2])): gl.append(Obj(k='8vb' if c in(0xe51c,0xe51d) else '8va',x=g[0],y=g[1],s=g[4],c=c)); continue # MuseScore のオクターブ記号
            if g[2]=='MScore' and m23:
                if c in M23: gl.append(Obj(k=M23[c],x=g[0],y=g[1],s=g[4],c=c))
                continue
            if g[2]=='MScoreRegular':
                if c in M2: gl.append(Obj(k=M2[c],x=g[0],y=g[1],s=g[4],c=c))
                continue
            if mus(g[2]) and c in SM:
                k=SM[c]; ks={'acst':['acc','st'],'tenst':['ten','st'],'tenac':['ten','acc']}.get(k,[k])
                for q in ks: gl.append(Obj(k=q,x=g[0],y=g[1],s=g[4],c=c))
            elif ('Text' in g[2] or mus(g[2])) and c&0xfff in DY and 0xe000<c<0xf000: dy.append(Obj(k=DY[c&0xfff],x=g[0],y=g[1],s=g[4]))
        tx=words(G,lambda f:f.startswith(('Edwin','FreeSerif','Times')) or 'Text' not in f and not mus(f)) if not pm else []
        H=[l for l in LN if abs(l[1]-l[3])<.05 and abs(l[2]-l[0])>14]
        if not H: continue
        wc=Counter()
        for l in H: wc[round(l[4],2)]+=abs(l[2]-l[0])
        wd=wc.most_common(1)[0][0]; H=[l for l in H if abs(l[4]-wd)<.02]
        Y={}
        for l in H:
            y=round(l[1],1); k=next((q for q in(y,round(y-.1,1),round(y+.1,1)) if q in Y),y); a=Y.setdefault(k,[1e9,-1e9,0]); a[0]=min(a[0],l[0],l[2]);a[1]=max(a[1],l[0],l[2]);a[2]+=abs(l[2]-l[0])
        ys=sorted(([y]+v for y,v in Y.items() if v[2]>.8*(v[1]-v[0]) and v[1]-v[0]>100),reverse=True)
        if os.environ.get('SAMEX'): VL=[(l[0],min(l[1],l[3]),max(l[1],l[3])) for l in LN if abs(l[0]-l[2])<.05 and abs(l[1]-l[3])>5]; ys=[a for a in ys if any(abs(v[0]-a[1])<1.5 and v[1]-1<=a[0]<=v[2]+1 for v in VL)] # 点線(cresc. のつづき)を五線の1本と見間違えないように、左端に縦線がある線だけにする
        five=[];i=0;st=[]
        dd=Counter(round(a[0]-b[0],1) for a,b in zip(ys,ys[1:])).most_common(1)[0][0] if len(ys)>1 else 2.8
        while i<len(ys):
            if i+4<len(ys) and all(abs(ys[i+j][0]-ys[i+j+1][0]-(ys[i][0]-ys[i+1][0]))<.35 and ys[i+j][0]-ys[i+j+1][0]<6 for j in range(4)): st.append(Obj(t=ys[i][0],b=ys[i+4][0],x0=ys[i][1],x1=ys[i][2],n=5)); i+=5
            else: st.append(Obj(t=ys[i][0],b=ys[i][0],x0=ys[i][1],x1=ys[i][2],n=1)); i+=1
        F=[s for s in st if s.n==5]
        if not F: continue
        sp=statistics.median((s.t-s.b)/4 for s in F); lx=statistics.median(s.x0 for s in F); st=[s for s in st if s.n==5 or abs(s.x0-lx)<1.5 or any(abs(s.x0-q.x0)<1.5 for q in F)]
        V=[(l[0],min(l[1],l[3]),max(l[1],l[3])) for l in LN if abs(l[0]-l[2])<.05 and abs(l[1]-l[3])>.8*sp]
        # トレモロ: 棒の真ん中を横切る短い平行四辺形
        FL2=[]
        for q in FL:
            X=[a for a,b in q];y=[b for a,b in q]; w=max(X)-min(X); cx=(max(X)+min(X))/2; cy=(max(y)+min(y))/2
            if .7*sp<w<2.6*sp and max(y)-min(y)<1.6*sp and len(q)<=6:
                on=any(abs(v[0]-cx)<.22*sp and v[1]-.5*sp<=cy<=v[2]+.5*sp for v in V); wh=any(g.k=='H1' and abs(g.x+.7*sp-cx)<.6*sp and abs(g.y-cy)<6*sp for g in gl)
                edge=any(min(abs(v[0]-min(X)),abs(v[0]-max(X)))<.2*sp and v[1]-.5*sp<=cy<=v[2]+.5*sp for v in V)
                if (on or wh) and not edge: gl.append(Obj(k='trem1',x=cx,y=cy,s=4*sp,c=0)); continue
            FL2.append(q)
        fmf=any(g[2]=='FinaleMaestro' for g in G); dor=fmf or any(g.c==0xf4be for g in gl) or any((g[5] or ' ')[0]=='@' for g in G) or any(g[2]=='Maestro' and g[5]=='Ï' for g in G) and len(LN)<3000 and len(S0_)>9 # Dorico と古い LilyPond と細線の束の Finale
        # 段のまとまり
        L=[v for v in V if any(abs(v[0]-s.x0)<1 for s in st) and v[2]-v[1]>6*sp]; L.sort(key=lambda v:-v[2]); sysl=[]
        for v in L:
            if sysl and v[2]>=sysl[-1][0]-1.5*sp-30 and v[2]>sysl[-1][0]+-.5: sysl[-1][0]=min(sysl[-1][0],v[1]); sysl[-1][1]=max(sysl[-1][1],v[2])
            else: sysl.append([v[1],v[2]])
        if not sysl: sysl=[[st[-1].b,st[0].t]]
        for ui,u in enumerate(sysl):
            hi=(sysl[ui-1][0]+u[1])/2 if ui else 1e9; lo=(sysl[ui+1][1]+u[0])/2 if ui+1<len(sysl) else -1e9
            S=[s for s in st if lo<(s.t+s.b)/2<hi]; F=[s for s in S if s.n==5]
            if not F: continue
            f1=lambda L,g:[q for q in L if lo<g(q)<hi]
            ded={}
            for g in f1(gl,lambda g:g.y): ded.setdefault((g.k,round(g.x,1),round(g.y,1)),g)
            v2=f1(V,lambda v:(v[1]+v[2])/2); xs={}
            for v in v2:
                c=sum(1 for s in F if v[1]<=s.b+.5 and v[2]>=s.t-.5 and v[0]>s.x0+3)
                if dor and c==1 and not any(abs(v[1]-s.b)<.7 and abs(v[2]-s.t)<.7 for s in F): c=0 # 和音の長い棒が全段でそろうと小節線に見える
                if EXACT and len(F)<=EXACT and not(any(min(abs(v[1]-s.b),abs(v[1]-s.t))<.9 for s in F) and any(min(abs(v[2]-s.b),abs(v[2]-s.t))<.9 for s in F)): c=0 # ピアノだけの段: 端が五線の端にそろう線だけが小節線
                if c: k=next((q for q in xs if abs(q-v[0])<.6),v[0]); xs[k]=xs.get(k,0)+c
            bl=sorted(x for x,c in xs.items() if c>=.75*len(F)); bars=[]
            for x in bl:
                if bars and x-bars[-1]<2.2*sp: continue
                bars.append(x)
            x0=F[0].x0; W=f1(tx,lambda w:w.y)
            if len(bars)>1 and not any(re.match(r'[HR]\d',g.k) and x0<g.x<bars[0] for g in f1(gl,lambda g:g.y)): bars=bars[1:]; # 行の頭の調号と反復記号だけの所は小節ではない
            lab=[]
            for i,s in enumerate(S):
                m=(s.t+s.b)/2; c=[w for w in W if w.x<x0-2 and w.x1<x0+1 and abs(w.y-m)<3.4*sp and min(range(len(S)),key=lambda j:abs((S[j].t+S[j].b)/2-w.y))==i and not re.fullmatch(r'\d+',w.t)]
                lab.append(' '.join(w.t for w in sorted(c,key=lambda w:(-round(w.y),w.x))))
            k_=[i for i,s in enumerate(S) if not(s.n==1 and lab[i]=='')]; S=[S[i] for i in k_]; lab=[lab[i] for i in k_] # 名前のない1本線は、1番かっこなどの線
            num=[w.t for w in sorted(W,key=lambda w:w.y) if re.fullmatch(r'\d+',w.t) and w.y>S[0].t and x0-12*sp<w.x<x0+4*sp and w.y<S[0].t+9*sp]
            tn=[Obj(k='t'+w.t,x=(w.x+w.x1)/2+.5*sp,y=w.y,s=w.s,c=0) for w in W if not fmf and 'Ital' in w.f and re.fullmatch(r'[2-9]|1[0-9]',w.t) and w.x>x0+4*sp and not any(abs(w.x-q.x)<1.2 and abs(w.y-q.y)<1 and q.t!=w.t for q in W)]
            out.append(Obj(page=pn,S=S,bars=bars,sp=sp,gl=list(ded.values())+tn,V=v2,FL=f1(FL2,lambda q:q[0][1]),CV=f1(CV,lambda q:q[0][1]),tx=[w for w in W if w.x>=x0-1],dy=f1(dy,lambda g:g.y),LN=f1(LN,lambda l:(l[1]+l[3])/2),x0=x0,x1=F[0].x1,bl=bl,lab=lab,num=num[0] if num else '',ui=ui))
    return out
if __name__=='__main__':
    P=__import__('os').environ.get('SCORE_DIR','.')+'/'; t=0; A=Counter()
    for s in read_ms(P+f'dl_{sys.argv[1]}/s.pdf'):
        for l in s.lab: A[l]+=1
        if s.num=='' and s.ui==0 or s.num and int(s.num)<t-20: t=0
        flag='' if s.num in('',str(t+1)) else '★'
        print(f'p{s.page}.{s.ui} 段{len(s.S)}({sum(1 for q in s.S if q.n==1)}) 小節{len(s.bars)} 頭{t+1}/{s.num}{flag} 連符{sum(1 for g in s.gl if g.k[0]=="t" and g.k[1:].isdigit())} 震{sum(1 for g in s.gl if g.k=="trem1")}',end=' | '); t+=len(s.bars)
    print(); print(A)
