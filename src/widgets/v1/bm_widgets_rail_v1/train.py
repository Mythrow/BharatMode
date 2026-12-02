import functools
from PIL import Image,ImageDraw
@functools.lru_cache(None)
def train_sprite():
 # Original-looking stylized 3-car electric train: separate carbody, roof, glazing, doors,
 # bogies and wheel hubs; driving cab is integrated into front carriage.
 S=3;sw,sh=490,112;im=Image.new('RGBA',(sw*S,sh*S));d=ImageDraw.Draw(im)
 def R(b,c,r=0,outline=None,w=1):d.rounded_rectangle(tuple(round(v*S) for v in b),radius=round(r*S),fill=c,outline=outline,width=max(1,round(w*S)))
 def Q(p,c):d.polygon([(round(x*S),round(y*S)) for x,y in p],fill=c)
 def L(p,c,w=1):d.line([(round(x*S),round(y*S)) for x,y in p],fill=c,width=max(1,round(w*S)),joint='curve')
 def E(x,y,r,c):d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=c)
 body='#E4E8DF';roof='#B8C3BE';glass='#203C46';stripe='#B4552E';frame='#526C6C';under='#33474B'
 for j in range(3):
  a=6+j*156; b=a+147; end=b if j<2 else b-39
  if j<2:R((a,31,b,95),body,8,outline='#849690',w=1)
  else:
   Q([(a,31),(b-37,31),(b-19,40),(b-6,57),(b,76),(b,91),(b-8,95),(a,95)],body);L([(a,31),(b-37,31),(b-19,40),(b-6,57),(b,76),(b,91),(b-8,95),(a,95)],'#849690',1)
  R((a+6,24,end-2,33),roof,4);R((a+20,19,a+69,24),'#9EAFA8',2)
  R((a+4,42,end-3,72),frame,3)
  for k in range(4 if j<2 else 3):
   xx=a+10+k*27;R((xx,46,xx+20,67),glass,2);L([(xx+2,48),(xx+16,48)],'#86B3B1',1)
  if j<2:
   R((b-22,39,b-7,87),'#C0D0C9',2,outline='#748B85',w=1);L([(b-14,42),(b-14,84)],'#69817D',1);R((b-19,45,b-10,64),glass,2)
  else:Q([(b-36,37),(b-22,42),(b-10,58),(b-6,67),(b-36,67)],glass);L([(b-31,42),(b-17,55)],'#638E91',1);R((b-10,75,b-3,80),'#FFE1A8',2)
  R((a+3,78,b-4,84),stripe,2);L([(a+3,77),(b-4,77)],'#E8752E',1);R((a+8,91,b-9,98),under,2)
  for dx in (28,118):
   R((a+dx-13,95,a+dx+13,102),'#33464A',2);E(a+dx-7,105,6,'#26353C');E(a+dx+7,105,6,'#26353C');E(a+dx-7,105,2,'#71837F');E(a+dx+7,105,2,'#71837F')
  if j<2:R((b,53,b+9,87),'#405557',2);L([(b+2,58),(b+7,58)],'#718783',1)
 # Pantograph touches the overhead catenary, roof-mounted equipment stays attached.
 L([(194,24),(211,7),(228,24),(194,24)],'#4B6263',2);L([(202,7),(220,7)],'#4B6263',2)
 return im.resize((sw,sh),Image.Resampling.LANCZOS)

