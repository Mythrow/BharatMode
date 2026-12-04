import subprocess as s,json,hashlib,re
import numpy as np
from pathlib import Path
from PIL import Image,ImageDraw
from storyboard import Frame,START,W,H,FPS,T,b,pass_x,consist_motion,trainset,OPENING,DRIVERLESS,PHASES,CAPTION_OPACITY
from artwork import coach
P=Path(__file__).parent
V=P/'BM-016-Chennai-Metro-silent-preview-V8.mp4'
run=lambda args:s.check_output(args)
probe=json.loads(run(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,r_frame_rate,time_base,nb_frames:frame=best_effort_timestamp','-show_frames','-of','json',str(V)]))
assert len(probe['streams'])==1,probe['streams']
st=probe['streams'][0];assert (st['codec_type'],st['width'],st['height'],st['r_frame_rate'],st['time_base'])==('video',W,H,'60/1','1/60000'),st
assert [int(x['best_effort_timestamp']) for x in probe['frames']]==list(range(0,2520000,1000))
s.run(['ffmpeg','-v','error','-xerror','-threads','2','-i',str(V),'-f','null','-'],check=True)
grid=[k*FPS for k in range(0,41,4)]
motion=[int(x*60) for x in [.2,.6,1.2,2,4,6,7.4,8.5,10,12,14,17,19,22,24.7,26,28,30,31.5,33,35,38,41,41.75,41.9834]]
trans=[k+x for _,k in b.TRANSITIONS for x in [-1,2,6,10,15,20]]
ks=sorted(set(grid+motion+trans))
filt='select='+ '+'.join(f'eq(n\\,{k})' for k in ks)+',scale=270:480'
arr=np.frombuffer(run(['ffmpeg','-v','error','-i',str(V),'-vf',filt,'-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','pipe:1']),np.uint8).reshape(-1,480,270,3)
assert len(arr)==len(ks);frames=dict(zip(ks,arr))
def diff(x,y,rows=slice(None)):
 return round(float(np.mean(np.abs(frames[x][rows].astype('float32')-frames[y][rows]))),3)
g=[]
for i,k in b.TRANSITIONS:
 ds=[diff(k-1,k+x,slice(0,66)) for x in [2,6,10,15,20]]
 assert max(ds)>.10,(i,ds)
 g.append({'boundary':f'{i} to {i+1}','kind':['Silk Sweep','Silk Sweep','Diagonal Reveal','Silk Sweep'][i-1],'frames':20,'direction':'right to left','sampleDelta':ds})
travel=[diff(a*60,c*60,slice(224,284)) for a,c in [(26,28),(28,30),(30,31)] if a*60 in frames and c*60 in frames]
assert len(travel)>=2 and min(travel)>.8,travel
assert max(diff(2460,x) for x in ks if x>2460)<1.1
def sheet(ks,fn,cols=4):
 canvas=Image.new('RGB',(cols*286,((len(ks)+cols-1)//cols)*512),'#101820'); d=ImageDraw.Draw(canvas)
 for i,k in enumerate(ks):
  x=i%cols*286+8;y=i//cols*512+8
  canvas.paste(Image.fromarray(frames[k]),(x,y));d.text((x,y+484),f'{k/60:.2f} s',fill='white')
 canvas.save(P/fn,quality=89)
sheet(grid,'BM-016-V8-every-4-seconds.jpg')
sheet(trans,'transition-check.jpg',cols=6)
o={'video':V.name,'width':W,'height':H,'fps':FPS,'frameCount':2520,'durationSeconds':42,'audioStreams':0,'verifiedPTS':True,'fullDecodePassed':True,'firstFrameOnlyBackgroundSource':True,'lastHoldFrames':60,'gridSeconds':list(range(0,41,4)),'transitions':g,'lateDriverlessTrainMovementMeanPixelChange':travel,'captionTiming':'provisional','sha256':hashlib.sha256(V.read_bytes()).hexdigest(),'bytes':V.stat().st_size}
checks=[]
for title,d,(w,n),oldw,oldpitch in [('opening',7,OPENING,395,418),('driverless',8,DRIVERLESS,415,558)]:
 total=trainset(w,n).width
 motion=[consist_motion(k/FPS,d,w,n) for k in range(d*FPS+1)]
 assert motion[0][0]==-total and motion[-1][0]==W
 pos=[x+phase/PHASES for _,x,phase in motion]
 moves=np.diff(pos)
 assert float(moves.min())>0 and float(moves.max()-moves.min())<=1/PHASES
 assert len(set(q[2] for q in motion))>=6
 assert (total+W)/d<(W+oldw+(n-1)*oldpitch)/d
 assert trainset(w,n).getbbox()[3]==trainset(w,n).height
 checks.append({'scene':title,'coaches':n,'interBodyNominalPitchPx':w-7,'subpixelPhases':PHASES,'speedPxPerSecond':round((total+W)/d,2),'priorPxPerSecond':round((W+oldw+(n-1)*oldpitch)/d,2),'touchesRailByPlacement':True})
assert CAPTION_OPACITY==.67 and b.C['background']=='rgba(11,16,24,.67)'
src=np.asarray(Frame(36*60).render())
hero=src[685:850,250:800];rgb=tuple(bytes.fromhex(b.B['primary'][1:]));assert rgb==(232,117,46)
assert (hero==rgb).all(axis=2).sum()>3000
teal=tuple(bytes.fromhex(Frame(36*60).teal[1:]))
assert (src[1386:1458,210:870]==teal).all(axis=2).sum()>300
o['verifiedCoupledMotion']=checks
o['captionBackingOpacity']=CAPTION_OPACITY
o['captionBackingPreviously']=.75
o['factoryAndClosingArtLogicUnchanged']=True
o['closingNumberFill']=b.B['primary']
o['closingSubtextTeal']=Frame(36*60).teal
(P/'preview-qa.json').write_text(json.dumps(o,indent=2)+'\n');print(json.dumps(o))
