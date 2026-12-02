"""Exact extracted editorial model source; no episode chrome, text, music or private media."""
import math, html


def rect(x,y,w,h,fill,rx=0,stroke='none',sw=1,op=1):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>'

def circ(x,y,r,fill,stroke='none',sw=1,op=1):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>'

def path(d,c,w=3,fill='none',op=1):return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'

def line(x,y,X,Y,c,w=3,op=1):return path(f'M{x} {y} L{X} {Y}',c,w,op=op)

def satellite(x,y,s=1,rotation=0,active=False):
 a=rect(-55,-46,110,92,'#A7BCC6',8,'#DCE4E3',2)+rect(-38,-35,76,70,'#4B626C',4)+rect(-25,-22,50,44,'#B6C9C9',5)+circ(0,0,17,'#243E50','#D9E3DB',4)
 for side in [-1,1]:
  a+=line(side*55,0,side*72,0,'#C5D3CF',5)+rect(side*72 if side==1 else -195,-30,123,60,'#22577B',4,'#80B5C8',2)
  xx=72 if side==1 else -195
  for k in range(1,4):a+=line(xx+k*30,-29,xx+k*30,29,'#80B5C8',1,.75)
  a+=line(xx,-1,xx+123,-1,'#80B5C8',1,.75)
 a+=rect(-18,46,36,19,'#79929C',3)+path('M-18 65 L18 65 L29 77 H-29 Z','#9BBBC8',2,'#314B5B')
 if active:a+=path('M-22 78 Q0 170 22 78 Z','none',0,'#53B8EE',.55)+path('M-10 78 L0 144 L10 78 Z','none',0,'#C4EDFF',.85)
 return f'<g transform="translate({x} {y}) rotate({rotation}) scale({s})">{a}</g>'
