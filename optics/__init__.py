"""Hverge Optical. Coordinates in UPM 1000. The original design is read-only."""
from pathlib import Path
import json, string, math, statistics
from design import PATHS,outlines,area
from font import bounds
from qa import hit,cross
ROOT=Path(__file__).resolve().parent
EXTRAS=json.loads((ROOT/'marks.json').read_text('utf8'))
MARKS=''.join(c for c in EXTRAS if not c.isspace())
L=string.ascii_letters
D=string.digits
CHARS=sorted(set(EXTRAS)|set(PATHS))
ORDER=['.notdef']+CHARS
GID={c:i for i,c in enumerate(ORDER)}
CASE={c:80 for c in '-‐‑–—'}
SAMPLES=['HOMONOMOH','nonononono','MVMVMVMV','AEHX0808','JLJLFLFL','Hverge Technology',
         'The future is already here.','Wait… What’s next?','$1,248.50 — 12.5%','Don’t stop!','RE-ENTRY','A–Z','O0O0','2025–2026','3.14','(HVERGE)','foo@hverge.co','“We’re here.”']
CORES={'0':.90,'E':.94,'A':.94,'X':.96,'K':.97,'8':.94,'7':.96,'3':.96,'e':.96,'a':.96}
GROW={'L':4,'J':4,'C':2,'F':2,'l':4,'j':4,'c':2,'f':2,'2':3}
def alphabet(power=1):
    result={'.notdef':outlines('.notdef')}
    for c in CHARS:
        if c in EXTRAS:
            ps,w=EXTRAS[c]
            result[c]=[[tuple(p) for p in loop] for loop in ps],w
            continue
        ps,w=outlines(c,core=1+power*(CORES.get(c,1)-1))
        # Thicken only the inward-facing edge, keeping outer vertices, joins and caps fixed.
        if c in GROW and power:
            cx=w/2;cy=268 if c.islower() else 355
            inner=outlines(c,weight=3+2*power*GROW[c]/(18.8 if c.islower() else 20))[0]
            dy=(round((3+2*power*GROW[c]/(18.8 if c.islower() else 20))*(9.4 if c.islower() else 20/3**.5))-(28 if c.islower() else 35))
            for p,q in zip(ps,inner):
                assert len(p)==len(q)
                for i,((x,y),(a,b)) in enumerate(zip(p,q)):
                    b-=dy
                    if (a-cx)**2+(b-cy)**2 < (x-cx)**2+(y-cy)**2 and math.hypot(x-cx,y-cy)>180:
                        p[i]=(a,b)
        result[c]=ps,w
    return result
def kerning(g,amount=1):
    metrics={c:bounds(sum(ps,[])) for c,(ps,w) in g.items()}
    pairs={}
    def trim(left,right,value,maxcut=222):
        for a in left:
            for b in right:
                gap=g[a][1]-metrics[a][2]+metrics[b][0]
                cut=min(maxcut,round(max(0,gap-value)*amount),gap-54)
                if cut>0:pairs[a+b]=-cut
    def both(a,b,gap,maxcut=222):
        trim(a,b,gap,maxcut);trim(b,a,gap,maxcut)
    # Keep lining figures and monetary amounts column-stable independent of digit sidebearings.
    both(L,"’‘'",100,218)
    both(L,'"',108,186)
    trim('“«‹',L+D,110,180);trim(L+D,'”»›',110,180)
    trim(L,'.,:;',108,216)
    trim('.,:;',L,120,208)
    trim(L,'!',112,210)
    trim(L,'?',86,32)
    both(L,'-‐‑',150,100)
    both(L,'–',145,70)
    both(L,'·',119,200)
    trim('([{',L+D,150,226);trim(L+D,')]}',150,226)
    trim('.,!?:;','”’")]}',109,330)
    trim('“‘"','([{',119,300)
    trim('!?','!?',120,298)
    trim('.,!?:;',' ',190,105)
    trim(' ','“‘',140,96)
    trim('”’',' ',140,96)
    trim('.,', '.,',130,385)
    trim('.,','!',125,320)
    for mark,lc,rc in [('.',204,204),(',',196,184),(':',190,190),('%',25,0),('‰',28,0),('!',202,0),('’',186,186),("'",212,212),('–',44,44),('-',84,84)]:
        for d in D:
            for p,n in [(d+mark,lc),(mark+d,rc)]:
                if n and round(n*amount):pairs[p]=-round(n*amount)
    for d in D:
        for a in '$£€':
            pairs[a+d]=-round(36*amount)
    # No letter-to-letter or figure-to-figure exceptions. Retain the hexagonal rhythm.
    return dict(sorted((k,v) for k,v in pairs.items() if v))
def metrics(ps,w,cy):
    if not ps:return {}
    X=Y=S=0
    for p in ps:
        for (x,y),(a,b) in zip(p,p[1:]+p[:1]):
            q=x*b-a*y;S+=q;X+=(x+a)*q;Y+=(y+b)*q
    x,y,a,b=bounds(sum(ps,[]))
    return dict(dx=round(X/(3*S)-w/2,2),dy=round(Y/(3*S)-cy,2),ink=abs(S/2),left=x,right=w-a,low=y,high=b)
def layout(g,pairs,text,case=False):
    x=0
    for i,c in enumerate(text):
        if c not in g:raise ValueError('Unsupported character U+%04X'%ord(c))
        d=pairs.get(text[i:i+2],0)
        yield c,x,CASE.get(c,0) if case else 0,g[c][1]+d
        x+=g[c][1]+d
def audit(g,pairs,optical=True):
    grid=outlines('O')[0][0]
    report={};problems=[];points=0;edges=list(zip(grid,grid[1:]+grid[:1]))
    for c,(ps,w) in g.items():
        if c=='.notdef' or not ps:continue
        m=metrics(ps,w,268 if c.islower() else 355)
        report[c]=m
        if c in MARKS and w!=700:problems.append('advance '+c)
        if min(m['left'],m['right'])<0 or m['low']< -160 or m['high']>840:problems.append('bounds '+c)
        seen=[]
        for n,p in enumerate(ps):
            if not area(p) or len(set(p))!=len(p):problems.append('degenerate '+c)
            for i,(a,b) in enumerate(zip(p,p[1:]+p[:1])):
                if c in MARKS:
                    points+=1
                    for y in (0,CASE.get(c,0)):
                        if any(cross(u,v,(a[0],a[1]+y))>0 for u,v in edges):problems.append('grid '+c)
                for k,j,d,e in seen:
                    if k==n and (i-j==1 or i-j==len(p)-1):continue
                    if hit(a,b,d,e):problems.append('intersection '+c)
                seen.append((n,i,a,b))
        m['ink_vs_O']=round(m['ink']/metrics(*g['O'],355)['ink'],3)
        m['advance']=w
    # The lower bound is computed on full horizontal ink boxes, including unkerned pairs.
    gaps={a+b:report[a]['right']+report[b]['left']+pairs.get(a+b,0) for a in report for b in report}
    bad=[s for s,v in gaps.items() if v<24]
    if bad:problems.append('tight pair '+repr(bad[:8]))
    if optical:
        if len(report)!=135:problems.append('missing glyphs')
        if len({g[c][1] for c in D})!=1 or any(a+b in pairs for a in D for b in D):problems.append('tabular')
        for mark in ',.:':
            if len({pairs.get(c+mark,0) for c in D})!=1 or len({pairs.get(mark+c,0) for c in D})!=1:problems.append('alignment '+mark)
    samples={}
    for s in SAMPLES:
        if not set(s)<=set(g):continue
        shaped=list(layout(g,pairs,s))
        length=sum(x[3] for x in shaped)
        ink=sum(report[c]['ink'] for c in s if c in report)
        samples[s]=dict(units=length,grid_units=sum(g[c][1] for c in s),density_pct=round(100*ink/(710*length),2))
    summary=dict(passed=not problems,errors=problems,visible=len(report),marks=sum(c in MARKS for c in report),
        symbol_vertices=points,kerning_pairs=len(pairs),checked_pairs=len(gaps),min_box_gap=min(gaps.values()),case_rise=CASE if optical else {},
        review={c:report[c] for c in 'OLJMV0!?' if c in report})
    return dict(summary=summary,glyphs=report,samples=samples,
       pairs={k:{'adjust':v,'gap':gaps.get(k)} for k,v in pairs.items()})
