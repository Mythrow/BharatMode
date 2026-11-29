from pathlib import Path
import sys, io, math, json, hashlib
from PIL import Image, ImageDraw, ImageFont
import cairosvg
src=Path(sys.argv[1]); sys.path.insert(0,str(src)); import render_storyboard as r
out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
W,H=1080,1920
IV='#FFF7EB'; DK='#0B1018'; OR='#E8752E'; TEAL='#117A7A'; INK='#283039'; MINT='#70D3CC'; BROWN='#A63F17'
F=Path('/usr/share/fonts/opentype/inter')
def font(n,s):return ImageFont.truetype(str(F/('Inter-'+n+'.otf')),s)
qa=[]
def layer(im,art):
 a=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=('<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">'+art+'</svg>').encode()))).convert('RGBA');im.paste(a,(0,0),a)
def ocean(im):
 art='<defs><linearGradient id="ocean" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#0B1018"/><stop offset=".32" stop-color="#11242D"/><stop offset=".62" stop-color="#215767"/><stop offset="1" stop-color="#0B1018"/></linearGradient></defs>'+r.rect(0,0,W,H,'url(#ocean)')
 for j in range(22):
  y=680+53*j;art+=r.path(f'M-30 {y} Q 160 {y-17} 350 {y} T730 {y} T1110 {y}', '#91C3C8',1.8,op=.11+.06*math.sin(j)**2)
 layer(im,art)
def ship(x,y,w,dark=True):
 q=w/800;yy=y+276*q
 return r.ell(x+w*.5,yy+4*q,w*.46,10*q,'#7AB9BD',op=.23)+r.ship(x,y,w,1.1,dark)+r.path(f'M{x+w*.07:.1f} {yy+14*q:.1f} Q{x+w*.3:.1f} {yy+5*q:.1f} {x+w*.53:.1f} {yy+14*q:.1f} T{x+w*.96:.1f} {yy+14*q:.1f}', '#93CFD1' if dark else '#9EBDB5',max(1,2.5*q),op=.65)
def make(key,dark):
 im=Image.new('RGB',(W,H),DK if dark else IV); bounds=[]
 if dark:ocean(im)
 else:
  art=''
  for x in range(0,1081,54):art+=r.line(x,0,x,H,'#97ADA6',1,op=.13)
  for y in range(0,1921,54):art+=r.line(0,y,W,y,'#97ADA6',1,op=.13)
  layer(im,art)
 def text(s,cy,size,fill,weight='Bold',x=80,center=False,maxw=920):
  d=ImageDraw.Draw(im);f=font(weight,size)
  while d.textlength(s,font=f)>maxw:f=font(weight,f.size-1)
  b=d.textbbox((0,0),s,font=f);w=b[2]-b[0];h=b[3]-b[1];xx=round((W-w)/2) if center else x;top=round(cy-h/2)
  d.text((xx-b[0],top-b[1]),s,font=f,fill=fill);box=(xx,top,xx+w,top+h);assert box[0]>=70 and box[2]<=1010 and box[1]>=70 and box[3]<=1850,(s,box);bounds.append((s,box));return box
 avatar=Image.open(io.BytesIO(cairosvg.svg2png(url=str(src/'avatar.svg'),output_width=138,output_height=138))).convert('RGBA');im.paste(avatar,(72,84),avatar)
 word=text('BHARAT MODE',153,32,IV if dark else INK,x=229,maxw=475);d=ImageDraw.Draw(im);d.rounded_rectangle((730,120,1008,185),radius=33,fill=IV if dark else DK)
 f=font('Medium',25);b=d.textbbox((0,0),'DEFENCE',font=f);d.text((869-(b[2]+b[0])/2,152.5-(b[1]+b[3])/2),'DEFENCE',font=f,fill=DK if dark else IV)
 assert abs((word[1]+word[3])/2-153)<=1
 if key=='A':
  text('INDIAN NAVY',315,37,MINT)
  text('7 Homegrown',466,126,IV)
  text('Stealth',620,154,IV)
  text('Warships',786,154,OR)
  layer(im,ship(70,1015,940))
  text('All 7 delivered',1550,85,IV,center=True)
  text('PROJECT 17A',1670,35,MINT,center=True)
 elif key=='B':
  text('India’s',425,145,IV,center=True)
  text('Stealth Fleet',595,127,OR,center=True)
  # Seven coherent conceptual silhouettes: one central leading frigate + six surrounding ships.
  art=''
  for x,y,w in [(130,815,350),(600,815,350),(86,1065,280),(400,1030,280),(714,1065,280),(130,1280,350),(600,1280,350)]:art+=ship(x,y,w)
  layer(im,art)
  text('7 of 7 delivered',1565,90,IV,center=True)
  text('INDIAN NAVY',1690,36,MINT,center=True)
 else:
  text('INDIAN NAVY',315,37,TEAL)
  text('Built in',465,154,INK)
  text('India',637,179,BROWN)
  text('7 stealth frigates delivered',799,56,INK)
  layer(im,ship(72,1030,936,False))
  text('75%',1510,170,TEAL,center=True)
  text('Indigenous content',1667,60,INK,center=True)
 # Verify text bounding boxes are independent.
 for i,(s,a) in enumerate(bounds):
  for ss,b in bounds[i+1:]:assert not(a[0]<b[2] and b[0]<a[2] and a[1]<b[3] and b[1]<a[3]),(s,ss)
 p=out/f'BM-007-thumbnail-{key}.png';im.save(p,optimize=True);qa.append({'option':key,'filename':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'resolution':[W,H],'headerCenterY':153,'textBounds':bounds})
for key,dark in [('A',True),('B',True),('C',False)]:make(key,dark)
thumb=Image.new('RGB',(1080,640),'#D9D4CB')
for i,k in enumerate('ABC'):
 im=Image.open(out/f'BM-007-thumbnail-{k}.png').resize((350,622),Image.Resampling.LANCZOS);thumb.paste(im,(i*360+5,9))
thumb.save(out/'BM-007-thumbnail-options.png')
(out/'thumbnail-qa.json').write_text(json.dumps({'options':qa,'fonts':'Inter fallback','artwork':'Existing V8 conceptual frigate renderer; not authentic photograph','videoSha256':'e28a16243b4d9c377b02f7231bd34de362a6a1672f0bfecae202b46667ed7137'},indent=2)+'\n')