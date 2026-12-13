"""Build the desktop family, web fonts, and Unicode companion kit."""
import json
from pathlib import Path
from family import compile_face, styles, VERSION, REFERENCE
from optics.build import sha, woff2
from unicode18 import OUT
from unicode18.release import build_all


def build():
    OUT.mkdir(exist_ok=True)
    meta = dict(family='Hverge', version=VERSION, unicode='18.0.0',
                glyphs=len(REFERENCE), codepoints=len(REFERENCE)-1,
                features=['kern','case'], faces={})
    for name,weight,italic in styles():
        dest = OUT / ('Hverge-'+name)
        sfnt = compile_face(weight,italic)
        web = woff2(sfnt)
        if not web:
            raise RuntimeError('Install brotli for Python or add the brotli executable to PATH')
        web = web[:24]+bytes([0,2,0,0])+web[28:]
        dest.with_suffix('.ttf').write_bytes(sfnt)
        dest.with_suffix('.woff2').write_bytes(web)
        meta['faces'][name] = dict(weight=weight, italic=italic, ttf=sha(sfnt), woff2=sha(web))
        print(name,len(sfnt),len(web),flush=True)
    build_all(meta)


if __name__ == '__main__':
    build()
