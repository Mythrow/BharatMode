import os,sys,subprocess as sp,hashlib,json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from storyboard import Frame,T,FPS,W,H,START
P=Path(__file__).resolve().parent; OUT=P/'BM-016-Chennai-Metro-silent-preview-V5.mp4'
def run(n):
 a,b=n; file=P/f'part-{a:04}.mp4'
 if b<=1650 and file.is_file(): return file.name
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-vf','scale=out_color_matrix=bt709,setsar=1','-c:v','libx264','-threads','2','-preset','ultrafast','-crf','17','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-g','120','-video_track_timescale','60000',str(file)]
 proc=sp.Popen(cmd,stdin=sp.PIPE)
 try:
  last=Frame(T*FPS).render().tobytes() if b>T*FPS else None
  for k in range(a,b):proc.stdin.write(last if k>=T*FPS else Frame(k).render().tobytes())
 finally:
  proc.stdin.close(); code=proc.wait()
 assert code==0,(a,code)
 count=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',str(file)],text=True)
 assert int(count)==b-a,(a,count)
 return file.name
if __name__=='__main__':
 N=(T+1)*FPS; chunk=330;jobs=[(a,min(a+chunk,N)) for a in range(0,N,chunk)]
 with ProcessPoolExecutor(max_workers=min(5,os.cpu_count() or 1)) as pool:
  parts=list(pool.map(run,jobs))
 (P/'parts.txt').write_text(''.join(f"file '{x}'\n" for x in parts))
 sp.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(P/'parts.txt'),'-c','copy','-movflags','+faststart',str(OUT)])
 print(OUT.name,OUT.stat().st_size,hashlib.sha256(OUT.read_bytes()).hexdigest())
