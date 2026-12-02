"""Exact extracted editorial model source; no episode chrome, text, music or private media."""
import math, html


def rect(x,y,w,h,fill,rx=0,stroke='none',sw=1,op=1):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>'

def circ(x,y,r,fill,stroke='none',sw=1,op=1):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>'

def path(d,c,w=3,fill='none',op=1):return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'

def line(x,y,X,Y,c,w=3,op=1):return path(f'M{x} {y} L{X} {Y}',c,w,op=op)

def poly(pts,fill,stroke='none',w=1,op=1):return path('M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+' Z',stroke,w,fill,op)

def ship(x,y,w,t=0,dark=False):
 c='#A8B8BE' if dark else '#71858D';light='#D8E1DF' if dark else '#A7B7B9'; edge='#4C686F' if dark else '#3C525A';low='#526A74' if dark else '#425960'
 s=poly([(0,204),(660,204),(790,170),(800,180),(737,256),(82,264),(21,242)],c,edge,2)
 s+=poly([(21,242),(737,239),(713,267),(85,276)],low,edge,2)+line(34,238,754,231,'#E8752E',2)
 s+=poly([(68,201),(95,161),(252,161),(282,201)],light,edge,2)
 s+=poly([(260,200),(296,119),(382,119),(410,89),(491,89),(526,200)],c,edge,2)
 s+=poly([(420,89),(437,53),(490,53),(513,89)],light,edge,2)
 s+=poly([(530,200),(558,144),(630,144),(659,200)],light,edge,2)
 s+=poly([(319,119),(333,78),(371,78),(389,119)],light,edge,2)
 s+=poly([(445,53),(454,8),(475,8),(485,53)],c,edge,2)+line(465,9,465,-20,edge,3)+line(449,-8,482,-8,edge,3)
 for j in range(6):s+=rect(422+j*12,100,9,13,low,1)
 for j in range(9):s+=rect(112+j*57,214,16,5,low,2)
 s+=path('M82 196 H260 M527 196 H659 M666 201 L752 181',edge,2)+line(104,164,240,164,'#E5ECE7',2)
 s+=path('M40 247 L92 259 L704 252 L747 234',edge,1.2,op=.75)
 for z in (162,208,309,360,418,574,610):s+=line(z,205,z-2,234,edge,1,op=.55)
 for z in (112,152,192):s+=rect(z,176,23,11,low,1,op=.6)
 s+=poly([(296,119),(382,119),(410,89),(399,119),(390,158),(280,158)],light,edge,1,op=.65)
 s+=line(438,55,477,55,'#E5ECE7',2)+line(559,146,628,146,'#E5ECE7',2)
 # Subtle deck lighting separated from silhouette.
 for j in range(3):s+=circ(315+j*67,190,3,'#70D3CC',op=.55+.22*math.sin(t*3+j))
 return f'<g transform="translate({x} {y}) scale({w/800})">{s}</g>'
