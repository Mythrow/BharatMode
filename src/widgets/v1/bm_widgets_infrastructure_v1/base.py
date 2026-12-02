"""Original editable vector illustrations for BM-009. No documentary images or AI assets."""
import math
from xml.sax.saxutils import escape

def mix(a,b,t):
 a=bytes.fromhex(a[1:]);b=bytes.fromhex(b[1:]);return '#'+''.join(f'{round(x+(y-x)*max(0,min(1,t))):02x}' for x,y in zip(a,b))
def ease(x):x=max(0,min(1,x));return x*x*(3-2*x)
def R(x,y,w,h,fill,stroke='none',sw=1,rx=0):return f'<rect x="{x:.2f}" y="{y:.2f}" width="{max(0,w):.2f}" height="{max(0,h):.2f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def P(points,fill,stroke='none',sw=1):return f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x,y in points)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
def L(points,stroke,sw=2,dash=None):return f'<polyline points="{" ".join(f"{x:.2f},{y:.2f}" for x,y in points)}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def C(x,y,r,fill,stroke='none',sw=1):return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def path(d,fill,stroke='none',sw=1):return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
def G(body,x=0,y=0,s=1,alpha=1):return f'<g transform="translate({x:.3f} {y:.3f}) scale({s:.4f})" opacity="{max(0,min(1,alpha)):.3f}">{body}</g>'
def enter(body,x,y,s,t,cue,axis='x',direction=1,initial=0):
 p=ease((t-cue)/.48);dx=direction*38*(1-p) if axis=='x' else 0;dy=direction*30*(1-p) if axis=='y' else 0
 return G(body,x+dx,y+dy,s,initial+(1-initial)*p if t>=cue else 0)

def svg(body,w=1080,h=1920):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'

class Art:
 def __init__(self,B,theme,t):
  self.B=B;self.t=t;self.bg=theme['bg'];self.ink=theme['text'];self.iv=B['ivory'];self.orng=B['primary'];self.teal=B['teal'];self.mint=B['tealOnDark'];self.dark=B['charcoal'];self.graph=B['graphite'];self.light=self.bg==B['ivory'];self.steel=mix(self.graph,self.mint,.26);self.darksteel=mix(self.dark,self.teal,.23);self.glass=mix(self.teal,self.dark,.2);self.edge=mix(self.mint,self.iv,.24);self.top=mix(self.steel,self.iv,.28);self.floor=mix(self.bg,self.teal,.23 if not self.light else .16);self.sand=mix(self.iv,self.orng,.30)
