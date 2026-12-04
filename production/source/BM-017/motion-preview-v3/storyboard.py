"""BM-017 NavIC: editable SVG story layers at a native 60 fps clock."""
import math
from html import escape
from PIL import ImageDraw
from chrome import Frame as Chrome, W,H,FPS, START,D,T, B, clamp,ease,mix
from fastsvg import raster
from bm_widgets_v1 import render as render_widget
from marine import MARINE_DEFS, BOAT, environment, wake

S='#E8752E'; I='#FFF7EB'; G='#283039'; C='#0B1018'; M='#70D3CC'; TE='#117A7A'
DEFS='''
<linearGradient id="panel" x2="1" y2="1"><stop stop-color="#457679"/><stop offset=".49" stop-color="#264952"/><stop offset="1" stop-color="#172832"/></linearGradient>
<linearGradient id="metal" x1="0" x2="1" y2="1"><stop stop-color="#FFF7EB"/><stop offset=".42" stop-color="#ACBDBD"/><stop offset="1" stop-color="#526B72"/></linearGradient>
<linearGradient id="gold" x2="1" y2="1"><stop stop-color="#FFE3CC"/><stop offset=".4" stop-color="#E8752E"/><stop offset="1" stop-color="#A63F17"/></linearGradient>
<linearGradient id="sea" x2="0" y2="1"><stop stop-color="#9BC8C0"/><stop offset=".64" stop-color="#B9D8CE" stop-opacity=".67"/><stop offset="1" stop-color="#E0F0EC" stop-opacity="0"/></linearGradient>
<linearGradient id="foilLight" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#FFDEA6"/><stop offset=".48" stop-color="#CA8945"/><stop offset=".76" stop-color="#EAB66B"/><stop offset="1" stop-color="#885132"/></linearGradient>
<linearGradient id="array" x1="0" y1="0" x2=".32" y2="1"><stop stop-color="#345B75"/><stop offset=".39" stop-color="#22405D"/><stop offset=".68" stop-color="#2C5269"/><stop offset="1" stop-color="#14273C"/></linearGradient>
<radialGradient id="reflector" cx=".36" cy=".28" r=".76"><stop stop-color="#FFF7EB"/><stop offset=".7" stop-color="#B1C9C8"/><stop offset="1" stop-color="#607C84"/></radialGradient>
<linearGradient id="hull" x2="0" y2="1"><stop stop-color="#46626A"/><stop offset="1" stop-color="#1A232E"/></linearGradient>
'''
def line(a,b,color,w=2,opacity=1):
 return f'<path d="M{a[0]:.3f} {a[1]:.3f}L{b[0]:.3f} {b[1]:.3f}" stroke="{color}" stroke-width="{w}" opacity="{opacity}" fill="none" stroke-linecap="round"/>'
def dot(x,y,r,color,alpha=1):
 return f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r:.3f}" fill="{color}" opacity="{alpha}"/>'
def group(a,x=0,y=0,scale=1,angle=0,opacity=1):
 return f'<g transform="translate({x:.4f},{y:.4f}) rotate({angle:.4f}) scale({scale:.5f})" opacity="{opacity:.4f}">{a}</g>'
def clock(a,ink=M,face=C):
 x,y=31*math.sin(a),-31*math.cos(a)
 ticks=''.join(line((33*math.sin(j*math.pi/6),33*math.cos(j*math.pi/6)),(39*math.sin(j*math.pi/6),39*math.cos(j*math.pi/6)),ink,2,.72) for j in range(12))
 return f'<circle r="48" fill="{face}" stroke="{ink}" stroke-width="3"/>{ticks}'+line((0,0),(x,y),ink,4)+line((0,0),(-12,11),I if face==C else G,4)+dot(0,0,4,ink)
def satellite():
 """Original illustrative NVS-03 design. Surface detail is not a technical model."""
 wings=[]
 for side in (-1,1):
  cells=[]
  for col in range(12):
   for row in range(5):
    x=col*10.2; y=row*11.3
    tint=('#426782','#355975','#315066','#466985')[(col*5+row*3)%4]
    cells.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="8.8" height="9.7" rx=".8" fill="{tint}" stroke="#A8C4CA" stroke-opacity=".65" stroke-width=".6"/>')
    cells.append(line((x+4.4,y+1.3),(x+4.4,y+8.6),'#88ABAC',.34,.65))
  detail="".join(cells)
  panel=f"""
  <path d="M63-20H106V17H63Z" fill="#526B72" stroke="#BFCCC8" stroke-width="2"/>
  <path d="M69-13H106M69-4H106M69 5H106" stroke="#B5CBC9" stroke-width="1.8"/>
  <path d="M101-41H229L240 28H112Z" fill="#142B38" stroke="#ADC7C8" stroke-width="3.8" stroke-linejoin="round"/>
  <path d="M106-37H226L235 23H115Z" fill="url(#array)" stroke="#5E8592" stroke-width="1.4"/>
  <g transform="translate(108 -36) skewX(8)">{detail}</g>
  <path d="M150-39L159 25M189-39L198 25" stroke="#A5BDC2" stroke-width="3"/>
  <path d="M103-40H229M114 24H233" stroke="#D4E2D9" stroke-width="1.4"/>
  <ellipse cx="109" cy="-9" rx="5.5" ry="8" fill="#D1D8CD" stroke="#4F7077" stroke-width="1.8"/>
  """
  wings.append(f'<g transform="scale({side} 1)">{panel}</g>')
 fasteners=''.join(f'<circle cx="{x}" cy="{y}" r="2.8" fill="#F8E7CA" stroke="#875A3D" stroke-width=".75"/>' for x,y in ((-47,-46),(43,-46),(-44,49),(39,49),(-37,61),(30,62)))
 folds=''.join(line((x,-50),(x+5,60),'#FFE3CC',.84,.35) for x in range(-45,45,7))
 return ''.join(wings)+f"""
 <path d="M-56-56L-27-77H58L80-50 72 50 49 68H-48L-59 47Z" fill="url(#metal)" stroke="#E3EDE2" stroke-width="2.1" stroke-linejoin="round"/>
 <path d="M-56-56L-27-77H58L46-56Z" fill="#E8D8B7" stroke="#B89C73" stroke-width="1.3"/>
 <path d="M46-56L80-50 72 50 49 68Z" fill="#50676B" stroke="#879C98" stroke-width="1.3"/>
 <path d="M53-43L71-40 66 21 54 32Z" fill="#253F48" stroke="#A1B4AF" stroke-width="1.3"/>
 <path d="M57-31L69-29M56-24L69-22M56-17L68-15M56-10L68-8M55-3L68-1M55 4L67 6M55 11L66 13" stroke="#9EACA5" stroke-width="1.2"/>
 <path d="M-56-56H46L49 68-48 64-59 47Z" fill="url(#foilLight)" stroke="#9F623D" stroke-width="1.8"/>{folds}
 <path d="M-46-46L-42 52M-33-49L-19-43 2-48 17-39 41-44M-39 45L-20 42-7 50 13 44 26 53 41 47" fill="none" stroke="#95613D" opacity=".62" stroke-width="1.4"/>
 <path d="M-39 49L-25 51-10 49 2 54 15 52 38 55M-41 57L-26 59-11 57 3 61 19 59 36 62" fill="none" stroke="#FFE3CC" opacity=".69" stroke-width="1.15"/>
 {fasteners}
 <path d="M-31-67L-56-93M61-55L87-85M79-76L91-87" fill="none" stroke="#BFD0C9" stroke-width="4.6" stroke-linecap="round"/>
 <path d="M-2-60V-97M16-65L20-94" stroke="#607C84" stroke-width="7"/>
 <g transform="translate(-10 -102) rotate(-12)">
  <path d="M-43-2Q0 38 43-2L38 12Q0 41-39 9Z" fill="#607C84" stroke="#9FB9BB" stroke-width="1.7"/>
  <ellipse rx="43" ry="17" fill="url(#reflector)" stroke="#FFF7EB" stroke-width="1.65"/>
  <ellipse rx="31" ry="12" fill="none" stroke="#879FA6" stroke-width=".9"/>
  <path d="M-29-9L2 1 31 9M-28 10L2 1 29-10M-9 15L2 1 11-16" fill="none" stroke="#9CB3B5" stroke-width=".85"/>
  <path d="M-1 0L7-27" stroke="#D1E2DB" stroke-width="3"/>
  <circle cx="7" cy="-27" r="4" fill="#E8752E" stroke="#FFF7EB" stroke-width="1"/>
 </g>
 <path d="M83-83Q93-94 104-86L100-76Q88-75 83-83Z" fill="url(#metal)" stroke="#D4DECB" stroke-width="1"/>
 <path d="M-63-92Q-78-108-90-95L-84-85Q-74-83-63-92Z" fill="url(#metal)" stroke="#D4DECB" stroke-width="1"/>
 <path d="M-28-33H26L37-21V21L26 32H-30L-37 21V-23Z" fill="#364D55" stroke="#DAC6A1" stroke-width="2.3"/>
 <rect x="-25" y="-23" width="50" height="45" rx="6" fill="#192D38" stroke="#92A6A4" stroke-width="1.7"/>
 <circle cx="-3" cy="-1" r="16" fill="url(#panel)" stroke="#B4CBC8" stroke-width="1.6"/>
 <circle cx="-3" cy="-1" r="10.4" fill="#1A2B33" stroke="#528388" stroke-width="1.2"/>
 <ellipse cx="-6" cy="-5" rx="5" ry="3" fill="#70D3CC" opacity=".67"/>
 <path d="M-25 25H25M-20 29H20" stroke="#93B1AC" stroke-width="1.2"/>
 """
SAT=satellite()
def pulse(a,b,t,c=M,travel=1.1,lead=0,opacity=1):
 q=clamp((t-lead)/.65)
 if q<=0:return ''
 end=(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q)
 color=line(a,end,c,3,.42*opacity)
 u=((t-lead)/travel)%1
 if u<q:
  x,y=(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
  color+=dot(x,y,15,c,.13*opacity)+dot(x,y,6,c,.93*opacity)+dot(x,y,2.8,I,.9*opacity)
 return color
def receiver(screen):
 return f'''<path d="M-130 -82V-145Q-130-153-121-153H-107Q-100-153-100-145V-77" fill="url(#metal)" stroke="#647D81" stroke-width="4"/>
 <rect x="-163" y="-105" width="326" height="211" rx="30" fill="url(#hull)" stroke="#A6C0BD" stroke-width="4"/>
 <rect x="-144" y="-85" width="288" height="135" rx="16" fill="#0B1018" stroke="#597C7E" stroke-width="3"/>{screen}
 <rect x="-56" y="70" width="112" height="12" rx="6" fill="#92B0A9"/><circle cx="-108" cy="75" r="6" fill="#70D3CC"/><circle cx="113" cy="75" r="6" fill="#E8752E"/>'''
def buoy(x,y):
 return group('''<path d="M-24 9H22L15 25H-15Z" fill="#E8752E" stroke="#A63F17" stroke-width="2"/><path d="M-7 8L-2-25H2L10 8M-4-10H6" fill="none" stroke="#A63F17" stroke-width="4"/><circle cy="-28" r="5" fill="#FFF7EB"/>''',x,y)
class Frame(Chrome):
 def native_background(self):
  i=self.i; t=self.seconds; d=self.d; k=mix(self.bg,self.teal,.10); h=mix(self.bg,self.teal,.055)
  if i==0:
   for j in range(47):
    x=(37+223*j)%1080; y=(181+307*j)%1880; z=1.2+(j%4)*.52
    c=mix(self.bg,self.teal,.08+.10*(1+math.sin(t*.6+j))/2); self.dot(x,y,z,c)
  elif i==1:
   for j in range(17):
    y=172+j*105+8*math.sin(.8*t+j*.2)
    self.line([(0,y),(124,y),(175,y-45)],k,2)
    self.line([(905,y-45),(956,y),(1080,y)],k,2)
  elif i==2:
   for j in range(10):
    points=[(x,690+j*70+16*math.sin(x/125+t*.7+j*.9)) for x in range(-20,1101,14)]
    self.line(points,h if j%2 else k,2)
  elif i==3:
   for j in range(26):
    for kx in range(15):
     x=12+kx*79;y=224+j*60
     if math.hypot(x-540,(y-986)*.8)>310:self.dot(x,y,1.7,k)
  else:
   for j in range(15):
    y=659+j*66
    points=[(x,y+22*math.sin(x/180+j*.9+t*.44)) for x in range(-20,1101,14)]
    self.line(points,k if j%3==0 else h,2)
 def put(self,a):
  # Rasterized vector source, never a generated or prior video frame.
  if a:
   svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{DEFS}{MARINE_DEFS}</defs>{a}</svg>'
   self.im.alpha_composite(raster(svg,W,H,1))
 def opening(self):
  t=self.t; q=ease((t-.04)/.88)
  globe=render_widget('earth',t,instance_id='bm017-earth',scale=250,longitude=round(84-.9*t,3),teal=M,accent=S,ink=I)
  art=group(globe,541,1012+110*(1-q),.93+.07*q,0,q)
  art+=group('<ellipse rx="431" ry="125" fill="none" stroke="#70D3CC" stroke-opacity=".44" stroke-width="2.5" stroke-dasharray="6 9"/>',540,995,1,-29,q)
  for j,(x,y) in enumerate(((227,937),(421,721),(885,968))):
   a=ease((t-.37-j*.25)/.48);o=t*.68+j
   art+=group(SAT,x+14*math.sin(o),y+26*(1-a)+11*math.cos(o),.39,-18+9*math.sin(j),a)
  a=ease((t-4.57)/.96)
  if a>0:
   x=798+151*(1-a)+12*math.sin(t*.56);y=798-77*(1-a)+8*math.cos(t)
   art+=dot(x,y,93,S,.1*a)+dot(x,y,66,S,.13*a)+group(SAT,x,y,.62,-17,a)
  self.put(art)
  self.label(str(min(4,1+int(4*clamp((t-4.90)/1.03)))),540,1355,106,'display',S,4.90,False) if t>=4.90 else None
  self.label('SATELLITES IN SERVICE',540,1450,35,ink=M,delay=5.26)
 def chart(self):
  t=self.t
  def smooth(v):q=clamp(v);return q*q*(3-2*q)
  def curve(p0,p1,p2,p3,u):
   v=1-u
   return tuple(v*v*v*p0[j]+3*v*v*u*p1[j]+3*v*u*u*p2[j]+u*u*u*p3[j] for j in range(2))
  def ptext(v):return f"{v[0]:.2f} {v[1]:.2f}"
  def poly(points,ink,width,alpha):
   if len(points)<2:return ''
   return f'<polyline points="{" ".join(ptext(v) for v in points)}" fill="none" stroke="{ink}" stroke-width="{width}" stroke-opacity="{alpha:.3f}" stroke-linecap="round" stroke-linejoin="round"/>'
  arrive=clamp((t-.08)/3.18)
  arrival_path=((289,1050),(381,1033),(394,888),(524,850))
  cx,cy=curve(*arrival_path,ease(arrive))
  test=smooth((t-3.25)/3.48); commit=smooth((t-6.73)/2.20)
  # Three continuous stages: arrival from lower left, measured inspection traverse,
  # then a broader commissioning pose with the marker anchored to the timeline.
  cx+=80*test-42*commit+10*commit*math.sin((t-6.73)*1.42)
  cy+=56*test-35*commit+9*commit*math.sin((t-6.73)*1.13)
  a=ease((t-.08)/.64)
  size=.72+.50*smooth(arrive)+.075*test-.085*commit
  phi=-24+17*smooth(arrive)+9*test-8*commit+2.4*commit*math.sin(t*1.63)
  art=''
  # The growing orbital trace uses the same path as the spacecraft. It retreats
  # in emphasis once the system check becomes the main visual.
  arrival=ease(arrive)
  pathGain=.91*a*(1-.80*smooth((t-3.12)/1.38))
  art+=poly([curve(*arrival_path,arrival*j/56) for j in range(57)],TE,4.6,pathGain)
  if t>.2:art+=dot(*arrival_path[0],5,S,pathGain)
  fadeOrbit=ease((t-1.50)/1.15)
  rings=''.join(f'<ellipse rx="{rr}" ry="{rr*.42}" fill="none" stroke="{TE}" stroke-opacity="{op}" stroke-width="{w}" stroke-dasharray="5 8"/>' for rr,op,w in ((272,.32,2.5),(335,.40,3)))
  art+=group(rings,554+19*test,908+19*test,1,-13+7*test-3*commit,fadeOrbit)
  # During checks, a succession of clear curved scan strokes expands below
  # the nose. Each dot follows the center of its own curved stroke.
  testGate=smooth((t-3.26)/.35)*(1-smooth((t-7.08)/.70))
  for n in range(5):
   age=t-3.29-n*.84
   if 0<=age<=1.13 and testGate>.01:
    u=clamp(age/1.13); envelope=testGate*min(1,age/.15)*min(1,(1.13-age)/.27)
    half=62+82*u; y=cy+83+84*u; bulge=43+20*u
    path=f'M{cx-half:.2f} {y:.2f}Q{cx:.2f} {y+bulge:.2f} {cx+half:.2f} {y:.2f}'
    art+=f'<path d="{path}" fill="none" stroke="#FFF7EB" stroke-width="13" stroke-linecap="round" opacity="{envelope*.83:.3f}"/>'
    art+=f'<path d="{path}" fill="none" stroke="{TE}" stroke-width="7" stroke-linecap="round" opacity="{envelope*.91:.3f}"/>'
    art+=dot(cx,y+bulge*.5,5.8,S,envelope)
  l,r,y=199,881,1268
  # Commissioning signal travels to the literal Dec 3 timeline marker. A
  # compact repeating ring is the visible confirmation; nothing uses telemetry.
  send=ease((t-6.79)/.66)
  if send:
   c0=(cx+31,cy+67);c1=(cx+72,cy+167);c2=(856,1130);c3=(r,y)
   full=[curve(c0,c1,c2,c3,j/64) for j in range(65)]
   art+=poly(full,TE,3.6,.53*send)
   for lead in (6.96,8.36,9.74,11.08):
    phase=clamp((t-lead)/1.16)
    if 0<phase<1:
     trail=max(0,phase-.22);v=curve(c0,c1,c2,c3,phase)
     art+=poly([curve(c0,c1,c2,c3,trail+(phase-trail)*j/32) for j in range(33)],TE,6,.87*send)
     art+=dot(*v,12,TE,.15*send)+dot(*v,6,S,.95*send)
  art+=group(SAT,cx,cy,size,phi,a)
  k=ease((t-.98)/.53);u=clamp((t-1.08)/6.32)
  art+=line((l,y),(r,y),TE,3,.29*k)
  if u>0:art+=line((l,y),(l+(r-l)*u,y),TE,5,.96)+dot(l+(r-l)*u,y,8,S)
  if k:art+=dot(l,y,11,S,k)
  if u==1:art+=dot(r,y,11,S)
  for hit in (8.12,9.52,10.9):
   if hit<=t<=hit+.62:
    q=clamp((t-hit)/.62); radius=12+26*ease(q)
    art+=f'<circle cx="{r}" cy="{y}" r="{radius:.1f}" fill="none" stroke="{TE}" stroke-width="3" opacity="{.72*(1-q):.3f}"/>'
  self.put(art)
  self.label('OCT 30',l,1348,40,'display',G,1.78,maxw=235)
  self.label('LAUNCH',l,1406,31,ink=TE,delay=1.95,maxw=235)
  self.label('DEC 3',r,1348,40,'display',G,6.89,maxw=235)
  self.label('IN SERVICE',r,1406,31,ink=TE,delay=7.30,maxw=245)
 def components(self):
  t=self.t;a=ease((t-.1)/.8)
  x=268+10*math.sin(t*.66); y=817+15*math.cos(t*.55)
  art=group(SAT,x,y,.71,-12,a)
  b=ease((t-.60)/.7)
  phase=(t*.96)%(math.pi*2)
  sc=group(clock(phase+.54),0,-15,1)
  art+=group(receiver(sc),740,1133+64*(1-b),1.03,0,b)
  for j in range(3):
   art+=pulse((x+20,y+70),(616,1010),t,M,1.75,1.25+j*.19,.76)
  c=ease((t-7.15)/.75)
  if c:
   art+=group(clock(phase,TE,I),309,1167,1.28,0,c)
   art+=line((398,1167),(556,1167),M,2,.48*c)
  self.put(art)
  self.label('SATELLITE TIME',307,1291,34,ink=M,delay=7.75,maxw=305)
  self.label('RECEIVER TIME',736,1291,34,ink=M,delay=7.95,maxw=305)
 def rank(self):
  t=self.t;a=ease((t-.12)/.65); target=(421,1116)
  nodes=[(281,776),(782,776),(228,1025),(856,1025)]
  art=''
  for j,(x,y) in enumerate(nodes):
   lead=.16+j*.29; q=ease((t-lead)/.66);y+=9*math.sin(t*.9+j)
   if q>0:
    art+=group(SAT,x,y+31*(1-q),.49,(-18,13,-11,16)[j],q)
    art+=pulse((x,y+37),target,t,S if j==3 else M,1.50+j*.15,lead+.35)
  done=ease((t-3.4)/.58)
  screen=f'<g opacity="{done}"><path d="M-120 15Q-90 18-78-2Q-70-15-49-20Q-31-23-10-44M-119-42L-93-27-69-36-46-20M-107 25L-94 36-73 32-57 15-32 12-13 25M-74-34V-4" fill="none" stroke="#4D7879" stroke-width="3"/><path d="M-81-17a14 14 0 1 1 28 0c0 9-14 22-14 22s-14-13-14-22Z" fill="#E8752E"/><circle cx="-67" cy="-17" r="5" fill="#0B1018"/></g>'
  clock_reveal=ease((t-5.97)/.60)
  screen+=group(clock(.8,M,C),75,-18,.65,0,clock_reveal)
  art+=group(receiver(screen),540,1271+46*(1-a),1.03,0,a)
  self.put(art)
 def closing(self):
  t=self.t;q=ease((t-.03)/.81)
  p0,p1,p2,p3=(341,1155),(471,1139),(599,1075),(742,1012)
  def point(u):
   v=1-u
   return tuple(v**3*p0[j]+3*v*v*u*p1[j]+3*v*u*u*p2[j]+u**3*p3[j] for j in range(2))
  r=clamp((t-.15)/6.40)
  x,y=point(r);y+=5*math.sin(t*1.95)
  scale=.98-.045*r
  angle=-7-2.6*r+1.1*math.sin(t*1.26)
  alpha=ease((t-.02)/.81)
  art=group(environment(t),0,14*(1-q),1,0,q)
  gate=ease((t-1.35)/.55)
  if gate:
   # The indicated course stays ahead of the bow and tracks the same boat pose.
   dst=(1016,943)
   start=(x+235*scale,y+6)
   if start[0]<1004:
    art+=f'<path d="M{start[0]:.2f} {start[1]:.2f}Q{(dst[0]+start[0])*.5:.2f} {(dst[1]+start[1])*.5-10:.2f} {dst[0]} {dst[1]}" fill="none" stroke="#117A7A" stroke-width="4" opacity="{.75*gate:.3f}" stroke-linecap="round" stroke-dasharray="6 11"/>'
   art+=group(buoy(dst[0],dst[1]),0,3*math.sin(t*1.75),1,0,gate)
  art+=group(wake(t,x,y,angle,scale),0,0,1,0,alpha)
  lead=ease((t-1.20)/.79); sx=721+12*math.sin(t*.53); sy=708+35*(1-lead)+8*math.cos(.8*t)
  ca,sa=math.cos(math.radians(angle)),math.sin(math.radians(angle))
  ax=x+scale*(12*ca+190*sa); ay=y+scale*(12*sa-190*ca)
  art+=pulse((sx-6,sy+31),(ax,ay),t,TE,1.65,1.53,.78)
  art+=group(BOAT,x,y,scale,angle,alpha)
  art+=group(SAT,sx,sy,.46,15+2*math.sin(t*.86),lead)
  self.put(art)
  self.label('NavIC',540,1434,48,'display',G,5.70)
