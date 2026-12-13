"""Independent contour checks, WOFF decompression and rendered character checks."""
import struct,zlib,json,sys
from pathlib import Path
from design import outlines,PATHS,area
from font import verify,ORDER
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def hit(a,b,c,d):
    for k in (0,1):
        if max(a[k],b[k])<min(c[k],d[k]) or max(c[k],d[k])<min(a[k],b[k]): return False
    return cross(a,b,c)*cross(a,b,d)<=0 and cross(c,d,a)*cross(c,d,b)<=0
def geometry(weight=3,tracking=0,core=1,overrides=None):
    total=0; points=0; margin=1e9
    for ch in sorted(PATHS):
        ps,adv=outlines(ch,weight,tracking,core,(overrides or {}).get(ch))
        edges=[]
        for j,p in enumerate(ps):
            if len(p)<3 or not area(p) or len(set(p))!=len(p): raise ValueError('Degenerate: '+ch)
            total+=1; points+=len(p)
            for i,(a,b) in enumerate(zip(p,p[1:]+p[:1])):
                margin=min(margin,a[0],adv-a[0])
                if not (0<a[0]<adv and -160<=a[1]<=840): raise ValueError('Bounds: '+ch)
                for k,h,c,d in edges:
                    if k==j and (i-h==1 or i-h==len(p)-1):continue
                    if hit(a,b,c,d):raise ValueError('Intersection: '+ch)
                edges.append((j,i,a,b))
    return dict(contours=total,points=points,minimum_side_bearing=margin)
def same_woff(font,web):
    sig,flavor,size,n,res,sfnt=struct.unpack_from('>4sIIHHI',web)
    assert (sig,flavor,size,n,res,sfnt)==(b'wOFF',65536,len(web),10,0,len(font))
    for i in range(n):
        tag,pos,comp,raw,chk=struct.unpack_from('>4sIIII',web,44+20*i)
        ref,cs,p,length=struct.unpack_from('>4sIII',font,12+16*i)
        assert (tag,chk,raw)==(ref,cs,length)
        data=web[pos:pos+comp]
        assert (zlib.decompress(data) if comp<raw else data)==font[p:p+length]
def check(folder):
    from PIL import ImageFont
    meta=json.loads((folder/'build.json').read_text())
    ttf=folder/(meta['family'].replace(' ','')+'-Regular.ttf')
    data=ttf.read_bytes(); report=verify(data)
    assert report['sha256']==meta['sha256']
    same_woff(data,ttf.with_suffix('.woff').read_bytes())
    geom=geometry(**{k:meta[k] for k in ['tracking','weight','core','overrides']})
    for px in (24,48,96,180):
        f=ImageFont.truetype(str(ttf),px)
        assert f.getname()==(meta['family'],'Regular')
        masks=[bytes(f.getmask(c)) for c in ORDER[2:]]
        assert all(any(m) for m in masks) and len(set(masks))==62
        assert f.getlength(' ')==f.getlength(chr(160)) and not f.getmask(' ').getbbox()
        assert len(set(f.getlength(c) for c in '0123456789'))==1
    if ttf.with_suffix('.fcp').exists():assert ttf.with_suffix('.fcp').read_bytes().startswith(b'\x89FCP\r\n\x1a\n')
    return dict(**report,**geom,render_px=[24,48,96,180],woff_matches=True)
if __name__=='__main__':
    print(json.dumps(check(Path(sys.argv[1])),indent=2))
