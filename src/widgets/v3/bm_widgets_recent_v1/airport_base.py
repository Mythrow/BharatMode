"""Exact source functions for the schematic terminal; not a site plan."""
from math import sin,cos,pi

def g(s,x=0,y=0,z=1,a=0,opacity=1):return f'<g transform="translate({x} {y}) rotate({a}) scale({z})" opacity="{opacity}">{s}</g>'

def p(d,fill='none',stroke='none',w=1):return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'

def r(x,y,w,h,c,rx=0,edge='none',stroke=1):
 return f'<rect x="{x}" y="{y}" width="{max(0,w)}" height="{h}" rx="{rx}" fill="{c}" stroke="{edge}" stroke-width="{stroke}"/>'

def el(x,y,a,b,c):return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}"/>'

def l(x,y,xx,yy,c,w=1):return p(f'M{x} {y}L{xx} {yy}',stroke=c,w=w)

def mix(a,b,v):return '#'+''.join(f'{round(int(a[j:j+2],16)*(1-v)+int(b[j:j+2],16)*v):02x}' for j in (1,3,5))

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
