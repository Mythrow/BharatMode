"""Verify actual encoded motion, exact 4 s review frames and pre/at/post transition samples."""
import collections,hashlib,json,math,subprocess as sp
from pathlib import Path
import numpy as np
from PIL import Image
from storyboard import Frame
from chrome import W,H,FPS,T,START,D,THEMES,TRANSITIONS,C,K
from export import sheet
from motion_export import OUT,N
P=Path(__file__).resolve().parent
frames=P/'frames';checks=P/'checks'
frames.mkdir(exist_ok=True);checks.mkdir(exist_ok=True)
def ff(*args):return sp.check_output(args,text=True)
def main():
 probe=json.loads(ff('ffprobe','-v','error','-show_streams','-show_format','-of','json',str(OUT)))
 assert len(probe['streams'])==1,probe
 v=probe['streams'][0]
 assert (v['codec_type'],v['codec_name'],v['width'],v['height'],v['r_frame_rate'],v['avg_frame_rate'],v['pix_fmt'],v['sample_aspect_ratio'])==('video','h264',W,H,'60/1','60/1','yuv420p','1:1'),v
 assert int(v['nb_frames'])==N and float(v['duration'])==49.0
 assert v['color_space']==v['color_primaries']==v['color_transfer']=='bt709'
 # Full software decode; check every output timestamp and exact pixel freeze runs.
 rows=ff('ffmpeg','-nostdin','-v','error','-xerror','-threads','2','-i',str(OUT),'-map','0:v:0','-f','framemd5','-').splitlines()
 tb=next(x for x in rows if x.startswith('#tb '))
 assert tb.endswith('1/60'),tb
 f=[x.replace(' ','').split(',') for x in rows if x and not x.startswith('#')]
 assert len(f)==N
 assert [int(x[2]) for x in f]==list(range(N)) and all(int(x[3])==1 for x in f)
 tail=[x[-1] for x in f[-FPS:]]
 assert len(set(tail))==1,collections.Counter(tail)
 hashes=[x[-1] for x in f]; runs=[]; start=0
 for k in range(1,N+1):
  if k==N or hashes[k]!=hashes[start]:
   if k-start>1:runs.append((start,k-1,k-start))
   start=k
 unintended=[r for r in runs if r[0]<T*FPS-1]
 assert max((k for _,_,k in unintended),default=0)<6,unintended
 grid=list(range(0,N,4*FPS))
 transition=[k+d for _,k in TRANSITIONS for d in (-1,4,10,15,20)]
 opening=[0,3,6,12,18,30,45,60,89]
 hero=[368,390,450,500,568,615,668,692,760,827,885,959,1030,1088,1350,1710,1830,1980,2135,2300,2480,2580,2700,2810,N-1]
 keys=sorted(set(grid+transition+opening+hero))
 filters='+'.join(rf'eq(n\,{k})' for k in keys)
 sp.run(['ffmpeg','-nostdin','-v','error','-xerror','-y','-threads','2','-i',str(OUT),'-vf','select='+filters,'-fps_mode','vfr','-threads','2',str(checks/'encoded-%03d.png')],check=True)
 states={}
 for ix,k in enumerate(keys,1):
  p=checks/f'encoded-{ix:03}.png'
  with Image.open(p) as im:
   assert im.size==(W,H)
   got=np.asarray(im.convert('RGB')).astype(np.int16)
  fr=Frame(k); sr=np.asarray(fr.render(measure=True)).astype(np.int16)
  diff=np.abs(got-sr); avg=round(float(diff.mean()),4)
  assert avg<2.8,(k,avg)
  if not k: assert np.max(diff)<=4 and np.max(np.ptp(got.reshape(-1,3),axis=0))==0
  states[str(k)]={'averageRgbDifference':avg,'scene':fr.i+1}
  if k in grid:
   p.rename(frames/f'frame-{k:04}.png')
 def decoded(k):return frames/f'frame-{k:04}.png' if k in grid else checks/f'encoded-{keys.index(k)+1:03}.png'
 sheet([decoded(k) for k in grid],grid,P/'BM-017-motion-preview-V6-every-4-seconds.jpg')
 sheet([decoded(k) for k in transition],transition,checks/'motion-transitions.jpg',5,149)
 stills=[0,12,30,60,368,615,1350,1710,1980,2135,2580,2700,2810,N-1]
 sheet([decoded(k) for k in stills],stills,checks/'motion-review.jpg',5,189)
 render=json.loads((P/'render-log.json').read_text());sha=hashlib.sha256(OUT.read_bytes()).hexdigest()
 assert render['sha256']==sha and sum(s['count'] for s in render['segments'])==N
 # Check that each hero-area sampled window has meaningful decoded visual change.
 for k0,k1 in ((60,368),(615,827),(1350,1710),(1980,2135),(2580,2700),(2700,2810)):
  with Image.open(decoded(k0)) as aa, Image.open(decoded(k1)) as bb:
   a,b=[np.asarray(f.crop((68,615,W-68,1500)).convert('RGB')).astype('int16') for f in (aa,bb)]
   assert float(np.abs(a-b).mean())>.22,(k0,k1)
 report={'filename':OUT.name,'sha256':sha,'bytes':OUT.stat().st_size,'productionCode':'BM-017','approvalScope':'silent motion review only','base':'storyboard V3','dimensions':[W,H],'fps':FPS,'videoFrameCount':N,'durationSeconds':49,'audioStreams':0,'color':'BT.709 yuv420p','fullDecode':True,'consecutivePts':True,'firstFrame':'uniform background only','finalHoldFrames':FPS,'exactTailPixels':True,'identicalFrameRunsBeforeLastFrameExcludingIntentionalHold':unintended,'sceneStartsFrames':[int(round(x*FPS)) for x in START],'sceneThemes':THEMES,'transitionModes':[{'boundary':i,'firstFrame':k,'durationFrames':20,'direction':'right-to-left','style':'diagonal reveal' if THEMES[i-1]==THEMES[i] else 'silk sweep'} for i,k in TRANSITIONS],'decodingProbes':states,'proofGridFrames':grid,'captionTiming':'provisional; no acoustic timing, no audio mixed','earlierArt':'original NVS-03 illustration, exact bm011-earth@1 and V3 coast and workboat','devicePlayback':'not independently checked'}
 (P/'motion-qa.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps({k:report[k] for k in ('bytes','sha256','videoFrameCount','durationSeconds','identicalFrameRunsBeforeLastFrameExcludingIntentionalHold')},indent=2))
if __name__=='__main__':main()
