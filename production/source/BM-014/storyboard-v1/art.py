"""Editable vectors for an editorial public-health diagram. No patient imagery."""
from math import sin,cos,pi
def clamp(x):return max(0,min(1,x))
def ease(x):return 1-(1-clamp(x))**3
def g(s,x=0,y=0,z=1,a=0,opacity=1):return f'<g transform="translate({x} {y}) rotate({a}) scale({z})" opacity="{opacity}">{s}</g>'
def p(d,fill='none',stroke='none',w=1):return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def r(x,y,w,h,c,rx=0,edge='none',stroke=1):
 return f'<rect x="{x}" y="{y}" width="{max(0,w)}" height="{max(0,h)}" rx="{max(0,min(rx,w/2,h/2))}" fill="{c}" stroke="{edge}" stroke-width="{stroke}"/>'
def el(x,y,a,b,c):return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}"/>'
def l(x,y,xx,yy,c,w=1):return p(f'M{x} {y}L{xx} {yy}',stroke=c,w=w)
def care(t,theme,b):
 t=max(0,t); stroke=theme['teal']; ink=theme['text']; surface=theme['surface']; soft=theme['soft']; accent=b['primary']
 # The connector is a graphic pathway, not an implied physical transfer or clinical protocol.
 s=p('M304 936H454M626 936H776',stroke=stroke,w=6)
 for x in (391,713):s+=p(f'M{x-11} 921l15 15-15 15',stroke=ink,w=4)
 for j in range(4):
  u=((t*.49+j/4)%1);x=310+123*u if t<3.8 else 636+123*u
  s+=el(x,936,8,8,accent)
 # Testing cassette silhouette, result window and sample well: no result or instructions.
 s+=r(187,816,108,241,surface,20,stroke,5)+r(217,856,48,66,soft,10,stroke,3)
 s+=l(228,879,253,879,stroke,4)+l(228,896,251,896,stroke,3)
 s+=r(224,964,33,39,theme['bg'],16,stroke,3)
 for y in (1019,1026):s+=l(218,y,264,y,stroke,2)
 # Generic person icon with no patient image, identifying traits, or medical status.
 s+=el(540,865,43,42,surface)+p('M498 866a42 42 0 1 1 84 0a42 42 0 1 1 -84 0Z',stroke=stroke,w=5)
 s+=p('M465 1018v-31q1-54 54-69h42q53 15 54 69v31Z',surface,stroke,5)
 s+=p('M502 1020v-27m77 27v-27',stroke=stroke,w=3)+l(458,1032,622,1032,stroke,3)
 # Unbranded medication bottle with a restrained pulse to highlight the next beat.
 s+=r(792,856,104,182,surface,18,stroke,5)+r(798,827,92,34,soft,8,stroke,4)
 for x in range(810,886,12):s+=l(x,833,x,854,stroke,2)
 s+=r(798,907,92,76,soft,3,stroke,2)+p('M844 920v47m-24-24h48',stroke=stroke,w=7)
 if t>=3.8:
  rad=65+7*sin((t-3.8)*3)
  s+=g(p(f'M844 {926-rad}a{rad} {rad} 0 1 1 0 {2*rad}a{rad} {rad} 0 1 1 0 {-2*rad}',stroke=accent,w=4),opacity=.18+.12*sin((t-3.8)*3))
 return s
