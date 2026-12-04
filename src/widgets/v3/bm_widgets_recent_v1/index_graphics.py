"""Exact artwork methods from BM-015; label placements returned as editable metadata.
The review adapter intentionally draws only graphical layers so episode copy is not baked in.
"""
import math
from PIL import Image,ImageDraw
def clamp(q):return min(1,max(0,q))
def ease(q):return 1-(1-clamp(q))**3
def mix(a,b,q):return '#'+''.join(f'{round(int(a[i:i+2],16)*(1-q)+int(b[i:i+2],16)*q):02x}' for i in (1,3,5))
PTS=[(2015,.632),(2020,.652),(2022,.676),(2023,.692),(2024,.699),(2025,.700)]
class GraphicLayer:
 def __init__(self,t,theme,brand):
  self.t=t
  self.bg,self.fg,self.teal,self.muted=map(theme.get,('bg','text','teal','muted'))
  self.dark=theme['bg']==brand['charcoal']
  self.im=Image.new('RGBA',(1080,1920))
  self.d=ImageDraw.Draw(self.im)
  self.labels=[]
 def label(self,text,x,y,size,role='body',ink=None,delay=0,typed=True,maxw=898):
  if self.t>=delay:
   self.labels.append(dict(text=text,x=x,y=y,size=size,role=role,ink=ink or self.fg,
                           delay=delay,typed=typed,maxw=maxw))
 def line(self,xy,ink,w=3):self.d.line(xy,fill=ink,width=w,joint='curve')

 def dot(self,x,y,r,ink):self.d.ellipse((x-r,y-r,x+r,y+r),fill=ink)

 def pill(self,box,ink,r=10):self.d.rounded_rectangle(box,radius=r,fill=ink)

 def chart(self):
   x0,x1,yt,yb=145,925,748,1250
   def X(year):return x0+(year-2015)*(x1-x0)/10
   def Y(v):return yb-(v-.60)/.12*(yb-yt)
   if self.t<.8:return
   self.label('HUMAN DEVELOPMENT INDEX',540,675,31,ink=self.teal,typed=True,delay=.8)
   grid=mix(self.bg,self.fg,.16)
   for v in (.60,.65,.70):
    y=Y(v); self.line([(x0,y),(x1,y)],grid,3)
    self.label(f'{v:.2f}',97,y,26,ink=self.muted,maxw=78)
   y=Y(.7)
   for x in range(x0,x1-16,31):self.line([(x,y),(x+17,y)],self.teal,3)
   self.label('0.700 threshold',767,y-39,32,ink=self.teal)
   for yr in (2015,2020,2025):
    self.label(str(yr),X(yr),1302,33,ink=self.fg,maxw=142)
   points=[(X(y),Y(v)) for y,v in PTS]; q=clamp((self.t-.95)/8.6)
   available=x0+(x1-x0)*q; path=[]
   for j,(x,y) in enumerate(points):
    if x<=available:path.append((x,y))
    elif j and path:
     xp,yp=points[j-1]; u=(available-xp)/(x-xp);path.append((available,yp+u*(y-yp)));break
   if len(path)>1:self.line(path,self.teal,8)
   for j,(x,y) in enumerate(points):
    if x<=available:
     hit=.95+8.6*(PTS[j][0]-2015)/10
     u=ease((self.t-hit)/.35)
     r=max(1,(12 if j in (0,5) else 7)*u)
     self.dot(x,y,r,B['primary'] if j in (0,5) else self.teal)
   if 0<q<1 and path:
    self.dot(*path[-1],8,B['primary'])
   if len(path):self.label('0.632',200,Y(.632)+52,39,'display',delay=.95)
   if q>=1:self.label('0.700',932,Y(.7)+66,45,'display',maxw=172)

 def components(self):
   def drawpath(points,u,ink):
    lengths=[math.dist(a,b) for a,b in zip(points,points[1:])]; remain=sum(lengths)*clamp(u)
    built=[points[0]]
    for (a,b),l in zip(zip(points,points[1:]),lengths):
     if remain>=l:built.append(b);remain-=l
     else:
      f=remain/l;built.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f));break
    if len(built)>1:self.line(built,ink,7)
   for j,(x,l) in enumerate(((236,'Health'),(540,'Education'),(844,'Income'))):
    t0=(.78,1.62,2.46)[j];age=self.t-t0
    if age<0:continue
    ring=ease(age/.56); stroke=ease((age-.1)/.76)
    y=781
    if ring>0:self.d.arc((x-74,y-74,x+74,y+74),-90,-90+360*ring,fill=self.teal,width=5)
    if j==0:drawpath([(x-35,y),(x-12,y),(x-2,y-23),(x+11,y+25),(x+23,y),(x+41,y)],stroke,self.fg)
    if j==1:drawpath([(x,y+28),(x-42,y+13),(x-42,y-28),(x,y-12),(x+42,y-28),(x+42,y+13),(x,y+28),(x,y-12)],stroke,self.fg)
    if j==2:
     for k,z in enumerate((23,38,55)):
      h=z*ease((age-.14-k*.14)/.52)
      if h>0:self.pill((x-39+k*28,y+28-h,x-25+k*28,y+28),self.fg,5)
    self.label(l,x,912,39,delay=t0+.22,maxw=276)
   if self.t>=4:
    self.label('LIFE EXPECTANCY AT BIRTH',540,1090,34,ink=self.teal,delay=4)
    if self.t>=4.65:
     u=ease((self.t-4.65)/.62)
     self.label('69.3',290,1213+17*(1-u),88,'display',ink=mix(self.bg,self.fg,u),typed=False)
     self.label('2015',290,1323,38,ink=self.muted,delay=4.86)
    if self.t>=6.25:
     u=clamp((self.t-6.25)/2.4)
     u=u*u*(3-2*u)
     xx=476+128*u;self.line([(476,1213),(xx,1213)],B['primary'],6)
     if xx>=505:self.line([(xx-20,1193),(xx,1213),(xx-20,1233)],B['primary'],6)
     self.label(f'{69.3+3.2*u:.1f}',790,1213+15*(1-ease((self.t-6.25)/.55)),88,'display',ink=B['primary'],typed=False)
     self.label('2025',790,1323,38,ink=self.muted,delay=6.55)

 def opening(self):
   t=self.t
   if t<.14:return
   if t<6.65:
    self.label(f'{.7*ease((t-.14)/2.6):.3f}',540,830,154,'display',ink=B['primary'],typed=False)
    self.label('HIGH HUMAN DEVELOPMENT',540,997,39,ink=self.teal,delay=3.20,typed=True)
    if t<.20:return
    x0,x1,y=133,947,1144
    zoom=ease((t-3.04)/1.45); lo=.65*zoom; hi=1-.25*zoom
    X=lambda v:max(x0,min(x1,x0+(x1-x0)*(v-lo)/(hi-lo)))
    x=X(.7);v=.7*ease((t-.20)/2.54);xx=X(v)
    self.pill((x0,y,x1,y+21),mix(self.bg,self.fg,.19),10)
    if xx>x0+1:self.pill((x0,y,xx,y+21),mix(B['primary'],self.teal,zoom*.55),10)
    if zoom>.3:
     reveal=ease((t-3.43)/.9);self.pill((x,y,x+(x1-x)*reveal,y+21),mix(self.bg,self.teal,.20),10)
    self.line([(x,y-25),(x,y+45)],self.fg,4);self.dot(x,y+10,10,B['primary'])
    if t<3.04:
     self.label('0',x0,1209,28,ink=self.muted);self.label('1',x1,1209,28,ink=self.muted)
    if t>=4.18:
     self.label('Medium',320,1232,37,ink=self.muted,delay=4.18,maxw=280)
     self.label('High',760,1232,37,ink=self.teal,delay=4.43,maxw=280)
     self.label('0.700 cutoff',540,1323,32,ink=self.muted,delay=4.68)
   else:
    # A date rail tees up the next scene without pre-revealing the index series.
    self.label('A DECADE OF CHANGE',540,865,41,ink=self.teal,delay=6.65)
    y=1095; x0,x1=176,904
    u=ease((t-6.65)/1.72);xe=x0+(x1-x0)*u
    self.pill((x0,y-3,x1,y+3),mix(self.bg,self.fg,.22),3)
    self.pill((x0,y-4,max(x0+1,xe),y+4),self.teal,4)
    self.dot(x0,y,10,B['primary']);self.dot(xe,y,8,self.teal)
    self.label('2015',x0,1205,44,'display',delay=6.83,maxw=150)
    self.label('2025',x1,1205,44,'display',delay=8.14,maxw=150)

 def closing(self):
   t=self.t
   if t<1.15:return
   x0,x1,y=160,920,1060; x=lambda a:x0+(x1-x0)*a
   q=ease((t-1.15)/2.3)
   self.pill((x0,y,x1,y+18),mix(self.bg,self.fg,.18),9)
   self.pill((x0,y,x(.7*q),y+18),self.teal,9)
   self.dot(x(.7*q),y+9,9,self.teal)
   self.label('0',x0,y+66,26,ink=self.muted); self.label('1',x1,y+66,26,ink=self.muted)
   self.label('India in 2025: 0.700',540,1223,46,'display',delay=2.16)
   if t>=4.3:
    u=ease((t-4.3)/1.7)
    self.label('NEXT UNDP CATEGORY',540,688,34,ink=self.teal,delay=4.3)
    self.label('0.800',540,837+17*(1-u),151,'display',ink=mix(self.bg,self.fg,u),typed=False)
    self.label('VERY HIGH HUMAN DEVELOPMENT',540,962,35,ink=self.teal,delay=4.67)
    mark=17+52*u
    self.line([(x(.8),y+9-mark/2),(x(.8),y+9+mark/2)],self.fg,4)
    for dx in range(0,65,13):
     if dx<65*u:self.line([(x(.70)+dx+7,y+42),(x(.70)+dx+12,y+42)],self.teal,3)

 def rank(self):
   if self.t>=.9:
    u=ease((self.t-.9)/1.65)
    self.label(f'{.699+.001*u:.3f}',540,825+14*(1-u),150,'display',ink=B['primary'],typed=False)
    self.label('UNDP HIGH CATEGORY CUTOFF',540,995,39,ink=self.teal,delay=1.8)
   if self.t>=3.1:
    u=ease((self.t-3.1)/1.55); half=320*u
    self.line([(540-half,1100),(540+half,1100)],mix(self.bg,self.fg,.25),3)
    self.label('127th of 193',540,1206+16*(1-u),64,'display',ink=mix(self.bg,self.fg,u),typed=False)
    self.label('Rank unchanged from 2024',540,1325,39,ink=self.teal,delay=4.30)
def render(entry,t,theme,brand):
 # The exact methods refer to the source module's B. Use immutable bound brand
 # tokens by injecting a private module namespace instead of changing globals.
 import types
 layer=GraphicLayer(t,theme,brand)
 f=getattr(GraphicLayer,entry)
 ns=dict(f.__globals__,B=brand)
 types.FunctionType(f.__code__,ns)(layer)
 return layer.im,layer.labels
