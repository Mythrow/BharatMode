"""Bharat Mode BM-015 native frame renderer and 5 s storyboard export."""
import base64,bisect,functools,hashlib,html,json,math,os,re
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from fontTools.ttLib import TTFont
from fastsvg import raster
from progress_style import draw_progress
P=Path(__file__).resolve().parent; W,H,FPS=1080,1920,60
K=json.loads((P/'tokens.json').read_text()); O=json.loads((P/'opening-motion-standard.json').read_text()); C=K['caption']; OFFSET=K['content']['offsetY']; assert OFFSET==64 and C['top']==1533; B=K['brand']; SC=json.loads((P/'script-v2.json').read_text()); assert SC['scriptApproved']
D=[9,12.5,12,10.5,10]; START=[0,9,21.5,33.5,44]; T=54
THEMES=['midnight','ivory','midnight','midnight','ivory']
TRANSITIONS=[(i,round(START[i]*60)-(0 if THEMES[i]==THEMES[i-1] else 10)) for i in range(1,5)]
HEAD=[('INDIA · HUMAN DEVELOPMENT','A new','milestone'),('INDIA’S HDI · 2015–2025','A decade','of progress'),('WHAT THE INDEX MEASURES','Health, education','and income'),('UNDP HUMAN DEVELOPMENT INDEX','India enters','the high category'),('THE NEXT THRESHOLD','Room to','go further')]
PTS=[(2015,.632),(2020,.652),(2022,.676),(2023,.692),(2024,.699),(2025,.700)]
FD=Path(os.environ.get('BM_FONT_DIR',P/'fonts'))
FILES={'display':('Sora-ExtraBold.ttf','Sora',800,'2b2522064ff47e780d404fdc7e83bfffca82cfdf0377d9be7eff43598026b926'),'body':('manrope-semibold.ttf','Manrope',600,'f43edb46a08e1538413ea2383ef01ed93cdab191a2c57d2489d9590985858cf7'),'topic':('manrope-medium.ttf','Manrope',500,'502ee33a6e140ad6ef10ef8b762a8e5cf01f33316f318800795725f4cfd539d9')}
CM={}
for role,(name,fam,weight,digest) in FILES.items():
 f=FD/name; assert hashlib.sha256(f.read_bytes()).hexdigest()==digest
 ft=TTFont(f); assert (ft['name'].getDebugName(16) or ft['name'].getDebugName(1))==fam and ft['OS/2'].usWeightClass==weight
 CM[role]=set(ft.getBestCmap()); ft.close()
logo_src=(P/'avatar.svg').read_bytes()
assert hashlib.sha1(b'blob '+str(len(logo_src)).encode()+b'\x00'+logo_src).hexdigest()=='70f6f62c122b2c98045f5f2a98f5081c0c9ea822'
logo=raster(logo_src.decode(),118,118,3)
@functools.lru_cache(None)
def font(role,n):return ImageFont.truetype(str(FD/FILES[role][0]),n,layout_engine=ImageFont.Layout.BASIC)
def clamp(q):return min(1,max(0,q))
def ease(q):return 1-(1-clamp(q))**3
def spring(q):return 1-math.exp(-7*clamp(q))*math.cos(10*clamp(q)) if q<1 else 1.
def mix(a,b,q):return '#'+''.join(f'{round(int(a[i:i+2],16)*(1-q)+int(b[i:i+2],16)*q):02x}' for i in (1,3,5))
SHORT=[('one hundred and twenty-seventh','127th'),('zero point six three two','0.632'),('zero point seven zero','0.700'),('zero point eight zero','0.800'),('sixty-nine point three','69.3'),('seventy-two point five','72.5'),('twenty twenty-five','2025'),('twenty fifteen','2015')]
def make_cues(text, duration):
 ws=text.split(); scores=[max(1,len(w)**.57)+(0.6 if w.endswith('.') else 0) for w in ws]
 total=sum(scores); starts=[]; p=.26
 for s in scores:
  n=p+s/total*(duration-.66); starts.append((p,n));p=n
 data=[];j=0
 while j<len(ws):
  for source,out in SHORT:
   n=len(source.split()); a=' '.join(ws[j:j+n]); bare=a.rstrip('.,!?;')
   if bare.lower()==source:
    data.append((out+a[len(bare):],starts[j][0],starts[j+n-1][1]));j+=n; break
  else:
   data.append((ws[j],*starts[j]));j+=1
 groups=[];g=[]
 for v in data:
  if g and (len(g)>=4 or len(' '.join(x[0] for x in g+[v]))>28):groups.append(g);g=[]
  g.append(v)
  if v[0].endswith(('.',',',';')):groups.append(g);g=[]
 if g:groups.append(g)
 return groups
CUES=[make_cues(s['narration'],d) for s,d in zip(SC['scenes'],D)]
class Frame:
 def __init__(self,k):
  assert 0<=k<(T+1)*FPS
  self.seconds=min(k,T*FPS)/FPS; self.i=bisect.bisect_right(START,self.seconds)-1; self.t=self.seconds-START[self.i]
  self.theme=THEMES[self.i]; th=K['themes'][self.theme]
  self.bg,self.fg,self.teal,self.muted=map(th.get,['bg','text','teal','muted']);self.ac=th['accentText'];self.bounds=[]
  self.im=Image.new('RGBA',(W,H),self.bg);self.d=ImageDraw.Draw(self.im)
 @property
 def dark(self):return self.theme=='midnight'
 def label(self,s,x,y,n,role='body',ink=None,delay=0,typed=True,maxw=898):
  assert all(ord(c) in CM[role] for c in s),s
  if self.t<delay: return
  f=font(role,n);b=f.getbbox(s,anchor='ls')
  while b[2]-b[0]>maxw:
   n-=1;f=font(role,n);b=f.getbbox(s,anchor='ls')
  if typed:
   shown=s[:min(len(s),int((self.t-delay)*O['editorialCursorlessCharactersPerSecond'])+1)]
  else:shown=s
  px=round(x-(b[0]+b[2])/2);py=round((y-OFFSET)+OFFSET-(b[1]+b[3])/2+(8*(1-ease((self.t-delay)/.48)) if typed else 0));bb=f.getbbox(shown,anchor='ls')
  box=(px+bb[0],py+bb[1],px+bb[2],py+bb[3])
  assert 48<=box[0]<box[2]<=1032 and 56<=box[1]<box[3]<=1681,(self.i,s,box)
  for old,ob in self.bounds:
   assert not(min(ob[2],box[2])>max(ob[0],box[0]) and min(ob[3],box[3])>max(ob[1],box[1])),(self.i,s,old,box,ob)
  self.bounds.append((s,box));self.d.text((px,py),shown,font=f,anchor='ls',fill=ink or self.fg)
 def line(self,xy,ink,w=3):self.d.line(xy,fill=ink,width=w,joint='curve')
 def dot(self,x,y,r,ink):self.d.ellipse((x-r,y-r,x+r,y+r),fill=ink)
 def pill(self,box,ink,r=10):self.d.rounded_rectangle(box,radius=r,fill=ink)
 def native_background(self):
  k=self.i; d=self.d; c=mix(self.bg,self.teal,.11); dim=mix(self.bg,self.teal,.055)
  # Separate contextual layers: gauge arcs, index grid, three component
  # networks, threshold bands, and open-ended stage ticks.
  t=self.seconds; drift=math.sin(t*.78)*10
  if k==0:
   for j in range(8):
    x=55+j*140; d.arc((x-65,720+j*35+drift,x+95,1790+j*25+drift),80,280,fill=dim,width=2)
  elif k==1:
   for j in range(12):
    y=220+j*132+drift; self.line([(0,y),(W,y)],dim,2)
   for j in range(8):
    x=75+j*146;self.line([(x,222),(x,1710)],dim,1)
  elif k==2:
   for x in (170,540,910):
    for j in range(3):
     rr=56+j*44; y=770+drift
     d.ellipse((x-rr,y-rr,x+rr,y+rr),outline=dim,width=2)
   for j in range(10):
    x=88+j*100; self.dot(x,1100+drift+33*math.sin(j),3,c)
  elif k==3:
   for j in range(9):
    y=250+j*162+drift; self.line([(15,y),(93,y),(124,y-31)],dim,2);self.line([(956,y-31),(987,y),(1065,y)],dim,2)
  else:
   for j in range(12):
    x=57+j*89+drift; self.line([(x,1070),(x-49,1320)],dim,2);self.dot(x-55,1345,3,c)
 def background(self):
  self.native_background()
  k=round(self.seconds*FPS)
  event=next(((dest,k-start) for dest,start in TRANSITIONS if start<=k<start+20),None)
  if not event: return
  dest,n=event
  def plate(i,t):
   f=Frame(round(t*FPS));assert f.i==i
   f.native_background();return f.im
  old=self.im if self.i==dest-1 else plate(dest-1,START[dest]-1/FPS)
  new=self.im if self.i==dest else plate(dest,START[dest])
  t=n/20;q=t*t*(3-2*t)
  x=np.linspace(1,0,W,dtype=np.float32)[None,:]
  same=THEMES[dest]==THEMES[dest-1]
  plane=.77*x+.23*(1-np.linspace(0,1,H,dtype=np.float32)[:,None]) if same else x
  feather=.06 if same else .16
  d=q*(1+feather)-plane
  u=np.clip(d/feather,0,1);u=(u*u*(3-2*u))[:,:,None]
  a=np.asarray(old,dtype=np.float32)[:,:,:3];b=np.asarray(new,dtype=np.float32)[:,:,:3]
  c=a+(b-a)*u
  if same:
   shine=(.86*np.sin(np.pi*t)*np.exp(-((d-feather/2)/.029)**2))[:,:,None]
   tint=np.array([30,69,70],dtype=np.float32)
  else:
   shine=.49*np.sin(np.pi*t)*np.exp(-((u-.5)/.28)**2)
   tint=np.array([61,110,106],dtype=np.float32)
  self.im=Image.fromarray(np.clip(np.rint(c+(tint-c)*shine),0,255).astype(np.uint8)).convert('RGBA');self.d=ImageDraw.Draw(self.im)
 def chrome(self):
  def settle(a):
   age=self.seconds-a['startSeconds']
   if age<=0:return 0.
   if age>=a['settleSeconds']:return 1.
   return 1-math.exp(-a['damping']*age)*math.cos(a['frequency']*age)
  l,p,rail=(O[x] for x in ('logo','pill','chapterRail'))
  if self.seconds>l['startSeconds']:
   x=round(72-l['travelPx']*(1-settle(l)));assert 0<=x and x+118<=1080
   self.im.alpha_composite(logo,(x,74))
  if self.seconds>p['startSeconds']:
   u=settle(p);f=font('topic',26);name='HUMAN DEVELOPMENT'
   assert all(ord(c) in CM['topic'] for c in name)
   width=max(335,math.ceil(f.getlength(name)+2*(14+p['additionalPerSidePaddingPx'])))
   right=min(1078,round(p['baselineRightPx']+p['travelPx']*(1-u)))
   left=round(right-width+p['expansionPx']*(1-u));assert 0<=left<right<1080
   self.pill((left,100,right,166),B['ivory'] if self.dark else B['charcoal'],33)
   if self.seconds>=p['referenceLabelStartSeconds']:
    shown=name[:1+int((self.seconds-p['referenceLabelStartSeconds'])*O['pillCursorlessCharactersPerSecond'])]
    self.d.text((left+(right-left-f.getlength(name))/2,133),shown,font=f,anchor='lm',fill=B['charcoal'] if self.dark else B['ivory'])
  if self.seconds>rail['startSeconds']:
   dy=round(rail['travelPx']*(1-settle(rail)))
   track=Image.new('RGBA',(W,76))
   mini=dict(K['progress']); mini['bottom']=76-mini['height']-4
   draw_progress(track,mini,self.theme,START,D,self.seconds,frame_lead=1/FPS)
   self.im.alpha_composite(track,(0,H-K['progress']['bottom']-K['progress']['height']-4+dy))
 def headings(self):
  k,a,b=HEAD[self.i]; self.label(k,540,306,32,ink=self.teal,delay=(1/FPS if self.i==0 else 0),typed=True)
  self.label(a,540,407,86,'display',delay=(.12 if self.i==0 else 0),typed=True)
  self.label(b,540,510,86,'display',delay=(.30 if self.i==0 else .18),typed=True)
 def scaled(self,primary,lab,tail=None):
  if self.t<(.14 if self.i==0 else 1.45):return
  self.label(primary,540,830,154,'display',ink=B['primary'] if self.dark else self.fg,delay=(.14 if self.i==0 else 1.45),typed=False)
  self.label(lab,540,1000,39,ink=self.teal,delay=1.75,typed=True)
  if tail:self.label(tail,540,1296,36,ink=self.muted,delay=2.25,typed=True)
 def opening(self):
  t=self.t
  if t<.14:return
  if t<6.65:
   self.label(f'{.7*ease((t-.14)/2.6):.3f}',540,830,154,'display',ink=B['primary'],typed=False)
   self.label('HIGH HUMAN DEVELOPMENT',540,997,39,ink=self.teal,delay=3.20,typed=True)
   if t<.20:return
   x0,x1,y=133,947,1144
   zoom=ease((t-3.04)/1.45); lo=.65*zoom; hi=1-.25*zoom
   X=lambda v:max(x0,min(x1,x0+(x1-x0)*(v-lo)/(hi-lo)))
   x=X(.7);v=.7*ease((t-.20)/2.54);xx=X(v)
   self.pill((x0,y,x1,y+21),mix(self.bg,self.fg,.19),10)
   if xx>x0+1:self.pill((x0,y,xx,y+21),mix(B['primary'],self.teal,zoom*.55),10)
   if zoom>.3:
    reveal=ease((t-3.43)/.9);self.pill((x,y,x+(x1-x)*reveal,y+21),mix(self.bg,self.teal,.20),10)
   self.line([(x,y-25),(x,y+45)],self.fg,4);self.dot(x,y+10,10,B['primary'])
   if t<3.04:
    self.label('0',x0,1209,28,ink=self.muted);self.label('1',x1,1209,28,ink=self.muted)
   if t>=4.18:
    self.label('Medium',320,1232,37,ink=self.muted,delay=4.18,maxw=280)
    self.label('High',760,1232,37,ink=self.teal,delay=4.43,maxw=280)
    self.label('0.700 cutoff',540,1323,32,ink=self.muted,delay=4.68)
  else:
   # A date rail tees up the next scene without pre-revealing the index series.
   self.label('A DECADE OF CHANGE',540,865,41,ink=self.teal,delay=6.65)
   y=1095; x0,x1=176,904
   u=ease((t-6.65)/1.72);xe=x0+(x1-x0)*u
   self.pill((x0,y-3,x1,y+3),mix(self.bg,self.fg,.22),3)
   self.pill((x0,y-4,max(x0+1,xe),y+4),self.teal,4)
   self.dot(x0,y,10,B['primary']);self.dot(xe,y,8,self.teal)
   self.label('2015',x0,1205,44,'display',delay=6.83,maxw=150)
   self.label('2025',x1,1205,44,'display',delay=8.14,maxw=150)
 def chart(self):
  x0,x1,yt,yb=145,925,748,1250
  def X(year):return x0+(year-2015)*(x1-x0)/10
  def Y(v):return yb-(v-.60)/.12*(yb-yt)
  if self.t<.8:return
  self.label('HUMAN DEVELOPMENT INDEX',540,675,31,ink=self.teal,typed=True,delay=.8)
  grid=mix(self.bg,self.fg,.16)
  for v in (.60,.65,.70):
   y=Y(v); self.line([(x0,y),(x1,y)],grid,3)
   self.label(f'{v:.2f}',97,y,26,ink=self.muted,maxw=78)
  y=Y(.7)
  for x in range(x0,x1-16,31):self.line([(x,y),(x+17,y)],self.teal,3)
  self.label('0.700 threshold',767,y-39,32,ink=self.teal)
  for yr in (2015,2020,2025):
   self.label(str(yr),X(yr),1302,33,ink=self.fg,maxw=142)
  points=[(X(y),Y(v)) for y,v in PTS]; q=clamp((self.t-.95)/8.6)
  available=x0+(x1-x0)*q; path=[]
  for j,(x,y) in enumerate(points):
   if x<=available:path.append((x,y))
   elif j and path:
    xp,yp=points[j-1]; u=(available-xp)/(x-xp);path.append((available,yp+u*(y-yp)));break
  if len(path)>1:self.line(path,self.teal,8)
  for j,(x,y) in enumerate(points):
   if x<=available:
    hit=.95+8.6*(PTS[j][0]-2015)/10
    u=ease((self.t-hit)/.35)
    r=max(1,(12 if j in (0,5) else 7)*u)
    self.dot(x,y,r,B['primary'] if j in (0,5) else self.teal)
  if 0<q<1 and path:
   self.dot(*path[-1],8,B['primary'])
  if len(path):self.label('0.632',200,Y(.632)+52,39,'display',delay=.95)
  if q>=1:self.label('0.700',932,Y(.7)+66,45,'display',maxw=172)
 def components(self):
  def drawpath(points,u,ink):
   lengths=[math.dist(a,b) for a,b in zip(points,points[1:])]; remain=sum(lengths)*clamp(u)
   built=[points[0]]
   for (a,b),l in zip(zip(points,points[1:]),lengths):
    if remain>=l:built.append(b);remain-=l
    else:
     f=remain/l;built.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f));break
   if len(built)>1:self.line(built,ink,7)
  for j,(x,l) in enumerate(((236,'Health'),(540,'Education'),(844,'Income'))):
   t0=(.78,1.62,2.46)[j];age=self.t-t0
   if age<0:continue
   ring=ease(age/.56); stroke=ease((age-.1)/.76)
   y=781
   if ring>0:self.d.arc((x-74,y-74,x+74,y+74),-90,-90+360*ring,fill=self.teal,width=5)
   if j==0:drawpath([(x-35,y),(x-12,y),(x-2,y-23),(x+11,y+25),(x+23,y),(x+41,y)],stroke,self.fg)
   if j==1:drawpath([(x,y+28),(x-42,y+13),(x-42,y-28),(x,y-12),(x+42,y-28),(x+42,y+13),(x,y+28),(x,y-12)],stroke,self.fg)
   if j==2:
    for k,z in enumerate((23,38,55)):
     h=z*ease((age-.14-k*.14)/.52)
     if h>0:self.pill((x-39+k*28,y+28-h,x-25+k*28,y+28),self.fg,5)
   self.label(l,x,912,39,delay=t0+.22,maxw=276)
  if self.t>=4:
   self.label('LIFE EXPECTANCY AT BIRTH',540,1090,34,ink=self.teal,delay=4)
   if self.t>=4.65:
    u=ease((self.t-4.65)/.62)
    self.label('69.3',290,1213+17*(1-u),88,'display',ink=mix(self.bg,self.fg,u),typed=False)
    self.label('2015',290,1323,38,ink=self.muted,delay=4.86)
   if self.t>=6.25:
    u=clamp((self.t-6.25)/2.4)
    u=u*u*(3-2*u)
    xx=476+128*u;self.line([(476,1213),(xx,1213)],B['primary'],6)
    if xx>=505:self.line([(xx-20,1193),(xx,1213),(xx-20,1233)],B['primary'],6)
    self.label(f'{69.3+3.2*u:.1f}',790,1213+15*(1-ease((self.t-6.25)/.55)),88,'display',ink=B['primary'],typed=False)
    self.label('2025',790,1323,38,ink=self.muted,delay=6.55)
 def rank(self):
  if self.t>=.9:
   u=ease((self.t-.9)/1.65)
   self.label(f'{.699+.001*u:.3f}',540,825+14*(1-u),150,'display',ink=B['primary'],typed=False)
   self.label('UNDP HIGH CATEGORY CUTOFF',540,995,39,ink=self.teal,delay=1.8)
  if self.t>=3.1:
   u=ease((self.t-3.1)/1.55); half=320*u
   self.line([(540-half,1100),(540+half,1100)],mix(self.bg,self.fg,.25),3)
   self.label('127th of 193',540,1206+16*(1-u),64,'display',ink=mix(self.bg,self.fg,u),typed=False)
   self.label('Rank unchanged from 2024',540,1325,39,ink=self.teal,delay=4.30)
 def closing(self):
  t=self.t
  if t<1.15:return
  x0,x1,y=160,920,1060; x=lambda a:x0+(x1-x0)*a
  q=ease((t-1.15)/2.3)
  self.pill((x0,y,x1,y+18),mix(self.bg,self.fg,.18),9)
  self.pill((x0,y,x(.7*q),y+18),self.teal,9)
  self.dot(x(.7*q),y+9,9,self.teal)
  self.label('0',x0,y+66,26,ink=self.muted); self.label('1',x1,y+66,26,ink=self.muted)
  self.label('India in 2025: 0.700',540,1223,46,'display',delay=2.16)
  if t>=4.3:
   u=ease((t-4.3)/1.7)
   self.label('NEXT UNDP CATEGORY',540,688,34,ink=self.teal,delay=4.3)
   self.label('0.800',540,837+17*(1-u),151,'display',ink=mix(self.bg,self.fg,u),typed=False)
   self.label('VERY HIGH HUMAN DEVELOPMENT',540,962,35,ink=self.teal,delay=4.67)
   mark=17+52*u
   self.line([(x(.8),y+9-mark/2),(x(.8),y+9+mark/2)],self.fg,4)
   for dx in range(0,65,13):
    if dx<65*u:self.line([(x(.70)+dx+7,y+42),(x(.70)+dx+12,y+42)],self.teal,3)
 def captions(self):
  group=next((g for g in CUES[self.i] if g[0][1]<=self.t<g[-1][2]),None)
  if not group:return
  assert all(ord(c) in CM['body'] for v,_,_ in group for c in v)
  def run(items,n,scale):
   space=font('body',n).getlength(' '); x=0; left=math.inf; right=-math.inf; words=[]
   for v,t0,t1 in items:
    f=font('body',max(1,round(n*scale(t0)))); b=f.getbbox(v,anchor='ls')
    words.append((v,t0,t1,x,f,b));left=min(left,x+b[0]);right=max(right,x+b[2]);x+=f.getlength(v)+space
   return words,left,right
  def pop(t0):
   q=clamp((self.t-t0)/C['popSeconds'])
   return C['popStart']+(C['popPeak']-C['popStart'])*q/.55 if q<.55 else C['popPeak']-(C['popPeak']-C['popSettle'])*(q-.55)/.45
  n=C['maxSize']; room=W-2*C['gutter']
  while n>=C['minSize']:
   _,a,b=run(group,n,lambda t:C['popPeak'])
   if math.ceil(b-a)+2*C['paddingX']+4<=room:break
   n-=1
  assert n>=C['minSize'],group
  words,a,b=run([z for z in group if self.t>=z[1]],n,pop); ww=math.ceil(b-a)+2*C['paddingX']+4
  top=round(C['top']+(C['height']-C['backingHeight'])/2); bot=top+C['backingHeight']; left=round((W-ww)/2)
  assert top>=1533 and H-K['progress']['bottom']-K['progress']['height']-bot>=40
  rgba=tuple(int(x) for x in C['background'][5:-1].split(',')[:3])+(round(float(C['background'][5:-1].split(',')[3])*255),)
  lay=Image.new('RGBA',(ww+1,C['backingHeight']+1));d=ImageDraw.Draw(lay);d.rounded_rectangle((0,0,ww,C['backingHeight']),radius=C['radius'],fill=rgba)
  base=round(C['backingHeight']/2+n*.34); place=(ww-(b-a))/2-a; prev=-1
  for v,t0,t1,x,f,bb in words:
   xx=round(place+x); assert xx+bb[0]>=0 and xx+bb[2]<=ww and base+bb[1]>=0 and base+bb[3]<C['backingHeight']+1,(v,bb)
   # Round once on the common baseline; allow a one-pixel metric rounding overlap.
   assert xx+bb[0]>=prev-1,(v,prev,xx);prev=xx+bb[2]
   d.text((xx,base),v,font=f,anchor='ls',fill=C['active'] if self.t<t1 else C['ink'])
  self.im.alpha_composite(lay,(left,top))
 def render(self, measure=False):
  self.background()
  if self.seconds>0:
   if measure:
    original=self.im;self.im=Image.new('RGBA',(W,H));self.d=ImageDraw.Draw(self.im)
    self.headings(); header=self.im.getbbox();original.alpha_composite(self.im)
    self.im=Image.new('RGBA',(W,H));self.d=ImageDraw.Draw(self.im)
    (self.opening,self.chart,self.components,self.rank,self.closing)[self.i]()
    art=self.im.getbbox();original.alpha_composite(self.im);self.im=original;self.d=ImageDraw.Draw(original)
    self.measured=(header,art)
   else:
    self.headings()
    (self.opening,self.chart,self.components,self.rank,self.closing)[self.i]()
   self.captions();self.chrome()
  return self.im.convert('RGB')
