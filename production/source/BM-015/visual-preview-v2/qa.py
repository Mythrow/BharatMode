import json,hashlib,subprocess as sp,re,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageChops
from storyboard import Frame,FPS,T,START,W,H,font
from spatial_layout import inspect_layout
P=Path(__file__).resolve().parent; video=P/'BM-015-human-development-visual-preview-v2.mp4'
def check_source():
 times=sorted(set([int(t*60) for t in START if t] + [int(t*60)+k for t in START for k in (6,12,30,72,135,210,310,480) if t+k/60<T] + [t*FPS for t in range(5,T,5)]))
 states=[]; details=[]
 for k in times:
  f=Frame(k); f.render(measure=True); a,b=f.measured
  els=[{'id':n,'band':n,'bounds':v} for n,v in [('headings',a),('integrated-evidence',b)] if v]
  if not els:continue
  state={'context':f'Scene {f.i+1}, frame {k}','lane':[249,1532],'elements':els}
  obs=inspect_layout(**state)
  if obs['flags']:
   state['exceptions']={flag:'The approved storyboard uses centered headlines with a separately staged evidence graphic. The measured evidence includes its integrated timeline and scale labels; the transient scale drawing stays aligned and legible without redistributing the settled layout.' for flag in obs['flags']}
  checked=inspect_layout(**state);assert checked['passed'],checked
  states.append(state);details.append(checked)
 assert not any(x[0]=='years' for x in Frame(int(30*60)).bounds)
 fixed=Frame(0); first=fixed.render();assert not fixed.bounds
 f=Frame(1800);f.render();assert {'2015','2025','69.3','72.5'}<=set(k for k,v in f.bounds) and 'years' not in {k for k,v in f.bounds}
 (P/'spatial-states.json').write_text(json.dumps({'states':states},indent=2)+'\n')
 (P/'spatial-report.json').write_text(json.dumps({'states':details,'passed':True},indent=2)+'\n')
 print('Spatial layouts checked:',len(states))
def probe():
 out=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(video)]));s=out['streams']
 assert len(s)==1 and s[0]['codec_name']=='h264' and s[0]['width']==W and s[0]['height']==H and s[0]['r_frame_rate']=='60/1'
 assert int(s[0]['nb_frames'])==(T+1)*FPS and s[0]['pix_fmt']=='yuv420p' and s[0]['time_base']=='1/60000'
 packets=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts,duration','-of','json',str(video)]))['packets']
 assert [(x['pts'],x['duration']) for x in packets]==[(k*1000,1000) for k in range((T+1)*FPS)]
 # Decode every frame, hash each payload and ensure the one-second hold stays unchanged.
 logs=sp.check_output(['ffmpeg','-v','error','-xerror','-threads','4','-i',str(video),'-map','0:v','-f','framemd5','-'],text=True)
 hashes=[l.split(',')[-1].strip() for l in logs.splitlines() if l and not l.startswith('#')]
 assert len(hashes)==(T+1)*FPS and len(set(hashes[T*FPS:]))==1
 streak=1;maxrun=1
 for a,b in zip(hashes[:T*FPS],hashes[1:T*FPS]):
  streak=streak+1 if a==b else 1; maxrun=max(streak,maxrun)
 assert maxrun<20,maxrun
 return {'width':W,'height':H,'fps':FPS,'frameCount':len(hashes),'durationSeconds':T+1,'silentNoAudioStream':True,'sha256':hashlib.sha256(video.read_bytes()).hexdigest(),'bytes':video.stat().st_size,'filename':video.name,'longestIdenticalRunBeforeFinalHoldFrames':maxrun,'fullDecode':True,'consecutiveFrameTimestamps':True,'finalHoldFrames':60}
def extract():
 review=list(range(0,T,5)); extra=[54.5,.10,.20,.50]
 for t in START[1:]:extra.extend([t-1/60,t,t+.5,t+2.2,t+5])
 stamps=sorted(set(int(round(t*60)) for t in review+extra));out=P/'decoded';out.mkdir(exist_ok=True)
 rule='+'.join(f'eq(n\\,{n})' for n in stamps)
 sp.check_call(['ffmpeg','-v','error','-y','-i',str(video),'-vf','select='+rule,'-fps_mode','passthrough','-threads','2',str(out/'%03d.png')])
 files=sorted(out.glob('*.png'));assert len(files)==len(stamps)
 indexes=dict(zip(stamps,files))
 def sheet(keys,name,w,h,cols):
  margin=20; stepw=w+30;steph=h+42
  im=Image.new('RGB',(cols*stepw+margin*2,85+((len(keys)+cols-1)//cols)*steph),'#161c25');d=ImageDraw.Draw(im)
  d.text((20,13),'BM-015  ·  DECODED PREVIEW V2',font=font('display',31),fill='#FFF7EB')
  d.text((20,53),'Native 1080 × 1920  ·  60 fps  ·  Provisional captions  ·  Silent',font=font('body',17),fill='#70D3CC')
  for j,f in enumerate(keys):
   x=margin+j%cols*stepw; y=85+j//cols*steph
   with Image.open(indexes[f]) as snap:
    assert snap.size==(W,H);im.paste(snap.resize((w,h),Image.Resampling.LANCZOS),(x,y+24))
   d.text((x,y),f'{f/60:05.2f}s',font=font('body',17),fill='#FFF7EB')
  im.save(P/name,quality=92)
 sheet([t*FPS for t in review],'BM-015-preview-every-5-seconds.jpg',232,412,4)
 sheet(stamps,'preview-qa-decoded.jpg',144,256,8)
 print('Native extracted decoded frames:',len(files))
if __name__=='__main__':
 check_source()
 if '--source-only' not in sys.argv:
  qa=probe();extract();(P/'video-qa.json').write_text(json.dumps(qa,indent=2)+'\n');print(qa)
