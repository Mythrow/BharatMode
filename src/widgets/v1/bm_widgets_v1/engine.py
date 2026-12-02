from .art import R,L,C,P,G,path,ease,mix
from .base import ellipse
import math
def engine(t,teal,ac):
 # Render a cohesive external sculpture. Each visual group seats onto a common centerline.
 defs='''<defs><linearGradient id="eSteel" x1="0" x2="1"><stop offset="0" stop-color="#41545b"/><stop offset=".18" stop-color="#899b9f"/><stop offset=".43" stop-color="#e0e7e2"/><stop offset=".68" stop-color="#a3b3b5"/><stop offset="1" stop-color="#43565d"/></linearGradient><linearGradient id="eDark" x1="0" x2="1"><stop offset="0" stop-color="#263c45"/><stop offset=".46" stop-color="#91a6aa"/><stop offset="1" stop-color="#334850"/></linearGradient><linearGradient id="eBronze" x1="0" x2="1"><stop offset="0" stop-color="#695747"/><stop offset=".5" stop-color="#baa087"/><stop offset="1" stop-color="#685447"/></linearGradient></defs>'''
 S='#aebfc0';D='#40545b';H='#e0e7e2';K='#223840';steel='url(#eSteel)';dark='url(#eDark)'
 # Editorial exterior sculpture: independent visual layers, NOT a technical assembly procedure.
 # Keep the settled silhouette identical; quicker staggered arrivals throughout the scene.
 b=defs
 def arrive(body,start,end,dx,dy):
  if t<start:return ''
  q=ease((t-start)/(end-start)); alpha=ease((t-start)/min(.14,(end-start)*.45))
  return G(body,dx*(1-q),dy*(1-q),1,alpha)
 # The cradle enters first, then its visible side supports and the large shell.
 b+=arrive(ellipse(0,482,213,23,'#b5c2bd')+ellipse(0,470,208,25,D,S,2)+R(-208,453,416,17,D,rx=5)+ellipse(0,451,208,19,S,D,2),0,.55,0,140)
 b+=arrive(P([(-154,437),(-131,410),(-100,440),(-100,450),(-154,450)],D,S,2),.30,.76,-190,20)
 b+=arrive(P([(154,437),(131,410),(100,440),(100,450),(154,450)],D,S,2),.43,.88,190,20)
 bell_shape='M -68 251 C -64 299 -97 355 -147 420 Q 0 456 147 420 C 97 355 64 299 68 251 Z'
 b+='<defs><clipPath id="engineBellClip"><path d="'+bell_shape+'"/></clipPath></defs>'
 bell=path(bell_shape,steel,D,2.2)+'<g clip-path="url(#engineBellClip)">'
 for y in (268,282,298,316,335,355,376,398,417):
  w=68+(y-251)*.44;bell+=path(f'M {-w:.2f} {y} Q 0 {y+12} {w:.2f} {y}','none',D,1.6)
 bell+='</g>'
 b+=arrive(bell,.78,1.52,-230,-40)
 b+=arrive(ellipse(0,420,147,19,dark,S,2)+ellipse(0,421,130,12,K,'#728b90',2),1.44,1.96,220,24)
 b+=arrive(ellipse(0,250,69,12,dark,S,2),1.78,2.15,0,-78)
 # Break the existing exterior housings into smaller visual groups, preserving final layer order.
 b+=arrive(R(-76,222,152,34,steel,D,2,4)+ellipse(0,224,76,11,steel,D,2),2.02,2.50,-205,-32)
 b+=arrive(R(-84,246,168,11,dark,S,1,2),2.32,2.77,205,-15)
 for j,x in enumerate(range(-65,66,26)):b+=arrive(C(x,250,3.7,H,D,1),2.60+j*.075,2.93+j*.075,0,-36)
 mid=path('M -87 138 L -87 167 Q -85 190 -66 212 L -66 228 L 66 228 L 66 212 Q 85 190 87 167 L 87 138 Z',steel,D,2)
 b+=arrive(mid,2.83,3.38,210,-30)
 b+=arrive(R(-92,139,184,17,dark,S,1.8,4)+R(-72,212,144,9,dark,S,1,2)+ellipse(0,140,87,13,steel,D,2),3.22,3.72,-180,-25)
 for j,y in enumerate((166,184,204)):
  b+=arrive(path(f'M -69 {y} Q 0 {y+10} 69 {y}','none','#64797e',1.5),3.62+j*.09,3.96+j*.09,0,-20)
 b+=arrive(R(-122,56,244,84,steel,D,2,10)+ellipse(0,59,122,22,steel,D,2)+ellipse(0,58,94,13,dark,S,2),3.82,4.43,0,-104)
 b+=arrive(R(-130,124,260,17,dark,S,1.5,4)+R(-130,69,260,9,dark,S,1,3),4.28,4.80,185,0)
 for j,x in enumerate((-107,-78,-49,-20,9,38,67,96)):
  b+=arrive(R(x,77,12,43,'#4e636c',S,1,3)+R(x+2,80,4,34,H,rx=1),4.68+j*.085,5.08+j*.085,(-1 if j<4 else 1)*110, -30)
 for j,x in enumerate(range(-108,109,27)):
  b+=arrive(C(x,134,3.5,H,D,1),5.05+j*.055,5.33+j*.055,0,-28)
 b+=arrive(ellipse(0,33,83,16,steel,D,2)+R(-83,33,166,27,steel,D,2,5)+ellipse(0,32,83,13,steel,D,2),5.26,5.85,0,-100)
 for sign,start in [(-1,5.62),(1,6.20)]:
  x=sign*112
  b+=arrive(R(x-26,85,52,61,dark,S,1.8,7)+ellipse(x,85,26,8,steel,D,1.5)+R(x-20,136,40,16,steel,D,1.5,3),start,start+.48,sign*210,-25)
  brace=path(f'M {sign*114} 144 C {sign*150} 163 {sign*140} 194 {sign*74} 208','none',D,12)+path(f'M {sign*114} 144 C {sign*150} 163 {sign*140} 194 {sign*74} 208','none',S,7)+R(sign*75-10,198,20,19,dark,S,1.5,3)
  b+=arrive(brace,start+.38,start+.85,sign*165,20)
 b+=arrive(R(-89,150,178,13,dark,S,1.5,4),7.10,7.60,0,-65)
 for j,x in enumerate(range(-72,73,24)):
  b+=arrive(C(x,157,3.8,H,D,1),7.40+j*.065,7.76+j*.065,0,-29)
 return b

