"""Native editable BM-009 vector additions. One common oblique projection for all buildings.
X is horizontal frontage, Y is depth receding up/right, Z is vertical. Front and right faces use
identical projections in scenes 1, 3, 6 and thumbnail; structures share their ground anchors.
"""
from .base import *

class ArtV3(Art):
 def q(self,x,y,z=0):return (x+.62*y,-z-.34*y)
 def plane(self,coords,fill,stroke='none',sw=1):return P([self.q(*q) for q in coords],fill,stroke,sw)
 def block(self,x,y,z,w,d,h,front=None,side=None,top=None):
  front=front or self.steel;side=side or self.darksteel;top=top or self.top
  return (self.plane([(x+w,y,z),(x+w,y+d,z),(x+w,y+d,z+h),(x+w,y,z+h)],side)+
   self.plane([(x,y,z+h),(x+w,y,z+h),(x+w,y+d,z+h),(x,y+d,z+h)],top)+
   self.plane([(x,y,z),(x+w,y,z),(x+w,y,z+h),(x,y,z+h)],front))
 def slab3(self,w,d=82):return self.block(0,-8,-9,w,d,9,self.steel,self.darksteel,self.top)
 def office3(self,w,h,depth=65,activity=True,phase=0):
  b=self.block(0,0,0,w,depth,h,self.steel,self.darksteel,self.top)
  rows=max(4,int(h/27));cols=max(2,int(w/31)); rh=(h-32)/rows; cw=(w-14)/cols
  # Window panes always share the wall projection. Smooth moving brightness, not blinking.
  for j in range(rows):
   z=20+j*rh
   for i in range(cols):
    x=8+i*cw;v=.5+.5*math.sin(self.t*1.8+phase+i*1.7+j*.8) if activity else .55
    co=mix(self.glass,self.mint,.62*v**4) if (i+2*j)%3==0 else self.glass
    b+=self.plane([(x,-.3,z),(x+cw-4,-.3,z),(x+cw-4,-.3,z+rh-5),(x,-.3,z+rh-5)],co)
   b+=self.plane([(w,6,z),(w,depth-7,z),(w,depth-7,z+rh-5),(w,6,z+rh-5)],mix(self.darksteel,self.teal,.42))
   b+=L([self.q(w,depth*.47,z),self.q(w,depth*.47,z+rh-5)],self.steel,2)
  b+=self.plane([(w*.39,-.5,0),(w*.61,-.5,0),(w*.61,-.5,25),(w*.39,-.5,25)],self.darksteel,self.top,1.5)
  b+=self.block(w*.19,depth*.32,h,w*.39,depth*.39,10,self.steel,self.darksteel,self.top)
  return b
 def factory3(self,w=195,d=64,h=140,activity=True):
  b=self.block(0,0,0,w,d,h,self.steel,self.darksteel,self.top)
  for i in range(3):
   x=i*w/3; xx=x+w/3; ridge=x+w/3*.62
   b+=self.plane([(x,0,h),(ridge,0,h+28),(ridge,d,h+28),(x,d,h)],self.top)
   b+=self.plane([(ridge,0,h+28),(xx,0,h),(xx,d,h),(ridge,d,h+28)],self.darksteel)
   b+=self.plane([(x,0,h),(ridge,0,h+28),(xx,0,h)],self.steel)
  b+=self.block(w*.78,d*.62,h,17,17,60,self.steel,self.darksteel,self.top)
  b+=self.block(w*.765,d*.59,h+58,22,21,6,self.top,self.darksteel,self.top)
  if activity:
   x,y=self.q(w*.84,d*.72,h+66)
   for i in range(3):
    p=(self.t*.48+i/3)%1; b+=G(C(x+p*19,y-p*34,4+p*8,self.top),alpha=.22*(1-p))
  b+=self.plane([(9,-.2,54),(w*.46,-.2,54),(w*.46,-.2,103),(9,-.2,103)],self.glass,self.top,2)
  for i in range(1,4):b+=L([self.q(9+(w*.46-9)*i/4,-.4,54),self.q(9+(w*.46-9)*i/4,-.4,103)],self.steel,2)
  b+=self.plane([(w*.62,-.5,0),(w*.87,-.5,0),(w*.87,-.5,83),(w*.62,-.5,83)],self.darksteel,self.top,2)
  for z in range(10,83,12):b+=L([self.q(w*.64,-.6,z),self.q(w*.85,-.6,z)],self.steel,1.8)
  # Loading crates move on a contiguous front loading strip.
  b+=self.block(6,-13,0,w*.48,12,7,self.darksteel,self.darksteel,self.top)
  for k in range(3):
   u=((self.t*22 if activity else 5)+k*31)%(w*.48-17)
   b+=self.block(8+u,-11,7,15,10,12,self.orng,mix(self.orng,self.dark,.3),mix(self.orng,self.iv,.35))
  return b
 def crane3(self,w=180,d=54,h=122,activity=True):
  b=''
  for z in [9,48,87,h]:b+=self.block(0,0,z,w,d,6,self.steel,self.darksteel,self.top)
  for x in [5,w*.35,w*.67,w-12]:
   for y in [d-9,0]:b+=self.block(x,y,0,8,8,h+8,self.steel,self.darksteel,self.top)
  # Lattice tower and jib in the same projected reference plane.
  tx=9;ty=-6;top=h+98
  b+=self.block(tx,ty,0,13,13,top,self.orng,mix(self.orng,self.dark,.35),mix(self.orng,self.iv,.36))
  for z in range(4,int(top)-12,14):b+=L([self.q(tx,ty-.2,z),self.q(tx+13,ty-.2,z+14),self.q(tx,ty-.2,z+14),self.q(tx+13,ty-.2,z)],self.dark,1.2)
  b+=self.block(-12,ty,top-4,w+21,12,7,self.orng,mix(self.orng,self.dark,.35),mix(self.orng,self.iv,.32))
  b+=L([self.q(tx+6,ty,top+25),self.q(tx+6,ty,top+3),self.q(w+9,ty,top+3),self.q(tx+6,ty,top+25)],self.orng,2.4)
  xx=w*.68+(w*.15*math.sin(self.t*1.04) if activity else 0);zz=h+28+15*math.sin(self.t*1.3) if activity else h+28
  b+=L([self.q(xx,ty-1,top-4),self.q(xx,ty-1,zz+10)],self.iv if not self.light else self.darksteel,1.6)
  b+=L([self.q(xx-15,ty,zz),self.q(xx,ty,zz+10),self.q(xx+15,ty,zz)],self.orng,2)
  b+=self.block(xx-18,ty-3,zz-5,36,10,5,self.steel,self.darksteel,self.top)
  return b
 def vehicle3(self,w=52,d=21,kind='truck'):
  b=self.block(0,0,8,w,d,6,self.graph,self.darksteel,self.top)
  b+=self.block(0,0,14,w*.62,d,17,self.teal if kind=='truck' else self.orng,self.darksteel,self.top)
  b+=self.block(w*.65,0,14,w*.35,d,17,self.orng,self.darksteel,mix(self.orng,self.iv,.3))
  b+=self.plane([(w*.70,-.3,23),(w*.94,-.3,23),(w*.94,-.3,29),(w*.70,-.3,29)],self.glass)
  for x in (w*.19,w*.80):
   q=self.q(x,-1,6);b+=C(*q,6,self.dark,self.steel,1.2)+C(*q,2.2,self.top)
  return b
 def road(self,w,t,duration=6.3,vehicle=True):
  # Road extends from left to right on the forward part of a shared foundation.
  p=ease(t/duration);length=w*p
  if length<1:return ''
  b=self.block(0,-51,-2,length,33,2,self.graph,self.darksteel,self.graph)
  b+=L([self.q(0,-49,0),self.q(length,-49,0)],self.top,1.4)
  b+=L([self.q(0,-19,0),self.q(length,-19,0)],self.top,1.4)
  for x in range(14,int(length)-10,29):b+=L([self.q(x,-34,.2),self.q(min(x+13,length),-34,.2)],self.iv,1.4)
  if vehicle and length>66:
   # Paver stays on the constructed road; wheel contact shares z=0 road surface.
   x=min(length-52,max(0,length-55));b+=G(self.vehicle3(50,18,'paver'),*self.q(x,-49,0),1)
  return b
 def city(self,t,mode='opening'):
  # Coordinates are in one world plane. The slab is continuous and all building feet z=0.
  width=875;depth=85
  b=self.block(0,-54,-12,width,depth+54,12,self.steel,self.darksteel,self.floor)
  # Individually staggered arrivals. After arrival, all continue live internal motion.
  specs=[(30,0,lambda a:a.office3(132,260,61,True,.7)),(184,.60,lambda a:a.factory3(185,66,126,True)),(417,1.22,lambda a:a.crane3(177,62,119,True)),(669,1.84,lambda a:a.office3(146,294,70,True,2.2))]
  if mode=='closing':specs=[(38,0,lambda a:a.factory3(190,64,130,True)),(345,.57,lambda a:a.office3(164,290,65,True,1.7)),(627,1.15,lambda a:a.crane3(178,64,124,True))]
  for x,cue,fn in specs:
   p=ease((t-cue)/.48);initial=.48 if cue==0 else 0
   if t>=cue:b+=G(fn(self),x-13*(1-p),0,1,initial+(1-initial)*p)
  b+=self.road(width,t,7.8 if mode=='opening' else 2.2,vehicle=(mode=='opening' or t<2.8))
  if t>3.0 and mode=='closing':
   x=60+(width-122)*(.5+.5*math.sin((t-3)*.68));b+=G(self.vehicle3(50,18),*self.q(x,-49,0),1)
  return b
 def farm3(self):
  # Recreated prior requested V2 field style: graded field plots, crop rows, barn, moving tractor.
  w,d=290,158;b=self.block(0,0,-17,w,d,17,mix(self.sand,self.graph,.45),mix(self.sand,self.graph,.6),mix(self.mint,self.iv,.32))
  for i in range(9):
   x=9+i*25;b+=self.plane([(x,9,.2),(x+17,9,.2),(x+17,141,.2),(x,141,.2)],mix(self.teal,self.iv,.34),self.teal,.8)
   for j in range(6):
    xx=x+8;yy=18+j*21;q=self.q(xx,yy,0);h=5+1.3*math.sin(self.t*2+i+j);b+=L([q,(q[0]+.8,q[1]-h)],self.teal,1.2)+L([(q[0]-4,q[1]-h*.60),(q[0],q[1]-h*.38),(q[0]+4,q[1]-h*.65)],self.teal,1.4)
  b+=self.block(244,95,0,39,44,44,self.steel,self.darksteel,self.top)
  b+=self.plane([(240,92,44),(265,92,69),(287,92,44)],self.orng)+self.plane([(265,92,69),(265,143,69),(287,143,44),(287,92,44)],mix(self.orng,self.graph,.20))
  b+=self.plane([(252,94,0),(269,94,0),(269,94,26),(252,94,26)],self.darksteel)
  # tractor within the unplanted lane, tires contact ground.
  yy=21+44*(.5+.5*math.sin(self.t*.62));b+=G(self.vehicle3(30,12,'tractor'),*self.q(244,yy),.8)
  return b
 def quarry3(self):
  # Continuous nested terraces, anchored working surface and a moving excavator arm.
  w,d=291,148;b=self.block(0,0,-44,w,d,44,mix(self.sand,self.graph,.44),mix(self.sand,self.graph,.62),mix(self.sand,self.graph,.20))
  for k in range(5):
   z=-k*8;xx=12+k*12;yy=10+k*10;ww=w-2*xx;dd=d-2*yy
   b+=self.plane([(xx,yy,z),(xx+ww,yy,z),(xx+ww,yy+dd,z),(xx,yy+dd,z)],mix(self.sand,self.graph,.22+k*.115),mix(self.sand,self.graph,.52),1.2)
  for z in [-8,-16,-24,-32,-40]:
   b+=L([self.q(0,0,z),self.q(w,0,z),self.q(w,d,z)],mix(self.sand,self.iv,.38),1.3)
  ox,oy=self.q(147,53,-31);b+=G(R(-35,-9,70,10,self.graph,rx=5)+R(-24,-19,48,11,self.orng,rx=2)+R(4,-35,21,17,self.teal,rx=2)+R(7,-32,14,9,self.glass),ox,oy)
  for j in range(5):b+=C(ox-25+j*12,oy-4,3,self.dark,self.steel,.8)
  # Arm rotates smoothly around chassis, bucket stays attached.
  a=.30*math.sin(self.t*1.0); elbow=(ox-17-17*math.cos(a),oy-43+8*math.sin(a));tip=(elbow[0]-28,elbow[1]+19+8*math.sin(a));b+=L([(ox-5,oy-19),elbow,tip],self.darksteel,8)+L([(ox-5,oy-19),elbow,tip],self.orng,5)+P([tip,(tip[0]-13,tip[1]+4),(tip[0]-7,tip[1]+15),(tip[0]+8,tip[1]+12)],self.graph)
  return b
