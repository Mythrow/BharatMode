"""Exact storyboard renderer to silent native MP4; no prior export used as input."""
import os,sys,subprocess,functools,json,shutil
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import render as R

OUT=Path(os.environ['BM_VIDEO_OUT']);OUT.mkdir(parents=True,exist_ok=True)
N=R.N; FPS=R.FPS; HOLD=FPS
# Only reuse identical SVG inputs; this does not quantize elapsed time or alter pixels.
R.raster=functools.lru_cache(maxsize=5)(R.raster)
def bounds(i):return round(R.START[i]*FPS),round(R.START[i+1]*FPS)
def pipe(i):
 k,stop=bounds(i)
 dest=OUT/f'scene-{i+1:02}.mp4'
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-video_size',f'{R.W}x{R.H}','-framerate',str(FPS),'-i','pipe:0','-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709','-movflags','+faststart',str(dest)]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 try:
  for frame in range(k,stop):
   im,_=R.frame(frame)
   last=im.tobytes()
   proc.stdin.write(last)
   if frame%120==0:print(f'scene {i+1}: {frame-k}/{stop-k}',flush=True)
  if stop==N:
   for _ in range(HOLD):proc.stdin.write(last)
 finally:
  proc.stdin.close()
  status=proc.wait()
 assert status==0,(i,status)
 expected=stop-k+(HOLD if stop==N else 0)
 observed=int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-count_frames','-show_entries','stream=nb_read_frames','-of','csv=p=0',str(dest)]))
 assert observed==expected,(i,observed,expected)
 print(f'Scene {i+1} complete: {observed} frames',flush=True)
 return dest.resolve()
def main():
 with ProcessPoolExecutor(max_workers=min(5,os.cpu_count() or 1)) as pool:
  scenes=list(pool.map(pipe,range(len(R.D))))
 concat=OUT/'concat.txt'
 concat.write_text(''.join(f"file '{s}'\n" for s in scenes))
 dest=OUT/'BM-014-ivory-care-silent-preview-v2.mp4'
 subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(concat),'-map','0:v:0','-c','copy','-movflags','+faststart',str(dest)],check=True)
 print(dest,flush=True)
if __name__=='__main__':main()
