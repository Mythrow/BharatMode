"""Create the owner-facing review sequence from the unchanged native checkpoint set."""
import argparse,json,re,hashlib
from pathlib import Path
from PIL import Image,ImageDraw
parser=argparse.ArgumentParser()
parser.add_argument('out',type=Path,help='Completed review.py output directory')
out=parser.parse_args().out
qa=json.loads((out/'qa.json').read_text());timing=json.loads((out/'provisional-timing.json').read_text())
original=(out/'BM-014-storyboard-v1.html').read_text()
m=re.search(r'const frames=(\[.*?\]),script=',original); assert m
stride=5*qa['targetFps']
by_frame={a['f']:a for a in json.loads(m.group(1))}
indices=list(range(0,timing['frameCount'],stride))
frames=[by_frame[k] for k in indices]
assert [f['t'] for f in frames]==list(range(0,45,5))
sheet=Image.new('RGB',(1080,2077),'#283039');draw=ImageDraw.Draw(sheet)
checkpoints={r['frame']:r for r in qa['frames']}
for j,f in enumerate(frames):
 row=checkpoints[f['f']];p=out/'frames'/row['file']
 assert hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256']
 im=Image.open(p); assert im.size==(1080,1920)
 x=(j%3)*360+8;y=(j//3)*689+8
 sheet.paste(im.resize((344,612),Image.Resampling.LANCZOS),(x,y))
 draw.text((x+10,y+632),f"{int(f['t'])//60:02}:{int(f['t'])%60:02}  |  SCENE {f['s']}",fill='#FFF7EB')
sheet.save(out/'BM-014-storyboard-every-5-seconds.jpg',quality=94,optimize=True)
new=original[:m.start(1)]+json.dumps(frames,separators=(',',':'))+original[m.end(1):]
new=new.replace('Silent native 1080 × 1920 checkpoints on a provisional 60 fps timeline. The 45-second timing is estimated. Checkpoint playback is not a continuous video, and no narration audio is included.','Nine original frames at exact five-second intervals from 0:00 to 0:40. The silent 45-second storyboard timing is provisional. At 0:45 the timeline ends, so there is no frame at that timestamp.')
new=new.replace('STORYBOARD V1','STORYBOARD V1 · EVERY 5 SECONDS')
(out/'BM-014-storyboard-every-5-seconds.html').write_text(new)
data={'frameIndices':indices,'timestampSeconds':[f['t'] for f in frames],'frameCount':timing['frameCount'],'checkpointCount':len(frames),'frameSha256':[checkpoints[k]['sha256'] for k in indices],'sourceUnchanged':True,'provisional':True}
for name in ('BM-014-storyboard-every-5-seconds.jpg','BM-014-storyboard-every-5-seconds.html'):
 data[name]={'sha256':hashlib.sha256((out/name).read_bytes()).hexdigest(),'bytes':(out/name).stat().st_size}
(out/'regular-review.json').write_text(json.dumps(data,indent=2)+'\n')
print('Verified frames at:',data['timestampSeconds'])
