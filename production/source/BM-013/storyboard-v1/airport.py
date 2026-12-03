"""Original editable airport vectors. SOM Terminal 2 project page is design reference only.
Airport extension and apron drawn as schematic, not a site plan; aircraft is generic and unbranded.
"""
from math import sin,cos,pi
def g(s,x=0,y=0,z=1,a=0,opacity=1):return f'<g transform="translate({x} {y}) rotate({a}) scale({z})" opacity="{opacity}">{s}</g>'
def p(d,fill='none',stroke='none',w=1):return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def r(x,y,w,h,c,rx=0,edge='none',stroke=1):
 return f'<rect x="{x}" y="{y}" width="{max(0,w)}" height="{h}" rx="{rx}" fill="{c}" stroke="{edge}" stroke-width="{stroke}"/>'
def el(x,y,a,b,c):return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}"/>'
def l(x,y,xx,yy,c,w=1):return p(f'M{x} {y}L{xx} {yy}',stroke=c,w=w)
def mix(a,b,v):return '#'+''.join(f'{round(int(a[j:j+2],16)*(1-v)+int(b[j:j+2],16)*v):02x}' for j in (1,3,5))
def clamp(x):return max(0,min(1,x))
def ease(x):return 1-(1-clamp(x))**3
def aircraft(t,b,x,y,z=1,rotation=0):
 ivory=b['ivory']; tea=b['teal']; navy=b['graphite']; edge=b['charcoal']; a=b['primary'];
 art=p('M-19 -30L-110 38Q-120 46 -108 51L-19 28H19L108 51Q120 46 110 38L19 -30Z',ivory,navy,2)
 art+=p('M-13 74L-51 100Q-55 104 -50 109L-12 101H12L50 109Q55 104 51 100L13 74Z',ivory,navy,2)
 for v in (-1,1):
  art+=r(v*51-8,15,16,38,navy,7,ivory,2)+el(v*51,17,5,3,tea)
 art+=p('M0 -120C-13 -115 -20 -95 -20 -73L-17 73C-16 97 -9 112 0 122C9 112 16 97 17 73L20 -73C20 -95 13 -115 0 -120Z',ivory,navy,2)
 art+=p('M-11 -90Q0 -103 11 -90L8 -84Q0 -89 -8 -84Z',edge)+p('M-7 102L0 63L7 102L0 115Z',tea)
 for yy in range(-66,61,11):
  for v in (-1,1):art+=el(12*v,yy,2.3,3.0,tea)
 art+=el(-110,42,4,4,a if sin(t*9)>.25 else mix(a,navy,.4))+el(110,42,4,4,tea)
 return g(art,x,y,z,rotation)
def terminal(t,b,x,y,z=1):
 wood=b['saffronOnDark']; tan=b['saffronText']; tea=b['teal']; mint=b['tealOnDark']; navy=b['graphite']; ink=b['charcoal']; ivory=b['ivory']
 glass=mix(ink,tea,.54); outline=mix(wood,navy,.38); dark=mix(ink,tea,.24)
 s=p('M-374 142L227 142L384 40L-205 40Z',navy,tea,2)
 s+=p('M-307 -111H223V106H-307Z',glass,outline,2)+p('M223 -111L345 -185V36L223 106Z',dark,outline,2)
 s+=p('M-307 -96L223 -96L345 -169','none',wood,3)
 for j in range(19):
  xx=-296+j*28
  s+=r(xx,-86,23,178,mix(dark,mint,.2+.10*sin(t*.8+j*.43)),1)
  s+=l(xx-3,-97,xx-3,105,outline,2)+l(xx+2,-74,xx+19,-38,mix(mint,glass,.50),1.4)
 for j in range(1,10):
  v=j/10;xx=223+122*v;yy=-111-74*v
  s+=l(xx,yy+5,xx,106-70*v,outline,1.7)
 for yy in (-55,-14,28,72):
  s+=p(f'M-307 {yy}H223L344 {yy-74}',stroke=outline,w=1.6)
 for j in range(6):
  xx=-284+j*99
  s+=p(f'M{xx} 112v-184m0 -2l-16 -27m16 27l16 -27',stroke=wood,w=5.5)
 s+=p('M-361 -123H249L379 -201H-216Z',wood,ivory,2)+p('M-361 -123H249V-99H-361Z',tan,wood,2)
 s+=p('M249 -123L379 -201V-178L249 -99Z',outline,wood,2)
 for xx in range(-339,239,19):s+=l(xx,-124,xx+137,-195,outline,1.35)
 for yy in range(-184,-124,12):
  dx=(-124-yy)*1.72; s+=l(-350+dx,yy,250+dx,yy,outline,1)
 for j in range(17):
  xx=-298+j*30; sway=3*sin(t*1.7+j*.8); drop=42+j%5*8
  s+=p(f'M{xx} -105q{sway} 12 {sway} {drop}',stroke=mint,w=2.2)
  for k in range(8):
   s+=el(xx+sway*k/8+(-1)**k*6,-103+k*drop/8,6.8-k*.36,3.7,mix(tea,mint,.31+k*.075))
 for j in range(9):
  xx=-306+j*59;yy=116+5*(j%2)
  s+=el(xx,yy,22,7,dark)+el(xx,yy-13,20,15,tea)+el(xx+4,yy-17,13,10,mix(tea,mint,.42))+el(xx-7,yy-18,9,8,mix(tea,mint,.22))
 pathx=-273+(t*28)%460
 s+=r(pathx,124,25,10,ivory,3)+r(pathx+17,125,6,5,glass,1)+el(pathx+5,135,3,3,ink)+el(pathx+18,135,3,3,ink)
 return g(s,x,y,z)
def extension(t,b,x,y,z=1,q=1):
 a=b['primary'];navy=b['graphite']; tea=b['tealOnDark']; pale=b['ivory'];q=ease(q)
 s=p('M-343 120L237 120L358 35L-222 35Z',navy,tea,2)
 if q<=0:return g(s,x,y,z)
 for j in range(6):
  xx=-292+j*96; height=174*ease((q-j*.065)/.35)
  if height>0:
   s+=l(xx,103,xx,103-height,a,5)+l(xx+91,42,xx+91,42-height,tea,3)
   s+=l(xx,103-height,xx+91,42-height,pale,2.6)
   for f in (.24,.52,.78):
    s+=l(xx,103-height*f,xx+91,42-height*f,mix(navy,tea,.56),2)
 if q>.55:
  u=ease((q-.55)/.45);X=-300+530*u
  s+=p(f'M-300 -79H{X}L{X+115} -158H-185Z',mix(a,navy,.42),a,4)
  for j in range(10):
   v=j/10;xx=-299+(X+299)*v;s+=l(xx,-78,xx+113,-157,pale,1.7)
  for d in (.22,.44,.66,.88):
   s+=l(-300+115*d,-79-79*d,X+115*d,-79-79*d,pale,1.15)
 return g(s,x,y,z)
def services(t,b,x,y,z=1,duct=1,data=1):
 a=b['primary']; m=b['tealOnDark']; navy=b['graphite']; ivory=b['ivory'];tea=b['teal']
 s=p('M-356 114L249 114L362 27H-243Z',navy,m,2)
 s+=p('M-329 -100L248 -100L348 -177H-229Z',mix(navy,tea,.3),m,3)
 for xx in range(-315,247,70):
  s+=l(xx,-96,xx,104,mix(navy,m,.63),3)+l(xx,-100,xx+98,-176,mix(navy,m,.60),2)
 for yy in (-72,-33,6,47,86):s+=l(-326,yy,247,yy,mix(navy,m,.33),1.6)
 if duct>0:
  s+=g(p('M-287 -48H-80Q-55 -48 -55 -25V24H187L250 -27',stroke=navy,w=25)+p('M-287 -48H-80Q-55 -48 -55 -25V24H187L250 -27',stroke=m,w=9),opacity=duct)
  for x0 in (-228,-163,42,111,176):
   yy=-48 if x0<0 else 24
   s+=g(p(f'M{x0} {yy}v41',stroke=m,w=5)+r(x0-13,yy+38,26,8,m,2),opacity=duct)
  xx=(t*88)%395-255; yy=-48 if xx<-55 else 24
  if abs(xx+55)>10:s+=g(el(xx,yy,6,6,ivory),opacity=duct)
 if data>0:
  s+=g(p('M-287 76H205L279 19',stroke=a,w=4),opacity=data)
  for xx in (-230,-120,0,120,208):
   s+=g(el(xx,76,7,7,ivory)+el(xx,76,3,3,a),opacity=data)
  xx=(t*94)%480-285;s+=g(el(xx,76,7,7,a),opacity=data)
 return g(s,x,y,z)
def apron(t,b,x,y,z=1):
 a=b['primary'];ivory=b['ivory'];m=b['tealOnDark']; navy=b['graphite'];tea=b['teal'];dark=b['charcoal']
 s=r(-355,-200,710,408,navy,27,m,2)
 for xx in range(-340,356,56):s+=l(xx,-188,xx,197,mix(navy,m,.17),1)
 for yy in range(-176,204,55):s+=l(-340,yy,340,yy,mix(navy,m,.17),1)
 s+=r(-323,-174,300,47,dark,5,m,2)+r(-321,-165,296,16,tea,5)
 s+=p('M-340 130H202A41 41 0 0 0 243 89V-86',stroke=a,w=5)
 for j in range(14):s+=l(-326+j*47,157,-309+j*47,157,ivory,2)
 s+=p('M216 -36V-129H270V-36',stroke=ivory,w=2)
 s+=p('M-112 -127V-93H145L192 -61',stroke=m,w=15)
 s+=p('M-112 -127V-93H145L192 -61',stroke=navy,w=8)
 q=clamp(t/5.4)
 # Travel along the guide line: tangent heading is continuous into and out of the turn.
 run=488; rad=41; arc=pi*rad/2; leg=174
 d=(run+arc+leg)*(q+q*q-q*q*q)
 if d<=run:xx=-286+d;yy=130;rot=90
 elif d<=run+arc:
  phi=(d-run)/rad;xx=202+rad*sin(phi);yy=89+rad*cos(phi);rot=90-phi*180/pi
 else:xx=243;yy=89-(d-run-arc);rot=0
 s+=aircraft(t,b,xx,yy,.55,rot)
 if q>.63:
  svc=ease((q-.63)/.26);xx=321-36*svc;yy=69-53*svc
  s+=g(r(xx,yy,20,13,ivory,3)+el(xx+5,yy+13,2.5,2.5,dark)+el(xx+15,yy+13,2.5,2.5,dark),opacity=ease((q-.63)/.12))
 return g(s,x,y,z)
