"""Hverge 2.000 — stroke and spacing masters in a 1000-unit em."""
from math import hypot, cos, sin, pi, tan, radians, sqrt
from functools import lru_cache
import unicodedata
from design import PATHS, stroke, orient, area
from font import bounds, pack, tables, encode, s16, u16
from optics import alphabet, GROW, CORES
from optics.build import positioning
from unicode18.master import native, mapping
from unicode18.rmb import SIGN, pairs
from qa import hit

WEIGHTS = dict(zip(range(100, 1000, 100),
                   ('Thin','ExtraLight','Light','Regular','Medium','SemiBold','Bold','ExtraBold','Black')))
STEMS = dict(zip(WEIGHTS, (20,32,45,60,74,88,102,117,132)))
ANGLE = 12
SLOPE = tan(radians(ANGLE))
VERSION = '2.000'


def styles():
    for weight, name in WEIGHTS.items():
        yield name, weight, False
        yield ('Italic' if weight == 400 else name+'Italic'), weight, True


def simple(p):
    if len(set(p)) != len(p) or not area(p):
        return False
    edges = list(zip(p,p[1:]+p[:1]))
    for j,(a,b) in enumerate(edges):
        for i,(c,d) in enumerate(edges[:j]):
            if j-i not in (1,len(p)-1) and hit(a,b,c,d):
                return False
    return True


def offset(p, amount):
    """Intersect displaced edges, backing off at tight counters and short facets."""
    normals = []
    for (x,y),(u,v) in zip(p,p[1:]+p[:1]):
        h = hypot(u-x,v-y)
        normals.append(((y-v)/h,(u-x)/h))
    moves = []
    for i,(x,y) in enumerate(normals):
        u,v = normals[i-1]
        scale = amount / max(.5, 1+x*u+y*v)
        moves.append(((x+u)*scale,(y+v)*scale))
    for factor in (1,.8,.6,.4,.2):
        q = [(round(x+factor*u), round(y+factor*v)) for (x,y),(u,v) in zip(p,moves)]
        # Retain each edge's direction as well as the original winding.
        if all((a-x)*(c-u)+(b-y)*(d-v)>0 for (x,y),(a,b),(u,v),(c,d)
               in zip(p,p[1:]+p[:1],q,q[1:]+q[:1])) and simple(q):
            return q
    return p


def fit(ps, width, bottom, top, inset=16):
    """Fit as one unit to retain the relationships of counters to their shells."""
    if not ps:
        return ps
    l,b,r,t = bounds(sum(ps,[]))
    sx = min(1, (width-2*inset)/max(1,r-l))
    dx = min(width-inset-r*sx, max(inset-l*sx, width*(1-sx)/2))
    sy = (top-bottom)/max(1,t-b)
    return [[(round(x*sx+dx), round(bottom+(y-b)*sy)) for x,y in p] for p in ps]


def letter(ch, stem, italic):
    lower = ch.islower()
    width, height = (684,536) if lower else (700,710)
    # Preserve optical corrections on the open letters, moderate gain in dense joins.
    density = .78 if ch in 'NnSsZzRrPpQq4' else .90 if ch in 'iIWw' else 1
    thick = (60+(stem-60)*(density if stem>60 else 1))*(.94 if lower else 1)
    thick += GROW.get(ch,0)*min(stem/60,1)
    cx,cy = width/2,height/2
    result = []
    for path in PATHS[ch]:
        if len(path)==1:
            # Switch point-up and flat-top hexagons. Lengthen only the leading facet.
            rad = (100 if lower else 163.2)*CORES.get(ch,1)
            rad *= (stem/60)**(.39 if stem<60 else .105)
            if italic and stem>60 and not lower:
                rad *= 1-(stem-60)*.00125
            phase = pi/2 if lower==italic else 0
            p = []
            for k in range(6):
                a = phase+k*pi/3
                x,y = rad*cos(a),rad*sin(a)
                if italic:
                    x = x*(1.13 if x>.95*rad else .95) + y*.055
                    if lower and y>.95*rad:
                        x += .19*rad
                p.append((cx+x,cy+y))
            result.append(orient(p))
            continue
        spine = []
        for x,y in path:
            x,y = 20*x,20*y
            if italic:
                # S and Z climb through the waist. Apexes run past the sloping uprights.
                if ch in 'sz' and y==0:
                    y += x*.115
                if ch in 'SZ' and abs(y)==160 and x*y*(1 if ch=='Z' else -1)>0:
                    y += x*.065
                x += y*SLOPE
                if not lower and abs(y)==320:
                    x += 25*(1 if y>0 else -1)
                if lower and abs(y)==240:
                    x += 11*(1 if y>0 else -1)
            spine.append((x+cx,y+cy))
        result += stroke(spine,thick)
    # Keep the baseline and cap/x height fixed even at the extremes.
    ref = BASE[ch][0]
    _,b,_,t = bounds(sum(ref,[]))
    return fit(result,width,b,t,18),width


def currency(stem, italic):
    # Two independently spaced rails and a welded 30-degree fork.
    h = round(32+(stem-60)*.44)
    rail = round(26+(stem-60)*.285)
    shoulder = round(60+(stem-60)*.82)
    wing = [(500,0),(500+h,round(.57*h))]
    for y in (169,300):
        wing += [(500+h,y-rail),(771-round(rail*sqrt(3)),y-rail),(771,y),
                 (771-round(rail*sqrt(3)),y+rail),(500+h,y+rail)]
    wing += [(500+h,366+round(h*.06)+round(max(0,stem-60)*.23)),(807,527),(807,710),
             (807-shoulder,710-round(shoulder/sqrt(3))),
             (807-shoulder,527+round(shoulder/sqrt(3))),
             (500,350+round(shoulder*1.13))]
    p = orient(wing+[(1000-x,y) for x,y in wing[-2:0:-1]])
    if italic:
        # The pointed ends stay horizontal while the spine moves forward.
        p = [(round(x+SLOPE*(y-355)),y) for x,y in p]
    return [p],1000


def symbol(c,ps,w,stem,italic):
    if not ps:
        return ps,w
    _,b,_,t = bounds(sum(ps,[]))
    delta = stem-60
    # Denser glyphs have less room for expansion. Accents are drawn separately.
    gain = .19 if c in '@%‰&€$£§©®' else .30
    if c in '‰™≤≥':
        gain = .085 if c in '‰™' else .16
    if delta<0:
        gain = .33
    if len(c)==1 and 0x2800<=ord(c)<=0x28ff:
        return [[(round(mx+(x-mx)*(1+delta*.003)),round(my+(y-my)*(1+delta*.003)))
                 for x,y in p] for p in ps
                 for mx,my in [(sum(x for x,y in p)/6,sum(y for x,y in p)/6)]],w
    loops = [offset(p,delta*gain) if delta else p for p in ps]
    if italic:
        loops = [[(x+SLOPE*(y-320),y) for x,y in p] for p in loops]
    _,lo,_,hi = bounds(sum(loops,[]))
    return fit(loops,w,b if t-b>400 else max(-180,lo),t if t-b>400 else min(1000,hi),10),w


BASE = alphabet()
REFERENCE = native()


@lru_cache(maxsize=2)
def master(weight=400,italic=False):
    if weight==400 and not italic:
        return REFERENCE
    stem = STEMS[weight]
    base = {c:letter(c,stem,italic) if c in PATHS else symbol(c,p,w,stem,italic)
            for c,(p,w) in BASE.items()}
    g = native(dict(base))
    for c,(ps,w) in g.items():
        if c in base or c==SIGN or 0xff01<=ord(c)<=0xff5e:
            continue
        if ps==REFERENCE[c][0]:
            g[c] = symbol(c,ps,w,stem,italic)
        elif c.isalpha() and c not in 'ÆæŒœĲĳ':
            # Keep a recomposed base identical to the standalone glyph.
            raw = unicodedata.normalize('NFD',c)[0]
            if raw in PATHS:
                n = len(base[raw][0])
                top = 268 if raw.islower() else 355
                marks = []
                for p in ps[n:]:
                    q = offset(p,(stem-60)*.113)
                    mark = [(round(x+(y-top)*SLOPE) if italic else x,y) for x,y in q]
                    dx = min(0,w-8-max(x for x,y in mark))
                    marks.append([(x+dx,y) for x,y in mark])
                g[c] = ps[:n]+marks,w
    ps,w = g['ŉ']
    _,b,_,t = bounds(sum(ps,[]))
    g['ŉ'] = fit(ps,w,b,t,8),w
    g[SIGN] = currency(stem,italic)
    return g


def names(weight,italic):
    name = WEIGHTS[weight]
    style = ('Italic' if weight==400 else name+' Italic') if italic else name
    group = 'Hverge' if weight in (400,700) else 'Hverge '+name
    legacy = ('Bold Italic' if italic else 'Bold') if weight==700 else ('Italic' if italic else 'Regular')
    ps = 'Hverge-'+style.replace(' ','')
    data = {1:group,2:legacy,3:VERSION+';NONE;'+ps,4:'Hverge '+style,
            5:'Version '+VERSION,6:ps,10:'Hexagonal display typeface.',16:'Hverge',17:style}
    buf = records = b''
    for i,s in data.items():
        enc = s.encode('utf-16-be')
        records += u16(3,1,1033,i,len(enc),len(buf))
        buf += enc
    return u16(0,len(data),6+len(records))+records+buf


def spacing(g,italic):
    # Compare edges in the sloped coordinate system. Axis-aligned boxes
    # underestimate clearances between the upper and lower corners.
    spans = {}
    for c in BASE.keys() | {SIGN}:
        xx = [x-(y*SLOPE if italic else 0) for p in g[c][0] for x,y in p]
        if xx:
            spans[c] = (min(xx),g[c][1]-max(xx))
    initial = pairs()
    result = initial.copy()
    for key,adjust in result.items():
        a,b = key
        if a in spans and b in spans:
            result[key] = min(0,max(adjust,round(48-spans[a][1]-spans[b][0])))
    for c in BASE.keys() | {SIGN}:
        for left in (True,False):
            keys = [c+d if left else d+c for d in '0123456789']
            if all(k in result for k in keys) and len({initial[k] for k in keys})==1:
                common = max(result[k] for k in keys)
                result.update(dict.fromkeys(keys,common))
    return {k:v for k,v in result.items() if v}


def compile_face(weight,italic):
    g = master(weight,italic)
    ids = {c:i for i,c in enumerate(g)}
    t = tables(g,'Hverge',3)
    t['cmap'] = mapping({ord(c):i for c,i in ids.items() if i})
    t['GPOS'] = positioning(spacing(g,italic),ids)
    t['name'] = names(weight,italic)
    thick = STEMS[weight]
    t['post'] = pack('IihhIIIII',0x30000,-ANGLE*65536 if italic else 0,-100,
                     round(thick*.9),0,0,0,0,0)
    bold = weight==700
    h = bytearray(t['head'])
    h[4:8] = pack('I',int(float(VERSION)*65536))
    h[44:46] = u16(int(bold)+2*int(italic))
    t['head'] = bytes(h)
    o = bytearray(t['OS/2'])
    o[4:6] = u16(weight)
    o[26:28] = s16(thick)
    o[33] = weight//100+1
    bits = [0,1,2,3,5,29,31,32,33,38,42,57,62,68,82]
    o[42:58] = pack('IIII',*(sum(1<<(i%32) for i in bits if i//32==j) for j in range(4)))
    flags = 128 | int(italic) | (32 if bold else 0) | (64 if not italic and not bold else 0)
    o[62:78] = u16(flags,32,65535)+s16(1000,-180,30)+u16(1000,180)
    o[78:86] = pack('II',1,0)
    t['OS/2'] = bytes(o)
    h = bytearray(t['hhea'])
    h[4:10] = s16(1000,-180,30)
    h[18:22] = s16(1000,round(1000*SLOPE)) if italic else s16(1,0)
    t['hhea'] = bytes(h)
    return encode(t)[0]
