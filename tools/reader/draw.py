# PDF の描画命令を、文字(記号)・線・塗りの図形・曲線の一覧にする
import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pdf import PDF
def mul(a,b): return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3],a[4]*b[0]+a[5]*b[2]+b[4],a[4]*b[1]+a[5]*b[3]+b[5])
def ap(m,x,y): return (m[0]*x+m[2]*y+m[4],m[1]*x+m[3]*y+m[5])
def toks(c):
    i=0;n=len(c)
    W=b' \t\r\n\x00\x0c'; D=b' \t\r\n\x00\x0c()<>[]/%'
    while i<n:
        ch=c[i:i+1]
        if ch in (b' ',b'\t',b'\r',b'\n',b'\x00',b'\x0c'): i+=1
        elif ch==b'(':
            i+=1;d=1;o=bytearray()
            while i<n:
                k=c[i]
                if k==92:
                    i+=1;k=c[i]
                    if 48<=k<=55:
                        j=i
                        while j<i+3 and j<n and 48<=c[j]<=55: j+=1
                        o.append(int(c[i:j],8)&255); i=j; continue
                    m={110:10,114:13,116:9,98:8,102:12}
                    if k==13:
                        i+=1
                        if c[i]==10: i+=1
                        continue
                    if k==10: i+=1; continue
                    o.append(m.get(k,k)); i+=1; continue
                if k==40: d+=1
                if k==41:
                    d-=1
                    if d==0: i+=1; break
                o.append(k); i+=1
            yield bytes(o)
        elif c[i:i+2] in (b'<<',b'>>'): i+=2
        elif ch==b'<':
            j=c.find(b'>',i); h=re.sub(rb'\s',b'',c[i+1:j]); yield bytes.fromhex((h+b'0'*(len(h)%2)).decode()); i=j+1
        elif ch in (b'[',b']'): yield ch.decode(); i+=1
        elif ch==b'%':
            while i<n and c[i] not in b'\r\n': i+=1
        else:
            j=i+1
            while j<n and c[j] not in D: j+=1
            t=c[i:j].decode('latin1'); i=j
            try: yield float(t)
            except ValueError: yield t
class Fonts:
    def __init__(s,p,pg):
        h=p.head(pg); r=h
        m=re.search(rb'/Resources\s+(\d+)\s+0\s+R',h)
        if m: r=p.head(int(m[1]))
        m=re.search(rb'/Font\s+(\d+)\s+0\s+R',r)
        r=p.head(int(m[1])) if m else (re.search(rb'/Font\s*<<(.*?)>>',r,re.S) or [0,b''])[1]
        s.f={}
        for a,b in re.findall(rb'/([\w.]+)\s+(\d+)\s+0\s+R',r):
            b=int(b); f=p.head(b); two=b'/Type0' in f; w={}; dw=1000
            m=re.search(rb'/BaseFont\s*/([^\s/<>]+)',f); nm=m[1].decode('latin1').split('+')[-1] if m else 'T3'+str(b) # 名前のない字体（古いLilyPond）
            if two:
                d=int(re.search(rb'/DescendantFonts\s*\[?\s*(\d+)',f)[1]); g=p.head(d)
                if b'/BaseFont' not in g: g=p.head(int(re.search(rb'(\d+)\s+0\s+R',g)[1]))
                m=re.search(rb'/DW\s+(\d+)',g); dw=int(m[1]) if m else 1000
                m=re.search(rb'/W\s+(\d+)\s+0\s+R',g); t=p.head(int(m[1])) if m else g[g.find(b'/W ')+3 if b'/W ' in g else g.find(b'/W[')+2:]
                L=[x for x in toks(t)]
                i=0
                if L and L[0]=='[': i=1
                while i<len(L) and isinstance(L[i],float):
                    if L[i+1]=='[':
                        c=int(L[i]); i+=2
                        while L[i]!=']': w[c]=L[i]; c+=1; i+=1
                        i+=1
                    else:
                        for c in range(int(L[i]),int(L[i+1])+1): w[c]=L[i+2]
                        i+=3
            else:
                m=re.search(rb'/FirstChar\s+(\d+)',f); fc=int(m[1]) if m else 0
                m=re.search(rb'/Widths\s*\[(.*?)\]',f,re.S); m2=re.search(rb'/Widths\s+(\d+)\s+0\s+R',f)
                t=m[1] if m else (p.head(int(m2[1])) if m2 else b'')
                for i,v in enumerate(re.findall(rb'[-\d.]+',t)): w[fc+i]=float(v)
            m=re.search(rb'/FontMatrix\s*\[\s*([\d.]+)',f)
            if m and b'/Type3' in f: w={c:v*float(m[1])*1000 for c,v in w.items()}
            u={}
            m=re.search(rb'/ToUnicode\s+(\d+)',f)
            if m:
                t=p.stream(int(m[1])).decode('latin1')
                for blk in re.findall(r'beginbfchar(.*?)endbfchar',t,re.S):
                    for x,y in re.findall(r'<(\w+)>\s*<(\w+)>',blk): u[int(x,16)]=bytes.fromhex(y).decode('utf-16-be','replace')
                for blk in re.findall(r'beginbfrange(.*?)endbfrange',t,re.S):
                    for x,y,z in re.findall(r'<(\w+)>\s*<(\w+)>\s*<(\w+)>',blk):
                        for k in range(int(x,16),int(y,16)+1): u[k]=chr(int(z[-4:],16)+k-int(x,16))
                    for x,y,z in re.findall(r'<(\w+)>\s*<(\w+)>\s*\[(.*?)\]',blk,re.S):
                        for k,h in enumerate(re.findall(r'<(\w+)>',z)): u[int(x,16)+k]=bytes.fromhex(h).decode('utf-16-be','replace')
            m=re.search(rb'/Encoding\s+(\d+)\s+0\s+R',f)
            if m and not two and b'/Differences' in p.head(int(m[1])) and nm.startswith('Emmentaler'): # LilyPond: 記号の名前が分かる
                c=0
                for x in re.search(rb'/Differences\s*\[(.*?)\]',p.head(int(m[1])),re.S)[1].replace(b'/',b' /').split():
                    if x[:1]==b'/': u[c]='@'+x[1:].decode(); c+=1
                    else: c=int(x)
            s.f[a.decode()]=(nm,two,w,dw,u)
def draw(p,pg,ctm0=(1,0,0,1,0,0),form=False):
    F=Fonts(p,pg).f; G=[];LN=[];FL=[];CV=[]
    ctm=ctm0;lw=1;st=[];a=[];path=[];cur=None;cv=False
    font=None;fs=1;tm=lm=ctm;tl=0;tc=0;tw=0;tz=1
    def show(b):
        nonlocal tm
        nm,two,w,dw,u=F[font]
        cs=[b[i]*256+b[i+1] for i in range(0,len(b)-1,2)] if two else list(b)
        for c in cs:
            m=mul(tm,ctm); G.append((m[4],m[5],nm,c,abs(fs*m[3]) or abs(fs*m[1]),u.get(c, chr(c) if not two else '?')))
            adv=(w.get(c,dw if two else 0)/1000*fs+tc+(tw if c==32 and not two else 0))*tz
            tm=mul((1,0,0,1,adv,0),tm)
    for t in toks(p.stream(pg) if form else p.content(pg)):
        if not isinstance(t,str) or t in '[]' or t[0]=='/': a.append(t); continue
        if t=='q': st.append((ctm,lw))
        elif t=='Q':
            if st: ctm,lw=st.pop()
        elif t=='cm': ctm=mul(tuple(a[-6:]),ctm)
        elif t=='w': lw=a[-1]
        elif t=='m': cur=ap(ctm,*a[-2:]); path.append([cur])
        elif t=='l': cur=ap(ctm,*a[-2:]); path[-1].append(cur)
        elif t=='c': cv=True; path[-1].append(ap(ctm,*a[-2:]))
        elif t in('v','y'): cv=True; path[-1].append(ap(ctm,*a[-2:]))
        elif t=='re':
            x,y,w,h=a[-4:]; path.append([ap(ctm,x,y),ap(ctm,x+w,y),ap(ctm,x+w,y+h),ap(ctm,x,y+h)])
        elif t in('S','s'):
            k=abs(ctm[0]) or abs(ctm[1])
            for q in path:
                if cv: CV.append(q)
                else:
                    for i in range(len(q)-1): LN.append((*q[i],*q[i+1],lw*k))
            path=[];cv=False
        elif t in('f','f*','F','B','B*','b','b*'):
            for q in path: (CV if cv else FL).append(q)
            path=[];cv=False
        elif t=='n': path=[];cv=False
        elif t=='Do': # 入れ子の部品
            h=p.head(pg); m=re.search(rb'/XObject\s+(\d+)\s+0\s+R',h); x=p.head(int(m[1])) if m else h; m=re.search(rb'/'+a[-1][1:].encode()+rb'\s+(\d+)\s+0\s+R',x)
            if m and b'/Form' in p.head(int(m[1])):
                for o,q in zip((G,LN,FL,CV),draw(p,int(m[1]),ctm,True)): o.extend(q)
        elif t=='BT': tm=lm=(1,0,0,1,0,0)
        elif t=='Tf': font=a[-2][1:]; fs=a[-1]
        elif t=='Tm': tm=lm=tuple(a[-6:])
        elif t in('Td','TD'):
            if t=='TD': tl=-a[-1]
            lm=mul((1,0,0,1,a[-2],a[-1]),lm); tm=lm
        elif t=='TL': tl=a[-1]
        elif t=='T*': lm=mul((1,0,0,1,0,-tl),lm); tm=lm
        elif t=='Tc': tc=a[-1]
        elif t=='Tw': tw=a[-1]
        elif t=='Tz': tz=a[-1]/100
        elif t=='Tj': show(a[-1])
        elif t=="'": lm=mul((1,0,0,1,0,-tl),lm); tm=lm; show(a[-1])
        elif t=='TJ':
            i=len(a)-1-a[::-1].index('[')
            for x in a[i+1:]:
                if isinstance(x,bytes): show(x)
                elif isinstance(x,float): tm=mul((1,0,0,1,-x/1000*fs*tz,0),tm)
        a=[]
    return G,LN,FL,CV
if __name__=='__main__':
    from collections import Counter,defaultdict
    p=PDF(sys.argv[1]); C=Counter();ex={}
    for n,pg in enumerate(p.pages(),1):
        G,LN,FL,CV=draw(p,pg)
        if n in(1,2): print(n,len(G),len(LN),len(FL),len(CV),Counter(round(l[4],2) for l in LN))
        for g in G: C[g[2],g[3],round(g[4],1)]+=1; ex.setdefault((g[2],g[3],round(g[4],1)),(n,round(g[0]),round(g[1]),g[5]))
    for k,v in sorted(C.items()):
        if len(sys.argv)>2 or not re.search('Times|Plantin|TextStd',k[0]): print(k,v,ex[k])
