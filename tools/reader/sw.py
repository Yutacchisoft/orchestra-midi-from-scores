# チャイコフスキー 組曲「白鳥の湖」作品20a: Dorico で打ち直された総譜の元データ(MusicXML, IMSLP #917974, Eugene Gajewski, CC0)を読む
# 音の高さ・長さ・連符・タイ・強弱・奏法が、書いた人の入力したまま入っている。play() が読む形にそろえる
import os,sys,re,io,zipfile
import xml.etree.ElementTree as ET
from tomidi import *
P=os.environ.get('SCORE_DIR','.').rstrip('/')+'/'
ZIP='sw_xml/a.zip'
_c={}
def root(k):
    if k not in _c:
        z=zipfile.ZipFile(P+ZIP); n=[q for q in z.namelist() if q.endswith('Flow %d.mxl'%k)][0]; m=zipfile.ZipFile(io.BytesIO(z.read(n)))
        _c[k]=ET.fromstring(m.read([q for q in m.namelist() if q.endswith('.xml') and 'META' not in q][0]))
    return _c[k]
PN=[('Piccolo','Picc'),('Flute','Fl'),('Oboe','Ob'),('Clarinet','Cl'),('Bassoon','Fg'),('Horn','Hn'),('Trumpet','Tp'),('Tenor Trombone','Tb'),('Bass Trombone','Tb'),('Tuba','Tb'),('Timpani','Tim'),('Harp','Ha'),('Triangle','Tri'),('Cymbals','Cym'),('Bass Drum','BD'),
    ('Solo Violoncello','VcS'),('Solo Violin','So'),('Violin II','Vn2'),('Violin I','Vn1'),('Violoncello','Vc'),('Viola','Va'),('Contrabass','Cb')]
LET='CDEFGAB'
def load(k):
    r=root(k); U=defaultdict(int); B=None; R=Obj(ev=[],dyn=defaultdict(list),hair=[],prog=[],words=[],fer=[],log=Counter(),U=defaultdict(list),lab=[],temp=[]); seen=set()
    for sp in r.iter('score-part'):
        nm=re.sub(r'\s+',' ',sp.findtext('part-name')).strip(); pt=next(p for a,p in PN if nm.startswith(a)); ms=[q for q in r.findall('part') if q.get('id')==sp.get('id')][0].findall('measure')
        ns=2 if pt=='Ha' else 1; ui=[U[pt]+j for j in range(ns)]; U[pt]+=ns; R.lab.append((nm,pt,ui))
        for j in ui: R.U[pt].append((pt,j))
        first=B is None; B=B or []; T=Q(0); dv=1; key={}; tr=0; dia=0; TM=(4,4); opn={}; slur={}; wedge={}; shift={}; grace=defaultdict(list); pre=None; alt={}
        for mi,m in enumerate(ms):
            t=T; far=T; bar=B[mi] if not first else Obj(no=mi+1,t=T,len=Q(0),rs=False,re=False,end=None,num=m.get('number'),imp=m.get('implicit')); 
            if first: B.append(bar)
            last=None; E=None
            for e in m:
                if e.tag=='attributes':
                    if e.find('divisions') is not None: dv=int(e.findtext('divisions'))
                    for q in e.findall('key'):
                        f=int(q.findtext('fifths')); key={'FCGDAEB'.index(c) and LET.index(c) or LET.index(c):1 for c in 'FCGDAEB'[:f]} if f>0 else {LET.index(c):-1 for c in 'BEADGCF'[:-f]}
                    if e.find('time') is not None: TM=(int(e.findtext('time/beats')),int(e.findtext('time/beat-type')))
                    q=e.find('transpose')
                    if q is not None: tr=int(q.findtext('chromatic'))+12*int(q.findtext('octave-change') or 0)
                elif e.tag=='backup': t-=Q(int(e.findtext('duration')),dv)
                elif e.tag=='forward': t+=Q(int(e.findtext('duration')),dv)
                elif e.tag in('direction','sound'):
                    s=int(e.findtext('staff') or 1)-1; u=(pt,ui[min(s,ns-1)]); t0=t+Q(int(e.findtext('offset') or 0),dv)
                    for q in ([e] if e.tag=='sound' else e.findall('sound')):
                        if q.get('tempo') and first: R.temp.append((t0+Q(int(q.findtext('offset') or 0),dv),float(q.get('tempo'))))
                    for y in e.findall('direction-type'):
                        for q in y:
                            if q.tag=='dynamics':
                                a=''.join(x.text or '' if x.tag=='other-dynamics' else x.tag for x in q); a={'pespress.':'p','pocof':'mf'}.get(a,a); R.dyn[u].append((t0,a)); R.log['強弱 '+a]+=1
                            elif q.tag=='wedge':
                                n=(u,q.get('number') or '1'); w=q.get('type')
                                if w in('crescendo','diminuendo'): wedge[n]=(t0,1 if w[0]=='c' else -1)
                                elif w=='stop':
                                    if n in wedge: a,s_=wedge.pop(n); R.hair.append((u,a,t0,s_)); R.log['松葉']+=1
                                    else: R.log['松葉の終わりだけ']+=1
                            elif q.tag=='octave-shift':
                                if q.get('type')=='stop': shift[u]=0
                                else: shift[u]=(1 if q.get('type')=='down' else -1)*(1 if int(q.get('size') or 8)==8 else 2)
                            elif q.tag=='words':
                                w=(q.text or '').strip(); R.words.append((t0,w,u))
                                if w.startswith(('pizz','arco')): R.prog.append((t0,u,'pizz' if w[0]=='p' else 'arco'))
                elif e.tag=='barline' and first:
                    q=e.find('repeat')
                    if q is not None: setattr(bar,'rs' if q.get('direction')=='forward' else 're',True)
                    q=e.find('ending')
                    if q is not None and q.get('type')=='start': bar.end=q.get('number')
                elif e.tag=='note':
                    d=Q(int(e.findtext('duration') or 0),dv); s=int(e.findtext('staff') or 1)-1; u=(pt,ui[min(s,ns-1)]); chord=e.find('chord') is not None; gr=e.find('grace') is not None; v=(u,e.findtext('voice'))
                    a=last if chord else t
                    if not chord and not gr: last=t; t+=d; far=max(far,t)
                    if e.find('rest') is not None:
                        if e.find('notations/fermata') is not None: R.fer.append((a,d,u))
                        continue
                    no=e.find('notations'); no=no if no is not None else ET.Element('x'); ty=e.findtext('type')
                    q=e.find('pitch')
                    if q is not None: l=LET.index(q.findtext('step')); o=int(q.findtext('octave')); nom=12*(o+1)+STP[l]+int(q.findtext('alter') or 0); mm=nom+tr
                    else: l,o,nom,mm=0,4,60,60
                    if gr: grace[v].append((len(grace[v]) if not chord else len(grace[v])-1,mm,e)); R.log['前打音']+=1; continue
                    if not chord: E=Obj(h=[],beam=[0]*len(e.findall('beam')),fl={'eighth':1,'16th':2,'32nd':3,'64th':4}.get(ty,0),kind='n',k={'whole':'H1','half':'H2'}.get(ty,'H4'),up=(e.findtext('stem')=='up'))
                    h=Obj(let=(l,o),nom=nom,w=nom,m=mm,y=nom,kk=dict(key),hasacc=e.find('accidental') is not None,shift=shift.get(u,0)); E.h.append(h)
                    n=Obj(part=pt,uid=u,bar=bar,t=a,d=d,m=mm,h=h,e=E,tie=None,gr=[],after=[],trl=None,art=set(),tr=0,alt=0,leg=False,x=float(a-T),v=v,arp=no.find('arpeggiate') is not None); R.ev.append(n)
                    for q in no.findall('articulations/*'): n.art.add({'accent':'acc','strong-accent':'marc','staccato':'st','staccatissimo':'wed','tenuto':'ten'}[q.tag])
                    if no.find('ornaments/trill-mark') is not None or no.find('ornaments/wavy-line') is not None: q=no.find('ornaments/accidental-mark'); n.trl=('tr',q is not None and {'sharp':'#','flat':'b','natural':'n'}[q.text] or None); R.log['トリル']+=1
                    q=no.find('ornaments/tremolo')
                    if q is not None and q.get('type')=='single': n.tr=int(q.text); R.log['連打']+=1
                    elif q is not None: n.alt=int(q.text); n.alts=q.get('type')
                    if no.find('fermata') is not None: R.fer.append((a,d,u))
                    if chord:
                        g0=[x for x in R.ev[-6:-1] if x.e is E]
                        n.art|=g0[0].art; n.tr=n.tr or g0[0].tr; n.arp=n.arp or g0[0].arp; n.leg=g0[0].leg; n.alt=n.alt or g0[0].alt; n.alts=getattr(n,'alts',None) or getattr(g0[0],'alts',None)
                        for x in g0: x.arp=x.arp or n.arp
                    elif grace[v]: # 前の小さい音は、次の音に付ける
                        g=defaultdict(list)
                        for i,mk,_ in grace.pop(v): g[i].append(mk)
                        n.gr=[(i,tuple(x)) for i,x in sorted(g.items())]
                    if not chord:
                        for q in no.findall('slur'):
                            if q.get('type')=='start': slur[v,q.get('number')]=1
                        for q in no.findall('slur'):
                            if q.get('type')=='stop': slur.pop((v,q.get('number')),None)
                        n.leg=any(z[0]==v for z in slur)
                    ts={q.get('type') for q in e.findall('tie')}
                    if 'stop' in ts:
                        c=opn.get((u,mm)) or next((x for (u2,m2),x in opn.items() if u2[0]==pt and m2==mm and x.t+x.d==a),None)
                        if c and c.t+c.d==a: c.tie=n; opn.pop((c.uid,mm),None)
                        else: R.log['始まりのないタイ']+=1; R.words.append((a,'タイ?',u))
                    if 'start' in ts: opn[u,mm]=n
            L=far-T; 
            if first: bar.len=L; bar.tm=TM
            elif L!=bar.len: R.log['長さの合わない小節']+=1; R.words.append((T,f'長さ? {nm} {L}/{bar.len}',(pt,0)))
            T+=bar.len
        for g in grace.values():
            if g: R.log['行き先のない前打音']+=len(g)
        if opn: R.log['終わりのないタイ']+=len(opn)
        if wedge: R.log['終わりのない松葉']+=len(wedge)
    # 2つの音を交互に刻む記号: 書かれた2つの音を合わせた長さの間、交互に鳴らす
    al=defaultdict(list); keep=[]
    import copy
    for n in R.ev: (al[n.v,n.e and id(n.e)].append(n) if n.alt else keep.append(n))
    G=sorted(al.values(),key=lambda L:(L[0].v,L[0].t)); i=0
    while i<len(G):
        a,b=G[i],G[i+1]; assert a[0].alts=='start' and b[0].alts=='stop' and a[0].t+a[0].d==b[0].t,(k,a[0].bar.no,a[0].v)
        full=a[0].d+b[0].d; u=Q(1,2**(a[0].alt+max(len(a[0].e.beam),a[0].e.fl) if len(a[0].e.beam)<a[0].alt else a[0].alt)); N=int(full/u); assert N*u==full
        for j in range(N):
            for q in (a if j%2==0 else b): c=copy.copy(q); c.t=a[0].t+u*j; c.d=u; c.alt=0; c.tie=None; c.leg=True; c.tr=0; c.exp=j>1; keep.append(c)
        R.log['交互の刻み']+=1; i+=2
    R.ev=sorted(keep,key=lambda n:(n.t,n.part,n.uid,n.m)); R.B=B; R.T=sum(b.len for b in B)
    # くり返し
    o=[];s=0;i=0;N=len(B); R.ord=[]
    st=0; i=0; done=set()
    while i<N:
        if B[i].rs and i not in done: st=i
        o.append(i+1)
        if B[i].re and i not in done:
            done.add(i); e1=[j for j in range(st,i+1) if B[j].end=='1']; o+=list(range(st+1,(e1[0] if e1 and i+1<N and B[i+1].end=='2' else i+1)+1)); st=i+1
        i+=1
    R.order=o; return R
if __name__=='__main__':
    for k in map(int,sys.argv[1:] or range(1,8)):
        R=load(k); print('==',k,'小節',len(R.B),'弾く小節',len(R.order),'音',len(R.ev),'長さ',Counter(str(b.len) for b in R.B),dict(R.log))
        r=defaultdict(list)
        for n in R.ev: r[n.part].append(n.m)
        print('  音域',{p:(min(v),max(v),len(v)) for p,v in r.items()}); print('  くり返し',[(b.no,b.rs,b.re,b.end) for b in R.B if b.rs or b.re or b.end]); print('  速さ',[(float(a),b) for a,b in R.temp][:12])
        print('  言葉',sorted({(next((b.no for b in R.B if b.t<=t<b.t+b.len),0),w) for t,w,u in R.words if not w.startswith(('pizz','arco'))})); print('  フェルマータ',sorted({(next(b.no for b in R.B if b.t<=t<b.t+b.len),str(t-next(b.t for b in R.B if b.t<=t<b.t+b.len)),str(d)) for t,d,u in R.fer}))
