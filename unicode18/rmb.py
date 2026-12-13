"""Independent fullwidth currency sign. All dimensions in 1000 UPM."""
from design import orient
from optics import kerning,alphabet
SIGN='\uffe5'
# Trace one side of a welded contour, starting at the baseline vertex.
RIGHT=[(500,0),(532,18),
       (532,143),(726,143),(771,169),(726,195),(532,195),
       (532,274),(726,274),(771,300),(726,326),(532,326),
       (532,368),(807,527),(807,710),(747,675),(747,561),(500,418)]
def glyph():
    contour=orient(RIGHT+[(1000-x,y) for x,y in RIGHT[-2:0:-1]])
    return [contour],1000
def pairs():
    # Same correction before all lining figures. Fullwidth digits stay on the em grid.
    return {**kerning(alphabet()),**{SIGN+d:-112 for d in '0123456789'}}
def svg():
    path='M'+'L'.join(f'{x} {855-y}' for x,y in glyph()[0][0])+'Z'
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1000" viewBox="0 0 1000 1000">\n'
            '  <title>Hverge · Renminbi · U+FFE5</title>\n'
            f'  <path fill="#101c2b" d="{path}"/>\n</svg>\n')
