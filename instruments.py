# 曲で使う楽器の番号（打楽器は drum、標準でない組は drum48 のように番号を付ける）と、使う打楽器の鍵
import struct
def instruments(p):
    d=open(p,'rb').read(); i=14; S=set(); K=set()
    while i<len(d):
        n=struct.unpack('>I',d[i+4:i+8])[0]; j=i+8; e=j+n; st=0; kit=0
        while j<e:
            while d[j]&128: j+=1
            j+=1
            if d[j]>=128: st=d[j]; j+=1
            if st==255 or st in(240,247):
                j+=st==255; l=0
                while 1:
                    b=d[j]; j+=1; l=l<<7|b&127
                    if b<128: break
                j+=l
            elif st>>4==12:
                if st&15!=9: S.add('%03d'%d[j])
                else: kit=d[j]
                j+=1
            elif st>>4==13: j+=1
            else:
                if st>>4==9 and st&15==9: S.add('drum%d'%kit if kit else 'drum'); K.add(d[j])
                j+=2
        i=e
    return sorted(S),K

# 曲の長さ（秒）
def duration(p):
    d=open(p,'rb').read(); div=struct.unpack('>H',d[12:14])[0]; ev=[]; i=14; end=0
    def vl(j):
        v=0
        while 1:
            b=d[j]; j+=1; v=v<<7|b&127
            if b<128: return v,j
    while i<len(d):
        n=struct.unpack('>I',d[i+4:i+8])[0]; j=i+8; e=j+n; tk=0; st=0
        while j<e:
            x,j=vl(j); tk+=x
            if d[j]>=128: st=d[j]; j+=1
            if st==255:
                y=d[j]; l,j=vl(j+1)
                if y==0x51: ev.append((tk,int.from_bytes(d[j:j+l],'big')))
                j+=l
            elif st in(240,247): l,j=vl(j); j+=l
            else:
                if st>>4 in(8,9): end=max(end,tk)
                j+=1 if st>>4 in(12,13) else 2
        i=e
    s=0; a=0; q=500000
    for k,v in sorted(ev):
        if k>=end: break
        s+=(k-a)*q; a=k; q=v
    return (s+(end-a)*q)/div/1e6
