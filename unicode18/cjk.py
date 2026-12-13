"""Create an independent OFL static fallback from a local Noto Sans SC VF."""
import ctypes as c,ctypes.util,os
from . import DATA,cmap,Path
def pin():
    p,s,i,u=c.c_void_p,c.c_char_p,c.c_int,c.c_uint
    dll=Path(r'C:\Program Files\Git\mingw64\bin\libHarfBuzzSharp.dll')
    hb=c.CDLL(os.environ.get('HVERGE_HB_SUBSET') or (str(dll) if dll.exists() else ctypes.util.find_library('harfbuzz-subset')))
    def call(name,ret,args,*values):
        f=getattr(hb,'hb_'+name);f.restype=ret;f.argtypes=args
        return f(*values)
    src=Path(os.getenv('HVERGE_SC','C:/Windows/Fonts/NotoSansSC-VF.ttf')).read_bytes()
    blob=call('blob_create',p,[s,u,i,p,p],src,len(src),0,None,None)
    face=call('face_create',p,[p,u],blob,0)
    options=call('subset_input_create_or_fail',p,[])
    call('subset_input_keep_everything',None,[p],options)
    ok=call('subset_input_pin_axis_location',i,[p,p,u,c.c_float],options,face,int.from_bytes(b'wght','big'),400.)
    assert ok
    static=call('subset_or_fail',p,[p,p],face,options)
    if not static:raise ValueError('Could not instantiate CJK font')
    out=call('face_reference_blob',p,[p],static)
    n=u()
    data=c.string_at(call('blob_get_data',p,[p,p],out,c.byref(n)),n.value)
    assert cmap(data).keys()==cmap(src).keys()
    (DATA/'NotoSansSC-Regular.ttf').write_bytes(data)
    print(len(data),len(cmap(data)))
if __name__=='__main__':pin()
