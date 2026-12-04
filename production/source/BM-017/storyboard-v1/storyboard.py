"""BM-017 NavIC: editable SVG story layers at a native 60 fps clock."""
import math
from html import escape
from PIL import ImageDraw
from chrome import Frame as Chrome, W,H,FPS, START,D,T, B, clamp,ease,mix
from fastsvg import raster

S='#E8752E'; I='#FFF7EB'; G='#283039'; C='#0B1018'; M='#70D3CC'; TE='#117A7A'
DEFS='''
<linearGradient id="panel" x2="1" y2="1"><stop stop-color="#457679"/><stop offset=".49" stop-color="#264952"/><stop offset="1" stop-color="#172832"/></linearGradient>
<linearGradient id="metal" x1="0" x2="1" y2="1"><stop stop-color="#FFF7EB"/><stop offset=".42" stop-color="#ACBDBD"/><stop offset="1" stop-color="#526B72"/></linearGradient>
<linearGradient id="gold" x2="1" y2="1"><stop stop-color="#FFE3CC"/><stop offset=".4" stop-color="#E8752E"/><stop offset="1" stop-color="#A63F17"/></linearGradient>
<linearGradient id="sea" x2="0" y2="1"><stop stop-color="#9BC8C0"/><stop offset=".64" stop-color="#B9D8CE" stop-opacity=".67"/><stop offset="1" stop-color="#E0F0EC" stop-opacity="0"/></linearGradient>
<linearGradient id="hull" x2="0" y2="1"><stop stop-color="#46626A"/><stop offset="1" stop-color="#1A232E"/></linearGradient>
<radialGradient id="planet" cx=".35" cy=".26" r=".75"><stop stop-color="#457D7D"/><stop offset=".47" stop-color="#23494E"/><stop offset=".84" stop-color="#122735"/><stop offset="1" stop-color="#0B1018"/></radialGradient>
<clipPath id="globe"><circle r="250"/></clipPath>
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
 solar=''.join(f'<path d="M{x} -46H{x+17}L{x+22} 11H{x+5}Z" fill="url(#panel)" stroke="#72A8A5" stroke-width=".65"/>' for x in (*range(-223,-97,18),*range(96,223,18)))
 traces=''.join(line((a,y),(a+126,y),M,.72,.5) for a in (-223,96) for y in (-31,-16,-1))
 foil=''.join(line((-50+i,-46),(-45+i,58),'#FFE3CC',.68,.43) for i in range(1,97,6))
 return f'''
 <path d="M-219 -5H216" stroke="#ACBDBD" stroke-width="11"/>
 <path d="M-225 -49H-95L-89 15H-220Z M94 -49H224L230 15H100Z" fill="#1A232E" stroke="#D1DED9" stroke-width="4" stroke-linejoin="round"/>{solar}{traces}
 <path d="M-52 -56L-22 -73H58L76 -49L74 43L49 70H-47Z" fill="url(#metal)" stroke="#FFF7EB" stroke-width="2" stroke-linejoin="round"/>
 <path d="M-52 -56H48V65L-47 60Z" fill="url(#gold)" stroke="#A63F17" stroke-width="2"/>{foil}
 <path d="M49 -53L74 -46V41L49 66Z" fill="#526B72"/><path d="M-39 42H37M-37 48H34M-35 54H32" stroke="#66391D" stroke-width="2"/>
 <path d="M-46 -55L-65 -85M59 -51L86 -78" stroke="#D9E4DE" stroke-width="4" stroke-linecap="round"/>
 <ellipse cx="-70" cy="-90" rx="15" ry="7" transform="rotate(27 -70 -90)" fill="#BBCCC5"/>
 <path d="M0 -63V-99" stroke="#768F93" stroke-width="8"/><ellipse cx="0" cy="-101" rx="33" ry="12" fill="url(#metal)" stroke="#FFF7EB" stroke-width="2"/>
 <path d="M0 -102L9 -127" stroke="#DDE9E3" stroke-width="3"/><circle cx="9" cy="-127" r="4" fill="#E8752E"/>
 <rect x="-33" y="-21" width="63" height="45" rx="5" fill="#283039" stroke="#D4B99B" stroke-width="2"/>
 <rect x="-23" y="-12" width="44" height="26" rx="3" fill="#365259"/>
 <circle cx="-15" cy="0" r="4" fill="#70D3CC"/>
 '''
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
def vessel():
 return '''<path d="M-221 42L197 42 245 15 226 67 144 104-157 104-200 86Z" fill="url(#hull)" stroke="#263942" stroke-width="4"/>
 <path d="M-192 79H190L165 93H-169Z" fill="#E8752E"/>
 <path d="M-204 38H209L241 17H-177Z" fill="#80A29E" stroke="#354D54" stroke-width="3"/>
 <path d="M-116 17V-59H-12L32-40V17Z" fill="url(#metal)" stroke="#607B7C" stroke-width="3"/>
 <path d="M-108-52H-17L19-36H-106Z" fill="#FFF7EB"/>
 <path d="M-95-32H-11L13-20V-8H-96Z" fill="#203A44"/>
 <path d="M-74-33V-9M-50-33V-9M-25-33V-9" stroke="#70D3CC" stroke-width="2"/>
 <path d="M-53-58V-98M-76-86H-32M-57-99H-38" stroke="#4F7475" stroke-width="5" stroke-linecap="round"/>
 <path d="M61 13V-7H115V15M75-6V12M90-6V12M105-6V13" fill="#E0F0EC" stroke="#527576" stroke-width="3"/>
 <path d="M139 12H189M153 4V20M177 4V20M-173 30H207" stroke="#D1E4DD" stroke-width="3"/>
 '''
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
   svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{DEFS}</defs>{a}</svg>'
   self.im.alpha_composite(raster(svg,W,H,1))
 def opening(self):
  t=self.t; q=ease((t-.04)/.88)
  lat=''.join(f'<ellipse rx="250" ry="{ry}" fill="none" stroke="#70D3CC" opacity=".22" stroke-width="1.8" transform="rotate(-18)"/>' for ry in (62,119,180))
  lon=''.join(f'<ellipse rx="{rx}" ry="250" fill="none" stroke="#70D3CC" opacity=".27" stroke-width="1.8" transform="rotate(-18)"/>' for rx in (64,132,208))
  orb=f'<circle r="253" fill="none" stroke="#70D3CC" stroke-opacity=".24" stroke-width="6"/><circle r="250" fill="url(#planet)" stroke="#64A9A5" stroke-width="2"/><g clip-path="url(#globe)">{lat}{lon}</g>'
  art=group(orb,541,1012+110*(1-q),.93+.07*q,0,q)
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
  t=self.t;a=ease((t-.08)/.95)
  orb=''.join(f'<ellipse rx="{r}" ry="{r*.43}" fill="none" stroke="#117A7A" stroke-opacity=".23" stroke-width="2" stroke-dasharray="4 8"/>' for r in (306,352))
  phase=t*.33+1.4
  cx=540+43*math.cos(phase)+41*(1-a); cy=900+55*(1-a)+28*math.sin(phase)
  art=group(orb,540,913,1,-17,a)+group(SAT,cx,cy,1.31+.13*a,-11+4.5*math.sin(phase),a)
  test=ease((t-3.30)/.72)
  if test:
   sweep=((t-3.30)/2.25)%1
   alpha=test*(1-.48*sweep)
   art+=f'<path d="M {cx-57:.2f} {cy+92+sweep*19:.2f} Q {cx:.2f} {cy+125+sweep*50:.2f} {cx+57:.2f} {cy+92+sweep*19:.2f}" fill="none" stroke="#117A7A" stroke-width="3" opacity="{alpha*.48:.3f}"/>'
   art+=dot(cx,cy+106+sweep*37,5,S,alpha)
  l,r,y=199,881,1268
  k=ease((t-.98)/.53);u=clamp((t-1.08)/6.32)
  art+=line((l,y),(r,y),TE,3,.31*k)
  if u>0:art+=line((l,y),(l+(r-l)*u,y),TE,5,.96)+dot(l+(r-l)*u,y,8,S)
  if k:art+=dot(l,y,11,S,k)
  if u==1:art+=dot(r,y,11,S)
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
  t=self.t;q=ease((t-.05)/.92)
  sea='<path d="M0 1312C225 1230 324 1005 436 953C551 888 685 932 801 834C877 774 957 764 1080 765V1405H0Z" fill="url(#sea)" opacity=".74"/>'
  p0=(250,1185);p1=(531,1090);p2=(751,956);p3=(865,932)
  def point(u):
   v=1-u
   return tuple(v**3*p0[j]+3*v*v*u*p1[j]+3*v*u*u*p2[j]+u**3*p3[j] for j in range(2))
  r=clamp((t-.70)/5.45);points=[point(r*k/60) for k in range(61)]
  p=points[-1];path=' '.join(f'{x:.2f},{y:.2f}' for x,y in points)
  art=group(sea,0,18*(1-q),1,0,q)
  art+=f'<path d="M251 1185C531 1090 751 956 865 932" fill="none" stroke="#46938C" stroke-width="4" opacity="{q*.4}" stroke-dasharray="9 12"/>'
  art+=f'<polyline points="{path}" fill="none" stroke="#117A7A" stroke-width="7" stroke-linecap="round" opacity="{q*.91}"/>'
  art+=group(vessel(),p[0]-22,p[1]-77+6*math.sin(t*1.3),.76,-8,q)
  art+=dot(p[0],p[1],8,S,q)+group(buoy(923,911),0,0,1,0,q)
  lead=ease((t-1.48)/.79)
  art+=group(SAT,651,714+39*(1-lead),.44,15,lead)
  art+=pulse((650,765),(p[0]-60,p[1]-143+6*math.sin(t*1.3)),t,TE,1.62,1.72,.85)
  # Separate visual motion follows the current vessel position rather than a fixed target.
  self.put(art)
  self.label('NavIC',540,1434,48,'display',G,5.70)
