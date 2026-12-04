"""Revision-specific native Scene 2 renderer and 1080p60 chat delivery encoder."""
import os, subprocess as sp, hashlib, json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from storyboard import Frame,W,H,FPS,START,T
from motion_export import OUT
P=Path(__file__).resolve().parent
ORIG=Path(os.environ.get('BM017_V1_BASELINE',P.parent/'BM-017-NavIC-silent-motion-preview-V1-review.mp4'))
BASE_SHA='6536fb721d5a44e7fe275a86c3b9c8dfbb287824d56242ac6c169c214520da08'
A,B=map(lambda t:round(t*FPS),START[1:3])
END=T*FPS
PART=P/'parts'
BSF='h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0'
COLOR=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
RAW=['-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate','60','-i','pipe:0']
CMD=['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y']
def native(span):
 a,b=span; dst=PART/f'patch-{a:04}.mkv'
 p=sp.Popen(CMD+RAW+['-an','-filter_threads','1','-vf','scale=out_color_matrix=bt709,setsar=1,format=yuv420p','-c:v','ffv1','-threads','1',*COLOR,str(dst)],stdin=sp.PIPE)
 try:
  for k in range(a,b):p.stdin.write(Frame(k).render(measure=True).tobytes())
 finally:
  p.stdin.close()
 assert p.wait()==0,(a,b)
 print('Native revised scene frames',a,b,flush=True)
 return dst
def encode_hold():
 p=PART/'review-hold.mp4'
 cmd=CMD+RAW+['-vf','scale=out_color_matrix=bt709,setsar=1','-an','-c:v','libx264','-threads','2','-preset','fast','-profile:v','high','-pix_fmt','yuv420p','-bf','0','-g','1','-qp','22','-bsf:v',BSF,*COLOR,'-video_track_timescale','60000',str(p)]
 data=Frame(END-1).render(measure=True).tobytes()
 ff=sp.Popen(cmd,stdin=sp.PIPE)
 for _ in range(FPS):ff.stdin.write(data)
 ff.stdin.close()
 assert ff.wait()==0
def main():
 assert hashlib.sha256(ORIG.read_bytes()).hexdigest()==BASE_SHA
 PART.mkdir(exist_ok=True);step=176
 spans=[(a,min(a+step,B)) for a in range(A,B,step)]
 with ProcessPoolExecutor(max_workers=5) as ex:
  hold=ex.submit(encode_hold)
  paths=list(ex.map(native,spans));hold.result()
 # Repackage the unchanged spans from the hash-verified motion master. All changed pictures are rendered from editable SVG source.
 ins=['-i',str(ORIG)]+sum((['-i',str(p)] for p in paths),[])
 fs=[f'[0:v]trim=end_frame={A},setpts=N/(60*TB)[pre]',f'[0:v]trim=start_frame={B}:end_frame={END},setpts=N/(60*TB)[post]']
 mid=[]
 for i in range(len(paths)):
  name=f's{i}';mid.append(f'[{name}]');fs.append(f'[{i+1}:v]setpts=N/(60*TB)[{name}]')
 fs.append(f'[pre]{"".join(mid)}[post]concat=n={len(paths)+2}:v=1:a=0,fps=60,setsar=1[v]')
 main=PART/'review-main.mp4'
 sp.run(CMD+ins+['-filter_complex_threads','2','-filter_complex',';'.join(fs),'-map','[v]','-an','-c:v','libx264','-threads','4','-preset','fast','-profile:v','high','-pix_fmt','yuv420p','-bf','0','-g','120','-crf','19','-maxrate','2210k','-bufsize','1000k','-bsf:v',BSF,*COLOR,'-video_track_timescale','60000',str(main)],check=True)
 files=PART/'review-concat.txt'; files.write_text("file 'review-main.mp4'\nfile 'review-hold.mp4'\n")
 sp.run(CMD+['-f','concat','-safe','0','-i',str(files),'-c','copy','-bsf:v',BSF,'-movflags','+faststart+write_colr',str(OUT)],check=True)
 assert OUT.stat().st_size<20*1024*1024,OUT.stat().st_size
 data={'sha256':hashlib.sha256(OUT.read_bytes()).hexdigest(),'bytes':OUT.stat().st_size,'plannedFrameCount':END+FPS,'baseSha256':BASE_SHA,'nativeChangedSpan':[A,B],'segments':[{'file':main.name,'count':END},{'file':'review-hold.mp4','count':FPS}]}
 (P/'render-log.json').write_text(json.dumps(data,indent=2)+'\n')
 print(json.dumps(data),flush=True)
if __name__=='__main__':main()
