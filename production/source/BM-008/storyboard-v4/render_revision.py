from pathlib import Path
import subprocess, hashlib, json
from render_video import scene
P=Path(__file__).parent
BASE=Path('/mnt/data/BM-008-V3-silent-preview.mp4')
OUT=Path('/mnt/data/BM-008-V4-silent-preview.mp4')
assert hashlib.sha256(BASE.read_bytes()).hexdigest()=='88361f3aff49b24f4800ab6b00ed4c41f8abb5dc90a13e48804f5d090b36d50c'
assert scene(4)==480
cmd=['ffmpeg','-y','-hide_banner','-loglevel','error']
subprocess.run(cmd+['-i',str(BASE),'-t','35','-map','0:v:0','-c','copy',str(P/'before.mp4')],check=True)
subprocess.run(cmd+['-ss','43','-i',str(BASE),'-map','0:v:0','-c','copy',str(P/'after.mp4')],check=True)
(P/'concat-v4.txt').write_text("file 'before.mp4'\nfile 'part-05.mp4'\nfile 'after.mp4'\n")
subprocess.run(cmd+['-f','concat','-safe','0','-i',str(P/'concat-v4.txt'),'-c','copy','-movflags','+faststart',str(OUT)],check=True)
def packets(p):
 return json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_packets','-show_data_hash','sha256','-show_entries','packet=pts,data_hash','-of','json',str(p)]))['packets']
a,b=packets(BASE),packets(OUT)
assert len(a)==len(b)==3180
assert [x['pts'] for x in b]==[i*256 for i in range(3180)]
assert all(a[i]['data_hash']==b[i]['data_hash'] for i in list(range(2100))+list(range(2580,3180)))
subprocess.run(cmd+['-i',str(OUT),'-f','null','-'],check=True)
print('VERIFIED',len(b),'frames, 2700 unchanged packets, 480 re-rendered',flush=True)
