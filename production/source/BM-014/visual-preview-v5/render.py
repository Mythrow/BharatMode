from pathlib import Path
import math,random,json,hashlib,functools,bisect,io,os
from PIL import Image,ImageDraw,ImageFont,ImageColor
from fontTools.ttLib import TTFont
from fastsvg import raster
from art import *
from progress_style import draw_progress
import numpy as np
P=Path(__file__).parent; TKS=json.loads((P/'tokens.json').read_text()); B=TKS['brand']; CAP=TKS['caption']; PR=TKS['progress']; OFF=TKS['content']['offsetY']; W,H,FPS=1080,1920,60
S=[v['narration'] for v in json.loads((P.parent/'script-v1.json').read_text())['scenes']]; D=[9.5,6.5,11,7.5,10.5]; START=[0]
for d in D:START.append(START[-1]+d)
N=round(START[-1]*60)
PLAN=[
 ('midnight','INDIA · 2010–2026',['AIDS-related','deaths'],'mortality'),
 ('midnight','INDIA · 2010–2026',['New HIV','infections'],'incidence'),
 ('ivory','ANNUAL HIV TESTS',['Testing','expanded'],'testing'),
 ('midnight','HIV CARE',['From testing','to treatment'],'care'),
 ('midnight','UNAIDS CARE TARGETS',['Two gaps','remain'],'targets')]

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
REPL={'eighty-nine point one percent':'89.1%','sixty point six percent':'60.6%','twenty twenty-six':'2026','twenty ten':'2010','twenty-seven million':'27 million','sixty-four million':'64 million'}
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
CUE=[{'change':cue(0,'eighty-nine point one percent')},{'change':cue(1,'sixty point six percent')},
{'first':cue(2,'twenty-seven million'),'second':cue(2,'sixty-four million')},
{'testing':cue(3,'testing'),'treatment':cue(3,'staying on treatment')},
{'suppressed':cue(4,'viral suppression'),'diagnosis':cue(4,'diagnosis'),'treatment':cue(4,'treatment coverage')}]

OPEN={'header':.035,'header_duration':.32,'chapter':.15,'chapter_duration':.26,
 'kicker':.09,'first_line':.15,'second_line':.32,'estimate_scope':.44,
 'baseline_label':.53,'baseline_rail':.64,'baseline_fill_duration':1.25}
PILL=(748,100,1008,166); PILL_X=(PILL[0]+PILL[2])/2
class Frame:
 def __init__(self,i,t,render=True):
  self.i=i;self.t=t;self.render=render;self.theme,self.kicker,self.head,self.bgid=PLAN[i];self.th=TKS['themes'][self.theme];self.bg=self.th['bg'];self.ink=self.th['text'];self.aux=self.th['teal'];self.bounds=[];self.artbounds=[];self.im=Image.new('RGBA',(W,H),self.bg) if render else None;self.dr=ImageDraw.Draw(self.im) if render else None
 def txt(self,s,x,y,size,role='body',color=None,delay=0,typed=True,lane='heading',maxwidth=920,entrance=None):
  if self.t<delay:return
  if lane in ('heading','stat','label'):y+=OFF
  while size>20 and measure(s,role,size)[0][2]-measure(s,role,size)[0][0]>maxwidth:size-=1
  bb,_=measure(s,role,size);shown=s[:max(1,min(len(s),int((self.t-delay)*19)+1))] if typed else s
  sb,_=measure(shown,role,size)
  if entrance is None and lane in ('label','stat'):entrance='support'
  if entrance=='opening':
   u=ease((self.t-delay)/.34);dy=13*(1-u);opacity=u
  elif entrance=='lead':
   u=ease((self.t-delay)/.48);dy=13*(1-u);opacity=1
  elif entrance=='support':
   u=ease((self.t-delay)/.38);dy=9*(1-u);opacity=.26+.74*u
  else:
   dy=13*(1-ease((self.t-delay)/.48)) if typed else 0;opacity=1
  xx=x-(bb[0]+bb[2])/2;yy=y-(bb[1]+bb[3])/2+dy
  box=(xx+sb[0],yy+sb[1],xx+sb[2],yy+sb[3]);self.bounds.append((lane,shown,box))
  if self.render:
   fill=color or self.ink
   if opacity<1:fill=(*ImageColor.getrgb(fill),round(255*opacity))
   self.dr.text((round(xx),round(yy)),shown,font=font(role,size),fill=fill,anchor='ls')
 def subject(self,b,box,delay=0,slide=26,initial_opacity=.55):
  if self.t<delay:return ''
  q=ease((self.t-delay)/.48);dy=slide*(1-q);x,y,X,Y=box;self.artbounds.append((x,y+dy+OFF,X,Y+dy+OFF));return g(b,0,dy,1,0,initial_opacity+(1-initial_opacity)*q)
 def bgart(self):
  t=self.t;i=self.i;c=mix(self.bg,self.aux,.10);f=mix(self.bg,self.aux,.047)
  if i in (0,1):return ''.join(p(f'M-12 {160+j*222}Q270 {220+j*222} 520 {160+j*222}T1092 {158+j*222+8*sin(t*.75+j)}',stroke=c if j%3==0 else f,w=2) for j in range(8))
  if i==2:return ''.join(l(x,0,x-90,H,f,1.5) for x in range(25,1150,90))+''.join(l(0,y,W,y,c,1.5) for y in range(178,1770,185))
  if i==3:return ''.join(el(72+x*117,242+y*118,2.4,2.4,c if (x+y)%3==0 else f) for x in range(9) for y in range(13))
  return ''.join(p(f'M-12 {225+j*194}H1095',stroke=c if j%3==0 else f,w=1.6) for j in range(8))
 def hero(self):
  i,t,c=self.i,self.t,CUE[self.i];a=[];ac=B['primary'];aux=self.aux
  def add(svg,box,delay=0,slide=0,initial_opacity=.55):a.append(self.subject(svg,box,delay,slide,initial_opacity))
  def text(s,x,y,n,role='body',color=None,delay=0,lane='label',width=885,entrance=None):self.txt(s,x,y,n,role,color,delay,False,lane,width,entrance)
  track=mix(self.bg,self.ink,.17)
  def bar(x,y,w,frac,h=23,col=ac):return r(x,y,w,h,track,h/2)+r(x,y,w*clip(frac),h,col,h/2)
  if i in (0,1):
   change=[89.1,60.6][i];delay=c['change'];q=ease((t-delay)/1.7)
   opening=i==0
   text('ESTIMATED ANNUAL TOTALS',540,660,33,color=self.aux,delay=OPEN['estimate_scope'] if opening else 0,entrance='opening' if opening else None)
   # Fixed reference extent; animated fill is a reveal, not a change in the 2010 data.
   rail=OPEN['baseline_rail'] if opening else 0
   u=clip((t-rail)/OPEN['baseline_fill_duration']);baseline=u*u*(3-2*u)
   add(bar(164,815,752,baseline,col=aux),(160,813,919,841),rail,15,0 if opening else .55)
   text('2010 baseline',540,766,40,delay=OPEN['baseline_label'] if opening else 0,entrance='opening' if opening else None)
   if t>=delay:
    add(bar(164,1019,752,1-change*q/100,col=ac),(160,1017,919,1046),delay)
    text('2026 estimate',540,967,40,delay=delay)
    text(f'−{change*q:.1f}%',540,1235,120,'display',ac,delay,'stat')
  elif i==2:
   keys=('first','second'); values=(26.7,63.9); dates=('FY 2014–15','FY 2025–26');xs=(284,796)
   for j,(k,v,x) in enumerate(zip(keys,values,xs)):
    add(r(x-112,794,224,370,track,15),(x-114,792,x+114,1166))
    if t>=c[k]:
     q=ease((t-c[k])/1.2);h=370*v*q/70
     add(r(x-112,1164-h,224,h,(aux,ac)[j],13),(x-114,1164-h-2,x+114,1166),c[k])
     text(f'{v*q:.1f}M',x,694,77,'display',self.ink,c[k],'stat',390)
    text(dates[j],x,1257,43,width=390)
   add(l(140,1168,940,1168,self.ink,3),(137,1166,943,1171))
  elif i==3:
   add(care(t,self.th,B),(181,810,918,1070),slide=23)
   for j,(lab,x) in enumerate(zip(('Test','Know your status','Treatment'),(239,540,844))):
    text(lab,x,1200,33,color=(self.ink,self.ink,aux)[j],delay=(0,0,c['treatment'])[j],width=292)
  else:
   x=167;w=746;tick=x+w*.95
   text('95% TARGET',826,651,33,color=self.aux,delay=.10)
   for j,(lab,key,v) in enumerate((('Know their HIV status','diagnosis',94.3),('On treatment · of those diagnosed','treatment',91.5),('Suppressed · of those on treatment','suppressed',96.4))):
    y=755+j*239;delay=c[key];q=ease((t-delay)/.7);row_start=.14+j*.23
    add(bar(x,y+92,w,v*q/100,col=aux if v>=95 else ac)+l(tick,y+79,tick,y+128,self.ink,3),(x-3,y+77,x+w+3,y+131),row_start,26,.12)
    text(lab,540,y-26,36,delay=row_start,width=780)
    if t>=delay:text(f'{v*q:.1f}%',540,y+34,57,'display',aux if v>=95 else ac,delay,'stat')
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
  if self.i==0:
   # Start from the background alone; reveal complete text units with independent eases.
   self.txt(self.kicker,540,242,31,color=self.aux,delay=OPEN['kicker'],typed=False,maxwidth=930,entrance='opening')
   self.txt(self.head[0],540,361,83,'display',delay=OPEN['first_line'],typed=False,maxwidth=930,entrance='opening')
   self.txt(self.head[1],540,465,83,'display',delay=OPEN['second_line'],typed=False,maxwidth=930,entrance='opening')
  else:
   self.txt(self.kicker,540,242,31,color=self.aux,delay=0,maxwidth=930)
   for j,h in enumerate(self.head):self.txt(h,540,361+j*104,83,'display',delay=j*.18,maxwidth=930)
  leading=self.i==0
  hdr=ease((self.t-OPEN['header'])/OPEN['header_duration']) if leading else 1
  prg=ease((self.t-OPEN['chapter'])/OPEN['chapter_duration']) if leading else 1
  if self.render:
   labels=self.im;base=Image.new('RGBA',(W,H),self.bg);base.alpha_composite(raster(svg(self.bgart()),W,H))
   if art:base.alpha_composite(raster(svg(g(art,0,OFF)),W,H,2))
   base.alpha_composite(labels);self.im=base;self.dr=ImageDraw.Draw(base)
   if 0<hdr<1:
    overlay=Image.new('RGBA',(W,H));self.dr=ImageDraw.Draw(overlay)
    overlay.alpha_composite(logo,(72,74))
    self.dr.rounded_rectangle(PILL,radius=33,fill=B['ivory'] if self.theme=='midnight' else B['charcoal'])
   elif hdr==1:
    base.alpha_composite(logo,(72,74));self.dr.rounded_rectangle(PILL,radius=33,fill=B['ivory'] if self.theme=='midnight' else B['charcoal'])
  if hdr>0:
   self.txt('PUBLIC HEALTH',PILL_X,133,29,'topic',B['charcoal'] if self.theme=='midnight' else B['ivory'],typed=False,lane='header',maxwidth=216)
  if self.render and 0<hdr<1:
   overlay.putalpha(overlay.getchannel('A').point(lambda x:round(x*hdr)))
   base.alpha_composite(overlay);self.dr=ImageDraw.Draw(base)
  self.cap()
  if self.render and prg>0:
   if prg<1:
    track=Image.new('RGBA',(W,H))
    draw_progress(track, PR, self.theme, START, D, START[self.i]+self.t, frame_lead=1/60)
    track.putalpha(track.getchannel('A').point(lambda x:round(x*prg)))
    self.im.alpha_composite(track)
   else:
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
 t=k/60;i=min(len(D)-1,bisect.bisect_right(START,t)-1);f=Frame(i,t-START[i],render);return f.run(),f
