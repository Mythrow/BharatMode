"""Exact extracted editorial model source; no episode chrome, text, music or private media."""
import math, html
IV='#FFF7EB'
STEEL='#849CA5'
GOLD='#D79A36'
SHADOW='#7B5622'
LIGHT='#E3EBE8'

def rect(x,y,w,h,fill,rx=0,stroke='none',sw=1,op=1):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>'

def circ(x,y,r,fill,stroke='none',sw=1,op=1):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>'

def ell(x,y,rx,ry,fill,stroke='none',sw=1,op=1):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>'

def path(d,c,w=3,fill='none',op=1):return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'

def line(x,y,X,Y,c,w=3,op=1):return path(f'M{x} {y} L{X} {Y}',c,w,op=op)

def poly(points,fill,stroke='none',w=1,op=1):
 return path('M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in points)+' Z',stroke,w,fill,op)

def trans(s,x,y,scale=1):return f'<g transform="translate({x} {y}) scale({scale})">{s}</g>'

def wheel(x,y,r,t=0):
 a=circ(x,y,r,'#17232D','#667D86',3)+circ(x,y,r*.65,'#344956')+circ(x,y,r*.29,'#B4C8CB')
 for k in range(6):
  p=t*1.6+k*math.pi/3;a+=circ(x+math.cos(p)*r*.47,y+math.sin(p)*r*.47,r*.075,'#ADBFC2')
 return a

def track(x,y,w,h,t=0):
 a=rect(x,y,w,h,'#22333C',h/2,'#728B93',2)+rect(x+8,y+8,w-16,h-16,'#596D76',(h-16)/2)
 for j in range(5):a+=wheel(x+h/2+j*(w-h)/4,y+h/2,h*.29,t)
 for j in range(int(w/19)):
  xx=x+12+(j*19+t*13)%(w-24);a+=line(xx,y+2,xx,y+7,'#9DAEB2',2)+line(xx,y+h-7,xx,y+h-2,'#9DAEB2',2)
 return a

def tbm(x,y,r,t):
 a=[];a.append(ell(35,0,r*.99,r*1.02,'#526A75','#93AAB1',5));a.append(rect(-r*.12,-r*.92,r*.34,r*1.84,'#455B65',12))
 a.append(circ(0,0,r,'#293F4C','#B3C7CB',6));a.append(circ(0,0,r*.94,'#A66F2C','#F2C36C',5));a.append(circ(0,0,r*.86,'#354B56','#203440',5));z=circ(0,0,r*.78,'#536B75','#92ACB0',4)
 for j in range(8):
  ang=j*45;u=math.radians(ang);v=math.radians(ang+16)
  z+=poly([(r*.13*math.cos(u),r*.13*math.sin(u)),(r*.77*math.cos(u),r*.77*math.sin(u)),(r*.8*math.cos(v),r*.8*math.sin(v)),(r*.19*math.cos(v),r*.19*math.sin(v))],GOLD,'#7F5626',2)
  for rr in [.28,.47,.66,.82]:
   xx=rr*r*math.cos(u+.09);yy=rr*r*math.sin(u+.09);z+=circ(xx,yy,r*.047,'#CDD5CF','#354B56',2)+circ(xx,yy,r*.017,'#24343A')
 for j in range(24):
  u=j*math.tau/24;xx=r*.90*math.cos(u);yy=r*.90*math.sin(u);z+=circ(xx,yy,r*.024,'#DDE7DF')
 z+=circ(0,0,r*.18,'#B1C3C6','#243744',5)+circ(0,0,r*.09,'#344956','#DBE3DC',2)
 a.append(f'<g transform="rotate({t*12:.3f})">{z}</g>');return trans(''.join(a),x,y)

def excavator(x,y,s,t):
 a=track(-136,28,244,54,t)+rect(-115,12,205,23,'#657F85',5)+rect(-121,-35,162,59,GOLD,8,'#A46E25',2)
 a+=path('M0 -35 V-101 H54 L80 -35 Z','#825B2A',3,GOLD)+poly([(10,-91),(49,-91),(65,-46),(10,-46)],'#77A5B0','#344956',2)+rect(-105,-22,60,25,SHADOW,3)
 a+=line(-95,-29,-95,-11,'#EAC276',2)
 # continuous articulation: connected boom and dipper, hydraulic cylinders follow joints.
 pivot=(63,-27); ang=-1.02+.10*math.sin(t*.75);el=(pivot[0]+117*math.cos(ang),pivot[1]+117*math.sin(ang));ang2=.99+.14*math.sin(t*.75+.5);end=(el[0]+97*math.cos(ang2),el[1]+97*math.sin(ang2))
 for p,q,w in [(pivot,el,24),(el,end,17)]:a+=line(*p,*q,SHADOW,w+5)+line(*p,*q,GOLD,w)+circ(*p,8,STEEL,'#4A5151',2)
 a+=line(38,-15,el[0]-8,el[1]+14,'#617981',11)+line(76,-53,el[0]-8,el[1]+14,LIGHT,5)+line(el[0]+5,el[1]+10,end[0]-10,end[1]-14,STEEL,8)
 ex,ey=end;a+=poly([(ex-12,ey-8),(ex+25,ey+2),(ex+30,ey+34),(ex-12,ey+39),(ex-31,ey+23)],GOLD,SHADOW,2)+line(ex-30,ey+23,ex-14,ey+39,'#DCE0D5',4)
 return trans(a,x,y,s)

def truck(x,y,s,t):
 a=rect(-160,15,319,18,'#536B75',4)+poly([(-150,-82),(70,-82),(92,-16),(-118,-16)],GOLD,SHADOW,4)+poly([(-136,-73),(59,-73),(70,-28),(-111,-28)],'#A46E25')
 for j in range(5):a+=line(-110+j*39,-69,-91+j*39,-31,'#F3C46C',4)
 a+=rect(76,-64,73,80,GOLD,8)+poly([(88,-54),(136,-54),(136,-23),(88,-23)],'#76A3AE','#4B6269',2)+rect(148,-6,19,24,'#AABDC0',3)+rect(87,-8,45,6,SHADOW,2)
 for xx in [-111,91]:a+=wheel(xx,36,47,t)
 return trans(a,x,y,s)

def crane(x,y,s,t):
 a=rect(-178,97,350,12,'#687D83',3)+rect(-165,108,330,7,'#42575F')
 for xx in [-111,84]:
  a+=line(xx,96,xx,-102,SHADOW,21)+line(xx,96,xx,-102,GOLD,14)+line(xx-32,96,xx,-8,GOLD,9)
  a+=wheel(xx-12,103,12,t)+wheel(xx+12,103,12,t)
 a+=line(-170,-102,174,-102,SHADOW,25)+line(-170,-102,174,-102,GOLD,17)+line(-110,-102,-18,-173,GOLD,9)+line(-18,-173,100,-102,GOLD,9)
 for j in range(8):a+=line(-160+j*40,-110,-140+j*40,-94,'#C88927',3)
 xx=24+45*math.sin(t*.55);yy=30+9*math.sin(t*.8);a+=rect(xx-21,-103,42,24,'#758D95',3)+line(xx-12,-79,xx-12,yy,'#DCE7E5',2)+line(xx+12,-79,xx+12,yy,'#DCE7E5',2)+rect(xx-52,yy,104,40,'#117A7A',3,'#75C3BD',2)
 for j in range(7):a+=line(xx-44+j*13,yy+4,xx-44+j*13,yy+36,'#55A9A3',2)
 return trans(a,x,y,s)

def engine(x,y,s=1):
 a=rect(-110,-48,206,108,'#58717B',12,'#94ACAF',3)+poly([(-98,-48),(-58,-90),(109,-90),(96,-48)],'#9EAFB1','#58717B',2)+rect(-91,-72,159,33,'#D1DDDA',7)+rect(-102,58,194,23,'#334956',5)
 for j in range(4):a+=rect(-85+j*43,-31,32,65,'#9EB1B2',5)+line(-72+j*43,-26,-72+j*43,28,'#D7E2DB',3)
 a+=circ(94,10,42,'#3B505A','#AFC1C2',5)+circ(94,10,18,'#99AAAD','#344956',3)+rect(-125,-25,17,48,STEEL,3)+rect(-20,-104,42,19,'#6C8589',3)
 return trans(a,x,y,s)

def gear(x,y,r,t):
 z=''
 for j in range(12):z+=f'<g transform="rotate({j*30})">'+rect(-r*.13,-r*1.12,r*.26,r*.31,'#7E959B',3,'#3B515B',2)+'</g>'
 z+=circ(0,0,r*.93,'#9BB0B2','#435B63',4)+circ(0,0,r*.68,'#5E777F','#D5DFDA',3)+circ(0,0,r*.29,IV,'#41565D',4)
 return f'<g transform="translate({x} {y}) rotate({t*21})">{z}</g>'

def hydraulic(x,y,s,t):
 extension=30+10*math.sin(t*.8);a=rect(-112,-28,155,56,'#54717A',13,'#2F4C56',3)+rect(-98,-19,128,38,'#A2B5B5',7)+rect(37,-14,90+extension,28,'#C8D7D4',7,'#6F8890',2)+rect(16,-30,28,60,'#344956',5)
 a+=circ(-112,0,22,'#657D85','#384D56',4)+circ(-112,0,9,IV)+circ(128+extension,0,21,'#657D85','#384D56',4)+circ(128+extension,0,9,IV)
 return trans(a,x,y,s)
