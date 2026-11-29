import render as r, subprocess, concurrent.futures, pathlib, json, sys, os
P=pathlib.Path(__file__).parent
N=60

def scene(i):
 out=P/f'part-{i+1:02}.mp4';n=r.D[i]*N
 cmd=['ffmpeg','-y','-hide_banner','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-an','-c:v','libx264','-preset','ultrafast','-crf','18','-pix_fmt','yuv420p','-threads','1','-movflags','+faststart',str(out)]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 minclear=10000
 for k in range(n):
  f=r.Frame(i,k/N);im=f.render();bs=f.bounds
  for name,a in bs:
   assert 0<=a[0]<a[2]<=1080 and 0<=a[1]<a[3]<=1920,(i,k,name,a)
  for j,(name,a) in enumerate(bs):
   for other,b in bs[j+1:]:
    assert min(a[2],b[2])<=max(a[0],b[0]) or min(a[3],b[3])<=max(a[1],b[1]),(i,k,name,other,a,b)
  proc.stdin.write(im.tobytes())
 proc.stdin.close();assert proc.wait()==0
 print('scene',i+1,'rendered',n,flush=True)
 return n
if __name__=='__main__':
 with concurrent.futures.ProcessPoolExecutor(max_workers=3) as ex: ns=list(ex.map(scene,range(6)))
 (P/'concat.txt').write_text(''.join(f"file 'part-{i+1:02}.mp4'\n" for i in range(6)))
 subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-f','concat','-safe','0','-i',str(P/'concat.txt'),'-c','copy','-movflags','+faststart','/mnt/data/BM-008-V4-full-source-render.mp4'],check=True)
 print('DONE',ns,flush=True)
