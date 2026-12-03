"""Encode/mux approved-source review and verify its actual decoded output."""
from pathlib import Path
from fractions import Fraction
from collections import Counter
import hashlib,json,subprocess,re,sys,shutil,wave
from PIL import Image,ImageDraw
import numpy as n
W=Path(__file__).resolve().parents[1]; O=W/'out'
T=json.loads((O/'timeline.json').read_text()); qas=[json.loads((O/f'qa-{i:02}.json').read_text()) for i in range(1,7)]
M=json.loads((O/'mix-qa.json').read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def exe(c):return subprocess.check_output(c)
def ff(*cmd):return exe(['ffmpeg','-y','-v','error',*map(str,cmd)])
def fp(*args):return json.loads(exe(['ffprobe','-v','error',*map(str,args),'-of','json']))
F=O/'BM-013-narrated-preview-v1.mp4'
concat=O/'segments.txt'
concat.write_text('ffconcat version 1.0\n'+''.join(f"file segment-{row['scene']:02}.mp4\nduration {row['encodedFrames']/60:.9f}\n" for row in qas))
ff('-f','concat','-safe','0','-i',concat,'-i',O/'mix.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-video_track_timescale','60000','-c:a','aac','-b:a','320k','-ar','48000','-movflags','+faststart',F)
probe=fp('-show_streams','-show_format',F)
video,a=probe['streams']
assert (video['width'],video['height'],video['r_frame_rate'],video['pix_fmt'])==(1080,1920,'60/1','yuv420p')
assert a['codec_name']=='aac' and a['channels']==2 and int(a['sample_rate'])==48000
assert abs(float(a['duration'])-T['frames']/60)<.023 and abs(float(video['duration'])-T['frames']/60)<.001
p=fp('-select_streams','v:0','-show_frames','-show_entries','frame=best_effort_timestamp,pkt_duration',F)['frames']
assert len(p)==T['frames']
ptscale=Fraction(video['time_base'])
assert all(Fraction(int(row['best_effort_timestamp']))*ptscale==Fraction(i,60) for i,row in enumerate(p)),[(i,row) for i,row in enumerate(p) if Fraction(int(row['best_effort_timestamp']))*ptscale!=Fraction(i,60)][:8]
# Full decode and freeze check, not merely container arithmetic.
raw=ff('-i',F,'-map','0:v:0','-an','-f','framemd5','-')
decoded_hash=[r.decode().split(',')[-1].strip() for r in raw.splitlines() if r and not r.startswith(b'#')]
assert len(decoded_hash)==T['frames']
dupes=[i for i in range(1,len(decoded_hash)) if decoded_hash[i]==decoded_hash[i-1]]
freeze_start=T['frames']-T['silentHoldFrames']
premature=[i for i in dupes if i<freeze_start-2]
longest=0;run=0;prev=-2
for i in premature:
 run=run+1 if i==prev+1 else 1;longest=max(longest,run);prev=i
assert longest<=2,(longest,premature[:35])
# The source repeats one exact RGB frame. Validate that encoded drift is limited
# to H.264 rounding, with no visible movement during the hold.
size=1080*1920*3//2
tailbytes=ff('-ss',str(freeze_start/60),'-i',F,'-an','-frames:v',T['silentHoldFrames'],'-pix_fmt','yuv420p','-f','rawvideo','-')
tailimages=n.frombuffer(tailbytes,n.uint8).reshape(-1,size)
assert len(tailimages)==T['silentHoldFrames']
fref=tailimages[-1].astype('int16')
hold_max=0;hold_mean=0.
for z in tailimages:
 diff=n.abs(z.astype('int16')-fref);hold_max=max(hold_max,int(diff.max()));hold_mean=max(hold_mean,float(diff.mean()))
assert hold_max<=3 and hold_mean<=.002,(hold_max,hold_mean)
# Validate the actual encoded audio and end hold.
PCM=n.frombuffer(ff('-i',F,'-map','0:a:0','-f','f32le','-'),dtype='<f4').reshape(-1,2)
assert n.isfinite(PCM).all() and len(PCM)>=round(T['frames']*800)
pk=float(n.max(n.abs(PCM)));assert pk<.995
tail=PCM[round((M['audibleFadeEndSeconds']+.03)*48000):round(T['frames']*800)]
assert float(n.max(n.abs(tail)))<.0005,(float(n.max(n.abs(tail))),M['audibleFadeEndSeconds'])
p0=subprocess.run(['ffmpeg','-hide_banner','-i',str(F),'-map','0:a:0','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True)
assert p0.returncode==0
s=p0.stderr.split('Summary:')[-1];(O/'ebur128.txt').write_text(s)
lufs=re.search(r'I:\s+(-?\d+(?:\.\d+)?) LUFS',s); dbtp=re.search(r'Peak:\s+(-?\d+(?:\.\d+)?) dBFS',s)
assert lufs and dbtp and float(dbtp.group(1))<0
samples=sorted([x for q in qas for x in q['sampled']],key=lambda x:x['frame'])
frames=[x['frame'] for x in samples]
dest=O/'decoded-samples';dest.mkdir(exist_ok=True)
select='+'.join(rf'eq(n\,{k})' for k in frames)
ff('-i',F,'-an','-vf','select='+select,'-fps_mode','passthrough','-q:v','2',dest/'frame-%03d.jpg')
imgs=sorted(dest.glob('*.jpg')); assert len(imgs)==len(frames)
for img in imgs:
 with Image.open(img) as im:assert im.size==(1080,1920);im.load()
# Native decoded → 360 px mobile-scale overview and inspection contacts.
def contact(seq,out,w,cols=3):
 tile_h=round(w*16/9); rows=(len(seq)+cols-1)//cols
 board=Image.new('RGB',(cols*w,rows*(tile_h+24)),'#283039');d=ImageDraw.Draw(board)
 for j,(k,impath) in enumerate(seq):
  x=(j%cols)*w;y=(j//cols)*(tile_h+24)
  with Image.open(impath) as im:board.paste(im.resize((w,tile_h),Image.Resampling.LANCZOS),(x,y))
  d.text((x+7,y+tile_h+4),f"Scene {k['scene']} · {k['seconds']:.2f}s",fill='#FFF7EB')
 board.save(out,quality=93)
pair=list(zip(samples,imgs));overview=[]
checks=O/'inspection';checks.mkdir(exist_ok=True)
for sc in range(1,7):
 x=[q for q in pair if q[0]['scene']==sc]
 m=T['scenes'][sc-1];preferred=m['startFrame']+m['speechFrames']-22
 overview.append(min(x,key=lambda v:abs(v[0]['frame']-preferred)))
 contact(x,checks/f'scene-{sc:02}.jpg',250,4)
contact(overview,O/'BM-013-narrated-preview-v1-overview.jpg',360,3)
(O/'spatial-states.json').write_text(json.dumps({'states':[x['spatial'] for x in samples]},separators=(',',':'))+'\n')
subprocess.run([sys.executable,str(W/'repo/src/spatial_layout.py'),str(O/'spatial-states.json'),'--report',str(O/'spatial-results.json')],check=True)
qa={'encoding':{'durationSeconds':T['frames']/60,'width':1080,'height':1920,'fps':60,'frames':T['frames'],'fullDecode':True,'exactConsecutivePts':True,'probe':probe['format']['format_name'],'isolatedRepeatedFramesBeforeHold':len(premature),'longestNonHoldRepeatedRun':longest,'intentionalFinalSilentHoldFrames':T['silentHoldFrames'],'holdCodecDriftMaxCodeValue':hold_max,'holdCodecDriftMeanCodeValue':hold_mean,'encodedAudioPeak':pk,'encodedIntegratedLufs':float(lufs.group(1)),'encodedTruePeakDbtp':float(dbtp.group(1)),'silentTailPcmPeak':float(n.max(n.abs(tail)))},'colorAndCaption':{'progressRaster':json.loads((O/'progress-qa.json').read_text()),'nativeDecodedSamples':len(samples),'authoredGeometryFrames':sum(q['authoredGeometryFrames'] for q in qas),'minimumMeasuredHeadingToArtGap':min(x['headlineGap'] for x in samples),'captionBackingToProgressGapPx':44.5},'files':{n.name:{'sha256':sha(n),'bytes':n.stat().st_size} for n in (F,O/'BM-013-narrated-preview-v1-overview.jpg')},'mix':M,'frameCheckpoints':[{'frame':x['frame'],'scene':x['scene'],'seconds':x['seconds']} for x in samples],'limitations':['Private review only. Owner audio approval precedes this mix. Final device listening, Shorts overlay review, independently confirmed music rights, final video and publication approvals remain separate.']}
(O/'preview-qa.json').write_text(json.dumps(qa,indent=2)+'\n');print(json.dumps({k:v for k,v in qa.items() if k not in ('frameCheckpoints','colorAndCaption')},indent=2))
