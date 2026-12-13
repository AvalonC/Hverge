"""Export a compact install kit and a self-contained browser specimen."""
import json
import base64
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import sys
from family import WEIGHTS, VERSION, styles
from unicode18 import OUT
from unicode18.release import family_css


def export(dest):
    dest.mkdir(exist_ok=True,parents=True)
    html = (OUT.parent/'specimen.tpl').read_text('utf8')
    html = html.replace('@@WEIGHTS@@',json.dumps(WEIGHTS))
    url = f'download/Hverge-{VERSION}.zip'
    live = html.replace('@@ZIP@@',url).replace('@@COVER@@','Hverge.svg')
    live = live.replace('<style>\n@@CSS@@','<link rel="stylesheet" href="fonts/hverge.css">\n<style>')
    (OUT.parent/'index.html').write_text(live,'utf8',newline='\n')
    art = base64.b64encode((OUT.parent/'Hverge.svg').read_bytes()).decode()
    html = html.replace('@@CSS@@',family_css(embed=True)).replace('@@COVER@@','data:image/svg+xml;base64,'+art)
    html = html.replace('@@ZIP@@','https://github.com/AvalonC/Hverge/raw/refs/heads/main/'+url)
    tester = dest/'Hverge.html'
    tester.write_text(html,'utf8',newline='\n')
    with ZipFile(dest/f'Hverge-{VERSION}.zip','w',ZIP_DEFLATED) as z:
        for name,_,_ in styles():
            for sub,ext in [('Desktop','ttf'),('Web','woff2')]:
                p = OUT/f'Hverge-{name}.{ext}'
                z.write(p,sub+'/'+p.name)
        z.write(OUT/'hverge.css','Web/hverge.css')
        z.write(tester,tester.name)
        z.write(OUT.parent/'Hverge-Specimen.png','Hverge-Specimen.png')
        z.write(OUT.parent/'INSTALL.md','INSTALL.md')


if __name__=='__main__':
    export(Path(sys.argv[1]))
