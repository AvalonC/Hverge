"""Convert only missing, assigned Unifont cells. These independent faces use OFL 1.1."""
import lzma,re,struct
from . import *
from .master import finish
from font import pack,u16,s16,tables,glyf,bounds
from design import outlines
def cells(hexdata):
    wide=len(hexdata)//4
    lines=format(int(hexdata,16),'0%db'%(wide*16))
    prev={};rects=[]
    for row in range(16):
        active={}
        for match in re.finditer('1+',lines[row*wide:(row+1)*wide]):
            k=match.span()
            if k in prev:rects[prev[k]][3]=row+1;active[k]=prev[k]
            else:active[k]=len(rects);rects.append([k[0],row,k[1],row+1])
        prev=active
    return [[(a*60,780-b*60),(c*60,780-b*60),(c*60,780-d*60),(a*60,780-d*60)] for a,b,c,d in rects],wide*60
def names(family):
    meta={0:'Copyright 1998–2024 Roman Czyborra, Paul Hardy and GNU Unifont contributors.',1:family,2:'Regular',3:'1.200;NONE;'+family.replace(' ',''),4:family+' Regular',5:'Version 1.200',6:family.replace(' ','')+'-Regular',10:'Pixel conversion of selected GNU Unifont 16.0.02 glyphs.',13:'Licensed under the SIL Open Font License, Version 1.1.',14:'https://openfontlicense.org/'}
    buf=bytearray();rec=bytearray()
    for k,v in meta.items():
        s=v.encode('utf-16-be');rec+=u16(3,1,1033,k,len(s),len(buf));buf+=s
    return u16(0,len(meta),6+len(rec))+rec+buf
def make(key,exclude):
    family='Atlas Pixel '+key.upper()
    a,control=ucd();ok=a-control-items('age16.txt')-exclude
    t=tables({'.notdef':outlines('.notdef'),' ':([],480)},family,3)
    m={32:1};data=bytearray(t['glyf']);loc=[0,len(data),len(data)]
    hmtx=bytearray(t['hmtx']);maxc=16
    for line in lzma.decompress((DATA/(key+'.hex.xz')).read_bytes()).decode('ascii').splitlines():
        code,hexdata=line.split(':');n=int(code,16)
        if n not in ok or not int(hexdata,16) or hexdata.startswith(('AAAA0001','55558000')) and hexdata.endswith(('80005555','0001AAAA')):continue
        ps,w=cells(hexdata)
        if w>960:continue
        m[n]=len(m)+1
        maxc=max(len(ps),maxc)
        hmtx+=pack('Hh',w,min(rect[0][0] for rect in ps))
        data+=glyf(ps);loc.append(len(data))
    count=len(m)+1
    t['name']=names(family)
    t['loca']=pack('%dI'%len(loc),*loc);t['glyf']=bytes(data);t['hmtx']=bytes(hmtx)
    t['head']=t['head'][:36]+s16(0,-180,960,780)+t['head'][44:]
    t['hhea']=t['hhea'][:10]+s16(960,0,0,960)+t['hhea'][18:34]+u16(count)
    t['maxp']=t['maxp'][:4]+u16(count,4*maxc,maxc)+t['maxp'][10:]
    t['OS/2']=t['OS/2'][:2]+s16(880)+t['OS/2'][4:]
    sfnt,web=finish(t,m,840,180,([57] if key=='smp' else [0,59]))
    file=OUT/(family.replace(' ','')+'-Regular.ttf')
    file.write_bytes(sfnt);file.with_suffix('.woff').write_bytes(web)
    print(key,count,len(web))
    return set(m)
def companions():
    return sorted(DATA.glob('*.[ot]tf'),key=lambda p:(0 if p.name=='NotoSansSC-Regular.ttf' else 1 if p.name=='NotoSans-Regular.ttf' else 2,p.name))
def make_all():
    have=set(cmap((OUT/(STEM+'.ttf')).read_bytes()))
    for src in companions():have.update(cmap(src.read_bytes()))
    for key in ['bmp','smp']:have.update(make(key,have))
if __name__=='__main__':make_all()
