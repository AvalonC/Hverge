"""Independent layout validation using the HarfBuzz C API, no installed font required."""
import ctypes as ct,ctypes.util,os,itertools
from pathlib import Path
from optics.build import *
p=ct.c_void_p;u=ct.c_uint;i=ct.c_int;s=ct.c_char_p
win=Path(r'C:\Program Files\Git\mingw64\bin\libHarfBuzzSharp.dll')
path=os.environ.get('HVERGE_HB') or (str(win) if win.exists() else ct.util.find_library('harfbuzz'))
if not path:raise SystemExit('Set HVERGE_HB to a local HarfBuzz shared library')
h=ct.CDLL(path)
def bind(name,typ,*args):
    f=getattr(h,'hb_'+name);f.argtypes=args;f.restype=typ;return f
raw=Path(__file__).resolve().parent/'fonts/Hverge-Regular.ttf'
data=raw.read_bytes()
blob=bind('blob_create',p,s,u,i,p,p)(data,len(data),0,None,None)
face=bind('face_create',p,p,u)(blob,0)
fon=bind('font_create',p,p)(face)
bind('ot_font_set_funcs',None,p)(fon)
bind('font_set_scale',None,p,i,i)(fon,1000,1000)
bufnew=bind('buffer_create',p)
add=bind('buffer_add_utf8',None,p,s,i,u,i)
props=bind('buffer_guess_segment_properties',None,p)
shape=bind('shape',None,p,p,p,u)
getpos=bind('buffer_get_glyph_positions',ct.POINTER(i),p,ct.POINTER(u))
getinfo=bind('buffer_get_glyph_infos',ct.POINTER(u),p,ct.POINTER(u))
destroy=bind('buffer_destroy',None,p)
def run(txt,case=0,kern=1):
    b=bufnew();add(b,txt.encode(),-1,0,-1);props(b)
    fs=(u*8)(int.from_bytes(b'case','big'),case,0,0xffffffff,int.from_bytes(b'kern','big'),kern,0,0xffffffff)
    shape(fon,b,fs,2)
    n=u();pos=getpos(b,ct.byref(n));info=getinfo(b,ct.byref(n))
    result=[(info[k*5],pos[k*5],pos[k*5+3]) for k in range(n.value)]
    destroy(b);return result
def select(data):
    global blob,face,fon
    bind('font_destroy',None,p)(fon)
    bind('face_destroy',None,p)(face)
    bind('blob_destroy',None,p)(blob)
    blob=h.hb_blob_create(data,len(data),0,None,None)
    face=h.hb_face_create(blob,0)
    fon=h.hb_font_create(face)
    h.hb_ot_font_set_funcs(fon)
    h.hb_font_set_scale(fon,1000,1000)
