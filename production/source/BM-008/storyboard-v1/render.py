from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math,json,random,io,base64,functools,re,zipfile
import cairosvg
P=Path(__file__).parent; W,H=1080,1920
IV='#FFF7EB'; DK='#0B1018'; INK='#283039'; TEAL='#117A7A'; OR='#E8752E'; MINT='#70D3CC'; BROWN='#A63F17'
S=json.loads((P/'script.json').read_text()); D=[10,8,9,8,8,10]; B=[0]
for v in D:B.append(B[-1]+v)
SC=[('midnight','RAILWAY MILESTONE',['Sikkim’s first','railway link'],'mountain-cutaway'),('ivory','HIMALAYAN ENGINEERING',['Through the','mountains'],'topographic-profile'),('midnight','FINAL BREAKTHROUGH',['The longest','tunnel'],'excavation-section'),('saffron','PROJECT INVESTMENT',['Building at','a massive scale'],'industrial-works'),('ivory','CONNECTING SIKKIM',['From Sivok','to Rangpo'],'railway-chainage'),('ivory','THE ROAD AHEAD',['Closer to','connection'],'valley-bridge')]
@functools.lru_cache(None)
def font(n,w='Bold'):return ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-'+w+'.otf',n)
def clamp(x):return max(0,min(1,x))
def ease(x):return 1-(1-clamp(x))**3
def col(a,b,t):
 a=tuple(bytes.fromhex(a[1:]));b=tuple(bytes.fromhex(b[1:]));return '#%02x%02x%02x'%tuple(round(x+(y-x)*clamp(t)) for x,y in zip(a,b))
def pts(xs):return [(round(x),round(y)) for x,y in xs]
logo=Image.open(io.BytesIO(cairosvg.svg2png(url=str(P/'avatar.svg'),output_width=118,output_height=118))).convert('RGBA')
class Frame:
 def __init__(self,i,t):
  self.i=i;self.t=t;self.theme,k,h,_=SC[i];self.bg=DK if self.theme=='midnight' else OR if self.theme=='saffron' else IV;self.fg=IV if self.theme=='midnight' else INK;self.ac=MINT if self.theme=='midnight' else DK if self.theme=='saffron' else BROWN;self.im=Image.new('RGB',(W,H),self.bg);self.d=ImageDraw.Draw(self.im);self.bounds=[]
 def text(self,s,x,y,n,fill=None,align='center',w='Bold',delay=0,type=True):
  if self.t<delay:return
  f=font(n,w);shown=s[:min(len(s),max(1,int((self.t-delay)*20)+1))] if type else s
  b=self.d.textbbox((0,0),s,font=f);ww=b[2]-b[0];hh=b[3]-b[1];xx=x-ww/2 if align=='center' else x if align=='left' else x-ww
  yy=y-hh/2+12*(1-ease((self.t-delay)/.48));self.d.text((round(xx-b[0]),round(yy-b[1])),shown,font=f,fill=fill or self.fg);self.bounds.append((s,(round(xx),round(yy),round(xx+ww),round(yy+hh))))
 def line(self,p,c,w=2):self.d.line(pts(p),fill=c,width=w,joint='curve')
 def poly(self,p,c):self.d.polygon(pts(p),fill=c)
 def rect(self,b,c,r=0,outline=None,width=1):self.d.rounded_rectangle(tuple(round(v) for v in b),radius=r,fill=c,outline=outline,width=width)
 def circle(self,x,y,r,c,outline=None,w=1):self.d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=outline,width=w)
 def arc(self,b,a,z,c,w):self.d.arc(b,start=a,end=z,fill=c,width=w)
 def background(self):
  i,t=self.i,self.t;d=self.d;bg=self.bg
  # Every environment fills the entire frame; subdued contrast to preserve foreground.
  if i==0:
   for k in range(4):
    ys=[1240,1380,1500,1650][k];p=[(-80,ys)]+[(x,ys-260-120*math.sin(x/155+k*1.6)-50*math.sin(x/65+k)) for x in range(-80,1200,40)]+[(1160,H),(-80,H)];self.poly(p,col(bg,'#244B52',.25+k*.1))
   for y in range(-20,H,120):self.line([(x,y+18*math.sin(x/180+t*.25)) for x in range(-30,1130,30)],col(bg,'#3D6870',.17),2)
  elif i==1:
   for y in range(-40,H+100,84):self.line([(x,y+37*math.sin(x/185+y/240)+18*math.cos(x/83+y/170+t*.09)) for x in range(-50,1140,20)],col(bg,TEAL,.13),2)
  elif i==2:
   for k in range(12):
    x=-120+k*120;self.line([(x,-100),(x+380,H+100)],col(bg,'#345058',.22),3)
   for y in range(0,H,98):self.line([(0,y),(W,y)],col(bg,'#345058',.17),1)
  elif i==3:
   for k in range(-8,20):
    x=k*120+int(t*4)%120;self.line([(x,-50),(x-700,H+50)],col(bg,IV,.19),2)
   for y in range(0,H,130):self.line([(0,y),(1080,y)],col(bg,BROWN,.13),2)
  elif i==4:
   for y in range(-80,H+150,110):self.line([(x,y+65*math.sin(x/210+y/230)+22*math.cos(x/97+t*.08)) for x in range(-40,1130,30)],col(bg,TEAL,.10),2)
  else:
   for k in range(5):
    y=1000+k*170;self.poly([(-40,y)]+[(x,y-230-100*math.sin(x/175+k*.9)) for x in range(-40,1140,25)]+[(1140,H),(-40,H)],col(bg,TEAL,.055+k*.025))
 def chrome(self):
  self.im.paste(logo,(72,74),logo);pill=IV if self.theme=='midnight' else DK;self.rect((708,100,1008,165),pill,33);self.text('INFRASTRUCTURE',858,132,22,DK if self.theme=='midnight' else IV,type=False,w='Medium')
  k,heads=SC[self.i][1:3];self.text(k,84,305,27,self.ac,'left',w='Medium');
  for j,s in enumerate(heads):self.text(s,82,426+j*105,86,self.fg,'left',delay=.18*j)
 def mountain(self,x0,y0,x1,y1,shift=0):
  # Detailed stylised cutaway, independent geological strata and portal.
  p=[(x0,y1),(x0+30,y0+175),(x0+110,y0+120),(x0+230,y0+10),(x0+312,y0+85),(x0+395,y0-38),(x0+505,y0+110),(x0+620,y0+18),(x1,y0+150),(x1,y1)]
  self.poly([(x+shift,y) for x,y in p],'#3C5F62');self.poly([(x0+shift,y1),(x0+shift,y0+250),(x0+200+shift,y0+170),(x0+400+shift,y0+220),(x0+620+shift,y0+156),(x1+shift,y0+236),(x1+shift,y1)],'#29474B')
  for k in range(5):self.line([(x+shift,y1-25-k*38+15*math.sin(x/100+k)) for x in range(x0,x1+1,18)],'#557579',3)
 def track(self,x1,x2,y,c='#9AABA9'):
  for x in range(int(x1),int(x2),24):self.line([(x,y-11),(x,y+16)],c,4)
  self.line([(x1,y-7),(x2,y-7)],c,4);self.line([(x1,y+9),(x2,y+9)],c,4)
 def portal(self,x,y,r,scale=1):
  self.d.pieslice((x-r,y-r,x+r,y+r),180,360,fill='#A9B4AA');self.rect((x-r,y,x+r,y+r*.62),'#A9B4AA');rr=r*.73;self.d.pieslice((x-rr,y-rr,x+rr,y+rr),180,360,fill=DK);self.rect((x-rr,y,x+rr,y+r*.62),DK);self.arc((x-r,y-r,x+r,y+r),180,360,'#D8DDD0',6)
 def train(self,x,y,scale=1):
  # Conceptual rolling stock, not specific service or operator.
  w=340*scale;h=72*scale;self.rect((x,y-h,x+w,y),TEAL,round(15*scale));self.poly([(x+w-42*scale,y-h),(x+w+25*scale,y-20*scale),(x+w+25*scale,y),(x+w-42*scale,y)],'#23535A');
  for k in range(5):self.rect((x+18*scale+k*58*scale,y-h+13*scale,x+57*scale+k*58*scale,y-h+41*scale),'#D2E9E4',5)
  self.line([(x+6*scale,y-12*scale),(x+w+19*scale,y-12*scale)],OR,5)
  for dx in (45,275):self.circle(x+dx*scale,y+5*scale,10*scale,DK)
 def art(self):
  i,t=self.i,self.t;d=self.d
  if i==0:
   shift=round(-85*(1-ease(t/.55)));self.mountain(72,740,1008,1110,shift);self.portal(540+shift,978,122);self.line([(120+shift,1080),(960+shift,1080)],'#77908B',7);
   for k in range(11):self.line([(440+shift+k*20,1070),(454+shift+k*20,1085)],'#78928F',3)
   # Construction light moves within the cutaway, no operational train implied.
   for k in range(3):self.circle(487+shift+k*52,1030,7,col(OR,IV,.45+.35*math.sin(t*2+k)))
   n=round(14*ease((t-3.2)/3));self.text(f'{n:02d}/14',540,1255,137,OR,type=False,delay=3.2);self.text('Tunnel excavations complete',540,1380,39,IV,delay=4.1,w='Medium')
  elif i==1:
   self.text('45 km',540,687,100,self.ac,type=False);# landscape profile and progressive underground band
   self.poly([(75,1050),(75,920),(170,817),(260,905),(360,760),(455,868),(560,795),(650,930),(760,788),(875,872),(1005,940),(1005,1050)],'#BCD4C9')
   for k in range(4):self.line([(x,1010-k*35+14*math.sin(x/100+k)) for x in range(80,1002,14)],'#9EBEB2',2)
   self.line([(90,985),(990,985)],'#809A92',11);a=ease((t-1.4)/2.3);self.line([(90,985),(90+900*.86*a,985)],TEAL,11)
   self.rect((93,1093,987,1122),'#DBDCD3',14);self.rect((93,1093,93+894*.86*a,1122),TEAL,14) if a>0 else None
   self.text(f'{round(86*a)}%',285,1224,99,self.ac,type=False,delay=1.4);self.text('Underground',285,1320,35,INK,delay=2.3,w='Medium');self.text(str(round(23*ease((t-4.6)/1.8))),795,1224,99,self.ac,type=False,delay=4.6);self.text('Bridges',795,1320,35,INK,delay=5,w='Medium')
  elif i==2:
   self.text('5.3 km',540,697,112,OR,delay=1,type=False);self.text('Tunnel No. 10',540,790,35,MINT,delay=1.3,w='Medium');
   # Rock cross section and four excavation entries. Directional cues depict method, not exact construction sequence.
   self.poly([(75,1170),(75,947),(190,911),(310,842),(430,895),(555,825),(680,900),(805,855),(1005,960),(1005,1170)],'#355156')
   for y in range(915,1171,38):self.line([(x,y+12*math.sin(x/93+y/100)) for x in range(80,1000,15)],'#49666B',3)
   self.rect((90,1020,990,1100),'#17282F',40);p=ease((t-2.0)/4.0);self.rect((90,1033,90+450*p,1087),MINT,25) if p else None;self.rect((990-450*p,1033,990,1087),MINT,25) if p else None
   for x,side in [(320,-1),(760,1)]:
    self.line([(x+side*120,1160),(x,1060)],'#759795',25);self.line([(x+side*120,1160),(x,1060)],'#C1D9D2',4)
   if t>=6:self.circle(540,1060,11,OR)
   self.text('Both ends',270,1265,40,IV,delay=3,w='Medium');self.text('2 access tunnels',760,1265,37,IV,delay=4.0,w='Medium');self.text('Excavation breakthrough',540,1380,43,MINT,delay=6,w='Medium')
  elif i==3:
   # Separate crane/foundation environment, not a rectangular panel.
   for x in (130,910):
    self.line([(x,1050),(x,745),(x+(-1 if x>500 else 1)*205,745)],col(OR,DK,.45),12)
    for y in range(755,1040,40):self.line([(x-16,y),(x+16,y+35)],col(OR,DK,.3),3)
   self.text('Estimated project cost',540,682,36,DK,w='Medium',delay=.5)
   n=round(11000*ease((t-1.1)/2.0));self.text('₹'+f'{n:,}'+('+' if n==11000 else ''),540,855,134,DK,delay=1.1,type=False);self.text('crore',540,974,54,DK,delay=1.5)
   self.line([(220,1060),(860,1060)],col(OR,DK,.4),3)
   self.text('≈ US$1.3 billion',540,1170,76,DK,delay=4.2);
   for x in range(0,1080,68):self.line([(x,1410),(x+36,1375)],col(OR,DK,.25),5)
  elif i==4:
   # Official chainage-based vertical schematic (not map). Distances intentionally proportional.
   stations=[('Sivok',.06),('Riyang',14.368),('Teesta Bazaar',21.0),('Melli',27.1),('Rangpo',44.421)]
   y=lambda v:1372-(v-.06)/(44.421-.06)*680
   self.text('Sikkim',735,672,39,TEAL,delay=2,w='Medium');self.text('West Bengal',735,1383,36,TEAL,delay=.3,w='Medium')
   self.line([(330,692),(330,1372)],'#D1D9D0',12);p=ease((t-.35)/3.8);self.line([(330,1372),(330,1372-680*p)],TEAL,12)
   # Intermediates have spaced dedicated left/right text lanes; no connector crosses a label.
   for j,(name,v) in enumerate(stations):
    yy=y(v);delay=.35+3.8*(1-(1-(v-.06)/(44.421-.06))**(1/3))
    if t<delay:continue
    self.circle(330,yy,15,OR if j in (0,4) else TEAL,IV,4);self.line([(346,yy),(401,yy)],TEAL,3);self.text(name,424,yy,42 if j!=2 else 38,INK,'left',delay=delay)
    if j==2:self.text('Underground halt',424,yy+52,30,BROWN,'left',delay=4.8,w='Medium')
   self.text('Planned railway route',540,1452,30,TEAL,w='Medium',delay=.4)
  else:
   # Three separately revealed construction tasks, then future passenger/freight connection.
   labels=['Tunnel lining','Track laying','Safety systems']
   for j,s in enumerate(labels):
    delay=.3+j*.85
    if t>=delay:
     x=194+j*346;self.circle(x,710,39,IV,TEAL,4);self.arc((x-24,686,x+24,734),-90,-90+100+35*math.sin(t*1.3+j),BROWN,5);self.text(s,x,792,30,INK,delay=delay,w='Medium')
   self.poly([(0,1100),(0,925),(200,840),(365,1020),(515,850),(710,940),(890,816),(1080,975),(1080,1330),(0,1330)],'#B6D0C3');self.poly([(0,1250),(0,1050),(180,1070),(375,1200),(540,1080),(760,1170),(960,1040),(1080,1120),(1080,1390),(0,1390)],'#8CB6AA')
   self.poly([(380,1190),(580,1180),(710,1390),(300,1390)],'#68A7AB')
   # Bridge supports and conceptual future rolling stock, cue after "once open".
   for x in (150,370,590,810,1030):self.poly([(x-17,1090),(x+17,1090),(x+34,1320),(x-34,1320)],'#A3A99D')
   self.rect((45,1080,1035,1117),'#596A67',6);self.track(45,1035,1070,'#435B5C')
   if t>=4.2:self.train(90+360*ease((t-4.2)/3.8),1061,.98)
   self.text('People · Goods · Tourism',540,1450,43,BROWN,delay=6.1,w='Medium')
 def footer(self):
  # Provisional phrase timing: exact words, no audio alignment claim.
  caption=S['scenes'][self.i]['narration'];
  for a,b in [('forty-five-kilometre','45-kilometre'),('eighty-six percent','86%'),('twenty-three','23'),('five point three','5.3'),('eleven thousand crore rupees','₹11,000 crore'),('one point three billion US dollars','US$1.3 billion'),('fourteen','14'),('two access','2 access')]:caption=caption.replace(a,b)
  raw=caption.split(); idx=min(len(raw)-1,int(self.t/D[self.i]*len(raw)));start=idx//3*3;tokens=raw[start:start+3];phrase=' '.join(tokens)
  f=font(40,'Medium');width=self.d.textlength(phrase,font=f);size=40
  while width>790:size-=1;f=font(size,'Medium');width=self.d.textlength(phrase,font=f)
  x=540-width/2; y=1640;fill=col(self.bg,DK,.85) if self.theme!='ivory' else '#E8E2D9';self.rect((x-22,y-37,x+width+22,y+38),fill,24)
  for j,w in enumerate(tokens):
   fg=(BROWN if self.theme=='ivory' else OR) if start+j==idx else (INK if self.theme=='ivory' else IV); self.d.text((x,y),w,font=f,anchor='lm',fill=fg);x+=self.d.textlength(w+' ',font=f)
  for j in range(6):
   xx=84+j*154;self.rect((xx,1805,xx+140,1818),col(self.bg,self.fg,.24),7);p=1 if j<self.i else clamp(self.t/D[j]) if j==self.i else 0
   if p>0:self.rect((xx,1805,xx+140*p,1818),IV if self.theme=='saffron' else OR, min(7,70*p))
 def render(self):self.background();self.art();self.chrome();self.footer();return self.im
if __name__=='__main__':
 records=[];frames=P/'frames';frames.mkdir(exist_ok=True)
 for i, dur in enumerate(D):
  for k,t in enumerate([0.0,2.5,5.0,dur-.15]):
   f=Frame(i,t);im=f.render();name=f's{i+1:02}-{k+1:02}.png';im.save(frames/name);records.append({'scene':i+1,'localSeconds':t,'absoluteSeconds':B[i]+t,'file':name,'textBounds':f.bounds});
 for r in records:
  bs=r['textBounds'];
  for s,(x1,y1,x2,y2) in bs:
   assert 0<=x1<x2<=1080 and 0<=y1<y2<=1920,(r['file'],s,(x1,y1,x2,y2))
  for j,(s,a) in enumerate(bs):
   for q,b in bs[j+1:]:
    assert min(a[2],b[2])<=max(a[0],b[0]) or min(a[3],b[3])<=max(a[1],b[1]),(r['file'],s,q,a,b)
 extra=0
 for i,dur in enumerate(D):
  for n in range(dur*4):
   f=Frame(i,n/4);f.render();bs=f.bounds;extra+=1
   for name,a in bs:
    assert 0<=a[0]<a[2]<=1080 and 0<=a[1]<a[3]<=1920,(i,n,name,a)
   for j,(name,a) in enumerate(bs):
    for other,b in bs[j+1:]:
     assert min(a[2],b[2])<=max(a[0],b[0]) or min(a[3],b[3])<=max(a[1],b[1]),(i,n,name,other,a,b)
 (P/'qa.json').write_text(json.dumps({'nativeSize':[1080,1920],'sampleCount':len(records),'provisionalDuration':sum(D),'sampledTextBoundsPassed':True,'quarterSecondStatesChecked':extra,'actualAudio':False,'fullMotionRender':False,'route':'official station chainages; schematic, not geographic alignment','font':'Inter fallback','frames':records},indent=2))
 for mode,indices in [('overview',[3,7,11,15,19,23]),('timeline',list(range(24)))]:
  cols=3 if mode=='overview' else 6;cw=324 if mode=='overview' else 216;ch=int(cw*1920/1080);sheet=Image.new('RGB',(cols*cw,math.ceil(len(indices)/cols)*(ch+32)),'#20262E');sd=ImageDraw.Draw(sheet)
  for n,idx in enumerate(indices):
   r=records[idx];xx=(n%cols)*cw;yy=(n//cols)*(ch+32);sheet.paste(Image.open(frames/r['file']).resize((cw,ch),Image.Resampling.LANCZOS),(xx,yy));sd.text((xx+8,yy+ch+5),f"S{r['scene']} · {r['absoluteSeconds']:.1f}s",font=font(17,'Medium'),fill=IV)
  sheet.save(P/f'{mode}.png')
 html='<!doctype html><meta charset="utf-8"><title>BM-008 storyboard V1</title><style>body{background:#111820;color:#fff7eb;font:16px system-ui;margin:24px}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:18px}img{width:100%;border-radius:8px}figure{margin:0}figcaption{margin:8px 0}a{color:#70d3cc}</style><h1>BM-008 · storyboard V1</h1><p>53s provisional timing · native 1080×1920 frames · no audio; estimated captions. Click a frame for full resolution.</p><main>'
 for r in records:
  data='data:image/png;base64,'+base64.b64encode((frames/r['file']).read_bytes()).decode();html+=f'<figure><a href="{data}" target="_blank"><img src="{data}"></a><figcaption>Scene {r["scene"]} · {r["absoluteSeconds"]:.2f}s</figcaption></figure>'
 (P/'gallery.html').write_text(html+'</main>')
