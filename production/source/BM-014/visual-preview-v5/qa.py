"""Verify opening and staggered entrances in both source and decoded silent preview."""
import json,hashlib,math,os,subprocess
from itertools import groupby
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
import render as R
from test_progress_style import validate

out=Path(os.environ['BM_VIDEO_OUT'])
name='BM-014-silent-preview-v5.mp4'
dest=out/name
def call(*args):return subprocess.check_output(args)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for name0 in ['art.py','avatar.svg','tokens.json','progress_style.py','fastsvg.py']:
 assert (R.P/name0).read_bytes()==(R.P.parent/'visual-preview-v4'/name0).read_bytes(),name0
for k in range(R.N):R.frame(k,False)
progress=validate(R.TKS)
a,f=R.frame(0)
bg=Image.new('RGBA',(R.W,R.H),f.bg);bg.alpha_composite(R.raster(R.svg(f.bgart()),R.W,R.H))
assert not f.bounds and not f.artbounds and np.array_equal(np.asarray(a),np.asarray(bg.convert('RGB')))
entries=[]
for k,head_expected in [(0,[]),(8,['INDIA · 2010–2026']),(13,['INDIA · 2010–2026','AIDS-related']),(23,['INDIA · 2010–2026','AIDS-related','deaths'])]:
 im,f=R.frame(k)
 assert [s for lane,s,_ in f.bounds if lane=='heading']==head_expected
 assert not f.artbounds
 entries.append({'frame':k,'headingParts':head_expected})
for k in (33,37,39,52):
 _,f=R.frame(k,False)
 assert bool(f.artbounds)==(k/60>=R.OPEN['baseline_rail'])
 entries.append({'frame':k,'baselineVisible':bool(f.artbounds)})
# On source frames after scene 1, only the pill's rectangle and centered text may differ.
import importlib.util
sp=importlib.util.spec_from_file_location('prior_visual',(R.P.parent/'visual-preview-v4'/'render.py'))
old=importlib.util.module_from_spec(sp);sp.loader.exec_module(old)
isolated=[]
for k in (570,632,900,960,1200,1560,1620,1800,2069,2070,2100,2400,2699):
 p0=np.asarray(old.frame(k)[0]);p1=np.asarray(R.frame(k)[0])
 y,x=np.where(np.any(p0!=p1,axis=2))
 assert len(x)>1000 and x.min()>=746 and x.max()<=1009 and y.min()>=98 and y.max()<=168,(k,x.min(),x.max(),y.min(),y.max())
 isolated.append(k)
pill_label,_=R.measure('PUBLIC HEALTH','topic',29)
gap=(R.PILL[2]-R.PILL[0]-(pill_label[2]-pill_label[0]))/2
assert R.PILL[2]==1008 and R.PILL[0]==748 and gap>=23
for i in (0,1):
 f=R.Frame(i,2.02 if i==0 else 1.32,False)
 art=R.raster(R.svg(R.g(f.hero(),0,R.OFF)),R.W,R.H,2).getchannel('A').point(lambda a: 255 if a>=20 else 0)
 # No end tick outside the bar's actual vertical extent.
 assert not art.crop((905,868,929,875)).getbbox()
 assert not art.crop((905,906,929,916)).getbbox()
# Check the last-scene visual rails before any percent fill can move.
motion=[]
for t,expected in ((.05,(0,0,0)),(.23,(1,0,0)),(.48,(1,1,0)),(.72,(1,1,1)),(1.15,(1,1,1))):
 f=R.Frame(4,t,False)
 art=R.raster(R.svg(R.g(f.hero(),0,R.OFF)),R.W,R.H,2)
 alpha=np.asarray(art.getchannel('A'))
 bands=[(890,980),(1129,1219),(1368,1458)]
 coverage=[int(np.count_nonzero(alpha[y:Y,160:920]>15)) for y,Y in bands]
 assert tuple(int(v>150) for v in coverage)==expected,(t,coverage)
 assert t<min(R.CUE[4].values())
 motion.append({'secondsIntoScene':t,'rasterCoverageByRow':coverage,'rowsVisible':list(expected)})
# Before, during and settled evidence for support-text motion. The rendered value/caption words remain unchanged.
label_states=[]
for i,query,delay in [(0,'2010 baseline',R.OPEN['baseline_label']),(1,'2026 estimate',R.CUE[1]['change']),(2,'FY 2014–15',0),(3,'Treatment',R.CUE[3]['treatment']),(4,'Suppressed · of those on treatment',.60)]:
 b=[]
 for dt in (.02,.20,.43):
  f=R.Frame(i,delay+dt,False);f.run()
  b.append(next(box for lane,s,box in f.bounds if lane=='label' and s==query))
 assert b[0][1]>b[1][1]>b[2][1],(i,b)
 label_states.append({'scene':i+1,'label':query,'cueSeconds':delay,'topPositions':[a[1] for a in b]})
video=json.loads(call('ffprobe','-v','error','-show_streams','-show_format','-of','json',str(dest)))
assert len(video['streams'])==1
s=video['streams'][0]; assert s['codec_name']=='h264' and s['width']==1080 and s['height']==1920 and s['avg_frame_rate']=='60/1'
lines=call('ffmpeg','-v','error','-xerror','-i',str(dest),'-map','0:v:0','-pix_fmt','yuv420p','-f','framemd5','-').decode().splitlines()
pts=[]; md5=[]
for l in lines:
 if l.startswith('#'):continue
 fields=[s.strip() for s in l.split(',')];pts.append(int(fields[2]));md5.append(fields[-1])
assert pts==list(range(2760))
pre=max(len(list(g)) for _,g in groupby(md5[:2700]));hold=len(set(md5[-60:]));assert pre<=8 and hold<=8,(pre,hold)
regular=set(range(0,2760,300))
extra={3,8,13,18,23,29,33,37,39,52,570,960,1620,1800,2069,2070,2073,2084,2099,2113,2139,2200,2228,2570,2759}
baseline_sets=[[45,60,81,111,120],[576,591,612,642,649]]
sel=sorted(regular|extra|set(sum(baseline_sets,[])))
p=out/'decoded-v5';p.mkdir(exist_ok=True)
for f in p.glob('f-*.png'):f.unlink()
selector='+'.join(f'eq(n,{k})' for k in sel)
subprocess.run(['ffmpeg','-v','error','-xerror','-y','-i',str(dest),'-vf',f"select='{selector}'",'-fps_mode','vfr',str(p/'f-%02d.png')],check=True)
picks=sorted(p.glob('f-*.png'));assert len(picks)==len(sel)
samples=[]
for k,pic in zip(sel,picks):
 im=np.asarray(Image.open(pic).convert('RGB')).astype('int16');ref=np.asarray(R.frame(min(k,R.N-1))[0]).astype('int16')
 err=float(np.mean(np.abs(im-ref)));assert err<2.75,(k,err)
 samples.append({'frame':k,'seconds':k/60,'decodedMeanAbsoluteRGBError':err})
baseline_evidence=[]
for group in baseline_sets:
 widths=[]
 for k in group:
  index=sel.index(k)
  A=np.asarray(Image.open(picks[index]).convert('RGB'),dtype='int16')[876:916,159:924]
  red,green,blue=np.moveaxis(A,2,0)
  bright=(green-red>36)&(blue-red>30)&(green>94)
  widths.append(int(np.count_nonzero(bright.sum(axis=0)>4)))
 assert widths[0]<widths[1]<widths[2]<widths[3]<=widths[4] and widths[-1]>=744,widths
 baseline_evidence.append({'frames':group,'decodedTealFillWidthPx':widths})
def grid(indices,file,ncol=5):
 pics=[(k,p) for k,p in zip(sel,picks) if k in indices]
 image=Image.new('RGB',(264*ncol,518*math.ceil(len(pics)/ncol)),R.B['graphite']);d=ImageDraw.Draw(image)
 for j,(k,p) in enumerate(pics):
  x=(j%ncol)*264;y=(j//ncol)*518
  image.paste(Image.open(p).resize((256,456),Image.Resampling.LANCZOS),(x+4,y+4))
  d.text((x+13,y+474),f'{k/60:05.2f}s  |  f{k}',fill=R.B['ivory'])
 image.save(out/file,quality=93,optimize=True)
grid(regular,'BM-014-preview-v5-every-5-seconds.jpg')
grid({0,3,8,13,18,23,29,39,60,120},'opening-entrance-inspection.jpg')
Image.open(picks[0]).save(out/'BM-014-v5-opening-frame.png')
record={'sha256':sha(dest),'bytes':dest.stat().st_size,'fps':60,'resolution':[1080,1920],'durationSeconds':46,'decodedFrames':len(pts),'uniqueHoldFramesAfterEncode':hold,'longestUnintendedDuplicateRun':pre,'audioGenerated':False,'captionTiming':'provisional','geometryStates':R.N,'fontEvidence':R.META,'progressColorChecks':progress,'preFillChartEntrances':motion,'supportingTextEntrances':label_states,'decodedSampleComparison':samples,'observedBaselineFill':baseline_evidence,'openingBackgroundOnlySourcePixelExact':True,'openingEntranceStates':entries,'pillOnlySourceDifferenceLaterSamples':isolated,'subjectPill':{'bounds':R.PILL,'computedTextSidePaddingPx':gap,'addedHorizontalPaddingPerSidePx':14},'ownerNotes':['Frame zero contains only the existing background.','Branding, title, labels and chart stage in; the baseline has no cursor.','Pill text size and right edge are unchanged. Later samples differ only inside the subject pill.']}

(out/'qa.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
print('Verified background-only first frame, staged opening, padded pill, full decode and five-second review sheet.',flush=True)
