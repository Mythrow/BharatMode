"""Full native BM-014 preview using the owner-approved chart-typewriter opener."""
from concurrent.futures import ProcessPoolExecutor
import subprocess
import variant_c_chart_typewriter as opener

R=opener.R
OUT=opener.OUT
OUT.mkdir(parents=True,exist_ok=True)
NAME='BM-014-silent-preview-v6.mp4'
def at(i,k):
 t=k/R.FPS-R.START[i]
 if i==0:return opener.frame(t)
 f=opener.ChartTypeFrame(i,t,True)
 return f.run(),f
def pipe(i):
 a,z=(round(R.START[j]*R.FPS) for j in (i,i+1))
 p=OUT/f'scene-{i+1:02}.mp4'
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-video_size','1080x1920','-framerate','60','-i','pipe:0','-an','-c:v','libx264','-threads','2','-preset','ultrafast','-crf','17','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709','-movflags','+faststart',str(p)]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 try:
  for k in range(a,z):
   im,_=at(i,k);last=im.tobytes()
   proc.stdin.write(last)
  if i==len(R.D)-1:
   for _ in range(R.FPS):proc.stdin.write(last)
 finally:
  proc.stdin.close()
  assert proc.wait()==0
 n=int(subprocess.check_output(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',str(p)]))
 assert n==z-a+(R.FPS if i==len(R.D)-1 else 0),(i,n)
 print('Full V6 scene',i+1,'complete',n,flush=True)
 return p.resolve()
def main():
 # Existing geometry check also exercises every partial label and late cue.
 for i in range(1,len(R.D)):
  for k in range(round(R.D[i]*R.FPS)):
   f=opener.ChartTypeFrame(i,k/R.FPS,False);f.run()
 print('Chart label geometry passed on every scene state',flush=True)
 with ProcessPoolExecutor(max_workers=5) as ex:
  segments=list(ex.map(pipe,range(len(R.D))))
 join=OUT/'concat.txt';join.write_text(''.join(f"file '{s}'\n" for s in segments))
 subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(join),'-map','0:v:0','-c','copy','-movflags','+faststart',str(OUT/NAME)],check=True)
if __name__=='__main__':main()
