from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math,json,random,io,base64,functools,re,zipfile
import cairosvg
P=Path(__file__).parent; W,H=1080,1920
IV='#FFF7EB'; DK='#0B1018'; INK='#283039'; TEAL='#117A7A'; OR='#E8752E'; MINT='#70D3CC'; BROWN='#A63F17'
S=json.loads((P/'script.json').read_text()); D=[10,8,9,8,8,10]; B=[0]
for v in D:B.append(B[-1]+v)
SC=[('midnight','RAILWAY MILESTONE',['Sikkim’s first','railway link'],'mountain-cutaway'),('ivory','HIMALAYAN ENGINEERING',['Through the','mountains'],'topographic-profile'),('midnight','FINAL BREAKTHROUGH',['The longest','tunnel'],'excavation-section'),('saffron','PROJECT INVESTMENT',['Building at','a massive scale'],'industrial-works'),('ivory','CONNECTING SIKKIM',['From Sivok','to Rangpo'],'regional-map'),('ivory','THE ROAD AHEAD',['Closer to','connection'],'valley-bridge')]
@functools.lru_cache(None)
def font(n,w='Bold'):return ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-'+w+'.otf',n)
def clamp(x):return max(0,min(1,x))
def ease(x):return 1-(1-clamp(x))**3
def col(a,b,t):
 a=tuple(bytes.fromhex(a[1:]));b=tuple(bytes.fromhex(b[1:]));return '#%02x%02x%02x'%tuple(round(x+(y-x)*clamp(t)) for x,y in zip(a,b))
def pts(xs):return [(round(x),round(y)) for x,y in xs]
logo=Image.open(io.BytesIO(cairosvg.svg2png(url=str(P/'avatar.svg'),output_width=118,output_height=118))).convert('RGBA')
MAP=json.loads((P/'map.json').read_text())
MAPMASK=Image.new('L',(W,H),0)
md=ImageDraw.Draw(MAPMASK)
for y in range(580,1585):
 alpha=round(255*min(1,(y-580)/95,(1585-y)/90));md.line((0,y,W,y),fill=alpha)
class Frame:
 def __init__(self,i,t):
  self.i=i;self.t=t;self.theme,k,h,_=SC[i];self.bg=DK if self.theme=='midnight' else OR if self.theme=='saffron' else IV;self.fg=IV if self.theme=='midnight' else INK;self.ac=MINT if self.theme=='midnight' else DK if self.theme=='saffron' else BROWN;self.im=Image.new('RGB',(W,H),self.bg);self.d=ImageDraw.Draw(self.im);self.bounds=[]
 def text(self,s,x,y,n,fill=None,align='center',w='Bold',delay=0,type=True):
  if self.t<delay:return
  f=font(n,w);shown=s[:min(len(s),max(1,int((self.t-delay)*20)+1))] if type else s
  b=self.d.textbbox((0,0),s,font=f);ww=b[2]-b[0];hh=b[3]-b[1];xx=x-ww/2 if align=='center' else x if align=='left' else x-ww
  yy=y-hh/2+12*(1-ease((self.t-delay)/.48));self.d.text((round(xx-b[0]),round(yy-b[1])),shown,font=f,fill=fill or self.fg);self.bounds.append((s,(round(xx),round(yy),round(xx+ww),round(yy+hh))))
 def line(self,p,c,w=2):self.d.line(pts(p),fill=c,width=w,joint='curve')
 def poly(self,p,c):self.d.polygon(pts(p),fill=c)
 def rect(self,b,c,r=0,outline=None,width=1):self.d.rounded_rectangle(tuple(round(v) for v in b),radius=r,fill=c,outline=outline,width=width)
 def circle(self,x,y,r,c,outline=None,w=1):self.d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=outline,width=w)
 def arc(self,b,a,z,c,w):self.d.arc(b,start=a,end=z,fill=c,width=w)
 def background(self):
  i,t=self.i,self.t;d=self.d;bg=self.bg
  # Every environment fills the entire frame; subdued contrast to preserve foreground.
  if i==0:
   for k in range(4):
    ys=[1240,1380,1500,1650][k];p=[(-80,ys)]+[(x,ys-260-120*math.sin(x/155+k*1.6)-50*math.sin(x/65+k)) for x in range(-80,1200,40)]+[(1160,H),(-80,H)];self.poly(p,col(bg,'#244B52',.25+k*.1))
   for y in range(-20,H,120):self.line([(x,y+18*math.sin(x/180+t*.25)) for x in range(-30,1130,30)],col(bg,'#3D6870',.17),2)
  elif i==1:
   for y in range(-40,H+100,84):self.line([(x,y+37*math.sin(x/185+y/240)+18*math.cos(x/83+y/170+t*.09)) for x in range(-50,1140,20)],col(bg,TEAL,.13),2)
  elif i==2:
   for k in range(12):
    x=-120+k*120;self.line([(x,-100),(x+380,H+100)],col(bg,'#345058',.22),3)
   for y in range(0,H,98):self.line([(0,y),(W,y)],col(bg,'#345058',.17),1)
  elif i==3:
   for k in range(-8,20):
    x=k*120+int(t*4)%120;self.line([(x,-50),(x-700,H+50)],col(bg,IV,.19),2)
   for y in range(0,H,130):self.line([(0,y),(1080,y)],col(bg,BROWN,.13),2)
  elif i==4:
   for y in range(-80,H+150,110):self.line([(x,y+65*math.sin(x/210+y/230)+22*math.cos(x/97+t*.08)) for x in range(-40,1130,30)],col(bg,TEAL,.10),2)
  else:
   for k in range(5):
    y=1000+k*170;self.poly([(-40,y)]+[(x,y-230-100*math.sin(x/175+k*.9)) for x in range(-40,1140,25)]+[(1140,H),(-40,H)],col(bg,TEAL,.055+k*.025))
 def chrome(self):
  self.im.paste(logo,(72,74),logo);pill=IV if self.theme=='midnight' else DK;self.rect((708,100,1008,165),pill,33);self.text('INFRASTRUCTURE',858,132,22,DK if self.theme=='midnight' else IV,type=False,w='Medium')
  k,heads=SC[self.i][1:3];self.text(k,84,305,27,self.ac,'left',w='Medium');
  for j,s in enumerate(heads):self.text(s,82,426+j*105,86,self.fg,'left',delay=.18*j)
 def mountain(self,x0,y0,x1,y1,shift=0):
  rng=random.Random(806)
  ridge=[(x0,y1),(x0,y0+145),(x0+100,y0+68),(x0+230,y0-50),(x0+340,y0+40),(x0+425,y0-95),(x0+535,y0+40),(x0+650,y0-30),(x1,y0+145),(x1,y1)]
  self.poly([(x+shift,y) for x,y in ridge],'#40575A')
  for j in range(1,len(ridge)-2):
   x,y=ridge[j];xx,yy=ridge[j+1];m=(x+xx)/2;self.poly([(x+shift,y),(xx+shift,yy),(m+65+shift,y1),(m-65+shift,y1)],col('#34464B','#738080',rng.random()*.65))
  for k in range(7):
   yy=y1-20-k*19;self.line([(x+shift,yy+9*math.sin(x/78+k)+5*math.sin(x/36+k)) for x in range(x0,x1+1,12)],col('#81908B','#23363B',.45+k*.045),3)
  for k in range(190):
   x=rng.randint(x0+16,x1-35)+shift;y=rng.randint(y0+150,y1-10);self.line([(x,y),(x+rng.randint(8,30),y-rng.randint(2,15))],col('#50676A','#A7B2A5',rng.random()*.32),2)
  for x in range(x0+65,x1-65,48):
   if abs(x-(x0+x1)/2)>175:
    for y in range(y0+165,y1-40,49):self.circle(x+shift,y,3,'#8F9B91');self.line([(x+shift-11,y+10),(x+shift+11,y-10)],'#637875',1)
 def track(self,x1,x2,y,c='#9AABA9'):
  for x in range(int(x1),int(x2),24):self.line([(x,y-11),(x,y+16)],c,4)
  self.line([(x1,y-7),(x2,y-7)],c,4);self.line([(x1,y+9),(x2,y+9)],c,4)
 def portal(self,x,y,r,scale=1):
  def arch(rr,c):
   self.d.pieslice((x-rr,y-rr,x+rr,y+rr),180,360,fill=c);self.rect((x-rr,y,x+rr,y+r*.62),c)
  arch(r,'#B4B9AA');arch(r*.82,'#778988');arch(r*.73,'#18262B')
  for a in range(180,361,15):
   th=math.radians(a);self.line([(x+r*.82*math.cos(th),y+r*.82*math.sin(th)),(x+r*math.cos(th),y+r*math.sin(th))],'#697B79',3)
  for k in range(6):
   rr=r*.70*(1-k*.105);cy=y-k*7;self.arc((x-rr,cy-rr,x+rr,cy+rr),180,360,col('#687876','#1F3036',k/6),5)
   for side in [-1,1]:self.line([(x+side*rr,cy),(x+side*rr,cy+rr*.45)],'#64736E',3);self.circle(x+side*rr*.68,cy-rr*.51,4 if k<3 else 2,col(OR,IV,.55))
  self.poly([(x-r*.73,y+r*.61),(x+r*.73,y+r*.61),(x+25,y+5),(x-25,y+5)],'#47534F')
  for k in range(9):
   v=k/8;yy=y+5+v*v*r*.60;ww=22+v*r*.59;self.line([(x-ww,yy),(x+ww,yy)],'#829089',max(2,int(5*v)))
  for side in (-1,1):self.line([(x+side*12,y+4),(x+side*r*.43,y+r*.62)],'#CED4C5',4)
 def train(self,x,y,scale=1):
  S=scale
  def R(b,c,r=0):self.rect(tuple((x+v*S if i%2==0 else y+v*S) for i,v in enumerate(b)),c,round(r*S))
  def L(p,c,w=2):self.line([(x+a*S,y+b*S) for a,b in p],c,max(1,round(w*S)))
  def Q(p,c):self.poly([(x+a*S,y+b*S) for a,b in p],c)
  for k in range(3):
   a=k*133;R((a,-65,a+129,-6),'#D8DED7',9);R((a+2,-56,a+127,-21),'#416F75',5);R((a+3,-17,a+126,-10),'#8D4E36',2);R((a+6,-7,a+123,0),'#33464C',2);R((a+8,-72,a+121,-62),'#B3BDB5',4)
   for j in range(4):R((a+10+j*25,-48,a+29+j*25,-29),'#172E39',3);L([(a+12+j*25,-45),(a+25+j*25,-45)],'#72999E',2)
   R((a+112,-53,a+124,-11),'#A6B8B5',2);L([(a+118,-51),(a+118,-13)],'#4C6668',1)
   for dx in (20,106):R((a+dx-8,-4,a+dx+8,5),'#25373B',2);self.circle(x+(a+dx)*S,y+3*S,6*S,'#273238')
   if k<2:R((a+129,-39,a+133,-10),'#29383B')
  Q([(399,-65),(414,-63),(435,-45),(444,-21),(444,-5),(399,-5)],'#D8DED7');Q([(405,-58),(416,-55),(435,-36),(438,-27),(410,-27)],'#213F48');Q([(399,-16),(443,-16),(443,-10),(399,-10)],'#A75238');R((437,-23,444,-19),'#F3D4A2',2)
  L([(150,-72),(170,-91),(190,-72),(170,-72)],'#4A5B5C',2);L([(160,-92),(182,-92)],'#4A5B5C',2)
 def art(self):
  i,t=self.i,self.t;d=self.d
  if i==0:
   shift=round(-85*(1-ease(t/.55)));self.mountain(72,740,1008,1110,shift);self.portal(540+shift,968,174);self.line([(120+shift,1090),(960+shift,1090)],'#77908B',4);
   for k in range(13):
    x=370+shift+k*26;self.line([(x,1095),(x+13,1104)],'#78928F',3)
   # Construction light moves within the cutaway, no operational train implied.
   for k in range(3):self.circle(465+shift+k*75,991,4,col(OR,IV,.35+.2*math.sin(t*2+k)))
   n=round(14*ease((t-3.2)/3));self.text(f'{n:02d}/14',540,1255,137,OR,type=False,delay=3.2);self.text('Tunnel excavations complete',540,1380,39,IV,delay=4.1,w='Medium')
  elif i==1:
   self.text('45 km',540,687,100,self.ac,type=False);# landscape profile and progressive underground band
   self.mountain(75,880,1005,1052)
   self.rect((90,963,990,1009),'#394B4B',23);self.rect((94,967,986,1005),'#71847F',19)
   a=ease((t-1.4)/2.3);self.rect((94,971,94+892*.86*a,1001),'#195D60',15) if a>0 else None
   for x in range(116,980,34):self.line([(x,972),(x,1000)],'#A8B8A9',2)
   self.line([(100,990),(982,990)],'#D2D4C1',3)
   self.rect((93,1093,987,1122),'#DBDCD3',14);self.rect((93,1093,93+894*.86*a,1122),TEAL,14) if a>0 else None
   self.text(f'{round(86*a)}%',285,1224,99,self.ac,type=False,delay=1.4);self.text('Underground',285,1320,35,INK,delay=2.3,w='Medium');self.text(str(round(23*ease((t-4.6)/1.8))),795,1224,99,self.ac,type=False,delay=4.6);self.text('Bridges',795,1320,35,INK,delay=5,w='Medium')
  elif i==2:
   self.text('5.3 km',540,697,112,OR,delay=1,type=False);self.text('Tunnel No. 10',540,790,35,MINT,delay=1.3,w='Medium');
   # Rock cross section and four excavation entries. Directional cues depict method, not exact construction sequence.
   self.mountain(75,952,1005,1170)
   p=ease((t-2.0)/4.0);span=450*p
   for side in (-1,1):
    lo,hi=(90,90+span) if side<0 else (990-span,990)
    if span>5:
     self.rect((lo,1012,hi,1103),'#9BA79C',20);self.rect((lo+2,1023,hi-2,1092),'#18292D',12)
     for x in range(int(lo+17),int(hi-8),28):self.line([(x,1025),(x,1090)],'#637B78',3);self.circle(x,1032,3,'#E4B67B')
     self.line([(lo,1080),(hi,1080)],'#AAB8AB',4)
     fx=hi-17 if side<0 else lo+17
     if span>55 and t<6:self.rect((fx-25,1053,fx+25,1077),'#A87B45',5);self.rect((fx-14,1042,fx+8,1056),'#C3AA72',3);self.line([(fx,1054),(fx-side*24,1039)],'#C0A66E',6)
   for x,side in [(320,-1),(760,1)]:
    self.line([(x+side*120,1160),(x,1060)],'#9CA99C',35);self.line([(x+side*120,1160),(x,1060)],'#243B40',25);self.line([(x+side*120,1160),(x,1060)],'#B0BDB0',3)
    for k in range(1,5):self.circle(x+side*120*k/5,1060+100*k/5,3,'#E4B67B')
   if t>=6:self.circle(540,1060,12,OR)
   self.text('Both ends',270,1265,40,IV,delay=3,w='Medium');self.text('2 access tunnels',760,1265,37,IV,delay=4.0,w='Medium');self.text('Excavation breakthrough',540,1380,43,MINT,delay=6,w='Medium')
  elif i==3:
   # Separate crane/foundation environment, not a rectangular panel.
   for x in (130,910):
    self.line([(x,1050),(x,745),(x+(-1 if x>500 else 1)*205,745)],col(OR,DK,.45),12)
    for y in range(755,1040,40):self.line([(x-16,y),(x+16,y+35)],col(OR,DK,.3),3)
   self.text('Estimated project cost',540,682,36,DK,w='Medium',delay=.5)
   n=round(11000*ease((t-1.1)/2.0));self.text('₹'+f'{n:,}'+('+' if n==11000 else ''),540,855,134,DK,delay=1.1,type=False);self.text('crore',540,974,54,DK,delay=1.5)
   self.line([(220,1060),(860,1060)],col(OR,DK,.4),3)
   self.text('≈ US$1.3 billion',540,1170,76,DK,delay=4.2);
   for x in range(0,1080,68):self.line([(x,1410),(x+36,1375)],col(OR,DK,.25),5)
  elif i==4:
   self.map_art()
  else:
   # Three separately revealed construction tasks, then future passenger/freight connection.
   labels=['Tunnel lining','Track laying','Safety systems']
   for j,s in enumerate(labels):
    delay=.3+j*.85
    if t>=delay:
     x=194+j*346;self.circle(x,710,39,IV,TEAL,4);self.arc((x-24,686,x+24,734),-90,-90+100+35*math.sin(t*1.3+j),BROWN,5);self.text(s,x,792,30,INK,delay=delay,w='Medium')
   rng=random.Random(810)
   for k in range(4):
    y0=1045+k*65;ridge=[(0,y0)]+[(x,y0-110-70*math.sin(x/135+k*1.5)-30*math.sin(x/47+k)) for x in range(0,1081,24)]+[(1080,1410),(0,1410)]
    self.poly(ridge,col('#C4D5CC','#4D746E',k/4))
   for k in range(170):
    x=rng.randrange(0,1080);y=rng.randrange(1132,1408)
    if 365<x<845:continue
    h=rng.randint(10,30);w=h*.35;self.poly([(x,y-h),(x-w,y),(x+w,y)],col('#4D746E','#294E4B',rng.random()*.55))
   self.poly([(520,1160),(470,1230),(425,1290),(370,1410),(845,1410),(725,1300),(665,1230),(580,1160)],'#4D777B');self.poly([(545,1160),(520,1230),(480,1300),(460,1410),(710,1410),(630,1300),(590,1230),(565,1160)],'#719998')
   for k in range(45):
    y=rng.randint(1190,1407);q=(y-1160)/250;x=540-rng.random()*130*q+rng.random()*210*q;w=rng.randint(8,40)*q;self.line([(x+7*math.sin(t*.6+k),y),(x+w+7*math.sin(t*.6+k),y-2)],col('#719998','#CBD8CA',.2+rng.random()*.25),2)
   for k in range(55):
    y=rng.randint(1190,1400);q=(y-1160)/250;x=(530-150*q-rng.randint(8,45)) if k%2 else (580+240*q+rng.randint(8,55));rr=rng.randint(3,13);self.d.ellipse((x-rr,y-rr/2,x+rr,y+rr/2),fill=col('#75877E','#A3AEA0',rng.random()))
   for x in (140,360,580,800,1020):
    self.poly([(x-15,1100),(x+19,1100),(x+30,1310),(x-26,1310)],'#A2A99D');self.poly([(x+19,1100),(x+29,1100),(x+43,1310),(x+30,1310)],'#70847B');self.rect((x-34,1095,x+43,1112),'#667A72',3);self.rect((x-36,1305,x+45,1322),'#8D9C8F',3)
   self.rect((0,1080,1080,1114),'#7F9185',2);self.rect((0,1080,1080,1091),'#C6CEC1',2);self.line([(0,1108),(1080,1108)],'#526C66',5);self.track(0,1080,1072,'#556B65')
   for x in range(60,1081,180):
    self.line([(x,1080),(x,950),(x+32,950),(x+32,961)],'#5B7773',4);self.line([(x,969),(x+32,950)],'#5B7773',2)
   self.line([(0,961),(1080,961)],'#7F958A',2)
   if t>=4.2:self.train(40+490*ease((t-4.2)/3.8),1068,1.05)
   self.text('People · Goods · Tourism',540,1450,43,BROWN,delay=6.1,w='Medium')
 def map_art(self):
  t=self.t;geo=MAP;d=self.d
  # Real regional coordinates. Wide context then smoothly magnify the corridor.
  u=clamp((t-.65)/1.35);u=u*u*(3-2*u)
  cy=27.39+(27.045-27.39)*u;scale=585+(1780-585)*u;cx=88.46
  proj=lambda lon,lat:(540+(lon-cx)*scale*math.cos(math.radians(27.2)),1050+(cy-lat)*scale)
  # Full width geographic layer, feather at vertical chrome lanes only.
  layer=Image.new('RGB',(W,H),'#E5E5D8');ld=ImageDraw.Draw(layer)
  for j,ring in reversed(list(enumerate(geo['boundaries']))):
   pp=pts([proj(*xy) for xy in ring]);ld.polygon(pp,fill='#B5CFC0' if j==0 else '#DBE4D3');ld.line(pp,fill='#718D80',width=3,joint='curve') if j==0 else None
  for lon in [88.0,88.2,88.4,88.6,88.8,89.0]:
   x,_=proj(lon,27);ld.line((x,0,x,H),fill='#BAC7B8',width=1)
  for lat in [26.6,26.8,27.0,27.2,27.4,27.6,27.8,28.0]:
   _,y=proj(88.4,lat);ld.line((0,y,W,y),fill='#BAC7B8',width=1)
  for river in geo['rivers']:
   pp=pts([proj(*xy) for xy in river]);ld.line(pp,fill='#568F93',width=max(3,round(4+2*u)),joint='curve')
  self.im.paste(layer,(0,0),MAPMASK)
  if t<2.0:
   self.text('SIKKIM',220+(1-u)*(482-220),687+(1-u)*(897-687),32,TEAL,w='Medium',delay=0.05,type=False)
   # Suppress the large regional label once it would leave the map's reading lane.
   self.text('WEST BENGAL',240+(1-u)*(-24),1480-(1-u)*120,28,TEAL,w='Medium',delay=.05,type=False)
   if u<.55:
    xy=[proj(v[1],v[2]) for v in geo['stations']]
    for xx,yy in (xy[0],xy[-1]):self.circle(xx,yy,8,OR,IV,2)
  else:
   self.text('SIKKIM',220,687,36,TEAL,w='Medium',delay=2,type=False)
   self.text('WEST BENGAL',240,1480,31,TEAL,w='Medium',delay=2,type=False)
   xy=[proj(v[1],v[2]) for v in geo['stations']];dist=[0.]
   for aa,bb in zip(xy,xy[1:]):dist.append(dist[-1]+math.dist(aa,bb))
   # Sequential, linear distance-based reveal. Dashed line signifies approximate links.
   p=clamp((t-2.0)/3.15)
   for j,(aa,bb) in enumerate(zip(xy,xy[1:])):
    length=dist[j+1]-dist[j];frac=clamp((p*dist[-1]-dist[j])/length)
    for z in range(0,int(length*frac),19):
     v=z/length;w=min((z+12)/length,frac);self.line([(aa[0]+(bb[0]-aa[0])*v,aa[1]+(bb[1]-aa[1])*v),(aa[0]+(bb[0]-aa[0])*w,aa[1]+(bb[1]-aa[1])*w)],BROWN,7)
   lanes=[(710,1380),(84,1190),(710,1100),(84,950),(710,725)]
   for j,(station,(xx,yy),(lx,ly)) in enumerate(zip(geo['stations'],xy,lanes)):
    delay=2+3.15*dist[j]/dist[-1]
    if t<delay:continue
    self.circle(xx,yy,10,OR if j in (0,4) else TEAL,IV,3)
    # Leaders terminate in clear space, independently of labels and camera.
    end=lx-16 if lx>xx else lx+font(34).getlength(station[0])+16
    self.line([(xx,yy),(end,ly)],'#607D73',2)
    self.text(station[0],lx,ly,34,INK,'left',delay=delay)
    desc='21.0 km · underground halt' if j==2 else ('Existing rail junction' if j==0 else f'{geo["chainageKm"][j]:.1f} km')
    self.text(desc,lx,ly+40,23,BROWN if j==2 else TEAL,'left',delay=delay+.35,w='Medium')
   self.text('Approximate rail connection',490,1570,27,INK,w='Medium',delay=2,type=False)
  # North and scale are fixed in their own lanes.
  self.line([(978,682),(978,624)],INK,3);self.poly([(978,615),(969,638),(987,638)],INK)
  self.text('N',978,596,21,INK,type=False,w='Medium')
  if t>=2:
   bar=10*scale/111.2;self.line([(802,1484),(802+bar,1484)],INK,3);self.line([(802,1477),(802,1491)],INK,3);self.line([(802+bar,1477),(802+bar,1491)],INK,3);self.text('10 km',802+bar/2,1452,22,INK,type=False,w='Medium')
   self.line([(82,1537),(129,1537)],'#568F93',5);self.text('Teesta River',140,1537,21,TEAL,'left',type=False,w='Medium')
 def footer(self):
  # Provisional phrase timing: exact words, no audio alignment claim.
  caption=S['scenes'][self.i]['narration'];
  for a,b in [('forty-five-kilometre','45-kilometre'),('eighty-six percent','86%'),('twenty-three','23'),('five point three','5.3'),('eleven thousand crore rupees','₹11,000 crore'),('one point three billion US dollars','US$1.3 billion'),('fourteen','14'),('two access','2 access')]:caption=caption.replace(a,b)
  raw=caption.split(); idx=min(len(raw)-1,int(self.t/D[self.i]*len(raw)));start=idx//3*3;tokens=raw[start:start+3];phrase=' '.join(tokens)
  f=font(40,'Medium');width=self.d.textlength(phrase,font=f);size=40
  while width>790:size-=1;f=font(size,'Medium');width=self.d.textlength(phrase,font=f)
  x=540-width/2; y=1640;fill=col(self.bg,DK,.85) if self.theme!='ivory' else '#E8E2D9';self.rect((x-22,y-37,x+width+22,y+38),fill,24)
  for j,w in enumerate(tokens):
   fg=(BROWN if self.theme=='ivory' else OR) if start+j==idx else (INK if self.theme=='ivory' else IV); self.d.text((x,y),w,font=f,anchor='lm',fill=fg);x+=self.d.textlength(w+' ',font=f)
  for j in range(6):
   xx=84+j*154;self.rect((xx,1805,xx+140,1818),col(self.bg,self.fg,.24),7);p=1 if j<self.i else clamp(self.t/D[j]) if j==self.i else 0
   if p>0:self.rect((xx,1805,xx+140*p,1818),IV if self.theme=='saffron' else OR, min(7,70*p))
 def render(self):self.background();self.art();self.chrome();self.footer();return self.im
if __name__=='__main__':
 records=[];frames=P/'frames';frames.mkdir(exist_ok=True)
 for i, dur in enumerate(D):
  for k,t in enumerate([0.0,2.5,5.0,dur-.15]):
   f=Frame(i,t);im=f.render();name=f's{i+1:02}-{k+1:02}.png';im.save(frames/name);records.append({'scene':i+1,'localSeconds':t,'absoluteSeconds':B[i]+t,'file':name,'textBounds':f.bounds});
 for r in records:
  bs=r['textBounds'];
  for s,(x1,y1,x2,y2) in bs:
   assert 0<=x1<x2<=1080 and 0<=y1<y2<=1920,(r['file'],s,(x1,y1,x2,y2))
  for j,(s,a) in enumerate(bs):
   for q,b in bs[j+1:]:
    assert min(a[2],b[2])<=max(a[0],b[0]) or min(a[3],b[3])<=max(a[1],b[1]),(r['file'],s,q,a,b)
 extra=0
 for i,dur in enumerate(D):
  for n in range(dur*4):
   f=Frame(i,n/4);f.render();bs=f.bounds;extra+=1
   for name,a in bs:
    assert 0<=a[0]<a[2]<=1080 and 0<=a[1]<a[3]<=1920,(i,n,name,a)
   for j,(name,a) in enumerate(bs):
    for other,b in bs[j+1:]:
     assert min(a[2],b[2])<=max(a[0],b[0]) or min(a[3],b[3])<=max(a[1],b[1]),(i,n,name,other,a,b)
 (P/'qa.json').write_text(json.dumps({'nativeSize':[1080,1920],'sampleCount':len(records),'provisionalDuration':sum(D),'sampledTextBoundsPassed':True,'quarterSecondStatesChecked':extra,'actualAudio':False,'fullMotionRender':False,'route':'wide-to-corridor geographic projection; sourced boundaries and generalized river; approximate station links, not surveyed alignment','font':'Inter fallback','frames':records},indent=2))
 for mode,indices in [('overview',[3,7,11,15,19,23]),('timeline',list(range(24)))]:
  cols=3 if mode=='overview' else 6;cw=324 if mode=='overview' else 216;ch=int(cw*1920/1080);sheet=Image.new('RGB',(cols*cw,math.ceil(len(indices)/cols)*(ch+32)),'#20262E');sd=ImageDraw.Draw(sheet)
  for n,idx in enumerate(indices):
   r=records[idx];xx=(n%cols)*cw;yy=(n//cols)*(ch+32);sheet.paste(Image.open(frames/r['file']).resize((cw,ch),Image.Resampling.LANCZOS),(xx,yy));sd.text((xx+8,yy+ch+5),f"S{r['scene']} · {r['absoluteSeconds']:.1f}s",font=font(17,'Medium'),fill=IV)
  sheet.save(P/f'{mode}.png')
 html='<!doctype html><meta charset="utf-8"><title>BM-008 storyboard V3</title><style>body{background:#111820;color:#fff7eb;font:16px system-ui;margin:24px}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:18px}img{width:100%;border-radius:8px}figure{margin:0}figcaption{margin:8px 0}a{color:#70d3cc}</style><h1>BM-008 · storyboard V3</h1><p>53s provisional timing · native 1080×1920 frames · no audio; estimated captions. Click a frame for full resolution.</p><main>'
 for r in records:
  data='data:image/png;base64,'+base64.b64encode((frames/r['file']).read_bytes()).decode();html+=f'<figure><a href="{data}" target="_blank"><img src="{data}"></a><figcaption>Scene {r["scene"]} · {r["absoluteSeconds"]:.2f}s</figcaption></figure>'
 (P/'gallery.html').write_text(html+'</main>')
