"""Decode all frames and verify the approved typewriter and anchored chrome."""
import bisect,hashlib,json,math,subprocess
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
import render_full as V
R=V.R;O=V.opener;T=O.T;OUT=V.OUT;p=OUT/V.NAME
def call(*a):return subprocess.check_output(a)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
cfg=json.loads((R.P.parents[3]/'src/opening-motion-standard.json').read_text())
assert O.RATE==36==cfg['pillCursorlessCharactersPerSecond']
assert T.logo_dx(T.LOGO_CUE)==-cfg['logo']['travelPx']
assert T.pill_geometry(T.PILL_CUE)[0]-R.PILL_X==cfg['pill']['travelPx']
assert T.TRACK_CUES==[cfg['chapterRail']['startSeconds']]*len(R.D)
assert R.PILL[2]==cfg['pill']['baselineRightPx'] and R.PILL[2]-R.PILL[0]==cfg['pill']['referenceWidthPx']
assert np.array_equal(np.asarray(V.at(0,0)[0]),np.asarray(R.frame(0)[0]))
assert not V.at(0,0)[1].bounds and not V.at(0,0)[1].artbounds
checks=[]
for i,t in ((0,.45),(1,.2),(2,.2),(3,.2),(4,.2)):
 k=round(R.START[i]*60);f=V.at(i,k)[1]
 if i>0:assert any(l=='header' and s=='PUBLIC HEALTH' for l,s,_ in f.bounds),(i,f.bounds)
 a=V.at(i,round((R.START[i]+t)*60))[1]
 old=R.frame(round((R.START[i]+t)*60))[1]
 n=[s for l,s,_ in a.bounds if l=='label'];o=[s for l,s,_ in old.bounds if l=='label']
 assert n and n!=o and all(any(x.startswith(y) for x in o) for y in n),(i,n,o)
 checks.append({'scene':i+1,'secondsInScene':t,'typedPrefixes':n,'completeLabels':o})
for k in (540,900,1560,2040,2698):
 i=min(4,bisect.bisect_right(R.START,k/60)-1)
 assert np.array_equal(np.asarray(V.at(i,k)[0]),np.asarray(R.frame(k)[0])),(k,i)
j=json.loads(call('ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)));s=j['streams']
assert len(s)==1 and s[0]['codec_name']=='h264' and (s[0]['width'],s[0]['height'])==(1080,1920) and s[0]['avg_frame_rate']=='60/1' and abs(float(j['format']['duration'])-46)<.002
dec=call('ffmpeg','-v','error','-xerror','-i',str(p),'-map','0:v:0','-pix_fmt','yuv420p','-f','framemd5','-').decode().splitlines()
pts=[int(x.split(',')[2]) for x in dec if not x.startswith('#')]
assert pts==list(range(2760))
regular=set(range(0,2760,300))
extra={12,27,45,105,150,215,570,582,620,960,972,1002,1620,1632,1662,2070,2082,2110,2645,2759}
sel=sorted(regular|extra);d=OUT/'decoded';d.mkdir(exist_ok=True)
for f in d.glob('f-*.png'):f.unlink()
subprocess.run(['ffmpeg','-v','error','-xerror','-y','-i',str(p),'-vf',"select='"+'+'.join(f'eq(n,{k})' for k in sel)+"'",'-fps_mode','vfr',str(d/'f-%02d.png')],check=True)
frames=sorted(d.glob('f-*.png'));assert len(frames)==len(sel)
rows=[]
for k,f in zip(sel,frames):
 kk=min(2699,k);i=min(4,bisect.bisect_right(R.START,kk/60)-1)
 ref=np.asarray(V.at(i,kk)[0],dtype='int16');got=np.asarray(Image.open(f).convert('RGB'),dtype='int16')
 err=float(np.mean(np.abs(got-ref)));assert err<2.6,(k,err)
 rows.append({'frame':k,'seconds':k/60,'meanRGBError':err})
def sheet(keep,name):
 pairs=[(k,f) for k,f in zip(sel,frames) if k in keep]
 out=Image.new('RGB',(1320,518*math.ceil(len(pairs)/5)),R.B['graphite']);d=ImageDraw.Draw(out)
 for j,(k,f) in enumerate(pairs):
  x=j%5*264;y=j//5*518
  out.paste(Image.open(f).resize((256,456),Image.Resampling.LANCZOS),(x+4,y+4));d.text((x+11,y+475),f'{k/60:.2f}s',fill=R.B['ivory'])
 out.save(OUT/name,quality=93)
sheet(regular,'BM-014-preview-v6-every-5-seconds.jpg')
sheet({0,27,45,105,582,972,1632,2082,2110,2759},'v6-entrance-inspection.jpg')
q={'previewSha256':sha(p),'bytes':p.stat().st_size,'decodedFrames':len(pts),'durationSeconds':46,'fps':60,'resolution':[1080,1920],'firstFrameBackgroundOnly':True,'laterChromeAnchoredAtEverySceneCut':True,'numericAndCaptionMotionPreserved':True,'laterSettledCompositionsMatchV5':True,'provisionalCaptionTiming':True,'audioGenerated':False,'chartEntranceChecks':checks,'approvedMotionValues':cfg,'decodedSamples':rows}
(OUT/'qa.json').write_text(json.dumps(q,indent=2)+'\n')
print('Verified all 2760 frames and motion rules.',flush=True)
