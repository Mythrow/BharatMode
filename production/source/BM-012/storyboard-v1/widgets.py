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
