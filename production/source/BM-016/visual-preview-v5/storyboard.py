"""BM-016 V4 enhanced editable visual design."""
from prior_motion import Frame as Prior, b, START,T,FPS,W,H,BEML,seated_top,wheel_y,WHEEL_RADIUS
from artwork import coach
from PIL import Image,ImageDraw
import math

def clamp(a): return min(1,max(0,a))
def pass_x(t,d,w,n,step,i,left=0,right=W):
    return left-w+(right-left+w+(n-1)*step)*clamp(t/d)-step*i

def spline(seq):
    out=[]
    q=[seq[0]]+seq+[seq[-1]]
    for j in range(len(seq)-1):
        a,b,c,d=q[j:j+4]
        for k in range(21):
            t=k/20
            out.append(tuple(.5*((2*y)+(-x+z)*t+(2*x-5*y+4*z-w)*t*t+(-x+3*y-3*z+w)*t*t*t) for x,y,z,w in zip(a,b,c,d)))
    return out

class Frame(Prior):
 def label(self,s,x,y,n,role='body',ink=None,delay=0,typed=True,maxw=898):
    if role!='body' and ink!=b.B['primary']:
        return super().label(s,x,y,n,role,ink,delay,typed,maxw)
    if self.t<delay:return
    before=self.d.text
    def weight_text(xy,text,*args,**kw):
        kw['stroke_width']=1 if role=='body' else (2 if not self.dark else 0)
        kw['stroke_fill']=kw.get('fill') if role=='body' or self.dark else '#713D28'
        return before(xy,text,*args,**kw)
    self.d.text=weight_text
    try:return super().label(s,x,y,n,role,ink,delay,typed,maxw)
    finally:self.d.text=before
 def steel_track(self,y,t=0):
    c1='#66888b' if self.dark else '#536a70';c2='#a0babe' if self.dark else '#9daab1';d=self.d
    ground=b.mix(self.bg,self.teal,.19)
    self.line([(-2,y+24),(W+2,y+24)],ground,36)
    for x in range(-33,W+65,46):
      d.polygon([(x,y+29),(x+22,y-1),(x+33,y-1),(x+12,y+29)],fill=ground)
      self.line([(x+4,y+29),(x+25,y)],c1,2)
    self.line([(0,y+24),(W,y+24)],c1,7);self.line([(0,y+21),(W,y+21)],c2,2)
    self.line([(0,y+1),(W,y+1)],c1,7);self.line([(0,y),(W,y)],c2,2)
    self.line([(0,y+44),(W,y+44)],ground,2)
 def actor(self,xx,rail_y,w=395,kind='cab'):
    im=coach(w,kind);x=round(xx)
    if x<-w or x>=W:return
    self.im.alpha_composite(im,(x,rail_y-im.height+1))
 def opening(self):
    y=1025; u=self.u(.02,.52)
    self.layer(u,lambda:self.steel_track(y))
    if not u:return
    w=395;step=418
    for i in range(3):
      self.actor(pass_x(self.t,7,w,3,step,i),y,w,'cab' if i!=1 else 'trailer')
    self.label('THREE CARS PER TRAIN',540,1195,40,ink=self.teal,delay=1.51)
 def chart(self):
    y=1088;hi=735; left=56;right=1024
    d=self.d
    metal='#4D6C6E'; dark='#1E3C43'; pale='#C5D1CC';m='#789698'; amber='#E8752E'
    def hall():
      d=self.d
      self.d.polygon([(left,810),(199,hi),(885,hi),(right,810),(right,1134),(left,1134)],fill='#C5D2CF')
      self.d.rectangle((left,852,right,1128),fill='#A1B5B4')
      for j in range(12):
       cy=850+round(j*23); g=b.mix('#789696','#D7DFD6',j/13)
       self.d.rectangle((left,cy,right,cy+23),fill=g)
      for x in range(103,1000,101):
       self.d.rectangle((x,838,x+17,1116),fill=m)
       self.line([(x+4,840),(x+4,1116)],'#E1E6DB',2)
       self.d.rectangle((x+29,873,x+71,929),fill='#56777E')
       self.line([(x+29,890),(x+71,890)],'#9FC0BC',2)
       self.line([(x+50,873),(x+50,928)],'#AFC3BF',2)
      self.d.rectangle((left,1013,left+35,1127),fill=dark)
      self.d.rectangle((right-35,1013,right,1127),fill=dark)
      self.line([(left,810),(199,hi),(885,hi),(right,810)],dark,8)
      self.line([(left+7,813),(207,750),(877,750),(right-7,813)],pale,3)
      self.line([(left,826),(right,826)],dark,12);self.line([(left,821),(right,821)],'#F2E7CE',3)
      for j in range(8):
       x=left+j*121
       self.line([(x,825),(min(x+61,right),779),(min(x+121,right),825)],metal,3)
      for x in range(140,1000,159):
       self.pill((x,836,x+90,842),'#F2EDCC',3)
      self.line([(left,1133),(right,1133)],dark,5)
      for x in range(left+11,right-10,61):self.line([(x,1126),(x+15,1106)],'#E7C699',2)
    self.layer(self.u(.10,.95),hall)
    self.layer(self.u(.22,.90),lambda:self.steel_track(y))
    if self.t<.06:return
    pos=[pass_x(self.t,9,332,4,400,i) for i in range(4)]
    def wagons():
      for i,x in enumerate(pos):
       self.actor(x,y,332,'trailer' if i in (1,2) else 'cab')
      # Hide vehicle pixels behind the outer jambs; reveal at the left portal, exit at the right.
      self.im.paste((0,0,0,0),(0,0,left,H));self.im.paste((0,0,0,0),(right,0,W,H))
    self.layer(.998,wagons)
    for i,x in enumerate((259,533,808)):
      a=self.u(.4+i*.2,.72)
      if not a:continue
      targets=[max(q+55,min(x+48,q+277)) for q in pos if q+45<x+80 and q+300>x-90]
      tick=.5-.5*math.cos(self.t*math.tau*.68+i*1.4)
      tip=(round(targets[0]),y-round(332*165/500)+20+round((1-tick)*13)) if targets else (x+58,913+round(tick*35))
      elbow=(x+(-41 if i%2 else 49),883+round(9*math.sin(self.t*2+i)))
      def arm():
       self.pill((x-33,811,x+33,849),dark,5)
       self.pill((x-19,824,x+19,841),amber,3)
       self.line([(x,840),elbow,tip],dark,22)
       self.line([(x,840),elbow,tip],amber,13)
       self.line([(x+4,840),(elbow[0]+6,elbow[1]),(tip[0]+4,tip[1]-1)],'#F2B189',3)
       self.dot(*elbow,11,dark);self.dot(*elbow,5,'#F5D3A6')
       self.pill((tip[0]-6,tip[1]-4,tip[0]+7,tip[1]+11),dark,2)
       if targets and tick>.82:
        for j in range(4):
         aa=(-2.9+j*.36);l=7+((round(self.t*60)+j*4)%12)
         self.line([(tip[0],tip[1]+10),(tip[0]+l*math.cos(aa),tip[1]+10+l*math.sin(aa))],'#FFD588',2)
      self.layer(a,arm)
    for x in (left,right-13):
      self.pill((x,818,x+13,1134),dark,2)
      self.line([(x+2,835),(x+2,1127)],'#CCD7CF',2)
    v=self.u(.28,.78)
    if v:
      mark=BEML.copy();mark.putalpha(mark.getchannel('A').point(lambda q:round(q*v)))
      self.im.alpha_composite(mark,(540-mark.width//2,625+round(13*(1-v))))
    self.label('BENGALURU RAIL COMPLEX',540,1240,41,ink=self.teal,delay=1.24)
 def rank(self):
    y=1114
    u=self.u(.12,.76);self.layer(u,lambda:self.steel_track(y))
    self.actor(pass_x(self.t,8,415,2,558,0),y,415)
    self.actor(pass_x(self.t,8,415,2,558,1),y,415,'trailer')
    for i,x in enumerate((272,540,808)):
       v=self.u(.48+i*.26,.7)
       if not v:continue
       z=842-round(26*v)
       def beacon():
         for dx in (43,28):self.d.arc((x-dx,z-dx,x+dx,z+dx),220,320,fill=self.acc(),width=4)
         self.dot(x,z-3,4,self.ac)
       self.layer(v*(.7+.3*(.5+.5*math.sin(self.t*4-i))),beacon)
    self.label('DRIVERLESS BY DESIGN',540,1251,41,ink=self.teal,delay=1.44)
 def pier(self,x,deck,floor,major=False):
    draw=self.d
    shaft=22 if major else 8
    cap=40 if major else 16
    light='#C0CBC5' if major else '#CBD6CC'
    dark='#728D89' if major else '#9CB4AA'
    shadow='#9EB0A7' if major else '#B2C6B9'
    draw.polygon([(x-cap/2,deck),(x+cap/2,deck),(x+shaft/2+2,deck+17),(x-shaft/2-2,deck+17)],fill=shadow)
    draw.polygon([(x-shaft/2,deck+15),(x+shaft/2,deck+15),(x+shaft*.37,floor-6),(x-shaft*.37,floor-6)],fill=light)
    draw.polygon([(x+shaft*.12,deck+16),(x+shaft/2,deck+16),(x+shaft*.37,floor-6),(x+shaft*.08,floor-6)],fill=dark)
    self.pill((x-shaft*.75,floor-7,x+shaft*.75,floor),shadow,2)
    if major:
      self.line([(x-shaft*.26,deck+22),(x-shaft*.21,floor-12)],'#DCE4DA',2)
      self.line([(x-shaft*.39,deck+44),(x+shaft*.37,deck+44)],shadow,1)
 def station(self,deck=1131):
    d=self.d
    # An original illustration of an elevated station, not a named stop.
    L,R=489,701; floor=1340
    for x in (534,656):self.pier(x,deck+13,floor,major=True)
    platform=(L-8,deck-7,R+8,deck+13)
    self.pill(platform,'#4A6B70',5)
    self.line([(L,deck-5),(R,deck-5)],'#DCDFCE',3)
    d.polygon([(L+12,deck-11),(L+12,deck-58),(R-15,deck-58),(R-15,deck-11)],fill='#7FA7A5',outline='#416970',width=2)
    for x in range(L+18,R-23,19):
      self.pill((x,deck-50,x+14,deck-16),'#355F69',2)
      self.line([(x+2,deck-46),(x+12,deck-38)],'#85BCB2',1)
    roof=[(L-6,deck-57),(L+23,deck-87),(R-27,deck-87),(R+8,deck-61),(R,deck-55),(L,deck-55)]
    d.polygon(roof,fill='#264951')
    d.polygon([(L+2,deck-62),(L+25,deck-84),(R-28,deck-84),(R-3,deck-64),(R-9,deck-61)],fill='#568580')
    self.line([(L+15,deck-67),(R-18,deck-67)],'#81AAA1',1)
    self.line([(L+4,deck-55),(R-2,deck-55)],'#E2E9D8',2)
    for x in (L+14,L+72,R-72,R-15):self.line([(x,deck-54),(x,deck-10)],'#CEE0D7',2)
    self.line([(L+11,deck-11),(R-13,deck-11)],'#B0C7BD',2)
    self.dot((L+R)/2,deck+2,8,'#1D5860');self.dot((L+R)/2,deck+2,4,b.B['primary'])
 def closing(self):
    u=self.u(.32,2.75)
    if self.t<.28:return
    self.label(f'{118.9*u:.1f}',540,773,140,'display',ink=b.B['primary'],delay=.28,typed=False)
    self.label('KM OF PLANNED METRO LINES',540,908,39,ink=self.teal,delay=.92)
    def city():
      city=[(93,76,41),(155,102,55),(239,57,31),(322,92,51),(384,104,46),(461,75,49),(551,123,64),(639,84,43),(708,67,47),(788,104,51),(861,85,59),(946,53,35)]
      for j,(x,h,w) in enumerate(city):
       floor=1340;y=floor-h
       c=b.mix(self.bg,self.teal,.14 if j%3 else .24)
       self.d.polygon([(x,floor),(x,y+9),(x+w*.19,y+9),(x+w*.19,y),(x+w*.77,y),(x+w*.77,y+13),(x+w,y+13),(x+w,floor)],fill=c)
       for col in range(x+8,x+w-5,13):
        for row in range(y+24,floor-8,17):self.pill((col,row,col+5,row+8),b.mix(self.bg,self.teal,.10),2)
       if j in (1,6,9):self.line([(x+w*.46,y),(x+w*.46,y-15)],c,2)
      self.line([(86,1340),(1018,1340)],b.mix(self.bg,self.teal,.28),2)
    self.layer(self.u(.65,1.45),city)
    pts=spline([(117,1221),(276,1160),(419,1104),(486,1131),(704,1131),(797,1082),(961,1018)])
    # Keep the short station platform on a level section of the illustration.
    pts=[(x,1131 if 489<=x<=701 else y) for x,y in pts]
    n=max(1,int(len(pts)*u))
    route=pts[:n]
    if n>1:
      for x0 in (184,304,420,773,865,942):
       j=min(range(len(pts)),key=lambda k:abs(pts[k][0]-x0))
       if j<n:
        x,y=pts[j];self.layer(clamp((n-j)/8),lambda:self.pier(x,y+5,1340))
      self.line([(x,y+12) for x,y in route],b.mix(self.bg,self.teal,.28),10)
      self.line(route,'#1D5860',19);self.line(route,'#368A82',13);self.line([(x,y-3) for x,y in route],'#9FC6AB',2)
      for x0 in (122,319,418,789,906):
       j=min(range(len(pts)),key=lambda k:abs(pts[k][0]-x0))
       if j<n:
        x,y=pts[j];self.dot(x,y,8,'#1D5860');self.dot(x,y,4,b.B['ivory'])
      x,y=route[-1];self.dot(x,y,10,b.B['primary'])
      if x>=655:self.layer(clamp((x-655)/105),lambda:self.station(1131))
    self.label('FULL PHASE TWO PLAN',540,1422,39,ink=self.teal,delay=1.41)
b.Frame=Frame
