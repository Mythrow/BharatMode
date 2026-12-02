from process_motion import *
import subprocess, concurrent.futures, time
ROOT=Path(__file__).parent.parent
OUT=ROOT/'segments';OUT.mkdir(exist_ok=True)
def segment(i):
 a,b=round(START[i]*FPS),round(START[i+1]*FPS);p=OUT/f'{i+1:02}.mp4';tmp=p.with_suffix('.tmp.mp4')
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','ultrafast','-crf','18','-threads','1','-pix_fmt','yuv420p','-movflags','+faststart',str(tmp)]
 start=time.monotonic();proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 try:
  for k in range(a,b):
   im,f=process_frame(k);proc.stdin.write(im.tobytes())
  proc.stdin.close();assert proc.wait()==0;tmp.replace(p)
 except BaseException:
  proc.kill();proc.wait();raise
 print(i+1,b-a,round(time.monotonic()-start,1),flush=True)
 return p
if __name__=='__main__':
 with concurrent.futures.ProcessPoolExecutor(max_workers=4) as pool: files=list(pool.map(segment,range(6)))
 listfile=OUT/'concat.txt';listfile.write_text(''.join(f"file '{p.name}'\n" for p in files));subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(listfile),'-c','copy','-movflags','+faststart','/mnt/data/BM-012-iit-guwahati-black-soldier-fly-food-waste-review-v4.mp4'],check=True)
