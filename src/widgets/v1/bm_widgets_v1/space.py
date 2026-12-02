from .art import R,L,C,P,G,path,ease,mix
from .base import rocket,ellipse,rot
from .globe_rotation import rotating_land
import math,functools
H="#e1e8e6";S="#aebfc0";D="#40545b";GUN="#223840"
def satellite(t,teal,ac):
 # Layered sensor housing, chamfered bus and blue photovoltaic panels, derived from BM-004's visual vocabulary.
 b='<defs><linearGradient id="bus" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#dce7e7"/><stop offset=".48" stop-color="#91abb4"/><stop offset="1" stop-color="#526a78"/></linearGradient><linearGradient id="solar" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#39769a"/><stop offset="1" stop-color="#174563"/></linearGradient></defs>'
 for s in (-1,1):
  b+=R(s*58-16,-8,32,16,S,D,2,2)
  x=-210 if s<0 else 75
  b+=R(x,-42,135,84,'url(#solar)','#9ab9c5',2.6,4)
  for i in range(5):
   for j in range(3):
    xx=x+5+i*25;yy=-37+j*25;b+=R(xx,yy,23,23,mix('#286285','#5284a0',.15+.12*((i+j)%4)),'#86a4b2',.65,1)
  b+=L([(x+4,-39),(x+131,-39)],'#b9ccd0',1.5)+L([(x+4,39),(x+131,39)],'#163c52',2)
 b+=P([(-49,-45),(42,-45),(55,-34),(55,41),(44,53),(-45,53),(-56,40),(-56,-32)],'url(#bus)','#d2e1e1',2.5)
 b+=P([(55,-34),(65,-26),(65,41),(44,60),(44,53),(55,41)],'#50636d','#a0b6bd',1.2)
 b+=R(-40,-32,79,68,'#607a86','#d9e6e3',2.4,6)+R(-27,-23,54,50,'#b7cbd0','#374b58',2,5)+C(0,2,19,'#294b63','#edf4eb',2)+C(-4,-3,10,'#142b3a')+C(-8,-6,3,'#94d2de')
 for x in (-46,46):
  for y in (-33,41):b+=C(x,y,2.8,'#eff4ed','#4c6774',.9)
 b+=P([(-15,54),(18,54),(23,70),(-22,70)],'#728c97','#b6cbd2',1.5)+P([(-22,70),(23,70),(32,79),(-32,79)],'#34505e','#a2bbc6',1.5)
 b+=L([(28,-44),(42,-67),(58,-74)],'#becfd1',2)+C(58,-74,3.2,ac)
 return rot(b,8*math.sin(t*.68))

def camera_state(t):
 # Illustration-space positions only; cinematic keyframes, not flight dynamics.
 def ramp(a,b):return ease((t-a)/(b-a))
 def lerp(a,b,q):return a+(b-a)*q
 launch=ramp(.15,2.55); sep=ramp(2.55,3.85); descend=ramp(3.85,6.95)
 x=306+294*launch; y=1178-468*launch; angle=29*launch
 if t>=2.55:
  x=600+180*sep; y=710-38*sep; angle=29*(1-sep)-13*sep
 if t>=3.85:
  x=780+90*math.sin(math.pi*descend)-6*descend; y=672+506*descend; angle=-13*(1-descend)
 # Smooth pan with a common zoom for rocket, landing surface and both stages.
 follow=ramp(.2,2.55); close=ramp(2.95,5.0); land=ramp(5.55,7.05)
 z=1+.10*follow+.85*close+.34*land
 cx=lerp(306,x,follow);cy=lerp(1178,y,follow)
 sx=lerp(306,484,follow)+56*close;sy=lerp(1178,1040,follow)+105*land
 return dict(x=x,y=y,angle=angle,z=z,cx=cx,cy=cy,sx=sx,sy=sy,upper=t>=2.55)

def cycle(t,teal,ac,ink):
 # Original editorial artwork; common camera matrix, not vehicle-only resizing.
 v=camera_state(t); sc=.76;pad=1178;left=306;right=774
 b=P([(120,pad-10),(845,pad-10),(960,pad+24),(235,pad+24)],'#617980','#9bb1b5',2)+P([(235,pad+24),(960,pad+24),(960,pad+48),(235,pad+48)],'#293f49')+P([(120,pad-10),(235,pad+24),(235,pad+48),(120,pad+14)],'#40545b')
 for x in (left,right):b+=ellipse(x,pad+4,91,16,'none',teal,2.4)+ellipse(x,pad+4,58,10,'none','#b4c5c4',1.8)
 for x in range(254,922,76):b+=R(x,pad+33,40,4,'#78949b',rx=2)
 b+='<defs><clipPath id="reuseUpper"><rect x="-100" y="-20" width="200" height="225"/></clipPath><clipPath id="reuseBooster"><rect x="-100" y="205" width="200" height="235"/></clipPath></defs>'
 def flame(y,l,w):
  if l<1:return ''
  return path(f'M {-w} {y} Q 0 {y+l*1.3} {w} {y} Z',ac)+path(f'M {-w*.43} {y} Q 0 {y+l*.82} {w*.43} {y} Z','#fff7eb')
 def pose(body,x,y,angle):
  return G(rot(G(body,0,-432),angle),x,y,sc)
 # Full stack starts upright on the original pad, then visibly tilts along the ascent.
 if t<2.55:
  l=(52+17*math.sin(t*19)**2)*ease(t/.18)
  l=min(l,max(0,(pad-v['y'])/sc));b+=pose(rocket(t,ac,teal)+flame(431,l,26),v['x'],v['y'],v['angle'])
 else:
  # The upper and lower visual layers have the same origin on the separation frame.
  u=max(0,t-2.55); q=ease(u/2.15)
  ux=600+760*q;uy=710-230*q
  uang=29+11*ease(u/1.1)
  # Upper-stage thrust begins as the separation gap opens; never fades the body.
  upper='<g data-stage="upper" clip-path="url(#reuseUpper)">'+rocket(t,ac,teal)+'</g>'
  upper+=ellipse(0,205,39,5,D,S,1.5)+flame(206,(43+13*math.sin(t*18)**2)*ease(u/.45),19)
  b+=pose(upper,ux,uy,uang)
  lower='<g data-stage="booster" clip-path="url(#reuseBooster)">'+rocket(t,ac,teal)+'</g>'+ellipse(0,205,45.24,5.5,D,S,1.6)
  # Visual landing exhaust tapers before the nozzle contacts the pad.
  l=(39+14*math.sin(t*17)**2)*ease((t-2.85)/.6)*(1-ease((t-6.45)/.5));l=min(l,max(0,(pad-v['y'])/sc))
  lower+=flame(431,l,24);b+=pose(lower,v['x'],v['y'],v['angle'])
 # Frame the landing as a genuine camera move; all scene-world geometry uses this transform.
 return f'<g data-camera="reuse" transform="translate({v["sx"]:.4f} {v["sy"]:.4f}) scale({v["z"]:.5f}) translate({-v["cx"]:.4f} {-v["cy"]:.4f})">{b}</g>'

def factory(t,teal,ac):
 # Front + right facade, consistent depth vector (+94,-46) for roof and slab.
 from .base import factory as original
 v=original(t,teal,ac)
 # Original ground is first three polygons. Replace with coherent platform; retain facade and all factory machinery.
 import re
 v=re.sub(r'^(?:<polygon[^>]*/>){3}','',v,count=1)
 # Front foundation and depth from common base-plane; top rear edge extends behind right wall.
 slab=P([(-4,363),(814,363),(916,315),(98,315)],'#b9c9c6',D,2)+P([(-4,363),(814,363),(814,391),(-4,391)],D,S,1.4)+P([(814,363),(916,315),(916,343),(814,391)],GUN,S,1.4)
 return slab+v

@functools.lru_cache(maxsize=640)
def globe(angle):
 b='<defs><radialGradient id="ocean" cx=".30" cy=".24" r=".85"><stop offset="0" stop-color="#367f9e"/><stop offset=".65" stop-color="#1c5273"/><stop offset="1" stop-color="#102e44"/></radialGradient><radialGradient id="land" cx=".32" cy=".20" r=".95"><stop offset="0" stop-color="#939b70"/><stop offset=".65" stop-color="#527d68"/><stop offset="1" stop-color="#284c48"/></radialGradient><radialGradient id="shade" cx=".28" cy=".22" r=".93"><stop offset=".25" stop-color="#0b1018" stop-opacity="0"/><stop offset="1" stop-color="#0b1018" stop-opacity=".35"/></radialGradient><clipPath id="globeClip"><circle r="1"/></clipPath></defs>'
 b+=C(0,0,1,'url(#ocean)')+'<g clip-path="url(#globeClip)" fill="url(#land)" fill-rule="evenodd">'+''.join(f'<path d="{p}"/>' for p in rotating_land(angle))+'</g>'+C(0,0,1,'url(#shade)')+C(0,0,1,'none','#5c94a4',.009)
 return b

def orbits(t,teal,ac):
 cx,cy=540,878;r=252;th=-.38
 def point(a,rx,ry):
  x=rx*math.cos(a);y=ry*math.sin(a);return cx+x*math.cos(th)-y*math.sin(th),cy+x*math.sin(th)+y*math.cos(th)
 def arc(a,z,rx,ry,col,w):return L([point(a+(z-a)*k/100,rx,ry) for k in range(101)],col,w)
 b=arc(0,2*math.pi,390,249,'#315b69',2.8)+arc(math.pi,2*math.pi,334,207,'#4a989a',2.8)
 sats=[(t*.48+.45,390,249,.39),(t*.38+2.3,334,207,.30),(t*.38+4.45,334,207,.27)]
 for a,rx,ry,sc in sats:
  if math.sin(a)<0:
   x,y=point(a,rx,ry);b+=G(satellite(t,teal,ac),x,y,sc)
 b+=G(globe(round(65-t*7.5,3)),cx,cy,r)
 b+=arc(0,math.pi,334,207,'#4a989a',3)+arc(0,math.pi,390,249,'#315b69',2.8)
 for a,rx,ry,sc in sats:
  if math.sin(a)>=0:
   x,y=point(a,rx,ry);b+=G(satellite(t,teal,ac),x,y,sc)
 return b

