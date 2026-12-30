# make_sounds.py 元.sf2 [確認用の .sf2 を出すフォルダ] : midi/ の曲が使う楽器ごとに sounds/番号.bin を作る（設定はそのまま。音は可逆の FLAC）
# .bin = 設定部分の長さ(4バイト) + 音を除いた .sf2 + FLAC。打楽器は、使わない音の録音だけを省く（残響の量が全体の平均で決まるので、設定は残す）
import struct,sys,os,mmap,glob,subprocess,tempfile
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
from instruments import instruments
f=open(sys.argv[1],'rb'); d=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ); out=sys.argv[2] if len(sys.argv)>2 else None
C={}; INFO=b''
def walk(a,b):
    global INFO
    while a<b:
        i=d[a:a+4]; n=struct.unpack('<I',d[a+4:a+8])[0]
        if i==b'LIST':
            if d[a+8:a+12]==b'INFO': INFO=d[a:a+8+n+(n&1)]
            else: walk(a+12,a+8+n)
        else: C[i]=(a+8,n)
        a+=8+n+(n&1)
walk(12,len(d))
def recs(k,s): a,n=C[k]; return [d[a+i:a+i+s] for i in range(0,n,s)]
ph,pb,pg,ih,ib,ig,sh=[recs(k,s) for k,s in ((b'phdr',38),(b'pbag',4),(b'pgen',4),(b'inst',22),(b'ibag',4),(b'igen',4),(b'shdr',46))]
pm,im=recs(b'pmod',10),recs(b'imod',10); smpl=C[b'smpl'][0]; sm24=C.get(b'sm24')
u2=lambda b,o:struct.unpack_from('<H',b,o)[0]
def bags(B,G,M,a,b): # -> [(gens,mods)]
    return [(G[u2(B[i],0):u2(B[i+1],0)],M[u2(B[i],2):u2(B[i+1],2)]) for i in range(a,b)]
def build(bank,prog,keys=None):
    k=next(i for i,p in enumerate(ph[:-1]) if (u2(p,20),u2(p,22))==(prog,bank)); P=bags(pb,pg,pm,u2(ph[k],24),u2(ph[k+1],24))
    tiny=min((i for i,r in enumerate(sh[:-1]) if u2(r,44)==1),key=lambda i:struct.unpack_from('<I',sh[i],24)[0]-struct.unpack_from('<I',sh[i],20)[0])
    I={}; S={}; SD=bytearray(); nI=[]; nS=[]
    def smp(s):
        if s in S: return S[s]
        S[s]=len(nS); nS.append(None); r=bytearray(sh[s]); st,en,ls,le,rate=struct.unpack_from('<5I',r,20); o=len(SD)//2
        SD.extend(d[smpl+2*st:smpl+2*en]); SD.extend(bytes(92)); struct.pack_into('<4I',r,20,o,o+en-st,o+ls-st,o+le-st); nS[S[s]]=(r,s); return S[s]
    def inst(i):
        if i in I: return I[i]
        Z=[]
        for g,m in bags(ib,ig,im,u2(ih[i],20),u2(ih[i+1],20)):
            kr=next((x[2:4] for x in g if u2(x,0)==43),None)
            skip=keys and kr and not any(kr[0]<=q<=kr[1] for q in keys)
            Z.append(([struct.pack('<HH',53,smp(tiny if skip else u2(x,2))) if u2(x,0)==53 else x for x in g],m))
        I[i]=len(nI); nI.append((ih[i][:20],Z)); return I[i]
    PZ=[]
    for g,m in P:
        kr=next((x[2:4] for x in g if u2(x,0)==43),None)
        PZ.append(([struct.pack('<HH',41,inst(u2(x,2))) if u2(x,0)==41 else x for x in g],m))
    for q in range(len(nS)): # 左右の組は番号を付け直す。組の相手が無ければ単独にする
        r,s=nS[q]; l=u2(r,42); t=u2(r,44)
        if t in(2,4) and l in S: struct.pack_into('<H',r,42,S[l])
        elif t in(2,4): struct.pack_into('<HH',r,42,0,1)
    def pack(items,hsz):
        H,B,G,M=[],[],[],[]
        for h,Z in items:
            H.append((h,len(B)))
            for g,m in Z: B.append(struct.pack('<HH',len(G),len(M))); G+=g; M+=m
        n=len(B); B.append(struct.pack('<HH',len(G),len(M))); return H,n,b''.join(B),b''.join(G)+bytes(4),b''.join(M)+bytes(10)
    H,n,B,G,M=pack([(ph[k],PZ)],38); hp=b''.join(h[:24]+struct.pack('<H',x)+h[26:] for h,x in H)+b'EOP'.ljust(20,b'\0')+struct.pack('<HHH',0,0,n)+bytes(12)
    H,n,B2,G2,M2=pack(nI,22); hi=b''.join(h+struct.pack('<H',x) for h,x in H)+b'EOI'.ljust(20,b'\0')+struct.pack('<H',n)
    hs=b''.join(bytes(r) for r,_ in nS)+b'EOS'.ljust(46,b'\0'); ck=lambda i,b:i+struct.pack('<I',len(b))+b+(b'\0' if len(b)&1 else b'')
    pd=b'pdta'+ck(b'phdr',hp)+ck(b'pbag',B)+ck(b'pmod',M)+ck(b'pgen',G)+ck(b'inst',hi)+ck(b'ibag',B2)+ck(b'imod',M2)+ck(b'igen',G2)+ck(b'shdr',hs)
    body=b'sfbk'+INFO+ck(b'LIST',b'sdta'+ck(b'smpl',bytes(SD)))+ck(b'LIST',pd); return ck(b'RIFF',body)
use=set(); keys={}; os.makedirs(here+'/sounds',exist_ok=True)
for p in glob.glob(here+'/midi/*.mid'): i,k=instruments(p); use|=set(i); [keys.setdefault(x,set()).update(k) for x in i if x[:4]=='drum'] # 使う鍵は打楽器の組ごとに集める
T=0
for n in sorted(use):
    b=build(128,int(n[4:] or 0),keys[n]) if n[:4]=='drum' else build(0,int(n)); i=b.index(b'LIST',12+len(INFO))+12; n0=struct.unpack('<I',b[i+4:i+8])[0]; assert b[i:i+4]==b'smpl'
    if out: os.makedirs(out,exist_ok=True); open(f'{out}/{n}.sf2','wb').write(b)
    head=b[:i-12]+b[i+8+n0:]
    with tempfile.TemporaryDirectory() as t: # ファイルに書かせる（長さが先頭に入る。無いと Safari が読めない）
        open(t+'/a.raw','wb').write(b[i+8:i+8+n0]); subprocess.run(['flac','--silent','--best','--force-raw-format','--endian=little','--sign=signed','--channels=1','--bps=16','--sample-rate=44100','--no-padding','-o',t+'/a.flac',t+'/a.raw'],check=True); fl=open(t+'/a.flac','rb').read()
    o=struct.pack('<I',len(head))+head+fl; open(f'{here}/sounds/{n}.bin','wb').write(o); T+=len(o); print(n,'%.2fMB'%(len(o)/1e6))
print('合計 %.1fMB'%(T/1e6))
