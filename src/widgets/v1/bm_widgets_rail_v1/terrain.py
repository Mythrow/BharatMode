from PIL import Image,ImageDraw
import random,functools,math
@functools.lru_cache(None)
def cutaway(w,h,light=False):
 im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);rng=random.Random(832)
 palettes=[('#A8C0B5','#88A9A0','#6F938D'),('#89ABA0','#6F948A','#4D756E'),('#6E9386','#537B70','#345D56')] if light else [('#456067','#354E57','#263C46'),('#587477','#416066','#304B53'),('#36555B','#28474F','#1B353F')]
 # Three irregular ridge bands with distinctive secondary ridges/faces, descending into atmospheric base.
 for k,(lit,mid,shadow) in enumerate(palettes):
  n=10+k;peaks=[]
  for j in range(n+2):
   x=-75+j*(w+140)/(n+1);y=h*(.23+k*.13)+rng.uniform(-.14,.14)*h;peaks.append((x,y))
  ridge=[]
  for j,(x,y) in enumerate(peaks[:-1]):
   nx,ny=peaks[j+1];ridge.extend([(x,y),((x+nx)/2+rng.randint(-12,12),max(y,ny)+h*(.14+rng.random()*.10))])
  ridge.append(peaks[-1]);d.polygon(ridge+[(w+80,h),(-80,h)],fill=mid)
  for j,(x,y) in enumerate(peaks[1:-1],1):
   lx,ly=ridge[(j-1)*2+1];rx,ry=ridge[j*2+1];bx=x+rng.uniform(-45,70);by=h*(.83+.13*rng.random());d.polygon([(lx,ly),(x,y),(bx,by),(lx-35,h)],fill=lit);d.polygon([(x,y),(rx,ry),(rx+65,h),(bx,by)],fill=shadow);d.polygon([(x,y),(x+(rx-x)*.44,y+(ry-y)*.7),(bx,by),(bx-18,by-25)],fill=mid)
  if k==2:
   for j in range(45):
    x=rng.randrange(w);y=rng.randrange(int(h*.70),max(int(h*.7)+1,int(h*.91)));q=rng.randint(3,12);d.polygon([(x,y-q),(x-q*.42,y),(x+q*.42,y)],fill=shadow)
 alpha=im.getchannel('A');aa=ImageDraw.Draw(alpha)
 # Preserve natural ridge transparency, fade only lower edge so artwork is full bleed.
 import numpy as np
 a=np.array(alpha);v=np.clip((h-np.arange(h))/(h*.23),0,1);v=v*v*(3-2*v);a=(a*v[:,None]).astype('uint8');im.putalpha(Image.fromarray(a));return im
@functools.lru_cache(None)
def valley(w,h):return cutaway(w,h,True)
