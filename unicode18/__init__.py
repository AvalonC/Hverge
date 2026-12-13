"""Unicode 18 data and sfnt coverage. No locale or host Unicode version dependency."""
from pathlib import Path
from struct import unpack_from as read
from functools import lru_cache
import os, json, sys
HERE=Path(__file__).resolve().parent
DATA=HERE/'data'
OUT=HERE.parent/'fonts'
STEM='Hverge-Regular'
def ranges(items):
    out=[]
    for n in sorted(items):
        if not out or n!=out[-1][1]+1: out.append([n,n])
        else: out[-1][1]=n
    return out
def ints(spec):
    bits=spec.strip().split('..')
    return range(int(bits[0],16),int(bits[-1],16)+1)
def parse(file):
    for line in (DATA/file).read_text('utf8').splitlines():
        line=line.partition('#')[0].strip()
        if line:
            spec,_,name=line.partition(';')
            yield ints(spec),name.strip()
def items(file):return {x for r,_ in parse(file) for x in r}
@lru_cache(None)
def ucd():
    assigned=set()
    for r,k in parse('ucd.txt'):
        if k not in ('Cn','Cs','Co','Cc'):assigned.update(r)
    assert len(assigned)==172808,len(assigned)
    control=items('ignore.txt')|{n for r,k in parse('ucd.txt') if k in ('Cf','Zp','Zl','Cc') for n in r}
    return assigned,control
def tables(d,start=0):
    for i in range(read('>H',d,start+4)[0]):
        tag,_,o,n=read('>4sIII',d,start+12+16*i)
        yield tag.decode('ascii'),memoryview(d)[o:o+n]
def cmap(d,start=0):
    t=dict(tables(d,start))['cmap']
    result={}
    for i in range(read('>H',t,2)[0]):
        p,e,o=read('>HHI',t,4+8*i)
        if p!=0 and (p,e) not in ((3,1),(3,10)):continue
        fmt=read('>H',t,o)[0]
        if fmt==12:
            result={}
            for j in range(read('>I',t,o+12)[0]):
                a,b,g=read('>III',t,o+16+12*j)
                if b>0x10ffff or b<a:raise ValueError('Invalid group')
                result.update((n,g+n-a) for n in range(a,b+1) if g+n-a)
            break
        if fmt==4 and not result:
            k=read('>H',t,o+6)[0]//2
            for j in range(k):
                q=o+14+j*2
                end=read('>H',t,q)[0]
                a,delta,off=[read('>H',t,q+2+x*2*k)[0] for x in (1,2,3)]
                for n in range(a,min(65535,end+1)):
                    g=read('>H',t,q+2+6*k+off+2*(n-a))[0] if off else n
                    if off and not g:continue
                    if (g+delta)&65535:result[n]=(g+delta)&65535
    return result
def faces(d):
    for offset in read('>%dI'%read('>I',d,8)[0],d,12) if d[:4]==b'ttcf' else (0,):
        yield cmap(d,offset)
def fontdirs():
    if os.name=='nt':return [Path(os.environ['WINDIR'])/'Fonts',Path(os.environ['LOCALAPPDATA'])/'Microsoft/Windows/Fonts']
    return list(map(Path,('/System/Library/Fonts','/Library/Fonts','/usr/share/fonts','/usr/local/share/fonts',Path.home()/'.local/share/fonts')))
@lru_cache(None)
def local():
    sources={}
    for folder in fontdirs():
        if not folder.is_dir():continue
        for file in sorted(folder.rglob('*')):
            if file.suffix.lower() not in ('.ttf','.otf','.ttc','.otc'):continue
            try:
                for face in faces(file.read_bytes()):
                    for n in face:sources.setdefault(n,file.name)
            except Exception:continue
    return sources
def classify(n):
    assigned,control=ucd()
    if 0xd800<=n<=0xdfff:raise ValueError('Unpaired UTF-16 surrogate')
    if 0xe000<=n<=0xf8ff or 0xf0000<=n<=0xffffd or 0x100000<=n<=0x10fffd:return 'private'
    if n in control and (n in assigned or n<160):return 'format'
    if n not in assigned:return 'unassigned'
    return 'character'
