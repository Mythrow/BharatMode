import base64,hashlib,html,io,json,zipfile
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from storyboard import Frame,START,T,FPS,W,H,b
P=Path(__file__).parent;out=P/'frames';out.mkdir(exist_ok=True)
times=list(range(0,T,5)); entries=[]
for sec in times:
 f=Frame(sec*FPS); im=f.render(measure=True); assert im.size==(W,H)
 dest=out/f'BM-016-{sec:02d}s.png';im.save(dest)
 entries.append((sec,dest,im))
qa=[]
for idx,t0 in enumerate(START):
 for rel in (.025,.25,.55,1.2,2.5,4,6):
  f=Frame(int((t0+rel)*FPS));f.render(measure=True)
  if hasattr(f,'measured'):
   head,art=f.measured
   if head and art: assert 580<=art[1] and art[3]<1500 and art[1]-head[3]>=36,(idx,rel,head,art)
   qa.append([idx+1,rel,head,art])
assert not Frame(0).bounds
sheet=Image.new('RGB',(1320,1910),'#111a20');d=ImageDraw.Draw(sheet)
d.text((30,22),'BM-016  /  CHENNAI METRO',font=ImageFont.truetype(str(b.FD/b.FILES['display'][0]),40),fill='#F7EME0'.replace('M','E'))
d.text((32,84),'SILENT STORYBOARD  ·  V1  ·  FIVE-SECOND CHECKPOINTS',font=ImageFont.truetype(str(b.FD/b.FILES['body'][0]),22),fill='#9BCCC1')
tiles=[]
for j,(sec,path,im) in enumerate(entries):
 x=29+j%4*325; y=124+j//4*591
 tile=im.resize((294,523),Image.Resampling.LANCZOS);sheet.paste(tile,(x,y))
 d.text((x,y+532),f'00:{sec:02d}',font=b.font('display',26),fill='#F3E8D9')
 q=io.BytesIO();im.resize((648,1152),Image.Resampling.LANCZOS).save(q,format='JPEG',quality=86,optimize=True)
 tiles.append(f'<figure><img alt="Frame at {sec} seconds" loading="lazy" src="data:image/jpeg;base64,{base64.b64encode(q.getvalue()).decode()}"><figcaption>00:{sec:02d}</figcaption></figure>')
titles=sheet.crop((0,0,1320,1902));titles.save(P/'BM-016-storyboard-every-5-seconds.jpg',quality=92,optimize=True)
(P/'BM-016-storyboard.html').write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>BM-016 · Chennai Metro</title><style>body{background:#111a20;color:#f4eee4;font:16px system-ui;max-width:1180px;padding:20px;margin:auto}h1{margin-bottom:0}p{color:#a9c7c3}a{color:#ffc182}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px}figure{margin:0}img{width:100%;display:block;border-radius:6px}figcaption{padding:.4em 0}</style><h1>BM-016 · Chennai Metro</h1><p>Storyboard V1 · Native source frames every five seconds · Provisional captions, no audio.</p><p>Manufacturing scene uses plain BEML identification for review. <a href="https://www.bemlindia.in/">Official mark reference</a> · <a href="https://www.bemlindia.in/wp-content/uploads/2024/08/Copyright_Policy.pdf">BEML asset policy</a>. No logo clearance assumed.</p><main class="grid">'''+''.join(tiles)+'</main></html>',encoding='utf-8')
with zipfile.ZipFile(P/'BM-016-native-storyboard-frames.zip','w',zipfile.ZIP_DEFLATED) as zip:
 for _,p,_ in entries:zip.write(p,p.name)
(P/'storyboard-qa.json').write_text(json.dumps({'native':[W,H],'sourceFps':FPS,'sampleSeconds':times,'shotStarts':START,'checks':qa,'provisional':True,'logo':'Plain BEML identifier, official artwork rights not verified.'},indent=2)+'\n')
print('Verified',times,len(qa),'scene checkpoints')
