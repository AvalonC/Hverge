"""Native Hverge outlines. Existing IDs and GPOS lookups stay stable."""
import math, unicodedata as ud, string
from design import orient,stroke
from optics import alphabet,kerning,CHARS,CASE
from optics.build import positioning,woff2,sha
from font import u16,s16,pack,tables,encode,bounds
from . import OUT,STEM,cmap
from . import rmb
FAMILY='Hverge'
def shape(points):return orient([(round(x),round(y)) for x,y in points])
def poly(x,y,r,k=6):
    return shape([(x+r*math.cos(math.tau*j/k),y+r*math.sin(math.tau*j/k)) for j in range(k)])
def shift(ps,x=0,y=0,s=1):
    return [[(round(a*s+x),round(b*s+y)) for a,b in p] for p in ps]
def bar(a,b,c,d):return shape([(a,b),(a,d),(c,d),(c,b)])
def accent(n):
    # marks use a common attachment baseline at y=0
    return {
    0x300:[shape([(-132,98),(-50,98),(49,0),(-25,0)])],
    0x301:[shape([(132,98),(50,98),(-49,0),(25,0)])],
    0x302:[shape([(-139,11),(0,98),(139,11),(68,11),(0,46),(-68,11)])],
    0x303:[shape([(-142,6),(-142,57),(-67,98),(62,54),(142,97),(142,45),(67,0),(-62,45)])],
    0x304:[bar(-138,18,138,68)],0x306:[shape([(-140,88),(-80,88),(0,49),(80,88),(140,88),(0,0)])],
    0x307:[poly(0,46,48)],0x308:[poly(-87,46,46),poly(87,46,46)],
    0x309:[shape([(-65,95),(47,95),(77,64),(4,0),(-55,0),(5,54),(-65,54)])],
    0x30a:[poly(0,57,64),poly(0,57,25)[::-1]],
    0x30b:[shape([(x-95,0),(x-36,0),(x+45,101),(x-25,101)]) for x in [-41,91]],
    0x30c:[shape([(-139,88),(0,1),(139,88),(68,88),(0,53),(-68,88)])],
    0x30f:[shape([(x+95,0),(x+36,0),(x-45,101),(x+25,101)]) for x in [-91,41]],
    0x311:[shape([(-134,0),(-80,0),(0,40),(80,0),(134,0),(0,91)])],
    0x31b:[shape([(0,0),(83,47),(83,133),(29,133),(29,79),(-16,50)])],
    0x323:[poly(0,-50,47)],0x324:[poly(-87,-50,46),poly(87,-50,46)],
    0x325:[poly(0,-55,58),poly(0,-55,22)[::-1]],
    0x326:[shape([(-44,-6),(40,-6),(40,-50),(-25,-116),(-67,-116),(0,-48),(-44,-48)])],
    0x327:[shape([(-25,12),(23,12),(23,-22),(80,-52),(80,-88),(0,-138),(-68,-100),(-31,-77),(0,-92),(30,-71),(-25,-40)])],
    0x328:[shape([(10,9),(67,9),(-10,-60),(26,-86),(65,-65),(79,-103),(23,-133),(-64,-72),(-64,-52)])],
    0x32d:[shape([(-138,-84),(0,0),(138,-84),(64,-84),(0,-49),(-64,-84)])],
    0x32e:[shape([(-132,0),(-80,0),(0,-40),(80,0),(132,0),(0,-95)])],
    0x330:[shape([(-142,-94),(-142,-43),(-67,-2),(62,-46),(142,-3),(142,-55),(67,-100),(-62,-55)])],
    0x331:[bar(-132,-72,132,-22)]
    }.get(n)
def native(g=None):
    if g is None:g=alphabet()
    for n in [*range(0xc0,0x250),*range(0x1e00,0x1f00),0x212b]:
        c=chr(n);seq=ud.normalize('NFD',c)
        if len(seq)<2 or seq[0] not in string.ascii_letters:continue
        marks=list(map(ord,seq[1:]))
        if not all(accent(m) for m in marks):continue
        ps,w=g[seq[0]];ps=ps[:];above=740 if seq[0].isupper() else 573
        for m in marks:
            if m==0x31b:ps+=shift(accent(m),w-105,above-169)
            elif m>0x31b:ps+=shift(accent(m),w//2+(100 if m==0x328 else 0),-22)
            else:
                ps+=shift(accent(m),w//2,above);above+=139 if m==0x30a else 121
        g[c]=ps,w
    # Joined forms keep both counter shapes. Fullwidth and enclosed forms are real spacing variants.
    for c,pair in zip('ÆæŒœĲĳ',['AE','ae','OE','oe','IJ','ij']):
        g[c]=(shift(g[pair[0]][0],0,65,.8)+shift(g[pair[1]][0],545,65,.8),1100)
    for c,base in zip('ØøŁłĐđĦħŦŧ','OoLlDdHhTt'):
        ps,w=g[base];cy=268 if base.islower() else 355
        cut=shape([(78,cy-260),(128,cy-292),(622,cy+260),(572,cy+292)]) if c in 'ØøŁł' else bar(5,cy-25,258,cy+25)
        g[c]=ps+[cut],w
    for c,base in [('¡','!'),('¿','?')]:
        ps,w=g[base];g[c]=[[(w-x,710-y) for x,y in p] for p in ps],w
    for c,base in zip('ªº¹²³⁰ⁱ⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿ','ao1230i456789+−=()n'):
        g[c]=shift(g[base][0],8,314,.56),410
    for c,base in zip('₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎','0123456789+−=()'):
        g[c]=shift(g[base][0],8,-138,.56),410
    for c,k in zip('¨¯´¸ˇ˘˙˚˛˜˝',[8,4,1,39,12,6,7,10,40,3,11]):
        g[c]=shift(accent(0x300+k),200,578 if k<39 else -18),400
    for c,left,right in [('¼','1','4'),('½','1','2'),('¾','3','4')]:
        g[c]=shift(g[left][0],0,360,.49)+[shape([(133,0),(192,0),(668,710),(609,710)])]+shift(g[right][0],457,0,.49),800
    g['¬']=[shape([(101,442),(599,442),(599,213),(542,213),(542,385),(101,385)])],700
    g['¤']=[poly(350,355,243),poly(350,355,182)[::-1]]+[shape([(350+sx*x,355+sy*y) for x,y in [(101,187),(208,294),(251,250),(147,147)]]) for sx in (1,-1) for sy in (1,-1)],700
    g['¥']=[shape([(33,691),(111,691),(350,402),(589,691),(667,691),(381,340),(381,0),(319,0),(319,340)]),bar(120,285,580,336),bar(120,157,580,208)],700
    g['µ']=g['u'][0]+[bar(175,-155,229,68)],684
    g['Ð']=g['D'][0]+[bar(7,340,248,390)],700
    g['ð']=g['o'][0]+[shape([(162,698),(226,733),(574,467),(520,424)]),shape([(203,568),(409,736),(461,715),(257,540)])],684
    for c,h in [('Þ',720),('þ',557)]:
        g[c]=[bar(81,h-720,142,h),shape([(135,h-112),(420,h-112),(608,h-222),(608,h-490),(420,h-600),(135,h-600)]),shape([(141,h-173),(397,h-173),(549,h-259),(549,h-453),(397,h-539),(141,h-539)])[::-1]],690
    g['ß']=[shape([(70,-40),(70,504),(283,641),(504,513),(504,377),(424,333),(604,231),(604,95),(426,-5),(252,93),(252,158),(426,60),(544,128),(544,199),(308,333),(444,411),(444,479),(283,573),(130,474),(130,-40)])],684
    g['ı']=[bar(123,0,182,536)],305
    g['ĸ']=[bar(60,0,117,536),shape([(105,257),(520,533),(616,533),(220,268),(610,0),(512,0)])],684
    for c,b in [('Ŀ','L'),('ŀ','l')]:
        g[c]=g[b][0]+[poly(484,390,46)],g[b][1]
    g['ŉ']=shift(g['n'][0],124)+shift(g['’'][0],-260,-35),808
    for c,b in [('Ŋ','N'),('ŋ','n')]:
        g[c]=g[b][0]+[shape([(540,175),(598,214),(598,-62),(443,-155),(354,-106),(354,-42),(443,-91),(540,-32)])],g[b][1]
    g['ſ']=[shape([(103,0),(160,0),(160,523),(322,618),(437,555),(437,620),(322,684),(103,560)])],500
    for c,v in zip('       　',[500,1000,333,250,167,286,222,1000]):g[c]=[],v
    for n in range(33,127):
        ps,w=g[chr(n)];g[chr(n+0xfee0)]=shift(ps,(1000-w)//2),1000
    for n in range(256):
        g[chr(0x2800+n)]=[poly(202+282*x,671-208*y,76) for j,(x,y) in enumerate([(0,0),(0,1),(0,2),(1,0),(1,1),(1,2),(0,3),(1,3)]) if n&(1<<j)],686
    for start,chars,kind in [(0x24b6,string.ascii_uppercase,0),(0x24d0,string.ascii_lowercase,0),(0x2460,'123456789',0),(0x24ea,'0',0),(0x1f130,string.ascii_uppercase,1),(0x1f110,string.ascii_uppercase,2)]:
        for j,c in enumerate(chars):
            ps,w=g[c]
            left=shape([(176,722),(38,584),(38,126),(176,-12),(213,25),(96,147),(96,563),(213,685)])
            loops=[poly(491,355,455,32),poly(491,355,410,32)[::-1]] if kind==0 else [bar(54,-82,928,792),bar(103,-33,879,743)[::-1]] if kind==1 else [left,[(982-x,y) for x,y in reversed(left)]]
            g[chr(start+j)]=loops+shift(ps,491-w*.39,355-(268 if c.islower() else 355)*.78,.78),982
    g[rmb.SIGN]=rmb.glyph()
    return g
def mapping(mp):
    spans=[]
    for n,g in sorted(mp.items()):
        if spans and n==spans[-1][1]+1 and n-spans[-1][0]==g-spans[-1][2]:spans[-1][1]=n
        else:spans.append([n,n,g])
    bmp=[(a,min(b,65534),(g-a)%65536) for a,b,g in spans if a<65535]+[(65535,65535,1)]
    count=len(bmp);k=count.bit_length()-1
    start,end,delta=zip(*bmp)
    t4=u16(4,16+8*count,0,count*2,2<<k,k,count*2-(2<<k),*end,0,*start,*delta,*([0]*count))
    t12=pack('HHIII',12,0,16+12*len(spans),0,len(spans))+b''.join(pack('III',*s) for s in spans)
    return u16(0,4)+b''.join(pack('HHI',p,e,36+ext*len(t4)) for p,e,ext in [(0,3,0),(0,4,1),(3,1,0),(3,10,1)])+t4+t12
def finish(t,mp,asc,des,bits,minor=200):
    t['cmap']=mapping(mp);t['post']=pack('IihhIIIII',0x30000,0,-100,55,0,0,0,0,0)
    t['head']=t['head'][:4]+pack('I',round(65536*(1+minor/1000)))+t['head'][8:]
    t['name']=t['name'].replace('1.000'.encode('utf-16-be'),f'1.{minor:03d}'.encode('utf-16-be'))
    os2=bytearray(t['OS/2']);os2[42:58]=pack('IIII',*(sum(1<<(i%32) for i in bits if i//32==j) for j in range(4)))
    os2[64:78]=u16(min(mp),min(65535,max(mp)))+s16(asc,-des,30)+u16(asc,des)
    t['OS/2']=bytes(os2);t['hhea']=t['hhea'][:4]+s16(asc,-des,30)+t['hhea'][10:]
    sfnt,woff=encode(t)
    assert cmap(sfnt)==mp
    return sfnt,woff[:22]+u16(minor)+woff[24:]
