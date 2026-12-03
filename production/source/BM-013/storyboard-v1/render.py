from pathlib import Path
import math,random,json,hashlib,functools,bisect,io,os
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
from fastsvg import raster
from airport import *
from progress_style import draw_progress
import numpy as np
P=Path(__file__).parent; TKS=json.loads((P/'tokens.json').read_text()); B=TKS['brand']; CAP=TKS['caption']; PR=TKS['progress']; OFF=TKS['content']['offsetY']; W,H,FPS=1080,1920,60
S=[v['narration'] for v in json.loads((P.parent/'script-v1.json').read_text())['scenes']]; D=[6.7,8.4,8.6,8.2,6.6,10.5]; START=[0]
for d in D:START.append(START[-1]+d)
N=round(START[-1]*60)
PLAN=[
 ('midnight','BENGALURU',['The garden','terminal'],'terraced-roof'),
 ('midnight','2 DECEMBER 2026',['Phase Two','contract awarded'],'construction-plan'),
 ('ivory','TERMINAL 2',['Inside the','expansion'],'terminal-section'),
 ('midnight','TERMINAL 2',['Out on','the apron'],'apron-grid'),
 ('midnight','TERMINAL 2',['Room for','more passengers'],'capacity-lanes'),
 ('midnight','BENGALURU AIRPORT',['One terminal','in perspective'],'two-scopes')]

FS={'display':('Sora-ExtraBold.ttf','Sora',800,'2b2522064ff47e780d404fdc7e83bfffca82cfdf0377d9be7eff43598026b926'),'body':('manrope-semibold.ttf','Manrope',600,'f43edb46a08e1538413ea2383ef01ed93cdab191a2c57d2489d9590985858cf7'),'topic':('manrope-medium.ttf','Manrope',500,'502ee33a6e140ad6ef10ef8b762a8e5cf01f33316f318800795725f4cfd539d9')}
FD=Path(os.getenv('BM_FONT_DIR','/mnt/data'));CM={};META={}
for role,(fn,fam,w,h) in FS.items():
 fp=FD/fn;assert hashlib.sha256(fp.read_bytes()).hexdigest()==h
 q=TTFont(fp);assert (q['name'].getDebugName(16) or q['name'].getDebugName(1))==fam and q['OS/2'].usWeightClass==w;CM[role]=set(q.getBestCmap());META[role]={'family':fam,'weight':w,'sha256':h,'glyphs':len(CM[role])};q.close()
@functools.lru_cache(None)
def font(role,n):return ImageFont.truetype(str(FD/FS[role][0]),n,layout_engine=ImageFont.Layout.BASIC)
@functools.lru_cache(None)
def measure(s,role,n):
 assert all(ord(x) in CM[role] for x in s),(role,s)
 f=font(role,n);return f.getbbox(s,anchor='ls'),f.getlength(s)
logo_bytes=(P/'avatar.svg').read_bytes();assert hashlib.sha1(b'blob '+str(len(logo_bytes)).encode()+b'\0'+logo_bytes).hexdigest()=='70f6f62c122b2c98045f5f2a98f5081c0c9ea822'
logo=raster(logo_bytes.decode(),118,118,3)
def caption_rgba(value):
 rgb=value.removeprefix('rgba(').removesuffix(')').split(',');return (*map(int,rgb[:3]),round(255*float(rgb[3])))
def clip(v):return max(0,min(1,v))
def ease(v):return 1-(1-clip(v))**3
def mix(a,b,v):return '#'+''.join(f'{round(int(a[j:j+2],16)*(1-v)+int(b[j:j+2],16)*v):02x}' for j in [1,3,5])
def svg(b):return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">{b}</svg>'
# PROVISIONAL timing: word spans evenly weighted by spoken word length, not acoustic evidence.
REPL={'forty-four and a half million':'44.5 million','twenty-five million':'25 million','forty-five million':'45 million','twenty twenty-six':'2026','terminal two':'Terminal 2','phase two':'Phase Two','december second':'2 December','l and t':'L&T'}
TIM=[]
for i,(s,d) in enumerate(zip(S,D)):
 words=s.split();weights=[max(1,len(w.strip('.,'))**.55)+(.6 if w.endswith(('.',',')) else 0) for w in words];total=sum(weights);time=.12;raw=[];original=[]
 for w,wt in zip(words,weights):
  end=time+(d-.35)*wt/total;original.append((w,time,end));time=end
 j=0
 while j<len(words):
  for k,v in REPL.items():
   n=len(k.split());phrase=' '.join(words[j:j+n]);clean=phrase.rstrip('.,;:!?')
   if clean.lower()==k:raw.append((v+phrase[len(clean):],original[j][1],original[j+n-1][2]));j+=n;break
  else:raw.append(original[j]);j+=1
 groups=[];gg=[]
 for a in raw:
  if gg and (len(gg)>=4 or len(' '.join(v[0] for v in gg+[a]))>26):groups.append(gg);gg=[]
  gg.append(a)
  if a[0].endswith(('.',',',';')):groups.append(gg);gg=[]
 if gg:groups.append(gg)
 TIM.append({'original':original,'groups':groups})
def cue(i,phrase):
 orig=TIM[i]['original'];ww=[w.lower().strip('.,;:!?') for w,_,_ in orig];q=phrase.split();j=next(j for j in range(len(ww)) if ww[j:j+len(q)]==q);return max(0,orig[j][1]-.35)
CUE=[{'plane':cue(0,'expansion')},{'build':cue(1,'expand')},{'baseline':cue(2,'twenty-five million'),'duct':cue(2,'building services'),'data':cue(2,'airport systems')},{'taxi':cue(3,'apron')},{'target':cue(4,'forty-five million')},{'actual':cue(5,'forty-four and a half million')}]

class Frame:
 def __init__(self,i,t,render=True):
  self.i=i;self.t=t;self.render=render;self.theme,self.kicker,self.head,self.bgid=PLAN[i];self.th=TKS['themes'][self.theme];self.bg=self.th['bg'];self.ink=self.th['text'];self.aux=self.th['teal'];self.bounds=[];self.artbounds=[];self.im=Image.new('RGBA',(W,H),self.bg) if render else None;self.dr=ImageDraw.Draw(self.im) if render else None
 def txt(self,s,x,y,size,role='body',color=None,delay=0,typed=True,lane='heading',maxwidth=920):
  if self.t<delay:return
  if lane in ('heading','stat','label'):y+=OFF
  while size>20 and measure(s,role,size)[0][2]-measure(s,role,size)[0][0]>maxwidth:size-=1
  bb,_=measure(s,role,size);shown=s[:max(1,min(len(s),int((self.t-delay)*19)+1))] if typed else s; sb,_=measure(shown,role,size); xx=x-(bb[0]+bb[2])/2;yy=y-(bb[1]+bb[3])/2+ (13*(1-ease((self.t-delay)/.48)) if typed else 0);box=(xx+sb[0],yy+sb[1],xx+sb[2],yy+sb[3]);self.bounds.append((lane,shown,box));
  if self.render:self.dr.text((round(xx),round(yy)),shown,font=font(role,size),fill=color or self.ink,anchor='ls')
 def subject(self,b,box,delay=0,slide=26):
  if self.t<delay:return ''
  q=ease((self.t-delay)/.48);dy=slide*(1-q);x,y,X,Y=box;self.artbounds.append((x,y+dy+OFF,X,Y+dy+OFF));return g(b,0,dy,1,0,.55+.45*q)
 def bgart(self):
  c=mix(self.bg,self.aux,.105); f=mix(self.bg,self.aux,.052); t=self.t; i=self.i; a=[]
  if i==0:
   for j in range(9):
    y=130+j*220;a.append(p(f'M-20 {y}Q370 {y+105} 700 {y+15}T1100 {y-14+8*sin(t+j)}',stroke=c if j%3==0 else f,w=1.7))
  elif i in (1,2,3):
   for j in range(15):
    xx=j*83-85
    a.append(l(xx,0,xx+215*(i-2),1920,f,1.4))
   for j in range(12):
    yy=j*177;a.append(l(0,yy,1080,yy+(i-2)*89,c if j%3==0 else f,1.4))
  else:
   for j in range(9):
    yy=156+j*217;a.append(p(f'M-15 {yy}Q520 {yy+15*sin(t*.4+j)} 1095 {yy-17}',stroke=c if j%3==0 else f,w=2))
   for xx in (160,540,920):a.append(l(xx,200,xx,1510,f,1.3))
  return ''.join(a)
 def hero(self):
  i,t,c=self.i,self.t,CUE[self.i]; a=[]; ac=B['primary'];aux=self.aux; labels=[]
  def add(b,box,delay=0,slide=23):a.append(self.subject(b,box,delay,slide))
  def text(s,y,n,role='body',color=None,delay=0):
   self.txt(s,540,y,n,role,color,delay,False,'label')
  if i==0:
   add(terminal(t,B,540,950,1.03),(142,733,945,1102))
   u=clamp(t/D[0]); pulse=ease((t+.04)/3.1)
   add(aircraft(t,B,286+402*u,1216-23*pulse,.60,72),(194,1109,775,1304))
  elif i==1:
   add(extension(t,B,540,960,1.03,(t-c['build'])/2.55),(157,784,917,1093))
   # The baseline and extension model are schematic, not actual building work in progress.
   if t>=c['build']:
    add(p('M205 1211H875M205 1194v36M875 1194v36',stroke=aux,w=2)+el(205+670*ease((t-c['build'])/2.55),1211,7,7,ac),(196,1189,885,1233),c['build'])
  elif i==2:
   add(services(t,B,540,900,.96,ease((t-c['duct'])/.52),ease((t-c['data'])/.52)),(191,721,892,1014))
   if t>=c['baseline']:
    text('25 million',1213,73,'display',self.ink,c['baseline'])
    text('Phase I annual capacity',1328,31,'body',self.aux,c['baseline'])
  elif i==3:
   # Hold the ramp establishing graphic until the word apron; follow the aircraft as it turns up the stand lane.
   local=max(0,t-c['taxi'])
   add(apron(local,B,540,979,1.07),(143,758,929,1210))
  else:
   bg=mix(self.bg,self.ink,.17)
   delay=c['target'] if i==4 else c['actual']
   q=ease((t-delay)/1.15)
   if i==4:
    upper,lower=25,25+20*q
    topText='25 million';bottomText=f'{round(lower)} million'
    topLabel='Phase I annual capacity';bottomLabel='Phase II annual capacity target'
   else:
    upper,lower=45,44.47*q
    topText='45 million';bottomText='44.5 million' if q>=1 else f'{lower:.1f} million'
    topLabel='Terminal 2 capacity target';bottomLabel='Whole airport actual · FY 2025–26'
   text(topLabel,687,33,'body',self.aux);text(topText,790,81,'display',self.ink)
   add(r(170,884,740,22,bg,11)+r(170,884,740*upper/45,22,aux,11),(168,880,912,910),slide=0)
   if t>=delay:
    text(bottomLabel,1091,33,'body',self.aux,delay)
    text(bottomText,1194,81,'display',ac,delay)
    add(r(170,1288,740,22,bg,11)+r(170,1288,740*lower/45,22,ac,min(11,370*lower/45)),(168,1284,912,1314),delay,slide=0)
  return ''.join(a)
 def cap(self):
  groups=TIM[self.i]['groups'];gg=next((g for g in groups if g[0][1]<=self.t<=g[-1][2]),None)
  if not gg:return
  seen=[v for v in gg if v[1]<=self.t];active=next((v for v in gg if v[1]<=self.t<v[2]),None)
  if not seen:return
  n=CAP['maxSize'];avail=W-2*CAP['gutter']-2*CAP['paddingX']
  while n>CAP['minSize'] and sum(measure(v[0],'body',round(n*CAP['popPeak']))[1] for v in gg)+measure(' ','body',n)[1]*(len(gg)-1)>avail-8:n-=1
  items=[];xx=0
  for v in seen:
   q=clip((self.t-v[1])/CAP['popSeconds']);scale=CAP['popStart']+(CAP['popPeak']-CAP['popStart'])*q/.55 if q<=.55 else CAP['popPeak']-(CAP['popPeak']-CAP['popSettle'])*(q-.55)/.45;size=round(n*scale);bb,adv=measure(v[0],'body',size);items.append((v,xx,size,bb));xx+=adv+measure(' ','body',n)[1]
  mn=min(x+bb[0] for v,x,z,bb in items);mx=max(x+bb[2] for v,x,z,bb in items);off=W/2-(mn+mx)/2;bbs=[measure(v[0],'body',round(n*CAP['popPeak']))[0] for v in gg];base=CAP['top']+CAP['height']/2-(min(bb[1] for bb in bbs)+max(bb[3] for bb in bbs))/2;top=CAP['top']+(CAP['height']-CAP['backingHeight'])/2;back=(off+mn-CAP['paddingX'],top,off+mx+CAP['paddingX'],top+CAP['backingHeight']);assert back[0]>=139 and back[2]<=941 and 1721-back[3]>=40
  if self.render:
   ov=Image.new('RGBA',(W,H));ImageDraw.Draw(ov).rounded_rectangle(back,radius=CAP['radius'],fill=caption_rgba(CAP['background']));self.im.alpha_composite(ov);self.dr=ImageDraw.Draw(self.im)
  prev=None
  for v,x,size,bb in items:
   box=(off+x+bb[0],base+bb[1],off+x+bb[2],base+bb[3]);assert prev is None or box[0]>=prev-1;prev=box[2];self.bounds.append(('caption',v[0],box));
   if self.render:self.dr.text((round(off+x),round(base)),v[0],font=font('body',size),fill=CAP['active'] if v==active else CAP['ink'],anchor='ls')
 def run(self):
  # Build graphics and labels independently, then composite labels on actual native source raster.
  if self.render:self.im=Image.new('RGBA',(W,H));self.dr=ImageDraw.Draw(self.im)
  art=self.hero()
  self.txt(self.kicker,540,242,31,color=self.aux,delay=0,maxwidth=930)
  for j,h in enumerate(self.head):self.txt(h,540,361+j*104,83,'display',delay=j*.18,maxwidth=930)
  if self.render:
   labels=self.im;base=Image.new('RGBA',(W,H),self.bg);base.alpha_composite(raster(svg(self.bgart()),W,H));base.alpha_composite(raster(svg(g(art,0,OFF)),W,H,2));base.alpha_composite(labels);self.im=base;self.dr=ImageDraw.Draw(base);base.alpha_composite(logo,(72,74));self.dr.rounded_rectangle((776,100,1008,166),radius=33,fill=B['ivory'] if self.theme=='midnight' else B['charcoal'])
  self.txt('INFRASTRUCTURE',892,133,29,'topic',B['charcoal'] if self.theme=='midnight' else B['ivory'],typed=False,lane='header',maxwidth=216);self.cap()
  if self.render:
   draw_progress(self.im, PR, self.theme, START, D, START[self.i]+self.t, frame_lead=1/60)
  self.check();return self.im.convert('RGB') if self.render else None
 def check(self):
  for lane,s,b in self.bounds:
   x,y,X,Y=b;assert x>=48 and X<=1032 and y>=0 and Y<=H,(self.i,self.t,lane,s,b)
   if lane=='heading':assert y>=251 and Y<=606,(self.i,self.t,s,b)
   if lane in ('stat','label'):assert y>=615 and Y<1533,(self.i,self.t,s,b)
   if lane=='caption':assert y>=1533 and Y<=1708
  for j,(lane,s,b) in enumerate(self.bounds):
   for lane2,s2,b2 in self.bounds[j+1:]:
    if lane==lane2=='caption':continue
    assert min(b[2],b2[2])-max(b[0],b2[0])<1 or min(b[3],b2[3])-max(b[1],b2[1])<1,(self.i,self.t,s,s2)
  for b in self.artbounds:
   assert b[0]>=48 and b[2]<=1032 and b[1]>=610 and b[3]<1530,(self.i,self.t,'art bounds',b)
   for lane,s,bb in self.bounds:
    if lane not in ('heading','stat','label'):continue
    assert min(b[2],bb[2])-max(b[0],bb[0])<=0 or min(b[3],bb[3])-max(b[1],bb[1])<=0,(self.i,self.t,'art/text',s,b,bb)
def frame(k,render=True):
 t=k/60;i=min(5,bisect.bisect_right(START,t)-1);f=Frame(i,t-START[i],render);return f.run(),f
