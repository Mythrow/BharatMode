"""Scene-one-only A/B of chrome motions; original scene art and visuals stay fixed."""
import functools, hashlib, json, math, os, subprocess, sys
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np

P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'visual-preview-v5'))
import render as R
from test_progress_style import validate
OUT=Path(os.environ['BM_VIDEO_OUT']);OUT.mkdir(exist_ok=True,parents=True)
W,H=R.W,R.H
FPS=R.FPS
N=round(R.D[0]*FPS)
R.raster=functools.lru_cache(maxsize=5)(R.raster)
names={'A':'BM-014-scene-1-A-smooth.mp4','B':'BM-014-scene-1-B-logo-spring.mp4'}
logo_start=.035; logo_dur=.30
pill_start=.105;pill_dur=.28
text_start=.290;text_dur=.16
rail_start=.21;rail_dur=.28
gain_start=.43;gain_dur=.10
LOGO_PAD=18
logo_tile=Image.new('RGBA',(118,118+LOGO_PAD*2))
logo_tile.alpha_composite(R.logo,(0,LOGO_PAD))
def opacity(layer,factor):
 if factor<1:layer.putalpha(layer.getchannel('A').point(lambda v:round(v*factor)))
 return layer
def logo_y(t,variant):
 dt=max(0,t-logo_start)
 if variant=='A':return 12*(1-R.ease(dt/logo_dur))
 # Under-damped step residual, less than 2.5 px overshoot; smooth final settle.
 w=math.sqrt(16.3**2-7.8**2)
 v=12*math.exp(-7.8*dt)*(math.cos(w*dt)+7.8/w*math.sin(w*dt))
 return v*(1-R.ease((dt-.40)/.16))
def logo_layer(t,variant):
 u=R.ease((t-logo_start)/logo_dur)
 if u<=0:return None,0
 dy=logo_y(t,variant)
 if abs(dy)<1e-9 and u==1:return R.logo,74
 tile=logo_tile.transform(logo_tile.size,Image.Transform.AFFINE,(1,0,0,0,1,-dy),resample=Image.Resampling.BICUBIC)
 return opacity(tile,u),74-LOGO_PAD
def pill_width(t):
 return 66+(R.PILL[2]-R.PILL[0]-66)*R.ease((t-pill_start)/pill_dur)
@functools.lru_cache(maxsize=32)
def pill_bg_material(w,alpha):
 box=Image.new('RGBA',(w+1,67));ImageDraw.Draw(box).rounded_rectangle((0,0,w,66),radius=33,fill=R.B['ivory'])
 # Cache only independent tiles. All returned copies are read-only to the caller.
 return opacity(box,alpha/255)
def title_and_story(t):
 # Re-use V5 editorial, caption and subject primitives with the same original timings.
 f=R.Frame(0,t,True);f.im=Image.new('RGBA',(W,H));f.dr=ImageDraw.Draw(f.im)
 art=f.hero()
 f.txt(f.kicker,540,242,31,color=f.aux,delay=R.OPEN['kicker'],typed=False,maxwidth=930,entrance='opening')
 f.txt(f.head[0],540,361,83,'display',delay=R.OPEN['first_line'],typed=False,maxwidth=930,entrance='opening')
 f.txt(f.head[1],540,465,83,'display',delay=R.OPEN['second_line'],typed=False,maxwidth=930,entrance='opening')
 base=Image.new('RGBA',(W,H),f.bg);base.alpha_composite(R.raster(R.svg(f.bgart()),W,H))
 if art:base.alpha_composite(R.raster(R.svg(R.g(art,0,R.OFF)),W,H,2))
 base.alpha_composite(f.im);f.im=base;f.dr=ImageDraw.Draw(base)
 f.cap();f.check()
 return base
def pill(dst,t):
 q=R.ease((t-pill_start)/.21)
 if q<=0:return
 w=round(pill_width(t))
 dst.alpha_composite(pill_bg_material(w,round(q*255)),(R.PILL[2]-w,R.PILL[1]))
 a=R.ease((t-text_start)/text_dur)
 if a>0:
  s='PUBLIC HEALTH'; bb,_=R.measure(s,'topic',29)
  # Whole label fits at first visible frame with positive left and right clearance.
  y=133-(bb[1]+bb[3])/2; x=R.PILL_X-(bb[0]+bb[2])/2+3*(1-a)
  assert x+bb[0]>R.PILL[2]-w+8 and x+bb[2]<R.PILL[2]-8
  layer=Image.new('RGBA',(260,67));ImageDraw.Draw(layer).text((round(x)-R.PILL[0],round(y)-R.PILL[1]),s,font=R.font('topic',29),fill=R.B['charcoal'],anchor='ls')
  dst.alpha_composite(opacity(layer,a),(R.PILL[0],R.PILL[1]))
def rail(dst,t):
 q=R.ease((t-rail_start)/rail_dur)
 if q<=0:return
 if q==1 and t>=gain_start+gain_dur:
  R.draw_progress(dst,R.PR,'midnight',R.START,R.D,t,frame_lead=1/FPS);return
 # Bring in the actual tracks, then separately expose the fill at current time.
 # Interpolation between the empty-track and actual-time versions is opacity only.
 empty=Image.new('RGBA',(W,H)); R.draw_progress(empty,R.PR,'midnight',R.START,R.D,0,frame_lead=0)
 au=R.ease((t-gain_start)/gain_dur)
 if au>0:
  live=Image.new('RGBA',(W,H)); R.draw_progress(live,R.PR,'midnight',R.START,R.D,t,frame_lead=1/FPS)
  empty=Image.blend(empty,live,au)
 dst.alpha_composite(opacity(empty,q),(0,round(8*(1-q))))
def common(t):
 base=title_and_story(t)
 pill(base,t);rail(base,t)
 return base
def compose(base,t,variant):
 im=base.copy()
 layer,y=logo_layer(t,variant)
 if layer is not None:im.alpha_composite(layer,(72,y))
 return im.convert('RGB')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def encode():
 pipes={}
 try:
  for v,n in names.items():
   c=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-video_size',f'{W}x{H}','-framerate',str(FPS),'-i','pipe:0','-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709','-movflags','+faststart',str(OUT/n)]
   pipes[v]=subprocess.Popen(c,stdin=subprocess.PIPE)
  for k in range(N):
   t=k/FPS;base=common(t)
   frames={v:compose(base,t,v).tobytes() for v in names} if t<.60 else dict.fromkeys(names,compose(base,t,'A').tobytes())
   for v,p in pipes.items():p.stdin.write(frames[v])
   if k%120==0:print('Rendered scene-one pairs:',k,flush=True)
 finally:
  statuses=[]
  for p in pipes.values():p.stdin.close();statuses.append(p.wait())
  assert not any(statuses),statuses
def verify():
 orig0,_=R.frame(0)
 a0=compose(common(0),0,'A')
 assert np.array_equal(np.asarray(orig0),np.asarray(a0))
 delta=[];poses=[]
 for k in range(42):
  t=k/FPS;base=common(t);a=np.asarray(compose(base,t,'A'));b=np.asarray(compose(base,t,'B'))
  y,x=np.where(np.any(a!=b,axis=2))
  if len(x):
   assert 72<=x.min() and x.max()<190 and 55<=y.min() and y.max()<220,(k,x.min(),x.max(),y.min(),y.max())
   delta.append({'frame':k,'changedPixels':len(x)})
  poses.append({'frame':k,'seconds':t,'smoothLogoY':round(logo_y(t,'A'),4),'springLogoY':round(logo_y(t,'B'),4),'pillWidthPx':round(pill_width(t),3)})
 assert len(delta)>8 and any(v['springLogoY']<-1 for v in poses) and min(v['springLogoY'] for v in poses)>-2.5
 assert np.array_equal(np.asarray(R.frame(45)[0]),np.asarray(compose(common(.75),.75,'B')))
 results={}
 for v,n in names.items():
  p=OUT/n
  ff=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)]))
  st=ff['streams'];assert len(st)==1 and st[0]['width']==W and st[0]['height']==H and st[0]['avg_frame_rate']=='60/1' and abs(float(ff['format']['duration'])-9.5)<.002
  decode=subprocess.check_output(['ffmpeg','-v','error','-xerror','-i',str(p),'-map','0:v:0','-pix_fmt','yuv420p','-f','framemd5','-']).decode()
  pts=[int(l.split(',')[2]) for l in decode.splitlines() if not l.startswith('#')]
  assert pts==list(range(N))
  results[v]={'file':n,'sha256':sha(p),'bytes':p.stat().st_size,'decodedFrames':len(pts),'seconds':9.5}
 (OUT/'qa.json').write_text(json.dumps({'scope':'Scene 1 only, no full-episode change','sourceCommit':'c38185986abe30a2e6e37bb1c86d6fa3df829c57','backgroundOnlyAtZero':True,'onlyActualVariationIsLogo':True,'settledPoseMatchesV5':True,'edition':'silent','dimensions':[W,H],'fps':FPS,'rasterMotionDifference':delta,'poses':poses,'progressColors':validate(R.TKS),'outputs':results},indent=2)+'\n')
 print(json.dumps(results),flush=True)
if __name__=='__main__': encode();verify()
