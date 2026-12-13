"""Read the unchanged format-12 cmap from the OFL-independent Jigmo3 webfont."""
from . import *
import subprocess,struct
def inspect():
    d=(DATA/'NewJigmo3.woff2').read_bytes()
    assert d[:4]==b'wOF2'
    o=48;idx=0
    def number():
        nonlocal o
        v=0
        while True:
            b=d[o];o+=1;v=v*128+(b&127)
            if b<128:return v
    for _ in range(read('>H',d,12)[0]):
        flags=d[o];o+=1;tag=flags&63
        if tag==63:o+=4
        size=number()
        if (flags>>6==0 if tag in (10,11) else flags>>6!=0):size=number()
        if tag==0:start,end=idx,idx+size
        idx+=size
    raw=subprocess.run(['node','-e','process.stdout.write(require("zlib").brotliDecompressSync(require("fs").readFileSync(0)))'],input=d[o:o+read('>I',d,20)[0]],capture_output=True,check=True).stdout
    assert len(raw)==idx
    mapping=cmap(struct.pack('>IHHHH4sIII',65536,1,16,0,0,b'cmap',0,28,end-start)+raw[start:end])
    print(len(mapping),max(mapping))
    (DATA/'jigmo3.json').write_text(json.dumps(ranges(mapping)),'ascii')
if __name__=='__main__':inspect()
