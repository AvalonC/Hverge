"""Small TrueType + WOFF writer for polygonal, unhinted Latin display fonts."""
import struct, zlib, string, json, hashlib
from pathlib import Path
from design import outlines,PATHS,area
def pack(fmt,*v): return struct.pack('>'+fmt,*v)
def pad(data): return data+b'\0'*(-len(data)%4)
def check(data): return sum(v[0] for v in struct.iter_unpack('>I',pad(data)))&0xffffffff
def bounds(points):
    if not points: return (0,0,0,0)
    x,y=zip(*points)
    return min(x),min(y),max(x),max(y)
def u16(*v): return pack('H'*len(v),*v)
def s16(*v): return pack('h'*len(v),*v)
ORDER=['.notdef',' ']+list(string.digits+string.ascii_uppercase+string.ascii_lowercase)
VERSION=0x10000
def glyf(loops):
    if not loops:return b''
    pts=sum(loops,[])
    end=[]; n=-1
    for p in loops:
        n+=len(p); end.append(n)
    header=s16(len(loops),*bounds(pts))+u16(*end,0)
    prev=[(0,0)]+pts[:-1]
    return pad(header+bytes([1])*len(pts)+b''.join(s16(*(p[i]-q[i] for p,q in zip(pts,prev))) for i in (0,1)))

def cmap():
    spans=[(32,32),(48,57),(65,90),(97,122),(160,160),(65535,65535)]
    n=len(spans)
    start,end=zip(*spans)
    delta=[(ORDER.index(chr(i))-i)&65535 for i in start[:-2]]+[(-159)&65535,1]
    table=u16(4,16+8*n,0,2*n,8,2,4,*end,0,*start,*delta,*([0]*n))
    return u16(0,2)+pack('HHIHHI',0,3,20,3,1,20)+table

def names(family):
    post=family.replace(' ','')+'-Regular'
    data={1:family,2:'Regular',3:'1.000;NONE;'+post,4:family+' Regular',5:'Version 1.000',6:post,
          10:'Hexagonal display typeface.'}
    buf=b''; records=b''
    for i,s in data.items():
        enc=s.encode('utf-16-be')
        records+=u16(3,1,0x409,i,len(enc),len(buf)); buf+=enc
    return u16(0,len(data),6+len(records))+records+buf

def tables(glyphs,family,weight):
    blobs=[]; loc=[0]; metrics=[]; hmtx=b''
    for ch,(loops,adv) in glyphs.items():
        blob=glyf(loops); blobs.append(blob); loc.append(loc[-1]+len(blob))
        box=bounds(sum(loops,[]))
        metrics.append((adv,box[0],adv-box[2],box[2]))
        hmtx+=pack('Hh',adv,box[0])
    bbox=bounds([pt for loops,adv in glyphs.values() for p in loops for pt in p])
    maxpts=max(sum(map(len,ps)) for ps,w in glyphs.values())
    maxloops=max(len(ps) for ps,w in glyphs.values())
    count=len(glyphs)
    # 2026-12-13, seconds since the TrueType epoch.
    date=3879964800
    head=pack('IIIIHHQQ',VERSION,VERSION,0,0x5f0f3cf5,3,1000,date,date)+s16(*bbox)+u16(0,8,2,1,0)
    asc,desc=840,-160
    advs,lsbs,rsbs,extents=zip(*metrics)
    hhea=pack('I',VERSION)+s16(asc,desc,80,max(advs),min(lsbs),min(rsbs),max(extents),1,0,0,0,0,0,0,0,count)
    maxp=pack('I',VERSION)+u16(count,maxpts,maxloops,0,0,1,0,0,0,0,0,0,0,0)
    os2=u16(4,round(sum(advs)/count),400,5,0)+s16(650,600,0,75,650,600,0,350,round(weight*20),300,0)
    os2+=bytes([4,0,0,0,0,0,0,0,0,0])+pack('IIII',3,0,0,0)+b'NONE'+u16(0xc0,32,160)
    os2+=s16(asc,desc,80)+u16(asc,-desc)+pack('II',0,0)+s16(480+2*round(weight*.94*10),640+2*round(weight*20/3**.5))+u16(0,32,1)
    post=pack('IihhIIIII',0x20000,0,-100,55,0,0,0,0,0)+u16(count,0,3,*(ord(ch)-29 for ch in ORDER[2:]))
    return {'head':head,'hhea':hhea,'maxp':maxp,'OS/2':os2,'hmtx':hmtx,'cmap':cmap(),'loca':pack('I'*len(loc),*loc),'glyf':b''.join(blobs),'name':names(family),'post':post}

def encode(t):
    n=len(t); k=n.bit_length()-1; span=16<<k
    header=pack('IHHHH',VERSION,n,span,k,16*n-span)
    offset=12+16*n; records=b''; body=b''; entries=[]
    for tag,raw in sorted(t.items()):
        chk=check(raw)
        entries.append((tag,chk,raw))
        records+=pack('4sIII',tag.encode(),chk,offset+len(body),len(raw))
        if tag=='head': pos=offset+len(body)+8
        body+=pad(raw)
    font=bytearray(header+records+body)
    adjust=pack('I',(0xb1b0afba-check(font))&0xffffffff)
    font[pos:pos+4]=adjust
    records=b''; body=b''; offset=44+20*n
    for tag,chk,raw in entries:
        if tag=='head': raw=raw[:8]+adjust+raw[12:]
        data=min(raw,zlib.compress(raw,9),key=len)
        records+=pack('4sIIII',tag.encode(),offset+len(body),len(data),len(raw),chk)
        body+=pad(data)
    woff=pack('4sIIHHIHHIIIII',b'wOFF',VERSION,offset+len(body),n,0,len(font),1,0,0,0,0,0,0)+records+body
    return bytes(font),woff

def verify(data):
    if check(data)!=0xb1b0afba: raise ValueError('Invalid sfnt checksum')
    n=struct.unpack_from('>H',data,4)[0]
    t={}
    for i in range(n):
        tag,checksum,off,size=struct.unpack_from('>4sIII',data,12+i*16)
        raw=data[off:off+size]
        if tag==b'head': raw=raw[:8]+bytes(4)+raw[12:]
        if len(raw)!=size or check(raw)!=checksum: raise ValueError('Table checksum: '+str(tag))
        t[tag.decode()]=raw
    if struct.unpack_from('>H',t['maxp'],4)[0]!=len(ORDER) or t['cmap']!=cmap(): raise ValueError('Incomplete mapping')
    if encode(t)[0]!=data: raise ValueError('Unexpected sfnt layout')
    return {'sha256':hashlib.sha256(data).hexdigest(),'glyphs':len(ORDER),'letters_digits':62,'space':['U+0020','U+00A0'],'tables':sorted(t)}

def build(dest,weight=3,tracking=0,core=1,overrides=None,family='Hverge'):
    overrides=overrides or {}
    glyphs={ch:outlines(ch,weight,tracking,core,overrides.get(ch)) for ch in ORDER}
    t=tables(glyphs,family,weight)
    font,web=encode(t)
    report=verify(font)
    report.update(family=family,weight=weight,tracking=tracking,core=core,overrides=overrides)
    dest=Path(dest); dest.mkdir(parents=True,exist_ok=True)
    stem=family.replace(' ','')+'-Regular'
    (dest/(stem+'.ttf')).write_bytes(font)
    (dest/(stem+'.woff')).write_bytes(web)
    (dest/'build.json').write_text(json.dumps(report,indent=2),encoding='utf8')
    return report
