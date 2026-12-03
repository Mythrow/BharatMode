"""Bharat Mode BM-015 native frame renderer and 5 s storyboard export."""
import base64,bisect,functools,hashlib,html,json,math,os,re
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
from fastsvg import raster
from progress_style import draw_progress
P=Path(__file__).resolve().parent; W,H,FPS=1080,1920,60
K=json.loads((P/'tokens.json').read_text()); B=K['brand']; SC=json.loads((P/'script-v2.json').read_text()); assert SC['scriptApproved']
D=[9,12.5,12,10.5,10]; START=[0,9,21.5,33.5,44]; T=54
THEMES=['midnight','ivory','midnight','midnight','ivory']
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
  assert 0<=k<T*FPS
  self.seconds=k/FPS; self.i=bisect.bisect_right(START,self.seconds)-1; self.t=self.seconds-START[self.i]
  self.theme=THEMES[self.i]; th=K['themes'][self.theme]
  self.bg,self.fg,self.teal,self.muted=map(th.get,['bg','text','teal','muted']);self.ac=th['accentText'];self.bounds=[]
  self.im=Image.new('RGBA',(W,H),self.bg);self.d=ImageDraw.Draw(self.im)
 @property
 def dark(self):return self.theme=='midnight'
 def label(self,s,x,y,n,role='body',ink=None,delay=0,typed=False,maxw=898):
  assert all(ord(c) in CM[role] for c in s),s
  if self.t<delay: return
  f=font(role,n);b=f.getbbox(s,anchor='ls')
  while b[2]-b[0]>maxw:
   n-=1;f=font(role,n);b=f.getbbox(s,anchor='ls')
  if typed:
   shown=s[:min(len(s),int((self.t-delay)*19)+1)]
  else:shown=s
  px=round(x-(b[0]+b[2])/2);py=round(y-(b[1]+b[3])/2);bb=f.getbbox(shown,anchor='ls')
  box=(px+bb[0],py+bb[1],px+bb[2],py+bb[3])
  assert 48<=box[0]<box[2]<=1032 and 56<=box[1]<box[3]<=1681,(self.i,s,box)
  for old,ob in self.bounds:
   assert not(min(ob[2],box[2])>max(ob[0],box[0]) and min(ob[3],box[3])>max(ob[1],box[1])),(self.i,s,old,box,ob)
  self.bounds.append((s,box));self.d.text((px,py),shown,font=f,anchor='ls',fill=ink or self.fg)
 def line(self,xy,ink,w=3):self.d.line(xy,fill=ink,width=w,joint='curve')
 def dot(self,x,y,r,ink):self.d.ellipse((x-r,y-r,x+r,y+r),fill=ink)
 def pill(self,box,ink,r=10):self.d.rounded_rectangle(box,radius=r,fill=ink)
 def background(self):
  c=mix(self.bg,self.teal,.085);dim=mix(self.bg,self.teal,.035)
  for j in range(12):
   y=238+j*140
   for i in range(8):
    x=68+i*134
    self.dot(x,y,2,c if (i+j)%3==0 else dim)
 def chrome(self):
  if self.seconds>0.03:
   u=spring((self.seconds-.035)/.38); off=round(172*(1-u))
   self.im.alpha_composite(logo,(72-off,74))
   w=max(1,round(335*u));right=min(1079,1008+off);left=max(0,right-w)
   if right>left:self.pill((left,100,right,166),B['ivory'] if self.dark else B['charcoal'],33)
   if self.seconds>.40:
    name='HUMAN DEVELOPMENT'; shown=name[:1+int((self.seconds-.40)*36)]
    # Centered inside the settled capsule; no cursor.
    f=font('topic',26); self.d.text((841,133),shown,font=f,anchor='mm',fill=B['charcoal'] if self.dark else B['ivory'])
  if self.seconds>.15:
   u=spring((self.seconds-.15)/.31); dy=round(65*(1-u))
   track=Image.new('RGBA',self.im.size)
   draw_progress(track,K['progress'],self.theme,START,D,self.seconds,frame_lead=1/FPS)
   self.im.alpha_composite(track,(0,dy))
 def headings(self):
  k,a,b=HEAD[self.i]; self.label(k,540,306,32,ink=self.teal,delay=.23,typed=True)
  self.label(a,540,407,86,'display',delay=.45,typed=True)
  self.label(b,540,510,86,'display',delay=.74,typed=True)
 def scaled(self,primary,lab,tail=None):
  if self.t<1.45:return
  self.label(primary,540,830,154,'display',ink=B['primary'] if self.dark else self.fg,delay=1.45)
  self.label(lab,540,1000,39,ink=self.teal,delay=1.75,typed=True)
  if tail:self.label(tail,540,1296,36,ink=self.muted,delay=2.25,typed=True)
 def opening(self):
  self.scaled(f'{.7*ease((self.t-1.45)/1.35):.3f}','HIGH HUMAN DEVELOPMENT','INDIA · 2025 DATA')
  if self.t<2.1:return
  x0,x1,y=133,947,1144; x=x0+(x1-x0)*.7; y2=y+21
  self.pill((x0,y,x1,y2),mix(self.bg,self.fg,.19),10)
  self.pill((x0,y,x0+(x-x0)*ease((self.t-2.1)/1.4),y2),B['primary'],10)
  self.line([(x,y-26),(x,y2+25)],self.fg,4);self.dot(x,y+10,10,self.fg)
  self.label('0',x0,1209,28,ink=self.muted); self.label('1',x1,1209,28,ink=self.muted)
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
   if x<=available:self.dot(x,y,12 if j in (0,5) else 6,B['primary'] if j in (0,5) else self.teal)
  if len(path):self.label('0.632',200,Y(.632)+52,39,'display',delay=.95)
  if q>=1:self.label('0.700',932,Y(.7)+66,45,'display',maxw=172)
  self.label('Selected UNDP data points',540,1390,29,ink=self.muted)
 def components(self):
  for j,(x,l) in enumerate(((236,'Health'),(540,'Education'),(844,'Income'))):
   if self.t<1.30+j*.22:continue
   y=781; self.d.ellipse((x-74,y-74,x+74,y+74),outline=self.teal,width=5)
   if j==0:
    self.line([(x-35,y),(x-12,y),(x-2,y-23),(x+11,y+25),(x+23,y),(x+41,y)],self.fg,7)
   if j==1:
    self.line([(x,y+28),(x-42,y+13),(x-42,y-28),(x,y-12),(x+42,y-28),(x+42,y+13),(x,y+28),(x,y-12)],self.fg,6)
   if j==2:
    for k,z in enumerate((23,38,55)):self.pill((x-39+k*28,y+28-z,x-25+k*28,y+28),self.fg,5)
   self.label(l,x,912,39,delay=1.36+j*.22,typed=True,maxw=276)
  if self.t>=4:
   self.label('LIFE EXPECTANCY AT BIRTH',540,1090,34,ink=self.teal,delay=4,typed=True)
   self.label('69.3',290,1213,88,'display',delay=4.65)
   self.label('2015',290,1323,38,ink=self.muted,delay=4.65)
   if self.t>=6.25:
    self.line([(476,1213),(604,1213),(584,1193)],B['primary'],6);self.line([(604,1213),(584,1233)],B['primary'],6)
    self.label('72.5',790,1213,88,'display',ink=B['primary'])
    self.label('2025',790,1323,38,ink=self.muted)
    self.label('years',540,1418,33,ink=self.muted)
 def rank(self):
  self.scaled('0.700','UNDP HIGH CATEGORY CUTOFF')
  if self.t>=2.7:
   self.line([(220,1100),(860,1100)],mix(self.bg,self.fg,.25),3)
   self.label('127th of 193',540,1206,64,'display')
   self.label('Rank unchanged from 2024',540,1325,39,ink=self.teal,delay=3,typed=True)
 def closing(self):
  if self.t<1.15:return
  x0,x1,y=160,920,1060; x=lambda a:x0+(x1-x0)*a
  self.label('NEXT UNDP CATEGORY',540,688,34,ink=self.teal,typed=True)
  self.label('0.800',540,837,151,'display')
  self.label('VERY HIGH HUMAN DEVELOPMENT',540,962,35,ink=self.teal,delay=1.55,typed=True)
  self.pill((x0,y,x1,y+18),mix(self.bg,self.fg,.18),9)
  self.pill((x0,y,x(.70),y+18),self.teal,9)
  self.line([(x(.8),y-25),(x(.8),y+43)],self.fg,4)
  self.dot(x(.7),y+9,10,self.teal)
  self.label('0',x0,y+66,26,ink=self.muted);self.label('1',x1,y+66,26,ink=self.muted)
  self.label('India in 2025: 0.700',540,1223,46,'display',delay=3.05)
  self.label('0.800 is a threshold, not a forecast',540,1310,31,ink=self.muted,delay=3.45,typed=True)
 def captions(self):
  group=next((g for g in CUES[self.i] if g[0][1]<=self.t<g[-1][2]),None)
  if not group:return
  ns=56; f=font('body',ns)
  full=' '.join(z[0] for z in group)
  assert all(ord(c) in CM['body'] for c in full),full
  while f.getlength(full)>740:ns-=1;f=font('body',ns)
  width=f.getlength(full)
  overlay=Image.new('RGBA',self.im.size); ImageDraw.Draw(overlay).rounded_rectangle((int(540-width/2)-24,1555,int(540+width/2)+24,1667),radius=24,fill=(11,16,24,192));self.im.alpha_composite(overlay)
  x=540-width/2
  for v,t0,t1 in group:
   w=f.getlength(v+' ')
   if self.t>=t0:
    q=clamp((self.t-t0)/.2); scale=.60+.52*q/.55 if q<.55 else 1.12-.12*(q-.55)/.45
    f1=font('body',max(12,round(ns*scale))); self.d.text((x+w/2,1610),v,font=f1,anchor='mm',fill=B['primary'] if self.t<t1 else B['ivory'])
   x+=w
 def render(self):
  self.background()
  if self.seconds>0:
   self.headings()
   (self.opening,self.chart,self.components,self.rank,self.closing)[self.i]()
   self.chrome();self.captions()
  return self.im.convert('RGB')
def main():
 out=P/'out';out.mkdir(exist_ok=True)
 grid=list(range(0,T,5)); tested=set(grid)
 for start in START:
  tested.update(x/60 for x in range(round(start*60),min(round(start*60)+85,T*60),5))
 tested.update(x/2 for x in range(T*2))
 for t in sorted(tested): Frame(round(t*60)).render()
 files=[];cards=[]
 for t in grid:
  k=t*FPS; f=Frame(k); p=out/f'BM-015-{t:02d}s.png'; f.render().save(p,optimize=True); files.append(p)
  cards.append(dict(time=t,frame=k,scene=f.i+1,file=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
 sheet=Image.new('RGB',(1500,1530),'#161c25');d=ImageDraw.Draw(sheet)
 d.text((30,22),'BM-015   /   HUMAN DEVELOPMENT',font=font('display',36),fill=B['ivory'])
 d.text((32,79),'NATIVE FRAMES EVERY 5 SECONDS  ·  PROVISIONAL TIMING  ·  NO AUDIO',font=font('body',21),fill=B['tealOnDark'])
 for j,p in enumerate(files):
  col,row=j%4,j//4;x=26+col*365;y=125+row*463
  with Image.open(p) as im:
   assert im.size==(1080,1920); thumb=im.resize((234,416),Image.Resampling.LANCZOS);sheet.paste(thumb,(x+55,y+29))
  d.text((x+55,y),f'0:{grid[j]:02}    /    SCENE {cards[j]["scene"]}',font=font('body',19),fill=B['ivory'])
 sheet.save(out/'BM-015-storyboard-every-5-seconds.jpg',quality=92)
 sections=[]
 for p,c in zip(files,cards):
  uri='data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode()
  sections.append(f'<figure><figcaption>0:{c["time"]:02} · Scene {c["scene"]}</figcaption><a href="{uri}" download="{p.name}"><img src="{uri}" width="1080" height="1920" alt="Frame at {c["time"]} seconds"></a></figure>')
 (out/'BM-015-storyboard.html').write_text('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>BM-015 Storyboard V1</title><style>body{background:#161c25;color:#fff7eb;margin:0;padding:24px;font:16px system-ui}h1{margin-bottom:4px}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(215px,1fr));gap:20px}figure{margin:0}figcaption{padding:12px 0}img{display:block;width:100%;height:auto;border-radius:6px}</style><h1>BM-015 · Storyboard V1</h1><p>Native frames every five seconds. Click to save a full-resolution still. Timing and captions are provisional; no audio.</p><main>'+''.join(sections)+'</main>',encoding='utf8')
 manifest={'productionCode':'BM-015','revision':'V1','scriptRevision':'V2','approved':False,'width':W,'height':H,'fps':FPS,'provisionalDurationSeconds':T,'intervalSeconds':5,'frames':cards,'sceneStartsSeconds':START,'noAudio':True,'sampledLayoutChecks':len(tested),'fontSha256':{k:v[3] for k,v in FILES.items()},'hdiValues':PTS}
 (P/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
if __name__=='__main__':main()
