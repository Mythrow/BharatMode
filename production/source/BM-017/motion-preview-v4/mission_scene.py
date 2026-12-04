"""Narration-led graphic beats for BM-017's commissioning timeline."""
import math
from storyboard import group, line, dot, pulse, SAT, TE, M, G, I, S, clamp, ease

MISSION_DEFS='''
<linearGradient id="launch-body"><stop stop-color="#91ADA8"/><stop offset=".45" stop-color="#FFF7EB"/><stop offset="1" stop-color="#A7BAB4"/></linearGradient>
<linearGradient id="launch-plume" x2="0" y2="1"><stop stop-color="#FFE3CC"/><stop offset=".24" stop-color="#E8752E" stop-opacity=".92"/><stop offset="1" stop-color="#E8752E" stop-opacity="0"/></linearGradient>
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
DISH='''
<path d="M-73 75H73L95 87H-98Z" fill="#A4BDB4"/>
<path d="M-36 71L-18 17H8L29 71Z" fill="url(#launch-body)" stroke="#5C8280" stroke-width="3"/>
<path d="M-70-4Q-5 49 68-42Q12-16-70-4Z" fill="#789C99" stroke="#507577" stroke-width="3" stroke-linecap="round"/>
<ellipse cx="-3" cy="-25" rx="72" ry="20" transform="rotate(-16 -3 -25)" fill="#FFF7EB" stroke="#65908C" stroke-width="3"/>
<path d="M-42-10L17-54M34-31L17-54M11-53L25-58" fill="none" stroke="#537D7F" stroke-width="2.8"/>
<circle cx="23" cy="-58" r="5" fill="#E8752E"/>
'''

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

def launch(t):
 alpha=ease((t-.02)/.47)*(1-smooth((t-3.12)/.33))
 if alpha<=0:return ''
 u=smooth((t-.52)/2.36)
 x=326+178*u;y=1026-257*u
 art='<path d="M125 1136Q297 1100 451 1130T922 1132V1179H125Z" fill="url(#launch-haze)" opacity=".62"/>'
 art+=group(PAD,326,1031,1.02,0,.86)
 thrust=smooth((t-.40)/.27)
 if thrust:
  o=11*math.sin(t*20)
  plume=f'<path d="M-40 105Q-22 110 0 107Q22 110 40 105Q30 144 {o:.2f} 212Q-30 152-40 105Z" fill="url(#launch-plume)" opacity="{thrust*.90:.3f}"/>'
  for i in range(14):
   ph=(t*1.10+i*.137)%1; xx=326+((i%7)-3)*(13+18*ph)
   yy=1140+38*ph+5*math.sin(i+t)
   rr=10+26*ph
   art+=f'<ellipse cx="{xx:.2f}" cy="{yy:.2f}" rx="{rr*1.4:.2f}" ry="{rr*.52:.2f}" fill="#D5DCD0" opacity="{thrust*(1-ph)*.48:.3f}"/>'
 else:plume=''
 track=((326,1087),(342,1002),(411,952),(x,y+40))
 if u>.1:
  art+=route(track,min(1,.22+u),TE,3.8,.42*u)
 art+=group(plume+VEHICLE,x,y,.86,-13*u)
 return group(art,opacity=alpha)

def commissioning(f):
 t=f.t
 ast=ease((t-3.24)/.35)
 commit=smooth((t-5.98)/.63)
 service=smooth((t-6.10)/.54)
 art=launch(t)
 # Intermediate composition: clearly a tracking/test diagram, not orbital telemetry.
 if ast:
  cx=lerp(662,542,commit)+7*math.sin(t*1.87);cy=lerp(837,802,commit)+6*math.sin(t*1.77)
  test=ast*(1-service)
  if test:
   art+=group(DISH,303,1048+10*(1-test),1.08,-5,test)
   art+=pulse((327,985),(cx-40,cy+31),t,TE,1.03,3.63,.95*test)
   art+=pulse((cx-37,cy+31),(327,985),t,S,1.30,4.26,.78*test)
   for i in range(3):
    age=t-3.62-i*.52
    if 0<age<1.36:
     q=clamp(age/1.36);opacity=min(1,age/.15)*(1-q)*test
     art+=wave(cx,cy+78+89*q,72+50*q,28+25*q,1,TE,opacity,6)
   art+=f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="266" ry="105" transform="rotate(-13 {cx:.2f} {cy:.2f})" stroke="{TE}" stroke-opacity="{.33*test:.3f}" stroke-width="2.8" stroke-dasharray="5 8" fill="none"/>'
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
  art+=group(SAT,cx,cy,lerp(1.12,.71,commit),lerp(-12,1,commit)+5*math.sin(t*1.35),ast)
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
