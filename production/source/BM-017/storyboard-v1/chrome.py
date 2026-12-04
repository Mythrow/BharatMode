"""Bharat Mode native chrome, typewriter and provisional caption renderer."""
import base64,bisect,functools,hashlib,html,json,math,os,re
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from fontTools.ttLib import TTFont
from fastsvg import raster
from progress_style import draw_progress
P=Path(__file__).resolve().parent; W,H,FPS=1080,1920,60
K=json.loads((P/'tokens.json').read_text()); O=json.loads((P/'opening-motion-standard.json').read_text()); C=K['caption']; C['background']='rgba(11,16,24,.67)'; OFFSET=K['content']['offsetY']; assert OFFSET==64 and C['top']==1533; B=K['brand']; SC=json.loads((P/'script-v1.json').read_text()); assert SC['scriptApproved']
D=[6.8,11.7,13.5,8.5,7.5]; START=[0,6.8,18.5,32,40.5]; T=48
THEMES=['midnight','ivory','midnight','midnight','ivory']
TRANSITIONS=[(i,round(START[i]*60)-(0 if THEMES[i]==THEMES[i-1] else 10)) for i in range(1,5)]
HEAD=[('INDIA’S SATELLITE NAVIGATION','NavIC back','in service'),('NVS-03','From launch','to service'),('SIGNAL TRAVEL TIME','The receiver','has a clock'),('FOUR SATELLITES','One position,','one clock offset'),('CIVILIAN NAVIGATION','From orbit','to sea')]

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
SHORT=[('n v s zero three','NVS-03'),('october thirtieth','Oct 30'),('december third','Dec 3')]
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
  self.seconds=min(k,T*FPS-1)/FPS; self.i=bisect.bisect_right(START,self.seconds)-1; self.t=self.seconds-START[self.i]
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
  self.bounds.append((s,box)); self.d.text((px,py),shown,font=f,anchor='ls',fill=ink or self.fg,stroke_width=(1 if role=='body' else 0),stroke_fill=ink or self.fg)
 def line(self,xy,ink,w=3):self.d.line(xy,fill=ink,width=w,joint='curve')
 def dot(self,x,y,r,ink):self.d.ellipse((x-r,y-r,x+r,y+r),fill=ink)
 def pill(self,box,ink,r=10):self.d.rounded_rectangle(box,radius=r,fill=ink)
 def background(self):
  self.native_background()
  k=round(self.seconds*FPS)
  event=next(((dest,k-start) for dest,start in TRANSITIONS if start<=k<start+20),None)
  if not event: return
  dest,n=event
  def plate(i,t):
   f=type(self)(round(t*FPS));assert f.i==i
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
   u=settle(p);f=font('topic',26);name='SPACE TECH'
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
   d.text((xx,base),v,font=f,anchor='ls',fill=('#FF7018' if self.theme=='ivory' else C['active']) if self.t<t1 else C['ink'])
  self.im.alpha_composite(lay,(left,top))
 def render(self, measure=False):
  if self.seconds>0:
   self.background()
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
