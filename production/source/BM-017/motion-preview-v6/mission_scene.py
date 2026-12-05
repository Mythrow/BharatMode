"""Narration-led graphic beats for BM-017's commissioning timeline."""
import math
from storyboard import group, line, dot, pulse, SAT, TE, M, G, I, S, clamp, ease

MISSION_DEFS='''
<clipPath id="mission-art-window"><rect x="0" y="635" width="1080" height="604"/></clipPath>
<clipPath id="released-body"><rect x="-100" y="-60" width="200" height="270"/></clipPath>
<clipPath id="dish-face"><ellipse cx="-6" cy="-50" rx="85" ry="32"/></clipPath>
<linearGradient id="dish-face-light" x1=".04" y1=".12" x2=".95" y2=".78"><stop stop-color="#FFF9EA"/><stop offset=".44" stop-color="#DCE9DE"/><stop offset=".85" stop-color="#9FBDB6"/><stop offset="1" stop-color="#6C9894"/></linearGradient>
<linearGradient id="dish-shell" x1=".15" y1="0" x2=".58" y2="1"><stop stop-color="#B5CFC4"/><stop offset=".52" stop-color="#769B99"/><stop offset="1" stop-color="#375B61"/></linearGradient>
<linearGradient id="mast" x2="1" y2="0"><stop stop-color="#395C60"/><stop offset=".42" stop-color="#94B5AB"/><stop offset="1" stop-color="#547C79"/></linearGradient>
<linearGradient id="launch-body"><stop stop-color="#91ADA8"/><stop offset=".45" stop-color="#FFF7EB"/><stop offset="1" stop-color="#A7BAB4"/></linearGradient>
<linearGradient id="launch-plume" x2="0" y2="1"><stop stop-color="#FFE3CC"/><stop offset=".24" stop-color="#E8752E" stop-opacity=".92"/><stop offset="1" stop-color="#E8752E" stop-opacity="0"/></linearGradient>
<linearGradient id="launch-window" gradientUnits="userSpaceOnUse" x1="0" y1="645" x2="0" y2="1194"><stop stop-color="white" stop-opacity="0"/><stop offset=".09" stop-color="white"/><stop offset=".88" stop-color="white"/><stop offset="1" stop-color="white" stop-opacity="0"/></linearGradient>
<linearGradient id="launch-sides"><stop stop-color="white" stop-opacity="0"/><stop offset=".18" stop-color="white"/><stop offset=".82" stop-color="white"/><stop offset="1" stop-color="white" stop-opacity="0"/></linearGradient>
<mask id="launch-window-mask" maskUnits="userSpaceOnUse" x="60" y="645" width="960" height="549"><rect x="60" y="645" width="960" height="549" fill="url(#launch-window)"/></mask>
<mask id="launch-side-mask" maskUnits="userSpaceOnUse" x="60" y="645" width="960" height="549"><rect x="60" y="645" width="960" height="549" fill="url(#launch-sides)"/></mask>
<linearGradient id="launch-haze" x2="1" y2="0"><stop stop-color="#E0F0EC" stop-opacity="0"/><stop offset=".52" stop-color="#A7C6BD" stop-opacity=".82"/><stop offset="1" stop-color="#E0F0EC" stop-opacity=".04"/></linearGradient>
'''
# Schematic launch silhouette: no engineering specifications, marks, footage or real trajectory.
VEHICLE='''
<path d="M-23-60Q-22-109 0-137Q22-109 23-60V95H-23Z" fill="url(#launch-body)" stroke="#54787A" stroke-width="2.6"/>
<path d="M-51 2L-39-30-27 0V97H-51Z M28 0L41-30 53 2V97H28Z" fill="url(#launch-body)" stroke="#54787A" stroke-width="2.4"/>
<path d="M-25-10H25V3H-25Z M-51 41H-27V51H-51Z M28 41H53V51H28Z" fill="#E8752E"/>
<path d="M-23 52H23M-23 80H23" stroke="#6D8D8C" stroke-width="2"/>
<path d="M-12-55H10M-11-49H9" stroke="#96A9A2" opacity=".8" stroke-width="2"/>
<path d="M-17 96H17L21 111H-21Z M-48 96H-29L-27 108H-50Z M30 96H49L52 108H28Z" fill="#46686C"/>
'''
PAD='''
<path d="M-157 111H155L178 124H-175Z" fill="#86A29A"/><path d="M-140 108H130" stroke="#F0F1E5" stroke-width="3"/>
<path d="M-95 107V-113H-64V107M-95-113L-65-137H-51L-60-109" fill="none" stroke="#386F71" stroke-width="5" stroke-linejoin="round"/>
<path d="M-95-106L-64-82-95-58-64-32-95-9-64 15-95 39-64 63-95 88-64 106M-96-30H-35M-96 56H-42" fill="none" stroke="#83A09A" stroke-width="3.5"/>
<path d="M-123 108V80H-107V108M49 108V83H99V108" fill="#94B1A7" stroke="#648885" stroke-width="2"/>
'''
DISH='''<ellipse cx="-9" cy="80" rx="144" ry="19" fill="#BCCEC2" opacity=".41"/>
<path d="M-135 65H82L132 81H-94Z" fill="#C3D6CB" stroke="#87A49D" stroke-width="1.8"/>
<path d="M-94 81H132V88H-94L-135 72V65Z" fill="#577A78"/>
<path d="M-45 66L-26 8H15L38 66L20 75H-29Z" fill="url(#mast)" stroke="#3F6265" stroke-width="2.4"/>
<path d="M-33 62L12 22M24 59L-23 23M-28 58H18M-21 40H13" fill="none" stroke="#D5E4D8" stroke-width="2.8"/>
<path d="M-33 69H27V75H-33Z" fill="#375B60"/>
<rect x="-29" y="-10" width="51" height="34" rx="12" fill="url(#launch-body)" stroke="#476D6E" stroke-width="2.5"/>
<circle cx="-9" cy="8" r="11" fill="#577F7E" stroke="#D5E5DD" stroke-width="2"/>
<circle cx="-9" cy="8" r="4" fill="#D6E3D9"/>
<path d="M-19 41V66H-73V55M-14 44V69H-52" fill="none" stroke="#4C716F" stroke-width="2" stroke-linecap="round"/>
<path d="M62 53L83 43H112L125 52L106 60Z" fill="#D4E0D6" stroke="#77978F" stroke-width="1.5"/>
<path d="M62 53L106 60V78L62 72Z" fill="#8BAAA0" stroke="#65877F" stroke-width="1.6"/>
<path d="M106 60L125 52V70L106 78Z" fill="#557C77"/>
<path d="M68 56L83 59V65L68 63Z M86 59L100 61V67L86 65Z" fill="#497477"/>
<path d="M110 64L119 60V68L110 72Z" fill="#739990"/>
<path d="M85 65V78M85 66L49 62M-125 67l31 11h34M-111 66l26 9" fill="none" stroke="#D9E5DA" stroke-width="1.4"/>
<g transform="rotate(-22 -5 -39)">
 <path d="M-94-55Q-65 22 14 17Q58 13 81-55Q25-13-94-55Z" fill="url(#dish-shell)" stroke="#527C7B" stroke-width="2.5"/>
 <path d="M-72-28Q-37 6-11 13M-42-22Q-22 8 7 15M-2-18Q9 2 16 15M37-27Q42-5 22 15M65-40Q47 2 28 13" fill="none" stroke="#ADCCC0" opacity=".64" stroke-width="1.6"/>
 <ellipse cx="-6" cy="-50" rx="85" ry="32" fill="url(#dish-face-light)" stroke="#537D7D" stroke-width="3.4"/>
 <g clip-path="url(#dish-face)" fill="none" stroke="#638F8D" stroke-opacity=".62" stroke-width="1">
  <ellipse cx="-6" cy="-50" rx="70" ry="24"/><ellipse cx="-6" cy="-50" rx="56" ry="19"/><ellipse cx="-6" cy="-50" rx="39" ry="14"/><ellipse cx="-6" cy="-50" rx="21" ry="8"/>
  <path d="M-96-59L87-39M-92-34L85-67M-71-77L65-22M-56-22L58-76M-8-83V-16M-39-85L22-15M-39-15L27-83"/>
 </g>
 <path d="M-84-39Q-11-1 72-39" fill="none" stroke="#FDF8EA" stroke-width="2.6"/>
 <path d="M-70-60L22-81L47-31M-18-22L22-81" fill="none" stroke="#426A6E" stroke-width="3" stroke-linejoin="round"/>
 <path d="M12-83L31-84L35-79L26-75L12-79Z" fill="#D0E0D6" stroke="#416A6B" stroke-width="2"/>
 <circle cx="28" cy="-83" r="4" fill="#E8752E"/>
</g>'''

def smooth(v):u=clamp(v);return u*u*(3-2*u)
def lerp(a,b,u):return a+(b-a)*u
def curve(a,b,c,d,u):
 v=1-u
 return tuple(v*v*v*a[i]+3*v*v*u*b[i]+3*v*u*u*c[i]+u*u*u*d[i] for i in range(2))
def xy(p):return f'{p[0]:.2f},{p[1]:.2f}'
def route(path,u,ink,w,alpha):
 if u<=0 or alpha<=0:return ''
 pp=' '.join(xy(curve(*path,k*u/36)) for k in range(37))
 return f'<polyline points="{pp}" fill="none" stroke="{ink}" stroke-width="{w}" stroke-opacity="{alpha:.3f}" stroke-linecap="round" stroke-linejoin="round"/>'
def wave(cx,cy,rx,ry,u,ink,alpha,w=3):
 if u<=0 or alpha<=0:return ''
 return f'<path d="M{cx-rx*u:.2f},{cy:.2f}Q{cx:.2f},{cy+ry*u:.2f} {cx+rx*u:.2f},{cy:.2f}" fill="none" stroke="{ink}" stroke-width="{w}" stroke-opacity="{alpha:.3f}" stroke-linecap="round"/>'

def camera(art,focus,screen,zoom):
 # One editorial camera matrix for all world layers, like BM-011's follow shot.
 return f'<g transform="translate({screen[0]:.3f} {screen[1]:.3f}) scale({zoom:.5f}) translate({-focus[0]:.3f} {-focus[1]:.3f})">{art}</g>'

CUT=2.58

def launch_pose(t):
 lift=clamp((t-.52)/2.68)
 pitch=smooth((lift-.13)/.77)
 x=412+210*lift**1.8; y=997-463*lift**1.52
 follow=smooth((t-.39)/2.46)
 focus=(lerp(455,x,follow),lerp(920,y,follow))
 screen=(lerp(472,575,follow),lerp(913,889,follow))
 z=lerp(1.06,1.50,follow)
 return x,y,pitch,focus,screen,z

def launch(t):
 alpha=smooth((t-.02)/.34)*(1-smooth((t-2.32)/.39))
 if alpha<=0:return ''
 lift=clamp((t-.52)/2.68)
 x,y,pitch,focus,screen,z=launch_pose(t)
 world='<path d="M-360 1152L960 1129L1230 1162L1350 1190H-360Z" fill="#C6D5C9"/>'
 world+='<path d="M-340 1154L950 1135" stroke="#F4F4E9" stroke-width="3"/>'
 world+='<path d="M246 1104H600L693 1141H316Z" fill="#789992" stroke="#C2CEC1" stroke-width="2.6"/><path d="M316 1141H693V1161H316L246 1126V1104Z" fill="#486F70"/><path d="M329 1150H665" stroke="#B4C8BC" stroke-width="2" stroke-dasharray="14 12"/>'
 world+=group(PAD,412,990,1.20,0,.96)
 ignition=smooth((t-.33)/.27)
 plume=''
 if ignition:
  # Exhaust is purely illustrative. Restrict the base glow while on the pad.
  q=smooth(lift/.19); ll=8+q*(76+11*math.sin(t*25)**2)
  glow=f'<path d="M-46 106Q0 127 46 106Q25 {113+ll*.65:.2f} 0 {111+ll:.2f}Q-24 {118+ll*.7:.2f} -46 106Z" fill="url(#launch-plume)" opacity="{ignition:.3f}"/>'
  core=f'<path d="M-14 109Q0 115 14 109Q9 {114+ll*.40:.2f} 0 {113+ll*.68:.2f}Q-9 {114+ll*.4:.2f} -14 109Z" fill="#FFF7EB" stroke="#E8752E" stroke-width="1.2" opacity="{ignition:.3f}"/>'
  plume=glow+core
  for i in range(22):
   phase=((t-.33)*.91+i*.071)%1
   age=smooth((t-.33)/.27)
   xx=412+((i%11)-5)*(8+38*phase)+6*math.sin(i)
   yy=1114+22*phase-12*math.sin(i+t)
   rr=12+34*phase
   world+=f'<ellipse cx="{xx:.2f}" cy="{yy:.2f}" rx="{rr*1.31:.2f}" ry="{rr*.46:.2f}" fill="{("#D6E0D5" if i%3 else "#B7CEC2")}" opacity="{age*(1-phase)**.9*.64:.3f}"/>'
 # The same approved scene vehicle silhouette, augmented only with lighting.
 highlight='<path d="M-12-62Q-11-97 0-120M-11 8V88M-44 10V38M42 10V37" fill="none" stroke="#FFF7EB" stroke-opacity=".76" stroke-width="2.2" stroke-linecap="round"/>'
 # Vehicle and camera pose are carried across the orbital match cut.
 launch_rocket=group(plume+VEHICLE+highlight,x,y,1.01,26*pitch)
 rocket=camera(launch_rocket,focus,screen,z) if t<CUT else ''

 world=camera(world,focus,screen,z)
 return f'<g mask="url(#launch-window-mask)" opacity="{alpha:.4f}"><g mask="url(#launch-side-mask)">{world}</g></g>'+group(rocket,opacity=smooth((t-.02)/.34))

def rocket_screen(t):
 x,y,pitch,focus,screen,z=launch_pose(t)
 return screen[0]+(x-focus[0])*z,screen[1]+(y-focus[1])*z,26*pitch,1.01*z

def deployment(t):
 if t<CUT:return ''
 x0,y0,angle,z=rocket_screen(CUT)
 fly=clamp((t-CUT)/1.14)
 x=x0+765*fly**1.56;y=y0-143*fly
 swing=angle+24*smooth(fly)
 a=math.radians(swing)
 # Split is a visual shorthand, not a depiction of mission hardware or geometry.
 open_=smooth((t-2.64)/.29)
 body=VEHICLE
 if open_>0:
  body=f'<g clip-path="url(#released-body)">{VEHICLE}</g>'
  coverL='<path d="M0-137Q-22-110-23-58H0Z" fill="url(#launch-body)" stroke="#54787A" stroke-width="2.1"/>'
  coverR='<path d="M0-137Q22-110 23-58H0Z" fill="url(#launch-body)" stroke="#54787A" stroke-width="2.1"/>'
  drift=clamp((t-2.64)/.60)
  body+=group(coverL,-48*open_,-34*open_,1,-22*open_,1-smooth((drift-.65)/.35))
  body+=group(coverR,59*open_,-33*open_,1,25*open_,1-smooth((drift-.65)/.35))
 flare='<path d="M-22 107Q0 120 22 107Q14 141 0 176Q-16 140-22 107Z" fill="url(#launch-plume)"/><path d="M-9 111Q0 119 9 111Q5 131 0 145Q-5 130-9 111Z" fill="#FFF7EB"/>'
 rocket=group(flare+body,x,y,z,swing)
 # The payload begins inside the illustration of the shroud and separates continuously.
 u=smooth((t-2.69)/.64)
 emerge=smooth((t-2.72)/.26)
 ax=x+math.sin(a)*122*z;ay=y-math.cos(a)*122*z
 pull=smooth((t-3.17)/.63)
 sx=lerp(ax,537,u);sy=lerp(ay+17*(1-emerge),832,u)
 size=lerp(.13,.53,u)+1.34*pull
 satellite=group(SAT,sx,sy,size,lerp(swing-21,-13,u),emerge)
 # Full-width viewport lets the rocket physically cross the right edge.
 return f'<g clip-path="url(#mission-art-window)">{satellite}{rocket}</g>'

def telegram(a,b,t,delay,color):
 out=''
 path=(a,(lerp(a[0],b[0],.28),lerp(a[1],b[1],.18)),(lerp(a[0],b[0],.78),lerp(a[1],b[1],.73)),b)
 for off in (0,.88,1.76):
  q=(t-delay-off)/.63
  if 0<q<1:
   for j in range(1,11):
    u=clamp(q-j*.019)
    if u:out+=dot(*curve(*path,u),4.2-j*.27,color,.76-j*.064)
   out+=dot(*curve(*path,q),8.1,color,.96)+dot(*curve(*path,q),3.1,I,.99)
   if q>.84:
    v=(q-.84)/.16
    out+=f'<circle cx="{b[0]:.2f}" cy="{b[1]:.2f}" r="{8+13*v:.2f}" fill="none" stroke="{color}" stroke-width="2" opacity="{.65*(1-v):.3f}"/>'
 return out

def commissioning(f):
 t=f.t
 commit=smooth((t-6.58)/.59)
 service=smooth((t-6.62)/.58)
 art=launch(t)
 if CUT<=t<3.80:art+=deployment(t)
 if t>=3.80:
  cx=lerp(673,542,commit)+6*math.sin((t-3.8)*1.4)
  cy=lerp(815,802,commit)+5*math.sin((t-3.8)*1.3)
  reveal=smooth((t-3.83)/1.15)
  test=1-service
  focus=(cx,cy)
  screen=(lerp(537,cx,reveal),lerp(832,cy,reveal))
  zoom=lerp(1.87/.91,1,reveal)
  tracking=''
  if test:
   dish_x,dish_y=270,1108
   near=(dish_x+10,dish_y-110)
   far=(cx-46,cy+39)
   # The dish is already in the camera world, initially outside the close framing.
   greens=f'<path d="M96 1167Q236 1147 430 1157L497 1182H67Z" fill="#A5C1B1" opacity=".50"/>'
   tracking+=group(greens,opacity=test)
   tracking+=group(DISH,dish_x,dish_y,1.12,0,test)
   link=smooth((t-4.72)/.36)*test
   tracking+=line(near,far,TE,3,.34*link)
   tracking+=group(telegram(near,far,t,4.75,TE)+telegram(far,near,t,5.05,S),opacity=link)
   for i in range(3):
    age=t-4.99-i*.67
    if 0<age<.97:
     q=clamp(age/.97)
     tracking+=wave(cx,cy+62+50*q,60+44*q,24+14*q,1,TE,min(1,age/.12)*(1-q)*.88*test,4)
   tracking+=f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="233" ry="71" transform="rotate(-13 {cx:.2f} {cy:.2f})" stroke="{TE}" stroke-opacity="{.24*link:.3f}" stroke-width="2.4" stroke-dasharray="5 8" fill="none"/>'
  sat=group(SAT,cx,cy,lerp(.91,.71,commit),-13+14*commit+4*math.sin((t-3.8)*1.22),1)
  art+=f'<g clip-path="url(#mission-art-window)">{camera(tracking+sat,focus,screen,zoom)}</g>'
  # The satellite becomes the service source; position, navigation and timing
  # are represented by independent concrete transformations.
  if service:
   for i,(x,delay) in enumerate(((230,8.44),(540,9.08),(850,9.78))):
    q=ease((t-delay)/.61)
    if q<=0:continue
    end=(x,1002)
    path=((cx,cy+59),(cx+(x-cx)*.34,cy+137),(x,936),end)
    art+=route(path,q,TE,3.6,.60*service)
    if t<delay+.82:
     u=clamp((t-delay)/.78)
     pos=curve(*path,u);art+=dot(*pos,6,S,.93*q)
    y=1073
    art+=f'<circle cx="{x}" cy="{y}" r="{58*q:.2f}" fill="#FFFCF6" stroke="{TE}" stroke-width="3.2" opacity="{q:.3f}"/>'
    if i==0:
     pin=f'<path d="M0-32C-17-32-28-19-28-4C-28 13 0 35 0 35S28 13 28-4C28-19 17-32 0-32Z" fill="{TE}"/><circle cy="-4" r="9" fill="{I}"/>'
     art+=group(pin,x,y+13*(1-q),.85+.15*q,0,q)
    if i==1:
     p=((x-32,y+20),(x-11,y-38),(x+10,y+28),(x+33,y-24))
     art+=route(p,q,TE,6,1)+dot(*curve(*p,q),6,S)
    if i==2:
     d=t-delay;a=d*3.65
     art+=f'<circle cx="{x}" cy="{y}" r="{32*q:.2f}" fill="none" stroke="{TE}" stroke-width="3.8" opacity="{q:.3f}"/>'
     for j in range(8):
      th=j*math.pi/4
      art+=line((x+26*math.sin(th),y-26*math.cos(th)),(x+31*math.sin(th),y-31*math.cos(th)),TE,2,q)
     art+=line((x,y),(x+22*math.sin(a),y-22*math.cos(a)),TE,4,q)+line((x,y),(x-11,y+3),G,4,q)+dot(x,y,4,S,q)

 # Permanent milestone timeline stays in a separate readable lane.
 l,r,y=199,881,1268
 k=ease((t-.98)/.53);u=clamp((t-1.08)/6.32)
 art+=line((l,y),(r,y),TE,3,.30*k)
 if u>0:art+=line((l,y),(l+(r-l)*u,y),TE,5,.96)+dot(l+(r-l)*u,y,8,S)
 if k:art+=dot(l,y,11,S,k)
 if u==1:art+=dot(r,y,11,S)
 g=smooth((t-6.72)/.55)
 for hit in (7.21,8.98,10.51):
  if hit<=t<=hit+.54:
   q=(t-hit)/.54
   art+=f'<circle cx="{r}" cy="{y}" r="{11+25*ease(q):.1f}" fill="none" stroke="{TE}" stroke-width="3" opacity="{.68*(1-q)*g:.3f}"/>'
 f.put(art)
 for x,label,delay in ((230,'POSITION',8.66),(540,'NAVIGATION',9.31),(850,'TIMING',10.05)):
  f.label(label,x,1178,31,ink=TE,delay=delay,maxw=247)
 f.label('OCT 30',l,1348,40,'display',G,1.78,maxw=235)
 f.label('LAUNCH',l,1406,31,ink=TE,delay=1.95,maxw=235)
 f.label('DEC 3',r,1348,40,'display',G,6.89,maxw=235)
 f.label('IN SERVICE',r,1406,31,ink=TE,delay=7.30,maxw=245)
