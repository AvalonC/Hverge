"""Read-only typographic proofs. The TTF is drawn at GPOS positions in 1000 UPM."""
import io
from PIL import Image,ImageDraw,ImageFont
from . import *
def render(src,positions,g,diagnostic,high_marks=False):
    size=92 if diagnostic else 112
    limit=16 if diagnostic else 21
    rows=[positions[i:i+limit] for i in range(0,len(positions),limit)]
    lineh=158 if diagnostic or high_marks else 135
    width=round(max(max(row[-1][1]+g[row[-1][0]][1]-row[0][1] for row in rows)*size/1000+60,360))
    im=Image.new('RGB',(width,lineh*len(rows)+30),'#fafaf7')
    d=ImageDraw.Draw(im)
    f=ImageFont.truetype(str(src),size)
    for j,row in enumerate(rows):
        y=(122 if high_marks else 99)+lineh*j
        for c,x,dy,adv in row:
            left=30+(x-row[0][1])*size/1000
            d.text((left,y-dy*size/1000),c,anchor='ls',fill='#121518',font=f)
            if diagnostic and not c.isspace():
                w=g[c][1];cy=268 if c.islower() else 355
                data=metrics(*g[c],cy)
                cx=left+w*size/2000;gy=y-cy*size/1000
                d.line((cx-5,gy,cx+5,gy),'#2a64f6',2);d.line((cx,gy-5,cx,gy+5),'#2a64f6',2)
                u=cx+data['dx']*size/1000;v=gy-(data['dy']+dy)*size/1000
                d.ellipse((u-2,v-2,u+2,v+2),'#ec5027')
        if diagnostic:
            d.text((30,y+32),'Grid +     Ink center (orange)     /     '+str(sum(a[3] for a in row))+' U',fill='#38425b',font=ImageFont.load_default())
    b=io.BytesIO();im.save(b,'PNG');return b.getvalue()
