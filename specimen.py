"""Typeset a specimen directly from the shipping TrueType faces."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from family import WEIGHTS, master, spacing
from optics import layout
from unicode18 import OUT, DATA

W,H = 1600,1830
S = 2
ink,paper,acid,muted = '#142321','#f6f5ed','#c6f274','#51605d'
im = Image.new('RGB',(W*S,H*S),paper)
d = ImageDraw.Draw(im)
sans = DATA/'NotoSans-Regular.ttf'


def text(x,y,s,size,color=ink,anchor='ls'):
    f = ImageFont.truetype(str(sans),size*S)
    d.text((x*S,y*S),s,font=f,fill=color,anchor=anchor)


def sample(x,y,s,size,weight,italic,color):
    name = WEIGHTS[weight]
    if italic:
        name = 'Italic' if weight==400 else name+'Italic'
    f = ImageFont.truetype(str(OUT/('Hverge-'+name+'.ttf')),size*S)
    g = master(weight,italic)
    for c,dx,dy,advance in layout(g,spacing(g,italic),s):
        d.text(((x+size*dx/1000)*S,(y-size*dy/1000)*S),c,font=f,fill=color,anchor='ls')


def rule(y,color):
    d.line((72*S,y*S,(W-72)*S,y*S),color,width=S)


def page():
    d.rectangle((0,0,W*S,488*S),fill=ink)
    text(72,76,'Hverge',46,paper)
    text(1528,72,'HEXAGONAL DISPLAY     /     18 STYLES                                     V 2.000',23,acid,'rs')
    rule(113,'#50615c')
    sample(58,398,'Hverge',345,600,True,acid)
    text(72,453,'SemiBold Italic',22,paper)
    text(1528,453,'12°  SLANT      /      30°  CORE ROTATION',22,paper,'rs')
    text(72,558,'WEIGHT',21,muted)
    text(378,558,'UPRIGHT',21,muted)
    text(1000,558,'ITALIC',21,muted)
    rule(582,ink)
    for j,(weight,name) in enumerate(WEIGHTS.items()):
        y = 582+103*j
        text(72,y+65,str(weight),29)
        text(156,y+63,name,23,muted)
        for x,it in [(369,False),(991,True)]:
            sample(x,y+78,'AEH sz 08',88,weight,it,ink)
        rule(y+103,'#c4cbc5' if j<8 else ink)
    text(72,1577,'REGULAR',21,muted)
    text(846,1577,'ITALIC',21,muted)
    sample(64,1688,'￥1,280.00',108,400,False,ink)
    sample(838,1688,'￥1,280.00',108,400,True,ink)
    rule(1744,ink)
    text(72,1795,'Hverge    /    Type specimen',22)
    text(1528,1795,'1000 UPM      ·      1,188 CODE POINTS PER STYLE',20,muted,'rs')
    im.resize((W,H),Image.Resampling.LANCZOS).save(OUT.parent/'Hverge-Specimen.png')


if __name__=='__main__':
    page()
