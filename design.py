"""Hverge • design grid, y upwards. 1 grid unit = 20 font units.
A repeated first point closes a stroke. A one-point path marks a solid core.
The source chart has two distinct hexagon orientations.
"""
from math import hypot, sqrt
from string import ascii_letters, digits

H=8*sqrt(3)
T=(0,16); B=(0,-16); L=(-H,8); D=(-H,-8); R=(H,8); F=(H,-8)
W=(-H,0); E=(H,0); C=(0,0)
a=(-H/2,12); b=(H/2,12); c=(H/2,-12); d=(-H/2,-12)
lt=(-H,4); lb=(-H,-4); rt=(H,4); rb=(H,-4)
nw=(-7,12); ne=(7,12); sw=(-7,-12); se=(7,-12)
lo=(-.75*H,6); ro=(.75*H,6); lu=(-.75*H,-6); ru=(.75*H,-6)
v=(0,12); u=(0,-12)
PATHS={
'A':[[sw,D,L,T,R,F,se],[C]],
'B':[[R,T,L,D,B,F],[(-8,0),E]],
'C':[[R,T,L,D,B,F]],
'D':[[W,L,T,R,F,B,D]],
'E':[[R,T,L,D,B,F],[C]],
'F':[[B,D,L,T,R],[C,E]],
'G':[[R,T,L,D,B,F,E,[ -7,0]]],
'H':[[W,L,T],[E,F,B],[C]],
'I':[[nw,L,D,sw],[T,B],[ne,R,F,se]],
'J':[[T,R,F,B,D]],
'K':[[T,L,D,B],[R,F],[C]],
'L':[[nw,L,D,B,F]],
'M':[[sw,D,L,T,R,F,se]],
'N':[[B,D,L,nw,se,F,R,T]],
'O':[[T,L,D,B,F,R,T]],
'P':[[D,L,T,R,F,B,(0,6)]],
'Q':[[B,D,L,T,R,F],[(0,0),(8,-14)]],
'R':[[B,D,L,T,R,F,se,(0,0)]],
'S':[[W,D,B,F,L,T,R,E]],
'T':[[sw,D,L,T,R,F,se],[(0,5),B]],
'U':[[L,D,B,F,R,T]],
'V':[[nw,L,D,B,F,R,ne]],
'W':[[nw,L,D,sw],[ne,R,F,se],[(0,5),B]],
'X':[[W,L,nw],[T,R],[E,F,se],[B,D],[C]],
'Y':[[sw,D,L,T,R,E],[(0,-4),B,F]],
'Z':[[L,T,R,D,B,F]],
'a':[[d,W,a,b,E,c],[C]],
'b':[[ru,c,d,W,a,b,ro],[(0,0),E]],
'c':[[ro,b,a,W,d,c,ru]],
'd':[[(-10.4,-6),d,c,E,b,a,W]],
'e':[[ro,b,a,W,d,c,ru],[C]],
'f':[[b,a,W,d,c],[C,E]],
'g':[[ro,b,a,W,d,c,E,C]],
'h':[[lu,W,a,v],[ro,E,c,u],[C]],
'i':[[a,W,d],[v,u],[b,E,c]],
'j':[[v,b,E,c,d,(-10.392,-6)]],
'k':[[v,a,W,d,u],[(10.392,6),E,(10.392,-6)],[C]],
'l':[[a,W,d,c,(10.392,-6)]],
'm':[[d,W,a,b,E,c]],
'n':[[d,W,a,c,E,b]],
'o':[[a,b,E,c,d,W,a]],
'p':[[(-10.392,-6),W,a,b,E,c,u,C]],
'q':[[u,d,W,a,b,E,(10.392,-6)],[C,c]],
'r':[[c,d,W,a,b,E,C]],
's':[[ro,b,a,W,E,c,d,lu]],
't':[[d,W,a,b,E,c],[C,u]],
'u':[[(-10.392,6),W,d,c,E,b,v]],
'v':[[a,W,d,c,E,b]],
'w':[[a,W,d],[C,u],[b,E,c]],
'x':[[W,a],[v,b,ro],[E,c],[u,d,lu],[C]],
'y':[[d,W,a,b,ro],[C,u,c,ru]],
'z':[[lo,a,b,E,W,d,c,ru]],
'1':[[D,L,T,B,F,R]],
'2':[[L,T,R],[D,B,F]],
'3':[[L,T,R],[D,B,F],[C]],
'4':[[T,L,D,B,(0,6)],[R,F]],
'5':[[R,T,L,W,E,F,B,D]],
'6':[[T,L,D,B,F,R]],
'7':[[L,T,R,F],[D,B],[C]],
'8':[[W,L,T,R],[E,F,B,D],[C]],
'9':[[D,L,T,R,F,B]],
'0':[[T,L,D,B,F,R,T],[C]],
}
assert set(PATHS)==set(ascii_letters+digits)

def area(p):
    return sum(x*y2-y*x2 for (x,y),(x2,y2) in zip(p,p[1:]+p[:1]))

def orient(p,outer=True):
    return p if (area(p)<0)==outer else p[::-1]

def stroke(p,width):
    closed=p[0]==p[-1]
    normals=[]
    for (x,y),(u1,v1) in zip(p,p[1:]):
        k=width/(2*hypot(u1-x,v1-y))
        normals.append(((y-v1)*k,(u1-x)*k))
    def edge(side):
        points=[]
        for i,(x,y) in enumerate(p[:-1] if closed else p):
            nx,ny=normals[i-1] if i or closed else normals[0]
            mx,my=normals[i%len(normals)] if i<len(normals) or closed else normals[-1]
            k=side/(1+4*(nx*mx+ny*my)/(width*width))
            dx,dy=(nx+mx)*k,(ny+my)*k
            length=hypot(dx,dy)
            # Trim acute outside corners to keep the tips inside the cell.
            if length>width*.62 and side*(nx*my-ny*mx)<0:
                t=(length-width*.54)/(length-(width/2)**2/length)
                for ax,ay in ((nx,ny),(mx,my)):
                    points.append((x+dx*(1-t)+side*ax*t,y+dy*(1-t)+side*ay*t))
            else:
                points.append((x+dx,y+dy))
        return points
    p1,p2=edge(1),edge(-1)
    if closed:
        big,small=sorted([p1,p2],key=lambda q:abs(area(q)),reverse=True)
        return [orient(big),orient(small,False)]
    return [orient(p1+p2[::-1])]

def outlines(ch,weight=3,tracking=0,core=1,paths=None):
    if ch==' ': return [],360+tracking
    if ch=='.notdef':
        return [[(65,0),(65,700),(545,700),(545,0)],[(120,55),(490,55),(490,645),(120,645)]],610
    lower=ch.islower()
    loops=[]
    for p in (paths if paths is not None else PATHS[ch]):
        if len(p)==1:
            x,y=p[0]
            hexagon=[a,b,E,c,d,W] if lower else [T,R,F,B,D,L]
            factor=(.36 if lower else .51)*core
            loops.append(orient([(x+i*factor,y+j*factor) for i,j in hexagon]))
        else:
            loops.extend(stroke(p,weight*(.94 if lower else 1)))
    advance=(684 if lower else 700)+tracking
    dy=240+round(weight*.94*10) if lower else 320+round(weight*20/sqrt(3))
    return [[(round(x*20+advance/2),round(y*20+dy)) for x,y in p] for p in loops],advance
