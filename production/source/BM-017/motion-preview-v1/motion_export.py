"""Render and encode BM-017's editable native 60 fps source."""
import json,os,hashlib
import subprocess as sp
from concurrent.futures import ProcessPoolExecutor,as_completed
from pathlib import Path
from storyboard import Frame,W,H,FPS,T
P=Path(__file__).resolve().parent
PARTS=P/'parts'; PARTS.mkdir(exist_ok=True)
OUT=P/'BM-017-NavIC-silent-motion-preview-V1-review.mp4'
N=(T+1)*FPS
def encode(span):
 a,b=span; dst=PARTS/f'part-{a:04}.mp4'; tmp=PARTS/f'.writing-{a:04}.mp4'
 cmd=['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','pipe:0','-an','-filter_threads','1','-vf','scale=out_color_matrix=bt709,setsar=1','-c:v','libx264','-threads','1','-preset','ultrafast','-crf','16','-pix_fmt','yuv420p','-color_range','tv','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-g','120','-video_track_timescale','60000',str(tmp)]
 if a==T*FPS:
  cmd[cmd.index('-g')+1]='1'
  q=cmd.index('-crf');cmd[q:q+2]=['-qp','20']
 p=sp.Popen(cmd,stdin=sp.PIPE)
 try:
  last=None
  for k in range(a,b):
   if k<T*FPS or last is None:
    pixel=Frame(k).render(measure=True).tobytes()
    if k>=T*FPS-1:last=pixel
   else:pixel=last
   p.stdin.write(pixel)
 except BaseException:
  p.kill();p.wait();raise
 finally:
  if p.stdin and not p.stdin.closed:p.stdin.close()
 if p.wait()!=0:raise RuntimeError(f'Encoder failed for {span}')
 cnt=int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',str(tmp)],text=True).strip())
 assert cnt==b-a,(span,cnt)
 tmp.replace(dst)
 return {'file':dst.name,'start':a,'stop':b,'count':cnt}
def work():
 step=252; spans=[(a,min(a+step,T*FPS)) for a in range(0,T*FPS,step)]+[(T*FPS,N)]; items=[]
 with ProcessPoolExecutor(max_workers=min(5,os.cpu_count() or 1)) as pool:
  for f in as_completed([pool.submit(encode,x) for x in spans]):
   result=f.result();items.append(result);print(json.dumps(result),flush=True)
 stitch(items)
def stitch(items):
 items.sort(key=lambda x:x['start']);assert sum(x['count'] for x in items)==N
 (PARTS/'concat.txt').write_text(''.join("file '"+i['file']+"'\n" for i in items))
 sp.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',str(PARTS/'concat.txt'),'-c','copy','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0','-movflags','+faststart+write_colr',str(OUT)],check=True)
 (P/'render-log.json').write_text(json.dumps({'segments':items,'sha256':hashlib.sha256(OUT.read_bytes()).hexdigest(),'bytes':OUT.stat().st_size,'plannedFrameCount':N},indent=2)+'\n')
 print(OUT.name,OUT.stat().st_size,flush=True)
if __name__=='__main__':work()
