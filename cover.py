"""Set the GitHub specimen as vector outlines from the actual Hverge masters."""
from math import sin, cos, radians
from pathlib import Path
from random import Random
from family import master, spacing
from optics import layout

ZH = ('汝若将降世', '切戒罪行恶果', '唯使光明降临')
EN = ('Should you come into this world,', 'beware the bitter fruit of sin.', 'Bring only light.')
ROOT = Path(__file__).resolve().parent


def line(text, x, y, size, w, italic, colour):
    glyphs = master(w, italic)
    path = []
    for c, dx, dy, advance in layout(glyphs,spacing(glyphs,italic),text):
        for contour in glyphs[c][0]:
            path.append('M'+' '.join(f'{i+dx},{j+dy}' for i,j in contour)+'Z')
    assert x + (dx+advance)*size/1000 < 1400
    return (f'<path aria-label="{text}" fill="{colour}" '
            f'transform="translate({x} {y}) scale({size/1000} {-size/1000})" d="{"".join(path)}"/>')


def cover():
    rand = Random(17)
    parts = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 884" width="1440" height="884" role="img">
<title>Hverge · 赫瓦格</title>
<desc>汝若将降世，切戒罪行恶果，唯使光明降临。Hverge SemiBold Italic, Regular and Bold.</desc>
<defs>
<radialGradient id="sky" cx=".84" cy=".56" r=".74"><stop stop-color="#135169"/><stop offset=".53" stop-color="#0c2135"/><stop offset="1" stop-color="#060e1c"/></radialGradient>
<radialGradient id="planet" cx=".5" cy=".5" r=".5"><stop offset=".85" stop-color="#050c18"/><stop offset=".958" stop-color="#0a1a2b"/><stop offset=".99" stop-color="#16607b"/><stop offset=".997" stop-color="#48cced"/><stop offset="1" stop-color="#c7fcff"/></radialGradient>
<radialGradient id="glow"><stop stop-color="#ffffff"/><stop offset=".09" stop-color="#a7ffff" stop-opacity=".9"/><stop offset=".4" stop-color="#2bdaff" stop-opacity=".3"/><stop offset="1" stop-color="#36b9ff" stop-opacity="0"/></radialGradient>
<linearGradient id="beam"><stop stop-color="#75edff" stop-opacity="0"/><stop offset=".5" stop-color="white"/><stop offset="1" stop-color="#75edff" stop-opacity="0"/></linearGradient>
</defs>
<rect width="1440" height="884" fill="url(#sky)"/>
<g fill="#ccefff">''']
    for _ in range(215):
        x,y = rand.randrange(1440),rand.randrange(884)
        parts.append(f'<circle cx="{x}" cy="{y}" r="{rand.choice((.6,.8,1.1,1.5))}" opacity="{rand.randrange(18,78)/100}"/>')
    parts.append('''</g>
<g fill="none" stroke="#69cbe4" stroke-opacity=".30">
<circle cx="1610" cy="1592" r="1320"/><circle cx="1610" cy="1592" r="1190"/>
<circle cx="1610" cy="1592" r="1220" stroke-dasharray="3 12"/>
<circle cx="1610" cy="1592" r="1135"/>
</g>
<circle cx="1610" cy="1592" r="1100" fill="url(#planet)"/>
<g transform="translate(1162.6 587.1) rotate(-24)">
<ellipse rx="350" ry="145" fill="url(#glow)"/><ellipse rx="130" ry="38" fill="url(#glow)"/>
<ellipse rx="400" ry="2" fill="url(#beam)"/>
</g>
<g fill="none" stroke="#a5edff" opacity=".82">''')
    for i in range(-54,1):
        a = radians(i)
        r = 1190
        end = r + (16 if i%5==0 else 6)
        parts.append(f'<path d="M{1610+r*sin(a):.2f} {1592-r*cos(a):.2f}L{1610+end*sin(a):.2f} {1592-end*cos(a):.2f}"/>')
    parts.append('''</g>
<g font-family="Consolas,monospace" font-size="20" fill="#ade9fa" letter-spacing="2">
<path fill="#70edff" d="M64 49l14-8 14 8v16l-14 8-14-8z"/>
<text x="111" y="64">HVERGE　 /　 赫瓦格</text>
<text x="1376" y="64" text-anchor="end">N.S.P.　 /　 GA-17</text>
<path d="M64 98H1376M64 798H1376" stroke="#92e1ed" stroke-opacity=".5"/>
<text x="64" y="847">02.000　 /　 09 WEIGHTS　 +　 ITALICS</text>
<text x="1376" y="847" text-anchor="end">Y U A N X I N G</text>
</g>'''.replace('02.000','V2.000'))
    parts.append(line('Hverge',52,378,317,600,True,'#e5faff'))
    for i,(cn,en) in enumerate(zip(ZH,EN)):
        y=516+i*105
        color='#74edff' if i==2 else '#e0f7ff'
        parts.append(f'<text x="65" y="{y}" fill="{color}" font-family="Microsoft YaHei,PingFang SC,sans-serif" font-size="30" letter-spacing="5">{cn}</text>')
        parts.append(line(en,312,y,32,700 if i==2 else 400,False,color))
        parts.append(f'<text x="313" y="{y+33}" font-family="Arial,sans-serif" font-size="21" letter-spacing=".6" fill="#b3cdda">{en}</text>')
    parts.append('</svg>')
    (ROOT/'Hverge.svg').write_text('\n'.join(parts)+'\n','utf8',newline='\n')


if __name__=='__main__':
    cover()
