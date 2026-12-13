"""Independent rendering, outline, layout and regression checks for the shipping family."""
import json
import struct
import sys
from PIL import ImageFont
from family import BASE, PATHS, REFERENCE, master, styles, spacing, simple, area, hit, bounds
from optics import layout, SAMPLES
from optics.build import read_tables, sha
from unicode18 import OUT, cmap
from unicode18.api import verify, coverage

BASELINE = '928a9001e69cb80fc979a110cc788f94148ec64ec444a251d5340bf56836bfc4'


def geometry(g):
    for c,(ps,w) in g.items():
        l,b,r,t = bounds(sum(ps,[]))
        assert 0<=l<=r<=w and -180<=b<=t<=1000,(c,l,b,r,t)
        assert all(simple(p) for p in ps),c
        if c in BASE:
            edges = []
            for p in ps:
                new = list(zip(p,p[1:]+p[:1]))
                assert not any(hit(a,b,u,v) for a,b in edges for u,v in new),c
                edges.extend(new)


def shape(g,mp,italic,data):
    import test_shape as hb
    hb.select(data)
    kern = spacing(g,italic)
    for txt in list(kern)+SAMPLES+['A–Z','￥2,048.00','Hverge','AEHX 0','🄰']:
        for case in (0,1):
            expected = [(mp[ord(c)],adv,y) for c,x,y,adv in layout(g,kern,txt,case)]
            assert hb.run(txt,case)==expected,(txt,case,expected,hb.run(txt,case))
    for d in range(10):
        assert hb.run('￥'+str(d))[0][1]==888
        assert hb.run('￥'+str(d),kern=0)[0][1]==1000
        assert hb.run('¥'+str(d))[0][1]==700
        assert [i[1] for i in hb.run('￥'+chr(0xff10+d))]==[1000,1000]
    assert hb.run('ǚ')==hb.run('u\u0308\u030c')


def check():
    meta = json.loads((OUT/'build.json').read_text('utf8'))
    seen = set()
    last = {}
    for face,weight,italic in styles():
        file = OUT/('Hverge-'+face+'.ttf')
        data = file.read_bytes()
        t = read_tables(data)
        g = master(weight,italic)
        mp = cmap(data)
        assert len(mp)==1188 and mp=={ord(c):i for i,c in enumerate(REFERENCE) if i}
        assert verify(file,meta,face)['codepoints']==1188
        if face=='Regular':
            assert sha(b''.join(t[k] for k in ('glyf','loca','hmtx','GPOS','cmap')))==BASELINE
        assert struct.unpack_from('>H',t['OS/2'],4)[0]==weight
        assert struct.unpack_from('>i',t['post'],4)[0]==(-12 if italic else 0)*65536
        assert struct.unpack_from('>H',t['head'],44)[0]==(weight==700)+italic*2
        flags = struct.unpack_from('>H',t['OS/2'],62)[0]
        assert bool(flags&1)==italic and bool(flags&32)==(weight==700)
        assert ('Hverge-'+face).encode('utf-16-be') in t['name']
        ft = ImageFont.truetype(str(file),72)
        assert ft.getname() not in seen and ft.getname()[0]=='Hverge'
        seen.add(ft.getname())
        for n in mp:
            c = chr(n)
            if not c.isspace() and n!=0x2800:
                assert ft.getmask(c).getbbox(),(face,c)
        geometry(g)
        for c in list(PATHS)+['￥']:
            ink = -sum(area(p) for p in g[c][0])
            assert ink>last.get((c,italic),0),(face,c)
            last[c,italic] = ink
        if '--shape' in sys.argv:
            shape(g,mp,italic,data)
        print('PASS',face,ft.getname(),flush=True)
    assert len(seen)==18
    assert [r['source'] for r in coverage('A中\u200d\ue000\U0010ffff',0)['characters']]==[
        'native','companion','format','private','unassigned']


if __name__=='__main__':
    check()
