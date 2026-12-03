"""Verify scope at all native storyboard checkpoints, and decode the entire preview."""
from pathlib import Path
import os,json,subprocess,hashlib,collections,math
from fractions import Fraction
import numpy as np
from PIL import Image,ImageDraw
import render as R
from test_progress_style import validate

original=Path(os.environ['BM_V1_OUT']);out=Path(os.environ['BM_VIDEO_OUT'])
video=out/'BM-014-ivory-care-silent-preview-v2.mp4'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def call(*argv):return subprocess.check_output(argv)
def dump(name,data):(out/name).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
def union(bxs):return [min(b[0] for b in bxs),min(b[1] for b in bxs),max(b[2] for b in bxs),max(b[3] for b in bxs)]
root=R.P.parent
old=root/'storyboard-v1'
for name in ('render.py','avatar.svg','fastsvg.py','progress_style.py','test_progress_style.py','tokens.json'):
 assert (old/name).read_bytes()==(R.P/name).read_bytes(),name
assert (R.P/'art.py').read_text().replace("stroke=b['ivory']; ink=theme['text'];","stroke=theme['teal']; ink=theme['text'];",1)==(old/'art.py').read_text()
progress=validate(R.TKS)
st=json.loads(call('ffprobe','-v','error','-show_streams','-show_format','-of','json',str(video)))
assert len(st['streams'])==1
v=st['streams'][0]
assert v['codec_name']=='h264' and v['codec_type']=='video' and v['pix_fmt']=='yuv420p'
assert [v['width'],v['height']]==[R.W,R.H] and Fraction(v['avg_frame_rate'])==60
assert float(st['format']['duration'])==46.0 and v['color_space']=='bt709'
dec=call('ffmpeg','-v','error','-xerror','-i',str(video),'-map','0:v:0','-f','framemd5','-').decode().splitlines()
pts=[]; hashes=[]
for row in dec:
 if row.startswith('#'):continue
 a=row.split(',');pts.append(int(a[2]));hashes.append(a[5].strip())
assert pts==list(range(R.N+60)),(len(pts),pts[:5],pts[-5:])
def runs(x):return [(k,len(list(g))) for k,g in __import__('itertools').groupby(x)]
run=runs(hashes); max_pre=max(n for _,n in runs(hashes[:R.N]));hold_unique=len(set(hashes[-60:]))
# Lossy interframes may encode subtly differently before settling but the rendered hold is a single source frame.
assert max_pre<=8,(max_pre,run[-8:])
assert hold_unique<=8,hold_unique
checkpoints=json.loads((original/'qa.json').read_text())['frames']
identical=[];deltas=[]
for row in checkpoints:
 k=row['frame'];im,f=R.frame(k)
 source=original/'frames'/row['file'];assert sha(source)==row['sha256']
 old_px=np.array(Image.open(source)); px=np.array(im); coords=np.argwhere(np.any(px!=old_px,axis=2))
 if f.i!=3:
  assert not len(coords),(k,len(coords));identical.append(k)
 else:
  assert len(coords)>500,(k,len(coords))
  y,x=coords.min(axis=0);Y,X=coords.max(axis=0)+1
  assert 181<=x<X<=918 and 874<=y<Y<=1159,(k,x,y,X,Y)
  deltas.append({'frame':k,'seconds':k/60,'changedPixels':len(coords),'bounds':[int(x),int(y),int(X),int(Y)]})
# Inspect the actual encoded samples at every five seconds plus scene-entry, bridge, and settled states.
sel=sorted(set(range(0,R.N+60,300))|{570,960,1620,1626,1710,1764,1908,2010,2069,2070,2640,2759})
path=out/'decoded';path.mkdir(exist_ok=True)
for p in path.glob('f-*.png'):p.unlink()
selector='+'.join(f'eq(n,{x})' for x in sel)
subprocess.run(['ffmpeg','-v','error','-xerror','-y','-i',str(video),'-vf',f"select='{selector}'",'-fps_mode','vfr',str(path/'f-%02d.png')],check=True)
png=sorted(path.glob('f-*.png'));assert len(png)==len(sel)
rows=[]
for k,p in zip(sel,png):
 decoded=np.asarray(Image.open(p).convert('RGB')).astype('int16')
 expected=np.asarray(R.frame(min(k,R.N-1))[0]).astype('int16')
 mad=float(np.mean(np.abs(decoded-expected)))
 assert mad<2.75,(k,mad)
 rows.append({'frame':k,'seconds':k/R.FPS,'decodedMeanAbsoluteRGBError':mad})
def sheet(label,indices,ncol=5):
 wanted=[(k,p) for k,p in zip(sel,png) if k in indices]
 w=264;h=470;g=48; sheet=Image.new('RGB',(ncol*w,math.ceil(len(wanted)/ncol)*(h+g)),R.B['graphite']);D=ImageDraw.Draw(sheet)
 for j,(k,p) in enumerate(wanted):
  x=(j%ncol)*w;y=(j//ncol)*(h+g)
  im=Image.open(p).convert('RGB').resize((w-8,h-10),Image.Resampling.LANCZOS);sheet.paste(im,(x+4,y+4))
  D.text((x+12,y+h+8),f'{k/60:05.2f}s  |  f{k}',fill=R.B['ivory'])
 sheet.save(out/label,quality=93,optimize=True)
sheet('BM-014-preview-every-5-seconds.jpg',set(range(0,R.N+60,300)))
sheet('BM-014-care-inspection.jpg',{1620,1626,1710,1764,1908,2010,2069,2070},4)
print('Decoded frames verified:',len(pts),'native scope samples:',len(identical),len(deltas),flush=True)
dump('qa.json',{'preview':'V2','resolution':[R.W,R.H],'fps':60,'decodedFrames':len(pts),'timeBasePtsConsecutive':True,'durationSeconds':46.0,'plannedVisualSeconds':45,'silentHoldFrames':60,'silentHoldDecodedUniqueHashes':hold_unique,'maximumDuplicateRunBeforeHold':max_pre,'streams':['h264'],'audioGenerated':False,'captionTiming':'Provisional storyboard timing; not acoustically aligned.','sourceChange':'Scene 4 care artwork strokes only: approved brand Warm Ivory, #FFF7EB, in place of teal. Background, original saffron pulse, text, wording, timings and other scenes unchanged.','sha256':sha(video),'bytes':video.stat().st_size,'scopeCheckpointsUnchanged':identical,'scopeCheckpointsCareArtworkChanges':deltas,'decodedVisualSamples':rows,'fonts':R.META,'progressColorChecks':progress,'sourceDependencies':{p.name:sha(p) for p in sorted(R.P.iterdir()) if p.suffix in ('.py','.json','.svg')},'scriptSha256':sha(root/'script-v1.json')})
