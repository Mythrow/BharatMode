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
 def slab(self,x,y,w,depth=38):
  return P([(x,y),(x+w,y),(x+w+depth,y+depth*.55),(x+depth,y+depth*.55)],self.top)+P([(x+depth,y+depth*.55),(x+w+depth,y+depth*.55),(x+w+depth,y+depth*.55+14),(x+depth,y+depth*.55+14)],self.darksteel)+P([(x,y),(x+depth,y+depth*.55),(x+depth,y+depth*.55+14),(x,y+14)],self.steel)
 def office(self,w=214,h=350):
  # Isometric glazing, parapet, windows, floor bands and roof mechanicals.
  d=38;x=18;y=14
  b=P([(x,y),(x+w-d,y),(x+w,y+26),(x+d,y+26)],self.top)+P([(x+w-d,y),(x+w,y+26),(x+w,y+h),(x+w-d,y+h-26)],self.darksteel)+R(x,y,w-d,h-26,self.steel)
  b+=R(x+9,y+9,w-d-18,h-45,self.glass)
  for i in range(1,5):b+=L([(x+9+i*(w-d-18)/5,y+9),(x+9+i*(w-d-18)/5,y+h-36)],self.top,2)
  for j in range(1,9):
   yy=y+10+j*(h-48)/9;b+=L([(x+9,yy),(x+w-d-9,yy)],self.darksteel,5)+L([(x+w-d,yy),(x+w,yy+25)],self.steel,3)
  for j in range(6):
   for i in range(4):
    if (i*3+j*5)%7<3:
     xx=x+13+i*(w-d-18)/5;yy=y+18+j*(h-48)/9;b+=R(xx,yy,17,9,self.mint if (int(self.t*2)+i+j)%5 else self.orng)
  b+=R(x+30,y-5,54,15,self.top)+P([(x+30,y-5),(x+45,y-15),(x+94,y-15),(x+84,y-5)],self.darksteel)+R(x+65,y+h-57,43,31,self.darksteel)+L([(x+86,y+h-55),(x+86,y+h-27)],self.edge,2)
  return b
 def factory(self):
  # Sawtooth roof, attached smokestack, doors, loading bay and conveyor.
  b=self.slab(5,286,260,29)
  b+=R(15,112,220,174,self.steel)+P([(235,112),(279,136),(279,286),(235,286)],self.darksteel)
  for i in range(3):
   x=15+i*73;b+=P([(x,112),(x+32,65),(x+73,112)],self.top,self.edge,1)+P([(x+32,65),(x+76,89),(x+117,136),(x+73,112)],self.darksteel)+P([(x+7,108),(x+32,74),(x+55,108)],self.glass)
  b+=P([(15,112),(235,112),(279,136),(59,136)],self.top)
  b+=R(15,124,220,13,self.darksteel)+R(32,158,92,62,self.darksteel)+R(36,162,84,52,self.glass)
  for i in range(1,4):b+=L([(36+21*i,162),(36+21*i,214)],self.steel,3)
  b+=R(153,175,65,111,self.darksteel)+R(160,181,51,95,self.graph)
  for i in range(7):b+=L([(161,190+i*12),(210,190+i*12)],self.steel,2)
  b+=P([(18,249),(114,249),(141,266),(44,266)],self.top)+R(44,266,97,14,self.darksteel)
  for k in range(4):
   x=44+((k*23+self.t*22)%88);b+=R(x,242,17,17,self.orng,rx=2)
  b+=P([(197,112),(202,9),(229,9),(235,112)],self.steel)+R(197,8,38,12,self.top)+R(201,37,31,10,self.orng)+P([(229,20),(235,24),(241,112),(235,112)],self.darksteel)
  return b
 def crane(self):
  b=self.slab(20,290,247,26)
  # Concrete building under construction, bracing, lattice crane and suspended beam.
  for yy in [190,238,286]:b+=P([(64,yy),(220,yy),(249,yy+18),(92,yy+18)],self.top)+R(92,yy+18,157,8,self.darksteel)
  for x in [68,117,164,213]:b+=R(x,155,10,135,self.steel)+P([(x+10,155),(x+16,160),(x+16,294),(x+10,290)],self.darksteel)
  for x in [100,149,198,245]:b+=R(x,185,8,107,self.darksteel)
  b+=R(30,44,18,246,self.orng)+R(29,38,20,9,self.top)
  for y in range(47,284,22):b+=L([(30,y),(48,y+20),(30,y+20),(48,y)],self.dark,1.5)
  b+=R(9,33,249,14,self.orng)+R(31,28,27,17,self.steel)+L([(40,33),(40,4),(235,33)],self.orng,3)
  for x in range(10,246,22):b+=L([(x,34),(x+18,46),(x+18,34)],self.dark,1.5)
  cable=90+10*math.sin(self.t*1.2);x=178;b+=L([(x,47),(x,47+cable)],self.iv,1.6)+L([(x,47+cable),(x-15,47+cable+13),(x+15,47+cable+13),(x,47+cable)],self.orng,2)+R(x-27,47+cable+13,54,9,self.top)
  return b
 def house(self):
  b=self.slab(12,226,215,36)+P([(30,120),(117,54),(216,120),(216,226),(30,226)],self.steel)+P([(216,120),(242,140),(242,226),(216,226)],self.darksteel)
  b+=P([(16,123),(116,44),(230,123),(214,137),(116,66),(30,138)],self.orng)+P([(116,44),(143,54),(257,129),(230,123)],mix(self.orng,self.graph,.27))
  b+=R(49,147,53,43,self.glass,self.top,3,2)+L([(75,148),(75,189)],self.top,2)+L([(50,168),(101,168)],self.top,2)+R(139,151,45,75,self.darksteel,self.top,2,2)+C(174,188,3,self.orng)
  return b
 def truck(self):
  b=R(8,35,162,80,self.steel,rx=5)+R(17,44,144,60,self.darksteel)+P([(170,66),(213,66),(241,97),(241,119),(170,119)],self.orng)+P([(181,72),(210,72),(228,97),(181,97)],self.glass)+R(7,117,236,10,self.graph,rx=4)
  for x in (42,143,215):b+=C(x,128,15,self.dark,self.steel,3)+C(x,128,6,self.top)
  for x in range(20,160,12):b+=L([(x,48),(x,100)],self.top,1)
  return b
 def ship(self):
  b=path('M 8 160 L 276 160 L 255 195 L 55 195 Q 20 187 8 160 Z',self.darksteel,self.top,2)+L([(22,173),(268,173)],self.orng,4)
  for row in range(2):
   for i in range(5):
    x=32+i*36;y=112-row*28;co=self.teal if (i+row)%3 else self.orng;b+=R(x,y,33,26,co,self.darksteel,1,1)
    for k in range(4):b+=L([(x+4+k*7,y+3),(x+4+k*7,y+22)],mix(co,self.iv,.3),1)
  b+=R(222,111,34,49,self.top)+R(230,88,22,24,self.iv)+R(234,93,14,8,self.glass)+R(243,65,7,23,self.orng)
  # Water and wake attached to hull, not a floating arbitrary graphic.
  for k in range(3):
   y=205+12*k;b+=path(f'M 0 {y} Q 65 {y-8} 130 {y} T 280 {y}', 'none',mix(self.teal,self.mint,.3),2.5)
  return b
 def gear(self,cx,cy,r):
  pts=[]
  for i in range(48):
   a=(i/48)*2*math.pi+self.t*.25;rr=r*(1 if i%4 in (1,2) else .82);pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
  return P(pts,self.steel,self.top,2)+C(cx,cy,r*.52,self.darksteel,self.edge,2)+C(cx,cy,r*.22,self.bg,self.edge,2)
 def machinery(self):
  b=self.slab(7,249,255,27)+R(22,178,238,70,self.darksteel,rx=4)+R(30,186,222,48,self.steel,rx=3)
  b+=self.gear(100,122,65)+self.gear(188,155,45)+R(41,219,205,12,self.top,rx=4)+R(45,232,195,9,self.graph)
  b+=R(27,62,25,116,self.steel)+R(27,62,128,17,self.top)+R(144,79,11,55,self.orng)+R(138,133,23,13,self.darksteel,rx=3)
  for k in range(3):b+=R(55+k*57,199,24,12,self.mint if int(self.t*3+k)%4 else self.orng,rx=2)
  return b
 def farm(self):
  b=P([(10,162),(211,96),(316,163),(119,238)],mix(self.teal,self.iv,.46),self.teal,2)+P([(10,162),(119,238),(119,278),(10,202)],mix(self.teal,self.graph,.22))+P([(119,238),(316,163),(316,202),(119,278)],mix(self.teal,self.iv,.25))
  for k in range(9):
   x=20+k*21;b+=L([(x,164-k*6.6),(x+111,235-k*6.6)],mix(self.teal,self.iv,.1),7)
   for j in range(4):
    xx=x+14+j*24;yy=164-k*6.6+9+j*15;h=13+2*math.sin(self.t*2+k+j);b+=L([(xx,yy),(xx,yy-h)],self.teal,2)+path(f'M {xx} {yy-h*.45} q -13 -11 -19 -8 q 8 10 19 11 M {xx} {yy-h*.45} q 13 -11 19 -8 q -8 10 -19 11','none',self.teal,2)
  # barn behind field
  b+=R(204,55,60,52,self.steel)+P([(195,56),(233,23),(274,56)],self.orng)+R(225,78,18,28,self.darksteel)
  return b
 def quarry(self):
  b=P([(6,141),(126,60),(316,137),(187,224)],mix(self.sand,self.graph,.28),self.steel,2)
  # stepped cutaway; each terrace is a contiguous connected polygon.
  b+=P([(6,141),(187,224),(187,282),(6,199)],mix(self.sand,self.graph,.43))+P([(187,224),(316,137),(316,196),(187,282)],mix(self.sand,self.graph,.6))
  for i in range(4):
   a=i*17;b+=P([(30+a,143+a*.45),(131+a*.5,78+a*.6),(286-a*.7,143+a*.48),(183,211-a*.6)],mix(self.sand,self.graph,.18+i*.15),mix(self.sand,self.graph,.45),1.5)
  # excavator track on a terrace
  b+=R(137,137,68,16,self.graph,rx=8)+R(147,122,46,15,self.orng,rx=3)+R(166,104,22,22,self.steel,rx=3)+R(170,108,13,12,self.glass)
  a=4*math.sin(self.t);b+=L([(166,124),(139,92+a),(116,115+a)],self.orng,7)+P([(109,109+a),(121,116+a),(113,130+a),(98,126+a)],self.graph)
  return b
 def skyline(self):
  # A continuous illustration rather than independent chart cards.
  b=self.slab(5,365,870,38)
  b+=G(self.office(150,300),38,60,.92)+G(self.factory(),190,80,.96)+G(self.crane(),450,65,1.0)+G(self.office(170,333),720,31,.95)
  b+=P([(40,345),(838,345),(900,365),(77,365)],self.graph)+L([(50,354),(858,354)],self.top,2,'16 14')
  return b

 def corridor(self):
  # Distinct closing panorama with logistics and urban productive assets along one continuous corridor.
  b=self.slab(20,342,863,34)
  b+=P([(30,317),(870,317),(911,342),(67,342)],self.graph)+L([(45,326),(895,326)],self.top,2,'19 18')
  b+=G(self.factory(),29,20,.98)+G(self.office(195,325),328,-8,.91)+G(self.crane(),593,20,.94)
  # Moving vehicle stays anchored to the corridor roadway; wheels share the deck plane.
  x=300+32*math.sin(self.t*.8)
  b+=G(self.truck(),x,235,.66)
  return b
