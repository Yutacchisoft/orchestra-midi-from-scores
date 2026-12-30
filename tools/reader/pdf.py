import re,zlib,sys
class PDF:
    def __init__(s,fn):
        s.d=open(fn,'rb').read(); s.o={}
        for m in re.finditer(rb'(?<!\d)(\d+)\s+0\s+obj\b',s.d):
            e=s.d.find(b'endobj',m.end()); s.o[int(m[1])]=s.d[m.end():e]
        for k in list(s.o):
            if b'/ObjStm' in s.o[k][:400]:
                b=s.stream(k); h=s.o[k].split(b'stream')[0]
                n=int(re.search(rb'/N\s+(\d+)',h)[1]); f=int(re.search(rb'/First\s+(\d+)',h)[1])
                v=list(map(int,b[:f].split()))
                for i in range(n):
                    a=v[2*i+1]; z=v[2*i+3] if i+1<n else len(b)-f
                    s.o.setdefault(v[2*i],b[f+a:f+z])
    def head(s,k): return s.o[k].split(b'stream')[0]
    def stream(s,k):
        b=s.o[k]; i=b.find(b'stream')+6; i+=2 if b[i:i+2]==b'\r\n' else 1
        r=b[i:]; 
        if b'FlateDecode' in b[:i]: return zlib.decompressobj().decompress(r)
        return r
    def pages(s):
        root=[k for k in s.o if re.search(rb'/Type\s*/Catalog',s.head(k))][0]
        out=[]
        def w(k):
            h=s.head(k)
            if re.search(rb'/Type\s*/Pages',h):
                for x in re.findall(rb'(\d+)\s+0\s+R',re.search(rb'/Kids\s*\[(.*?)\]',h,re.S)[1]): w(int(x))
            else: out.append(k)
        w(int(re.search(rb'/Pages\s+(\d+)',s.head(root))[1])); return out
    def content(s,k):
        h=s.head(k); m=re.search(rb'/Contents\s*(\[.*?\]|\d+\s+0\s+R)',h,re.S)
        if m[1][:1]!=b'[' and s.o[int(m[1].split()[0])].strip()[:1]==b'[': m=re.search(rb'(\[.*?\])',s.o[int(m[1].split()[0])],re.S) # 中身の一覧が別の場所にある
        return b'\n'.join(s.stream(int(x)) for x in re.findall(rb'(\d+)\s+0\s+R',m[1]))
if __name__=='__main__':
    p=PDF(sys.argv[1]); g=p.pages(); print(len(g),p.head(g[1])[:900]); c=p.content(g[1]); print(len(c)); print(c[:2500].decode('latin1'))
