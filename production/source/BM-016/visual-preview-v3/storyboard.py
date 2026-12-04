"""BM-016 concept artwork. Native frame source; narration timing is provisional."""
import base as b
import math
from pathlib import Path
from PIL import Image, ImageDraw
b.D=[7,9,8,8,9];b.START=[0,7,16,24,32];b.T=41
b.THEMES=['midnight','ivory','midnight','midnight','ivory']
b.TRANSITIONS=[(i,round(b.START[i]*60)-(0 if b.THEMES[i]==b.THEMES[i-1] else 10)) for i in range(1,5)]
b.HEAD=[('PROTOTYPE BUILD BEGINS','Driverless','Metro trains'),('BENGALURU · DECEMBER 2','From design','to factory'),('CHENNAI METRO ORDER','Seventy','trainsets'),('UNATTENDED TRAIN OPERATION','Designed to','drive itself'),('CHENNAI METRO · PHASE TWO','A bigger','Metro network')]
b.SHORT=[('one hundred and nineteen','119'),('two hundred and ten','210'),('december second','December 2'),('phase two','Phase Two'),('seventy','70')]
b.CUES=[b.make_cues(x['narration'],d) for x,d in zip(b.SC['scenes'],b.D)]
START,T,FPS,W,H=b.START,b.T,b.FPS,b.W,b.H
WHEEL_DROP=6
WHEEL_RADIUS=7
def seated_top(rail_y, car_h):
 return rail_y-car_h-WHEEL_DROP-WHEEL_RADIUS
def wheel_y(car_y,car_h):
 return car_y+car_h+WHEEL_DROP
BEML=Image.open(Path(__file__).with_name('beml-review.png')).convert('RGBA')

class Frame(b.Frame):
 def u(self,delay=0,duration=.8): return b.ease((self.t-delay)/duration)
 def layer(self,v,paint):
  if v<=0:return
  if v>=.999:
   paint();return
  original=self.im
  self.im=Image.new('RGBA',(W,H));self.d=ImageDraw.Draw(self.im)
  paint()
  box=self.im.getbbox()
  if box:
   tile=self.im.crop(box);tile.putalpha(tile.getchannel('A').point(lambda a:round(a*v)))
   original.alpha_composite(tile,box[:2])
  self.im=original;self.d=ImageDraw.Draw(original)
 def acc(self):return b.B['primary'] if self.dark else '#A94A16'
 def rail(self,x,y,w,c):
  self.line([(x,y),(x+w,y)],c,4)
  self.line([(x+12,y+20),(x+w-14,y+20)],c,3)
  for j in range(x+25,x+w-14,40):self.line([(j,y+20),(j+11,y)],c,2)
 def car(self,x,y,w,h,end=0,shell=False,motion=False):
  outline=self.teal if shell else self.fg
  metal=b.mix(self.bg,self.teal,.24 if self.dark else .13)
  p=[(x+11,y),(x+w-(34 if end==1 else 10),y),(x+w-4,y+18),(x+w,y+h-15),(x+w-12,y+h),(x+12,y+h),(x,y+h-12),(x+(4 if end!=-1 else 12),y+19)]
  self.d.polygon(p,fill=(self.bg if shell else metal))
  self.line(p+[p[0]],outline,3)
  self.line([(x+9,y+h*.73),(x+w-8,y+h*.73)],self.acc(),5)
  if shell:
   for k in range(x+20,x+w-12,20):self.line([(k,y+6),(k-12,y+h-10)],b.mix(self.bg,self.teal,.46),2)
  else:
   for k in range(4):
    z=x+w*(.13+.2*k);self.pill((z,y+h*.22,z+w*.135,y+h*.59),b.mix(self.bg,self.teal,.6),6)
   for off in (.31,.71):
    dx=x+w*off;self.line([(dx,y+h*.16),(dx,y+h*.64)],outline,2)
   if end==1:self.dot(x+w-14,y+h*.67,4,self.acc())
  for off in (.21,.76):self.dot(x+w*off,wheel_y(y,h),WHEEL_RADIUS,outline)
 def train(self,x,y,w,h,gap=10,n=3,shell=False):
  for i in range(n):
   xx=x+i*(w+gap)
   if i:self.line([(xx-gap,y+h*.82),(xx,y+h*.82)],self.fg,5)
   self.car(xx,y,w,h,1 if i==n-1 else (-1 if i==0 else 0),shell)
 def native_background(self):
  dim=b.mix(self.bg,self.teal,.07)
  baseline=1328+math.sin(self.seconds*.72)*6
  if self.i in (0,1):
   for j in range(13):
    y=632+j*73;self.line([(0,y),(1080,y)],dim,1)
   for x in range(40,1080,103):self.line([(x,570),(x,1460)],dim,1)
  elif self.i==2:
   for y in range(630,1500,70):
    for x in range(80,1000,50):self.dot(x,y,2,dim)
  elif self.i==3:
   for x in range(62,1050,110):
    self.line([(x,704),(x+28,733),(x+28,1348)],dim,2)
  else:
   for i in range(8):
    self.line([(0,1370+18*i),(320,1165+18*i),(690,1165+18*i),(1080,890+18*i)],dim,2)
  self.line([(70,baseline),(1010,baseline)],dim,1)
 def opening(self):
  u=self.u(.35,1.35)
  if not u:return
  x=91+round(77*b.clamp((self.t-.38)/6.62)); rail_y=1000; y=seated_top(rail_y,116); w=249
  self.layer(self.u(.22,.77),lambda:self.rail(73,rail_y,933,self.muted))
  for j in range(3):
   v=self.u(.43+j*.26,.55)
   self.layer(v,lambda:self.car(x+j*(w+10)+round(22*(1-v)),y,w,116,1 if j==2 else 0))
  self.label('THREE CARS PER TRAIN',540,1125,34,ink=self.teal,delay=1.55)
 def chart(self):
  u=self.u(.25,1);a=self.acc()
  if not u:return
  floor=1112; rail_y=1053; h=103
  def factory():
   self.line([(141,floor),(939,floor)],self.muted,4)
   self.line([(148,floor),(148,834),(230,765),(852,765),(932,834),(932,floor)],self.teal,6)
   for x in (207,867): self.line([(x,817),(x,floor)],self.muted,3)
   self.line([(228,813),(852,813)],self.muted,3)
  self.layer(u,factory)
  self.layer(self.u(.36,1),lambda:self.rail(218,rail_y,643,self.muted))
  for i in range(3):
   age=self.t-(.64+i*.85)
   lower=b.ease(age/1.75)
   dress=b.ease((age-.18)/2.6)
   lift=b.ease((age-1.78)/1.48)
   x=248+198*i; yy=seated_top(rail_y,h)-round(38*(1-lower))
   kx=x+32+round(61*dress+15*math.sin(max(0,age)*1.3)*(1-lift))
   tip=min(yy-8,889+round(36*lower-64*lift))
   def arm():
    self.line([(kx,818),(kx,859),(kx+25,873),(kx+25,tip)],a,5)
    self.dot(kx+25,tip,6,a)
   self.layer(b.ease(age/.6),arm)
   self.layer(b.ease(age/.53)*(1-dress),lambda:self.car(x,yy,188,h,1 if i==2 else 0,shell=True))
   self.layer(dress,lambda:self.car(x,yy,188,h,1 if i==2 else 0))
   pulse=max(0,math.sin(max(0,age)*3))*.64
   if lower>.96 and self.t<7.8:
    self.layer(pulse,lambda:self.line([(x+21,yy+9),(x+41,yy+9)],a,2))
  v=self.u(.28,.78)
  if v:
   mark=BEML.copy();mark.putalpha(mark.getchannel('A').point(lambda x:round(x*v)))
   self.im.alpha_composite(mark,(540-mark.width//2,650+round(16*(1-v))))
  self.label('BENGALURU RAIL COMPLEX',540,1235,37,ink=self.teal,delay=1.37)
 def components(self):
  if self.t<.34:return
  a=self.acc(); n=round(70*self.u(.34,2.55))
  self.label(str(n),540,747,132,'display',ink=a,delay=.34,typed=False)
  self.label('TRAINSETS ORDERED',540,852,34,ink=self.teal,delay=.7)
  def marks():
   for i in range(70):
    x=187+(i%14)*52;y=934+36*(i//14)
    fill=a if i<n else b.mix(self.bg,self.teal,.32)
    self.pill((x,y,x+37,y+18),fill,5)
  self.layer(self.u(.34,.56),marks)
  if self.t>=2.30:
   self.label(str(round(210*self.u(2.30,1.65))),540,1205,94,'display',ink=self.fg,delay=2.30,typed=False)
   self.label('METRO CARS TOTAL',540,1298,34,ink=self.teal,delay=2.6)
 def rank(self):
  u=self.u(.35,1.2)
  if not u:return
  rail_y=1114
  self.layer(self.u(.14,.72),lambda:self.rail(108,rail_y,864,self.muted))
  phase=b.clamp((self.t-.35)/7.65)
  x=129+round(496*(.08*phase+.92*(.5-.5*math.cos(math.pi*phase))))
  self.layer(self.u(.35,.73),lambda:self.car(x,seated_top(rail_y,109),280,109,1))
  for i in range(3):
   v=self.u(.42+i*.31,.65)
   if not v:continue
   c=305+i*235; yy=801-round(38*v)
   def beacon():
    self.d.arc((c-50,yy-50,c+50,yy+50),220,320,fill=self.acc(),width=5)
    self.d.arc((c-28,yy-28,c+28,yy+28),220,320,fill=self.acc(),width=5)
    self.dot(c,yy-2,5,self.acc())
    self.line([(c,yy+20),(c,yy+round(72*v))],self.muted,2)
   proximity=max(0,1-abs((x+140)-c)/280)
   self.layer(v*(.54+.46*proximity),beacon)
  self.label('DRIVERLESS BY DESIGN',540,1210,37,ink=self.teal,delay=1.4)
 def closing(self):
  u=self.u(.35,2.7)
  if self.t<.28:return
  self.label(f'{118.9*u:.1f}',540,774,141,'display',ink=self.acc(),delay=.28,typed=False)
  self.label('KM OF PLANNED METRO LINES',540,893,36,ink=self.teal,delay=.9)
  pts=[(164,1149),(333,1149),(425,1028),(560,1028),(657,1108),(825,1108),(911,1018)]
  for i,(p,q) in enumerate(zip(pts,pts[1:])):
   v=b.clamp(u*(len(pts)-1)-i)
   if v>0:
    self.line([p,(p[0]+(q[0]-p[0])*v,p[1]+(q[1]-p[1])*v)],self.teal,12)
    self.dot(*p,10,self.acc())
   if v>=1:self.dot(*q,10,self.acc())
  for i,(x,h) in enumerate([(173,48),(231,65),(325,107),(412,77),(521,124),(629,54),(722,90),(827,71),(888,98)]):
   v=self.u(.62+i*.14,.9)
   if v:self.d.rectangle((x,1328-h*v,x+47,1328),fill=b.mix(self.bg,self.teal,.23))
  self.label('FULL PHASE TWO PLAN',540,1410,32,ink=self.muted,delay=1.25)
b.Frame=Frame
