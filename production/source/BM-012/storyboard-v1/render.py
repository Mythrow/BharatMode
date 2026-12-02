from pathlib import Path
import math,random,json,hashlib,functools,bisect,io,os
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
from fastsvg import raster
from widgets import *
import numpy as np
P=Path(__file__).parent; TKS=json.loads((P/'tokens.json').read_text()); B=TKS['brand']; CAP=TKS['caption']; PR=TKS['progress']; OFF=TKS['content']['offsetY']; W,H,FPS=1080,1920,60
S=json.loads((P/'script.json').read_text()); D=[7.5,8,7.2,8.4,8.4,10.5]; START=[0]
for d in D:START.append(START[-1]+d)
N=round(START[-1]*60)
PLAN=[('midnight','IIT GUWAHATI',['Waste into','resources'],'organic-stream'),('ivory','BIOCONVERSION',['Nature’s tiny','recyclers'],'substrate-section'),('midnight','VEGETABLE WASTE',['Less waste.','More value.'],'reduction-contours'),('midnight','VEGETABLES + SAWDUST',['Protein from','food waste'],'biomass-microtexture'),('ivory','VEGETABLES + COW DUNG + SAWDUST',['Nutrients in','just days.'],'compost-strata'),('midnight','POTENTIAL AT SCALE',['A circular','food system'],'fields-and-water')]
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
def clip(v):return max(0,min(1,v))
def ease(v):return 1-(1-clip(v))**3
def mix(a,b,v):return '#'+''.join(f'{round(int(a[j:j+2],16)*(1-v)+int(b[j:j+2],16)*v):02x}' for j in [1,3,5])
def svg(b):return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">{b}</svg>'
# PROVISIONAL timing: word spans evenly weighted by spoken word length, not acoustic evidence.
REPL={'ninety-four point one percent':'94.1%','forty-five point five percent':'45.5%','eleven days':'11 days'}
TIM=[]
for i,(s,d) in enumerate(zip(S,D)):
 words=s.split();weights=[max(1,len(w.strip('.,'))**.55)+(.6 if w.endswith(('.',',')) else 0) for w in words];total=sum(weights);time=.12;raw=[];original=[]
 for w,wt in zip(words,weights):
  end=time+(d-.35)*wt/total;original.append((w,time,end));time=end
 j=0
 while j<len(words):
  for k,v in REPL.items():
   n=len(k.split());phrase=' '.join(words[j:j+n]);clean=phrase.rstrip('.,;:!?')
   if clean==k:raw.append((v+phrase[len(clean):],original[j][1],original[j+n-1][2]));j+=n;break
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
CUE=[{'out':cue(0,'two valuable resources')},{'biomass':cue(1,'protein-rich biomass'),'frass':cue(1,'material called frass')},{'stat':cue(2,'ninety-four point one percent')},{'stat':cue(3,'forty-five point five percent'),'dust':cue(3,'adding sawdust')},{'stat':cue(4,'eleven days'),'frass':cue(4,'nutrient-rich residue')},{'landfill':cue(5,'landfill waste'),'farm':cue(5,'chemical fertilisers'),'fish':cue(5,'conventional fish feed')}]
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
  i,t=self.i,self.t; c=mix(self.bg,self.aux,.13);f=mix(self.bg,self.aux,.065);a=[]
  if i==0:
   for j in range(9):
    y=180+j*205;a.append(p(f'M-50 {y}Q240 {y+60} 545 {y-18}T1130 {y+46+12*math.sin(t*.4+j)}','none',f if j%2 else c,2))
  elif i==1:
   for j in range(12):
    y=j*170+36;a.append(p(f'M-50 {y}C300 {y+90+7*math.sin(t+j)} 710 {y-55} 1130 {y+20}','none',c if j%3==0 else f,1.5))
   rng=random.Random(72)
   for j in range(100):a.append(e(rng.uniform(0,W),rng.uniform(0,H),2,2,c))
  elif i==2:
   for j in range(9):
    q=160+j*145;a.append(e(540,995,q,q*.73,'none',c if j%2 else f,2))
  elif i==3:
   for j in range(11):
    for k in range(19):
     x=j*106;y=k*107;rr=3+1.1*math.sin(t*1.8+j+k);a.append(e(x,y,rr,rr,c))
   for j in range(-4,10):a.append(p(f'M{j*160} 0L{j*160+460} 1920','none',f,1.5))
  elif i==4:
   for j in range(15):
    y=90+j*132;a.append(p(f'M-20 {y}Q230 {y-35} 560 {y+40}T1100 {y-12+10*math.sin(t+j)}','none',c if j%3==0 else f,2))
  else:
   for j in range(-5,9):
    x=j*200;a.append(p(f'M540 540Q{x} 1300 {x+200} 1950','none',f,2))
   for j in range(10):
    y=j*190;a.append(p(f'M-20 {y}Q540 {y+30+12*math.sin(t*.6+j)} 1100 {y}','none',c,2))
  return ''.join(a)
 def hero(self):
  i,t,c=self.i,self.t,CUE[self.i];a=[];ac=B['primary'];aux=self.aux
  def add(b,box,delay=0):a.append(self.subject(b,box,delay))
  if i==0:
   # Visible opening tray; larval peristalsis is independent of directional entrance.
   add(tray(t,540,770,1.62), (192,560,888,950))
   q=ease((t-c['out'])/.65);lx=540-258*q;ls=1.86-.54*q
   add(larva(t,lx,1150,ls,-12),(max(55,lx-150*ls),1030,min(1020,lx+150*ls),1270),.55)
   if t>=c['out']:
    add(arrow(540,960,330,1030,aux)+arrow(540,960,750,1030,aux),(310,956,770,1040),c['out'])
    add(pile(t,795,1158,1.05,'frass'),(630,1090,970,1255),c['out'])
    self.txt('Larval biomass',282,1343,36,color=aux,delay=c['out']+.2,lane='label',maxwidth=410)
    self.txt('Frass',795,1343,36,color=aux,delay=c['out']+.2,lane='label',maxwidth=380)
  elif i==1:
   add(tray(t,540,1140,1.7,'veg',1,True),(178,945,902,1325))
   # Close up uses same larva geometry. Macro magnification schematic; actual scale not implied.
   add(larva(t,540,760,2.65,-7),(155,610,915,912))
   if t>=c['frass']:
    # emphasize the substrate in tray without a redundant callout.
    add(pile(t,540,1390,.62,'frass'),(440,1350,640,1430),c['frass'],)
  elif i==2:
   add(tray(t,540,795,1.66,'veg',1,True),(188,580,892,980))
   if t>=c['stat']:
    q=ease((t-c['stat'])/.78);value=94.1*q
    self.txt(f'{value:.1f}%',540,1090,142,'display',ac,c['stat'],False,'stat')
    add(r(150,1240,780,38,mix(self.bg,self.ink,.19),19)+r(150,1240,780*value/100,38,ac,min(19,390*value/100)),(150,1240,930,1278),c['stat'])
    self.txt('Waste reduction',540,1360,41,color=aux,delay=c['stat']+.15,lane='label')
  elif i==3:
   add(pile(t,302,687,1.04,'veg')+pile(t,779,687,.96,'dust'),(130,550,955,810))
   add(larva(t,540,916,2.3,-5),(218,790,865,1040),c['dust'])
   if t>=c['stat']:
    q=ease((t-c['stat'])/.78);value=45.5*q
    self.txt(f'{value:.1f}%',540,1135,132,'display',ac,c['stat'],False,'stat')
    add(r(150,1250,780,38,mix(self.bg,self.ink,.19),19)+r(150,1250,780*value/100,38,ac,min(19,390*value/100)),(150,1250,930,1288),c['stat'])
    self.txt('Crude protein in larvae',540,1370,37,color=aux,delay=c['stat']+.15,lane='label')
  elif i==4:
   add(pile(t,220,675,.72,'veg')+pile(t,540,675,.72,'dung')+pile(t,860,675,.72,'dust'),(95,550,983,760))
   add(tray(t,540,905,1.48,'frass',1,True),(225,740,855,1068))
   if t>=c['stat']:
    q=ease((t-c['stat'])/.72);self.txt(f'{round(11*q)} days',540,1190,106,'display',B['graphite'],c['stat'],False,'stat')
   if t>=c['frass']:add(pile(t,540,1380,.78,'frass'),(420,1320,660,1440),c['frass'])
  else:
   # Potential resource pathways, no implied numerical substitution rate.
   add(tray(t,540,730,1.25,'veg',1,True),(265,570,815,885))
   if t>=c['farm']:
    add(arrow(540,875,331,925,aux),(310,870,550,935),c['farm'])
    add(seedling(t,288,1195,1.30),(139,952,437,1320),c['farm']);self.txt('Soil nutrients',288,1394,38,color=aux,delay=c['farm']+.3,lane='label',maxwidth=410)
   if t>=c['fish']:
    add(arrow(540,875,780,978,aux),(530,870,800,990),c['fish'])
    body=p('M592 1072Q772 997 958 1072L958 1208Q774 1270 592 1208Z','#1E555F','#42888B',3)+e(775,1072,183,50,'#408A94','#70D3CC',2)
    for j,(X,Y,Z) in enumerate([(735,1130,.57),(841,1185,.46),(800,1094,.40)]):body+=fish(t+j*.5,X+14*math.sin(t*1.8+j),Y,Z)
    add(body,(576,1010,977,1270),c['fish']);self.txt('Fish feed',785,1394,38,color=aux,delay=c['fish']+.3,lane='label',maxwidth=410)
  return ''.join(a)
 def cap(self):
  groups=TIM[self.i]['groups'];gg=next((g for g in groups if g[0][1]<=self.t<=g[-1][2]),None)
  if not gg:return
  seen=[v for v in gg if v[1]<=self.t];active=next((v for v in gg if v[1]<=self.t<v[2]),None)
  if not seen:return
  n=CAP['maxSize'];avail=W-2*CAP['gutter']-2*CAP['paddingX']
  while n>CAP['minSize'] and sum(measure(v[0],'body',round(n*1.12))[1] for v in gg)+measure(' ','body',n)[1]*(len(gg)-1)>avail-8:n-=1
  items=[];xx=0
  for v in seen:
   q=clip((self.t-v[1])/.2);scale=.6+(.52*q/.55) if q<=.55 else 1.12-.12*(q-.55)/.45;size=round(n*scale);bb,adv=measure(v[0],'body',size);items.append((v,xx,size,bb));xx+=adv+measure(' ','body',n)[1]
  mn=min(x+bb[0] for v,x,z,bb in items);mx=max(x+bb[2] for v,x,z,bb in items);off=W/2-(mn+mx)/2;bbs=[measure(v[0],'body',round(n*1.12))[0] for v in gg];base=CAP['top']+CAP['height']/2-(min(bb[1] for bb in bbs)+max(bb[3] for bb in bbs))/2;top=CAP['top']+(CAP['height']-CAP['backingHeight'])/2;back=(off+mn-24,top,off+mx+24,top+CAP['backingHeight']);assert back[0]>=139 and back[2]<=941 and 1721-back[3]>=40
  if self.render:
   ov=Image.new('RGBA',(W,H));ImageDraw.Draw(ov).rounded_rectangle(back,radius=24,fill=(11,16,24,191));self.im.alpha_composite(ov);self.dr=ImageDraw.Draw(self.im)
  prev=None
  for v,x,size,bb in items:
   box=(off+x+bb[0],base+bb[1],off+x+bb[2],base+bb[3]);assert prev is None or box[0]>=prev-1;prev=box[2];self.bounds.append(('caption',v[0],box));
   if self.render:self.dr.text((round(off+x),round(base)),v[0],font=font('body',size),fill=B['primary'] if v==active else B['ivory'],anchor='ls')
 def run(self):
  # Build graphics and labels independently, then composite labels on actual native source raster.
  if self.render:self.im=Image.new('RGBA',(W,H));self.dr=ImageDraw.Draw(self.im)
  art=self.hero()
  self.txt(self.kicker,540,229,31,color=self.aux,delay=0,maxwidth=930)
  for j,h in enumerate(self.head):self.txt(h,540,345+j*104,83,'display',delay=j*.18,maxwidth=930)
  if self.render:
   labels=self.im;base=Image.new('RGBA',(W,H),self.bg);base.alpha_composite(raster(svg(self.bgart()),W,H));base.alpha_composite(raster(svg(g(art,0,OFF)),W,H,2));base.alpha_composite(labels);self.im=base;self.dr=ImageDraw.Draw(base);base.alpha_composite(logo,(72,74));self.dr.rounded_rectangle((776,100,1008,166),radius=33,fill=B['ivory'] if self.theme=='midnight' else B['charcoal'])
  self.txt('SCIENCE',892,133,29,'topic',B['charcoal'] if self.theme=='midnight' else B['ivory'],typed=False,lane='header',maxwidth=216);self.cap()
  if self.render:
   w=(W-168-14*5)/6;global_t=START[self.i]+self.t
   for j,d in enumerate(D):
    x=84+j*(w+14);y=1721;self.dr.rounded_rectangle((round(x),y,round(x+w),y+13),radius=6,fill=mix(self.bg,self.ink,.23));q=clip((global_t-START[j]+1/60)/d)
    if q>0:self.dr.rounded_rectangle((round(x),y,round(x+w*q),y+13),radius=min(6,w*q/2),fill=B['primary'] if self.theme=='midnight' else B['teal'])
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
