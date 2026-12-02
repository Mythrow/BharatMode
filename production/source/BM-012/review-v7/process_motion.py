"""BM-012 reconstructed process animation. V2 editable source only; V3 samples are not inputs.
All diagrams are qualitative conceptual art except proportional measured reduction/protein metrics.
"""
from render import *
from widgets import *

def poly(pts,fill,stroke='none',w=1):return p('M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+'Z',fill,stroke,w)
def flow(x,y,X,Y,t,start,c,phase=0):
 q=ease((t-start)/.5)
 if q<=0:return ''
 xx=x+(X-x)*q;yy=y+(Y-y)*q
 b=arrow(x,y,xx,yy,c)
 if q>=.999:
  for j in range(3):
   k=((t-start)*.7+j/3+phase)%1;b+=e(x+(X-x)*k,y+(Y-y)*k,6,6,I if c!=I else O)
 return b

def bowl(t,x,y,s,kind,amount):
 b=e(0,0,143,47,'#526F63','#A3B9A9',2)+e(0,1,130,37,'#3C3930')
 if kind=='larva':
  for j,(xx,yy,a) in enumerate([(-65,-8,18),(45,0,-20),(0,13,9)]):b+=larva(t+j*.3,xx,yy,.44,a)
 else:b+=pile(t,0,0,.75,kind,amount)
 b+=p('M-143 0Q-130 72 0 83Q130 72 143 0Q0 55 -143 0Z','#496A61','#91ADA1',2)+p('M-127 35Q0 85 127 35','none','#789B8A',2)+p('M-108 56Q0 94 108 56','none','#789B8A',2)
 return g(b,x,y,s)

def material(t,x,y,s=1,kind='veg',q=0):
 # moving material in a cutaway: discrete fragments decrease, granular residue appears.
 b=p('M-300 -36Q-160 -75 0 -39T300 -35L300 122Q160 146 0 118T-300 124Z','#8E795A','#5D4D38',3)
 b+=p('M-300 38Q-110 4 0 38T300 43L300 122Q160 146 0 118T-300 124Z','#66533C')
 rng=random.Random(922)
 for j in range(110):
  X=rng.uniform(-289,289);Y=rng.uniform(-22,119);rad=rng.uniform(1.6,5.2);b+=e(X,Y,rad,rad*.63,'#C9B58C' if j%4==0 else '#9B8768','none')
 for j in range(9):
  k=clip(1-q*(1.05+j*.05));
  if k>.03:b+=veg(['leaf','carrot','tomato','slice'][j%4],-247+j*62,-41+8*math.sin(j),.29*k,15*j)
 return g(b,x,y,s)

def container_cut(t,x,y,s=1,q=0,larvae=True):
 b=p('M-256 -60L174 -60L251 -17L-176 -17Z','#56796F','#A1B6A6',2)+p('M-235 -53L169 -53L231 -20L-174 -20Z','#514535')
 for j in range(12):
  X=-196+j%6*66;Y=-42+(j//6)*15
  if j%4<3:b+=veg(['leaf','carrot','tomato','slice'][j%4],X,Y,.22*(1-.85*q),j*28)
 if larvae:
  for j in range(5):b+=larva(t+j*.4,-170+j*78+5*math.sin(t*1.6+j),-31+10*math.sin(j),.29,8*math.sin(j+t))
 b+=p('M-256 -60L-176 -17L-176 123L-256 70Z','#314F47','#86A397',3)+p('M-176 -17L251 -17L251 123L-176 123Z','#425F57','#A3B9A9',3)+r(-158,-2,390,108,'#665640',6,'#AD9A75',2)
 rng=random.Random(50)
 for j in range(100):
  X=rng.uniform(-151,224);Y=rng.uniform(6,99);rad=rng.uniform(1.3,4.8);b+=e(X,Y,rad,rad*.7,'#AB9873' if j%3 else '#D1B992')
 b+=p('M-176 -17H251V-5H-176Z','#779B8D')+p('M-176 111H251V123H-176Z','#769A89')
 return g(b,x,y,s)

def bin_metric(x,y,s,q,c):
 w=250*s;h=310*s;xx=x-w/2;yy=y-h/2
 b=r(xx,yy,w,h,'#263B36',12,'#87A99B',3)
 fill=(h-18)*q
 if fill>0:
  b+=r(xx+9,yy+h-9-fill,w-18,fill,c,min(7,fill/2))
  for j in range(1,16):
   ly=yy+h-9-j*(h-18)/15
   if ly>yy+h-9-fill:b+=l(xx+12,ly,xx+w-12,ly,'#8EA18C',1.5)
 for j in range(6):b+=l(xx-12,yy+9+j*(h-18)/5,xx-2,yy+9+j*(h-18)/5,'#77978A',2)
 return b

def market(x,y,s=1):
 b=poly([(-155,52),(-20,100),(160,34),(27,-8)],'#5D776A','#A4B7A1',2)+poly([(-155,52),(-20,100),(-20,115),(-155,67)],'#3C554C')+poly([(-20,100),(160,34),(160,49),(-20,115)],'#334E47')
 b+=poly([(-113,-71),(21,-25),(21,66),(-113,18)],'#A98F65','#D6C196',2)+poly([(21,-25),(118,-62),(118,30),(21,66)],'#7E755B','#C1B18B',2)+poly([(-125,-80),(15,-36),(131,-78),(-7,-123)],'#D4BB91','#E5D1A9',2)
 for j in range(5):b+=poly([(-125+j*28,-80+j*9),(-98+j*28,-71+j*9),(-98+j*28,-44+j*9),(-125+j*28,-53+j*9)],O if j%2==0 else I)
 for j in range(3):b+=r(-105+j*39,-12+j*13,32,30,'#4C6758',2)+veg(['leaf','carrot','tomato'][j],-90+j*39,-9+j*13,.20,j*12)
 b+=p('M44 5L96 -15V21L44 41Z','#384E46')
 return g(b,x,y,s)

def plant_factory(t,x,y,s):
 b=poly([(-145,48),(12,100),(155,39),(-2,-15)],'#4C6D62','#A0B6A6',2)+poly([(-145,48),(12,100),(12,118),(-145,65)],'#304F48')+poly([(12,100),(155,39),(155,57),(12,118)],'#314D44')
 b+=poly([(-100,-73),(30,-27),(30,67),(-100,22)],'#648D7D','#A1BAA6',2)+poly([(30,-27),(132,-68),(132,28),(30,67)],'#3D6E62','#98B6A4',2)+poly([(-110,-77),(22,-35),(142,-80),(10,-123)],'#83A395','#B2C8B5',2)
 for j in range(5):b+=l(-93+j*24,-73+j*8,24+j*24,-116+j*8,'#64887B',2)
 for j in range(4):b+=p(f'M{-85+j*26} {-41+j*9}l16 5v25l-16 -5Z','#273F3A')
 b+=container_cut(t,-58,54,.26,.6)
 b+=e(98,7,17,19,'#27483F','#90B7A6',2)
 for j in range(4):a=t*3+j*math.pi/2;b+=l(98,7,98+13*math.cos(a),7+15*math.sin(a),'#82B3A0',3)
 return g(b,x,y,s)

def field(t,x,y,s):
 b=poly([(-169,26),(-22,-83),(167,-18),(21,96)],'#9B7953','#C8AC82',2)+poly([(-169,26),(21,96),(21,117),(-169,47)],'#71523D')+poly([(21,96),(167,-18),(167,3),(21,117)],'#806045')
 for j in range(6):
  a=j/6;X=-159+a*165;Y=24+a*61;XX=-22+a*178;YY=-70+a*59;b+=l(X,Y,XX,YY,'#C6A879',3)
  for k in range(5):
   u=(k+.6)/6;px=X+(XX-X)*u;py=Y+(YY-Y)*u;sw=2.4*math.sin(t*2+j+k);b+=p(f'M{px} {py}q{sw} -10 {sw} -22M{px+sw} {py-14}q-14 -14 -17 -7q3 12 17 7M{px+sw} {py-18}q13 -14 17 -7q-2 11 -17 7','none','#A0C58B',3)
 return g(b,x,y,s)

def pond(t,x,y,s):
 b=poly([(-165,0),(-8,-76),(165,-10),(8,75)],'#326D71','#9FC4B8',3)+poly([(-165,0),(8,75),(8,96),(-165,21)],'#2C514B')+poly([(8,75),(165,-10),(165,11),(8,96)],'#254C4B')+poly([(-143,0),(-8,-62),(143,-10),(8,61)],'#438D94','#6BB0AD',2)
 for j in range(4):b+=p(f'M{-111+j*20} {j*7-10}q40 {-12+3*math.sin(t*2+j)} 82 2','none','#88C6C0',1.6)
 for j in range(3):b+=fish(t+j, -55+j*49+12*math.sin(t*1.6+j),-1+j*9,.23, -12+6*math.sin(t+j))
 return g(b,x,y,s)

class ProcessFrame(Frame):
 def hero(self):
  i,t,c=self.i,self.t,CUE[self.i];a=[];ac=B['primary'];aux=self.aux
  def add(b,box,delay=0,slide=0):a.append(self.subject(b,box,delay,slide))
  if i==0:
   # Waste enters, material transforms, outputs follow separate paths.
   q=clip(t/max(.5,c['out']));bx=540;by=785
   add(container_cut(t,bx,by,1.55,q),(140,690,940,985),0,20)
   for j in range(9):
    st=.15+j*.29;z=clip((t-st)/.85)
    if 0<z<1:
     X=540+(-1)**j*(240-j*13)*(1-z);Y=615+(by-40-615)*z*z;add(veg(['leaf','carrot','tomato','slice'][j%4],X,Y,.38*(1-.18*z),j*40+80*z),(X-55,Y-60,X+55,Y+55))
   if t>=c['out']:
    b=flow(540,1000,540,1055,t,c['out'],aux)+flow(540,1055,280,1055,t,c['out']+.25,aux)+flow(540,1055,800,1055,t,c['out']+.25,aux)+flow(280,1055,280,1110,t,c['out']+.5,aux)+flow(800,1055,800,1110,t,c['out']+.5,aux)
    add(b,(255,995,825,1120),c['out'])
    add(bowl(t,280,1210,.99,'larva',1),(135,1160,425,1295),c['out']+.35,22);add(bowl(t,800,1210,.99,'frass',1),(655,1160,945,1295),c['out']+.55,22)
    self.txt('Larval biomass',280,1380,37,color=aux,delay=c['out']+.45,lane='label',maxwidth=410);self.txt('Frass',800,1380,37,color=aux,delay=c['out']+.65,lane='label',maxwidth=380)
  elif i==1:
   # One macro larva crawls across, consuming food fragments, revealing granular frass.
   q=clip((t-.3)/max(1,D[i]-.55));x=780-410*q;z=1.52+.55*ease(q);y=908-12*q+3*math.sin(t*1.5)
   add(material(t,540,1000,1.82,q=q),(0,860,1080,1215))
   add(larva(t,x,y,z,4),(max(50,x-144*z),y-62*z,min(1030,x+144*z),y+62*z),0,12)
   if q<.92:
    fx=x-155*z;fy=y+5
    if fx>90:add(veg('leaf',fx,fy,.37*(1-q),-22),(fx-40,fy-48,fx+40,fy+48))
   self.txt('Larval growth',540,1283,38,color=aux,delay=c['biomass'],lane='label')
   self.txt('Frass',540,1390,39,color=aux,delay=c['frass'],lane='label')
  elif i==2:
   # Both measurement columns use identical geometry; final remaining=5.9%.
   q=ease((t-max(0,c['stat']-.55))/.90);val=94.1*q
   add(bin_metric(260,860,1.08,1,'#5E927E')+bin_metric(820,860,1.08,1-val/100,ac)+flow(414,860,665,860,t,.25,aux),(100,680,980,1040),0,14)
   self.txt('Initial waste',260,1115,35,color=aux,delay=.2,lane='label',maxwidth=410);self.txt('Remaining waste',820,1115,35,color=aux,delay=.5,lane='label',maxwidth=410)
   if t>=c['stat']:
    self.txt(f'{val:.1f}%',540,1250,145,'display',ac,c['stat'],False,'stat');self.txt('Waste reduction',540,1400,38,color=aux,delay=c['stat']+.15,lane='label')
  elif i==3:
   q=clip((t-c['dust'])/1.7)
   add(pile(t,250,650,.72,'veg'),(115,560,385,730));add(pile(t,830,650,.78,'dust'),(685,590,975,735),c['dust'])
   self.txt('Vegetable waste',205,760,27,color=aux,delay=.12,lane='label',maxwidth=250)
   self.txt('Sawdust',875,760,27,color=aux,delay=c['dust']+.05,lane='label',maxwidth=220)
   add(bowl(t,540,890,1.7,'frass',1),(290,800,790,1040),.4,15)
   for j in range(10):
    st=(j*.17 if j<5 else c['dust']+(j-5)*.19);z=clip((t-st)/.9)
    if 0<z<1:
     X=(250 if j<5 else 830)+(540-(250 if j<5 else 830))*z;Y=690+170*z*z
     body=veg(['leaf','carrot','slice'][j%3],X,Y,.18,40*z) if j<5 else ''.join(e(X+k*6,Y+k%2*4,3,2,'#C9B28B') for k in range(5));add(body,(X-25,Y-25,X+35,Y+25))
   add(larva(t,540,884,1.26+.26*q,-5),(310,820,770,950),c['dust']+.35)
   if t>=c['stat']:
    q=ease((t-c['stat'])/.85);v=45.5*q;R=123;cc=math.tau*R
    ring=e(270,1260,R,R,'none','#3B464F',24)+f'<circle cx="270" cy="1260" r="{R}" fill="none" stroke="{ac}" stroke-width="24" stroke-dasharray="{cc*v/100} {cc}" transform="rotate(-90 270 1260)" stroke-linecap="round"/>'+larva(t,270,1260,.64,0)
    add(ring,(126,1116,414,1404),c['stat']);self.txt(f'{v:.1f}%',724,1235,102,'display',ac,c['stat'],False,'stat',maxwidth=510);self.txt('Crude protein',724,1350,38,color=aux,delay=c['stat']+.15,lane='label',maxwidth=450)
  elif i==4:
   q=ease((t-.7)/max(.8,c['frass']-.7));
   for j,(X,kind,name,labelX) in enumerate([(220,'veg','Vegetable waste',154),(540,'dung','Cow dung',540),(860,'dust','Sawdust',910)]):
    delay=j*.4;add(pile(t,X,670,.70,kind),(X-120,575,X+120,735),delay,14)
    self.txt(name,labelX,562,22,color=aux,delay=delay+1.18,typed=False,lane='label',maxwidth=220)
    for k in range(4):
     st=delay+.4+k*.25;z=clip((t-st)/1.05)
     if 0<z<1:
      px=X+(540-X)*z*.5;py=710+165*z*z;body=veg('leaf',px,py,.18,30*z) if j==0 else e(px,py,8,5,'#77604B' if j==1 else '#BBA581');add(body,(px-24,py-25,px+24,py+25))
   add(container_cut(t,540,920,1.56,q),(135,810,940,1120),.2,16)
   if t>=c['stat']:
    v=round(11*ease((t-c['stat'])/.8));self.txt(f'{v} days',540,1215,104,'display',self.ink,c['stat'],False,'stat')
   if t>=c['frass']:
    for j,(lab,name,col) in enumerate([('N','Nitrogen',B['teal']),('P','Phosphorus','#709D80'),('K','Potassium',B['primary'])]):
     X=280+j*260;d=c['frass']+j*.2;add(e(X,1360,35,35,col)+e(X-9,1349,8,5,I),(X-38,1322,X+38,1398),d,9);self.txt(name,X,1434,24,color=aux,delay=d+.12,lane='label',maxwidth=220)
  else:
   # Network assembly: market/landfill first, diversion and processing, then two outputs.
   add(market(252,690,.87),(100,570,405,800),0,12)
   if t>=c['landfill']:
    add(pile(t,825,725,.78,'veg'),(675,635,965,790),c['landfill'],12)
    add(flow(409,725,687,725,t,c['landfill'],aux),(410,707,685,746),c['landfill'])
    d=c['landfill']+.55
    if t>=d:add(l(655,712,675,732,ac,5)+l(675,712,655,732,ac,5),(645,700,682,742),d)
   if t>=c['landfill']+.45:
    d=c['landfill']+.45;add(flow(252,808,252,855,t,d,aux)+flow(252,855,540,855,t,d+.12,aux),(232,800,560,880),d)
    add(plant_factory(t,540,1005,1.05),(371,870,711,1138),d+.28,16)
   if t>=c['farm']:
    add(flow(540,1140,540,1175,t,c['farm'],aux)+flow(540,1175,280,1175,t,c['farm']+.15,aux)+flow(280,1175,280,1210,t,c['farm']+.30,aux),(260,1139,560,1225),c['farm'])
    add(field(t,280,1305,.86),(130,1225,430,1410),c['farm']+.32,10);self.txt('Farmland',280,1440,31,color=aux,delay=c['farm']+.4,lane='label',maxwidth=400)
   if t>=c['fish']:
    add(flow(540,1175,800,1175,t,c['fish'],aux)+flow(800,1175,800,1210,t,c['fish']+.15,aux),(530,1160,820,1225),c['fish']);add(pond(t,800,1305,.86),(650,1235,950,1400),c['fish']+.25,10);self.txt('Fish farms',800,1440,31,color=aux,delay=c['fish']+.4,lane='label',maxwidth=400)
  return ''.join(a)
 def run(self):
  # V2 chrome/captions exactly retained, render native independent editable SVG layers.
  if self.render:self.im=Image.new('RGBA',(W,H));self.dr=ImageDraw.Draw(self.im)
  art=self.hero();self.txt(self.kicker,540,229,31,color=self.aux,delay=0,maxwidth=930)
  for j,h in enumerate(self.head):self.txt(h,540,345+j*104,83,'display',delay=j*.18,maxwidth=930)
  if self.render:
   labels=self.im;base=Image.new('RGBA',(W,H),self.bg);base.alpha_composite(raster(svg(self.bgart()),W,H));
   # crop the art viewport only; exact native coordinate transform, no previous frames.
   boxsvg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="950" viewBox="0 600 1080 950">{g(art,0,OFF)}</svg>'
   base.alpha_composite(raster(boxsvg,W,950,1),(0,600));base.alpha_composite(labels);self.im=base;self.dr=ImageDraw.Draw(base);base.alpha_composite(logo,(72,74));self.dr.rounded_rectangle((776,100,1008,166),radius=33,fill=B['ivory'] if self.theme=='midnight' else B['charcoal'])
  self.txt('SCIENCE',892,133,29,'topic',B['charcoal'] if self.theme=='midnight' else B['ivory'],typed=False,lane='header',maxwidth=216);self.cap()
  if self.render:draw_progress(self.im,PR,self.theme,START,D,START[self.i]+self.t,frame_lead=1/60)
  self.check();return self.im.convert('RGB') if self.render else None

def process_frame(k,render=True):
 t=k/60;i=min(5,bisect.bisect_right(START,t)-1);f=ProcessFrame(i,t-START[i],render);return f.run(),f
