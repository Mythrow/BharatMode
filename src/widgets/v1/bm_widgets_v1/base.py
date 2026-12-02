from .art import R,L,C,P,G,path,ease,mix
import math
S="#aebfc0";D="#40545b";H="#e0e7e2";GUN="#223840"
def ellipse(x,y,rx,ry,fill,stroke='none',sw=1):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def rot(s,a,x=0,y=0):return f'<g transform="rotate({a} {x} {y})">{s}</g>'

def rocket(t,ac,teal,boost=False):
 # generic exterior, not exact company vehicle geometry
 b='<defs><linearGradient id="metal" x1="0" x2="1"><stop offset="0" stop-color="#44565d"/><stop offset=".22" stop-color="#acbdc0"/><stop offset=".48" stop-color="#e0e7e2"/><stop offset=".77" stop-color="#a7b8ba"/><stop offset="1" stop-color="#4f6268"/></linearGradient></defs>'
 if not boost:b+=path('M -58 120 Q -58 58 0 0 Q 58 58 58 120 Z','url(#metal)',S,1.5)
 else:b+=ellipse(0,112,58,12,D,S,2)
 b+=R(-58,117,116,293,'url(#metal)',S,1.5,7)+R(-58,205,116,11,D)+R(-58,218,116,5,H)
 for y in (159,260,302,357,394):b+=L([(-56,y),(56,y)],D,1.5)
 b+=R(-48,136,96,22,D,rx=2)+R(-35,143,48,7,teal,rx=2)+C(42,148,3,ac)
 b+=P([(-58,310),(-96,349),(-96,390),(-58,370)],D,S,1.7)+P([(58,310),(96,349),(96,390),(58,370)],D,S,1.7)
 b+=ellipse(0,409,58,9,D,S,2)+P([(-32,409),(-43,432),(43,432),(32,409)],D,S,2)
 b+=R(-40,175+((t*43)%180),80,3,teal,rx=1.5)
 # Fine external metal seams, not internal engineering geometry.
 for x in (-45,45):b+=L([(x,226),(x,389)],D,1.4)
 b+=R(-46,405,92,5,H,rx=2)
 return '<g transform="scale(.78 1)">'+b+'</g>'

def platform(t,x,y,teal,ac):
 b=P([(x-330,y-24),(x+250,y-24),(x+330,y+20),(x-250,y+20)],D,S,2)+P([(x-250,y+20),(x+330,y+20),(x+330,y+44),(x-250,y+44)],GUN)+L([(x-260,y+5),(x+280,y+5)],S,3)
 # launch service gantry and travelling inspection carriage
 for xx in (-224,224):b+=R(x+xx-12,y-450,24,424,D,S,2)
 b+=R(x-236,y-450,472,22,D,S,2)
 for j in range(8):b+=L([(x-216+j*55,y-447),(x-187+j*55,y-431)],S,2)
 cx=x+170*math.sin(t*.85);b+=R(cx-28,y-454,56,30,teal,D,2,3)+L([(cx,y-423),(cx,y-386)],H,3)+R(cx-18,y-386,36,12,ac,rx=3)
 return b

def factory(t,teal,ac):
 # schematic fabrication hall: overhead crane and moving workstations on a grounded conveyor.
 b=P([(0,360),(790,360),(890,415),(100,415)],S,D,2)+P([(100,415),(890,415),(890,438),(100,438)],D)+P([(0,360),(100,415),(100,438),(0,383)],GUN)
 b+=R(25,38,780,320,'#d5ded9',D,3,3)+P([(25,38),(104,0),(882,0),(805,38)],S,D,2)+P([(805,38),(882,0),(882,318),(805,358)],D,S,2)
 b+=R(39,64,752,30,GUN)
 for x in range(66,790,102):b+=R(x,70,64,14,teal,rx=2)
 # open view of representative factory, not actual facility layout
 b+=R(55,124,718,218,D,rx=5)+R(66,139,696,190,'#657b80')
 for x in range(100,760,160):b+=R(x,151,16,155,S)+R(x-15,151,46,8,H)
 b+=R(83,290,665,31,GUN,rx=8)+R(91,288,650,6,S)
 for j in range(10):x=95+(j*67+t*35)%640;b+=C(x,305,7,S,D,1)
 for j in range(3):
  x=133+(j*205+t*37)%570;b+=P([(x+11,244),(x+61,244),(x+72,280),(x,280)],S,D,2)+ellipse(x+36,244,25,8,H,D,2)+ellipse(x+36,244,13,4,GUN)+R(x-5,280,82,9,D,rx=2)
 cx=380+180*math.sin(t*.9);b+=R(74,130,680,12,ac)+R(cx-30,126,60,25,ac,D,2,3)+L([(cx,151),(cx,195+15*math.sin(t*1.4))],H,3)+R(cx-19,195+15*math.sin(t*1.4),38,13,S,D,2,3)
 return b

