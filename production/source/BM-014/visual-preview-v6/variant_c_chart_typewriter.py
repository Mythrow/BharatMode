"""Approved cursorless text entrance, keeping the C-together chrome."""
import json,subprocess,math,hashlib
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw
import numpy as np
import variant_c_together as T

S=T.S
R=T.R
OUT=T.OUT
NAME='BM-014-scene-1-C-chart-typewriter.mp4'
LABEL_START=.39
RATE=36  # pill only; chart and headers inherit the existing 19 cps
def count(s,t,start):return max(0,min(len(s),math.floor((t-start)*RATE)+1)) if t>=start else 0
def type_label(t,center,left,right):
 text='PUBLIC HEALTH';shown=text[:count(text,t,LABEL_START)]
 if not shown:return None
 bb,_=R.measure(text,'topic',29)
 xx=center-(bb[0]+bb[2])/2
 yy=133-(bb[1]+bb[3])/2
 assert xx+bb[0]>=left+10 and xx+bb[2]<=right-10
 img=Image.new('RGBA',(right-left+1,67))
 ImageDraw.Draw(img).text((round(xx)-left,round(yy)-R.PILL[1]),shown,font=R.font('topic',29),fill=R.B['charcoal'],anchor='ls')
 return img
T.label_layer=type_label
class ChartTypeFrame(R.Frame):
 def txt(self,s,x,y,size,role='body',color=None,delay=0,typed=True,lane='heading',maxwidth=920,entrance=None):
  if lane=='label':
   typed=True
   entrance=None
  return super().txt(s,x,y,size,role,color,delay,typed,lane,maxwidth,entrance)
def frame(t):
 # Match the canonical renderer's cursorless typewriter; preserve the clean lead frame.
 f=ChartTypeFrame(0,t,True);f.im=Image.new('RGBA',T.SIZE);f.dr=ImageDraw.Draw(f.im)
 art=f.hero()
 f.txt(f.kicker,540,242,31,color=f.aux,delay=R.OPEN['kicker'],typed=True,maxwidth=930)
 f.txt(f.head[0],540,361,83,'display',delay=R.OPEN['first_line'],typed=True,maxwidth=930)
 f.txt(f.head[1],540,465,83,'display',delay=R.OPEN['second_line'],typed=True,maxwidth=930)
 base=Image.new('RGBA',T.SIZE,f.bg);base.alpha_composite(R.raster(R.svg(f.bgart()),S.W,S.H))
 if art:base.alpha_composite(R.raster(R.svg(R.g(art,0,R.OFF)),S.W,S.H,2))
 base.alpha_composite(f.im);f.im=base;f.dr=ImageDraw.Draw(base);f.cap();f.check()
 T.progress(base,t);T.pill(base,t);T.logo(base,t)
 return base.convert('RGB'),f
def encode(pair):
 start,end=pair;p=OUT/f'part-{start}.mp4'
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-video_size','1080x1920','-framerate','60','-i','pipe:0','-an','-c:v','libx264','-threads','2','-preset','ultrafast','-crf','16','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709','-movflags','+faststart',str(p)]
 r=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 try:
  for n in range(start,end):r.stdin.write(frame(n/60)[0].tobytes())
 finally:
  r.stdin.close()
  assert r.wait()==0
 return p.resolve()
def main():
 assert np.array_equal(np.asarray(frame(0)[0]),np.asarray(R.frame(0)[0]))
 assert np.array_equal(np.asarray(frame(4.0)[0]),np.asarray(T.frame(4.0)))
 with ProcessPoolExecutor(max_workers=2) as e:segs=list(e.map(encode,[(0,285),(285,570)]))
 l=OUT/'join.txt';l.write_text(''.join(f"file '{x}'\n" for x in segs))
 p=OUT/NAME
 subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(l),'-c','copy','-movflags','+faststart',str(p)],check=True)
 r=subprocess.check_output(['ffmpeg','-v','error','-xerror','-i',str(p),'-map','0:v:0','-f','framemd5','-']).decode()
 pts=[int(x.split(',')[2]) for x in r.splitlines() if not x.startswith('#')]
 assert pts==list(range(570)),(len(pts),pts[-4:])
 states=[];grid=Image.new('RGB',(1008,980),'#283039');d=ImageDraw.Draw(grid)
 for j,k in enumerate((0,27,36,45,65,105,150,215)):
  t=k/60;im,f=frame(t);part='PUBLIC HEALTH'[:count('PUBLIC HEALTH',t,LABEL_START)]
  dec=OUT/f'check-{k}.png'
  subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(p),'-frames:v','1',str(dec)],check=True)
  got=Image.open(dec).convert('RGB')
  diff=float(np.mean(np.abs(np.asarray(im,dtype='int16')-np.asarray(got,dtype='int16'))))
  assert diff<2.5,(k,diff)
  x=(j%4)*252;y=(j//4)*490;grid.paste(got.resize((244,434),Image.Resampling.LANCZOS),(x+4,y+4));d.text((x+11,y+452),f'{t:.2f}s',fill='#fff7eb')
  states.append({'frame':k,'label':part,'sceneEditorial':[s for ln,s,bb in f.bounds if ln=='heading'],'chartLabels':[s for ln,s,bb in f.bounds if ln=='label'],'decodeMeanError':diff})
 assert states[0]['label']=='' and states[0]['sceneEditorial']==[]
 assert 0<len(states[1]['label'])<len(states[2]['label'])<len(states[3]['label']) and states[3]['label']=='PUBLIC HEALTH'
 assert states[1]['chartLabels']==['E']
 assert 'ESTIMATED ANNUAL TOTALS' in states[5]['chartLabels'] and '2010 baseline' in states[5]['chartLabels']
 assert '2026 estimate' in states[-1]['chartLabels']
 grid.save(OUT/'decoded-typewriter-review.jpg',quality=93)
 (OUT/'qa.json').write_text(json.dumps({'decodedFrames':len(pts),'seconds':9.5,'sha256':S.sha(p),'bytes':p.stat().st_size,'states':states,'pillCharactersPerSecond':36,'editorialCharactersPerSecond':19,'status':'preview only, not integrated'},indent=2)+'\n')
 print('Verified the cursorless reveals and all 570 frames.',flush=True)
if __name__=='__main__':main()
