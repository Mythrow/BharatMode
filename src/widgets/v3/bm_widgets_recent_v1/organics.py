"""Original conceptual SVG models for BM-012. No external image assets.
Larva morphology reference: UF/IFAS IN830; OSU Extension soldier fly larvae.
Coordinates local; t seconds, s uniform scale, angle degrees. Illustrative, not measured dimensions.
"""
import math,random
O='#E8752E'; T='#117A7A'; M='#70D3CC'; I='#FFF7EB'; K='#283039'
def g(body,x=0,y=0,s=1,a=0,op=1):return f'<g transform="translate({x:.3f} {y:.3f}) rotate({a:.3f}) scale({s:.4f})" opacity="{op:.4f}">{body}</g>'
def p(d,f,st='none',w=1):return f'<path d="{d}" fill="{f}" stroke="{st}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def e(x,y,rx,ry,f,st='none',w=1):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{st}" stroke-width="{w}"/>'
def l(x,y,X,Y,c,w=2):return p(f'M{x} {y}L{X} {Y}','none',c,w)
def r(x,y,w,h,f,rx=0,st='none',sw=1):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{st}" stroke-width="{sw}"/>'
def larva(t,x,y,s=1,a=0):
 # Continuous flattened body, taper toward small head; transverse ridges flex with peristalsis.
 pts=[]
 for j in range(13):
  u=j/12;X=-126+j*21+2.8*math.sin(t*4.7-j*.8);Y=9*math.sin(t*3.7-j*.53)
  rr=12+20*math.sin(math.pi*(.09+.80*u));rr*=1-.34*max(0,(u-.76)/.24);pts.append((X,Y,rr))
 def contour(sign):
  out=[]
  for j,(X,Y,rad) in enumerate(pts):
   out.append((X,Y+sign*rad*.91))
   if j<len(pts)-1:
    X2,Y2,r2=pts[j+1];out.append(((X+X2)/2,(Y+Y2)/2+sign*(rad+r2)*.52))
  return out
 top=contour(-1);bottom=contour(1);allpts=top+list(reversed(bottom));d='M'+f'{allpts[0][0]:.2f} {allpts[0][1]:.2f}'
 for j in range(1,len(allpts)):
  nx,ny=allpts[j];px,py=allpts[j-1];d+=f' Q{px:.2f} {py:.2f} {(nx+px)/2:.2f} {(ny+py)/2:.2f}'
 d+='Z';body=p(d,'#C8AD82','#77664D',1.7)
 for j,(X,Y,rad) in enumerate(pts[1:-1],1):
  body+=p(f'M{X-1:.2f} {Y-rad*.86:.2f}Q{X+6:.2f} {Y:.2f} {X-1:.2f} {Y+rad*.86:.2f}','none','#90795A',2.4)
  body+=p(f'M{X+3:.2f} {Y-rad*.80:.2f}Q{X+10:.2f} {Y-3:.2f} {X+3:.2f} {Y+rad*.78:.2f}','none','#E7CE9D',1.9)
  for h in range(4):body+=e(X+10+(h%2)*3,Y-rad*.57+h*rad*.35,.8,.8,'#927B5D')
 X,Y,rad=pts[0];body+=e(X-5,Y,10,10,'#8C7453','#66523C',1.3)+p(f'M{X-9} {Y-5}L{X-17} {Y-3}L{X-17} {Y+3}L{X-9} {Y+5}Z','#64523C')
 return g(body,x,y,s,a)

def veg(kind,x,y,s=1,a=0):
 if kind=='carrot':
  b=p('M-31 -39Q-12 -48 13 -34L34 66Q30 82 19 68L-40 -15Q-50 -33 -31 -39Z',O,'#B34C1F',2)+p('M-26 -35Q-58 -77 -37 -94Q-13 -87 -12 -40 M-16 -39Q-11 -93 9 -89Q22 -66 -2 -36','#528B65','#30624F',2)
  for j in range(4): b+=l(-23+j*10,-11+j*18,-5+j*9,-7+j*18,'#A84E25',3)
 elif kind=='leaf':
  b=p('M-52 14Q-76 -25 -40 -55Q-4 -80 47 -54Q71 -26 48 18Q20 60 -18 54Q-46 50 -52 14Z','#699D73','#335C48',2)+p('M-30 44Q0 2 38 -48','none','#C0D5A3',4)
  for j in range(4): b+=p(f'M{-19+j*11} {29-j*20}Q{-47+j*6} {9-j*18} {-43+j*10} {-21-j*7}','none','#B1C999',2)
 elif kind=='tomato':
  b=p('M-44 -18Q-37 -50 -5 -41Q25 -54 45 -21Q68 18 31 48Q1 65 -29 44Q-61 20 -44 -18Z','#C86743','#8B462F',2)+p('M-4 -40L-31 -48L-9 -24L8 -43L28 -30L18 -53L3 -48L1 -65Z','#5D925E','#34583C',2)+e(-23,-11,7,13,'#E7A07A')
 else:
  b=e(0,0,47,36,'#8CB083','#3A7857',3)+e(0,0,36,27,'#DFE4B1','#B6C78A',2)
  for i in range(7):
   a0=i*math.tau/7;b+=g(e(0,0,3,7,'#A3B576'),math.cos(a0)*18,math.sin(a0)*12,1,i*360/7)
 return g(b,x,y,s,a)
def pile(t,x,y,s=1,kind='veg',amount=1):
 rng=random.Random(18 if kind=='veg' else 27 if kind=='dust' else 41);b=e(0,36,145,34,'#172D2A' if kind=='veg' else '#5F4937')
 if kind=='veg':
  items=[('leaf',-76,8,1,-25),('carrot',-35,-12,.85,-55),('tomato',55,8,.7,12),('slice',98,22,.8,-8),('leaf',20,0,.72,45),('slice',-48,37,.65,-28),('carrot',72,-29,.6,70),('tomato',-97,27,.55,0)]
  b=''.join(veg(k,X,Y,z,a) for k,X,Y,z,a in items[:max(1,round(len(items)*amount))])
 else:
  base='#A68A62' if kind=='dust' else '#78604B' if kind=='dung' else '#655642';st='#D7BE8D' if kind=='dust' else '#9D8367'
  b=p('M-140 30Q-115 -1 -82 -8Q-65 -42 -15 -47Q23 -58 48 -27Q94 -24 137 34Q105 64 0 62Q-105 63 -140 30Z',base,'#68563D',2)
  for j in range(85):
   X=rng.uniform(-110,110);Y=rng.uniform(-30,46);q=1-(X/140)**2
   if Y< -40*q or Y>56:continue
   if kind=='dust':b+=l(X,Y,X+rng.uniform(5,17),Y+rng.uniform(-6,7),st,rng.uniform(1,3))
   else:b+=e(X,Y,rng.uniform(2,7),rng.uniform(1,4),st if j%3==0 else '#4D4334')
 return g(b,x,y,s*max(.12,amount)**.5)
def tray(t,x,y,s=1,kind='veg',amount=1,larvae=True):
 b=p('M-200 -45L65 -100L205 -37L-62 20Z','#485B53','#77918A',3)+p('M-200 -45L-62 20L-62 103L-200 36Z','#344743','#77918A',2)+p('M-62 20L205 -37L205 43L-62 103Z','#49655D','#77918A',2)+p('M-174 -41L65 -83L179 -37L-62 7Z','#3B3028')
 b+=pile(t,-10,-37,.95,kind,amount)
 if larvae:
  for j,(X,Y,A) in enumerate([(-88,-17,-18),(15,-34,20),(91,-25,-32),(-23,1,12)]):b+=larva(t+j*.37,X+7*math.sin(t*1.7+j),Y,.24,A+5*math.sin(t*2+j))
 b+=p('M-200 -45L-62 20L-62 103L-200 36Z','#344743','#77918A',2)+p('M-62 20L205 -37L205 43L-62 103Z','#49655D','#77918A',2)
 b+=p('M-200 -45L-62 20L205 -37L205 -12L-62 44L-200 -20Z','#69847B','#9BB0A3',2)
 return g(b,x,y,s)
def fish(t,x,y,s=1,a=0):
 bend=9*math.sin(t*6);b=p(f'M-78 0Q-105 {-27+bend} -133 {-44+bend}L-127 {42+bend}Q-100 {20+bend} -78 0Z','#4DA5AD','#24737B',2)+p('M-85 0Q-41 -60 27 -51Q80 -37 107 0Q76 44 16 49Q-43 52 -85 0Z','#64B7BA','#2D777B',2)+p('M-36 -39L-6 -77L27 -49Z','#398F97','#2D777B',2)+p('M-2 46L20 65L40 43Z','#398F97','#2D777B',2)+p('M23 -1L-9 18L-30 -4Z','#3C8F97')+p('M63 -32Q46 -4 64 30','none','#24737B',3)+e(78,-12,9,9,'#E5E0C9')+e(80,-12,4,4,'#17252A')
 for j in range(5):b+=p(f'M{-38+j*18} -20Q{-24+j*18} 0 {-38+j*18} 19','none','#93D1CA',1.8)
 return g(b,x,y,s,a)
def seedling(t,x,y,s=1):
 sway=6*math.sin(t*1.8);b=p('M-110 0L110 0L85 86L-85 86Z','#795A42','#A28A66',2)+p('M-110 0L0 -36L110 0L0 38Z','#B49668','#D4BB8F',2)
 for j in range(5):b+=p(f'M{-66+j*24} 13Q{-55+j*25} 35 {-52+j*24} 62','none','#C7A979',2)
 b+=p(f'M0 7Q{sway} -69 {sway} -138','none','#6B9D6B',6)+p(f'M{sway} -100Q-75 -158 -78 -83Q-27 -70 {sway} -100Z','#78AA73','#4C7854',2)+p(f'M{sway} -124Q81 -190 79 -118Q38 -96 {sway} -124Z','#94BE85','#4C7854',2)+p(f'M{sway} -54Q48 -113 62 -66Q34 -36 {sway} -54Z','#629864','#4C7854',2)
 return g(b,x,y,s)
def arrow(x,y,X,Y,c='#70D3CC'):
 a=math.atan2(Y-y,X-x);return l(x,y,X,Y,c,4)+p(f'M{X} {Y}L{X-16*math.cos(a-.45)} {Y-16*math.sin(a-.45)}L{X-16*math.cos(a+.45)} {Y-16*math.sin(a+.45)}Z',c)

# Extracted independent V7 objects. Episode staging and labels are not included.
def clip(v):return max(0,min(1,v))
def ease(v):return 1-(1-clip(v))**3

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
