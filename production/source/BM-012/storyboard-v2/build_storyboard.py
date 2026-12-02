import render as R
from test_progress_style import validate
from pathlib import Path
from PIL import Image,ImageDraw
import json,hashlib,base64,io,numpy as np
P=Path(__file__).parent; OUT=P.parent; FR=OUT/'frames';FR.mkdir(exist_ok=True)
progress_qa=validate(R.TKS)
placements=0
for k in range(R.N):
 _,f=R.frame(k,False);placements+=len(f.bounds)
print('geometry states',R.N,flush=True)
samples=set(range(0,R.N,300));samples.add(R.N-1)
for i,d in enumerate(R.D):
 start=R.START[i]
 for rel in [0,.1,.2,.5,1.4,d/2,d-.65,d-.12]:samples.add(min(R.N-1,round((start+rel)*60)))
 for c in R.CUE[i].values():
  for rel in [max(0,c-.05),min(d-.05,c+.5),min(d-.05,c+.9)]:samples.add(min(R.N-1,round((start+rel)*60)))
rows=[];motion=[];min_gap=1e9
for i,d in enumerate(R.D):
 t1=d-1.5;t2=d-.3; a=R.Frame(i,t1,False);b=R.Frame(i,t2,False);A=R.raster(R.svg(R.g(a.hero(),0,R.OFF)),1080,1920);B=R.raster(R.svg(R.g(b.hero(),0,R.OFF)),1080,1920)
 delta=int(np.count_nonzero(np.max(np.abs(np.asarray(A,dtype=np.int16)-np.asarray(B,dtype=np.int16)),axis=2)>12));assert delta>1000,(i,delta);motion.append({'scene':i+1,'localSeconds':[t1,t2],'changedSubjectPixels':delta})
for k in sorted(samples):
 im,f=R.frame(k);art=R.raster(R.svg(R.g(f.hero(),0,R.OFF)),1080,1920);ab=art.getchannel('A').getbbox();assert ab and ab[0]>=48 and ab[2]<=1032 and ab[1]>=610 and ab[3]<1530,(k,ab)
 for lane,s,bb in f.bounds:
  if lane not in ['heading','stat','label']:continue
  x,y,X,Y=map(round,bb);sub=art.getchannel('A').crop((x,y,X,Y));assert not sub.getbbox(),(k,s,sub.getbbox(),bb)
  if lane=='heading':min_gap=min(min_gap,ab[1]-Y)
 fn=f'frame-{k:04}.png';im.save(FR/fn);rows.append({'frame':k,'seconds':k/60,'scene':f.i+1,'file':fn,'sha256':hashlib.sha256((FR/fn).read_bytes()).hexdigest(),'artBounds':ab,'textBounds':f.bounds})
print('rendered',len(rows),'min heading/art',min_gap,flush=True)
for idx in range(0,len(rows),15):
 sub=rows[idx:idx+15];sh=Image.new('RGB',(5*216,3*416),'#20252b');dr=ImageDraw.Draw(sh)
 for j,r in enumerate(sub):
  im=Image.open(FR/r['file']).resize((216,384),Image.Resampling.LANCZOS);x=j%5*216;y=j//5*416;sh.paste(im,(x,y));dr.text((x+7,y+389),f"S{r['scene']} · {r['seconds']:.2f}s",fill='white')
 sh.save(OUT/f'contact-{idx//15+1:02}.jpg',quality=92)
sh=Image.new('RGB',(3*320,2*600),'#20252b');dr=ImageDraw.Draw(sh)
for i in range(6):
 r=min([r for r in rows if r['scene']==i+1],key=lambda r:abs(r['seconds']-(R.START[i+1]-.65)));im=Image.open(FR/r['file']).resize((320,568),Image.Resampling.LANCZOS);x=i%3*320;y=i//3*600;sh.paste(im,(x,y));dr.text((x+7,y+573),f"Scene {i+1} · {r['seconds']:.2f}s",fill='white')
sh.save('/mnt/data/BM-012-storyboard-v2-overview.jpg',quality=94)
items=[]
for r in rows:
 im=Image.open(FR/r['file']);buf=io.BytesIO();im.save(buf,format='JPEG',quality=88,optimize=True);items.append({'seconds':r['seconds'],'scene':r['scene'],'data':'data:image/jpeg;base64,'+base64.b64encode(buf.getvalue()).decode()})
page='''<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>BM-012 — Storyboard V2</title><style>*{box-sizing:border-box}body{background:#0B1018;color:#FFF7EB;font:16px system-ui;margin:0;padding:20px}main{max-width:1220px;margin:auto}h1{font-size:26px}p{color:#c7d1d6}section{display:grid;grid-template-columns:minmax(240px,390px) minmax(240px,1fr);gap:24px}img{max-width:100%;display:block}button{background:#283039;color:#FFF7EB;border:1px solid #56656d;border-radius:6px;padding:10px;cursor:pointer}button[aria-current=true]{border:2px solid #E8752E}#thumbs{display:grid;grid-template-columns:repeat(4,1fr);gap:7px;max-height:600px;overflow:auto}#thumbs button{padding:3px;font-size:12px}#thumbs img{width:100%;margin-bottom:4px}input{width:100%;accent-color:#E8752E}.bar{display:flex;gap:8px;align-items:center;margin:12px 0;flex-wrap:wrap}@media(max-width:640px){section{grid-template-columns:1fr}#hero{max-height:65vh;margin:auto}#thumbs{max-height:260px}}</style></head><body><main><h1>BM-012 · Storyboard V2</h1><p>IIT Guwahati Uses Insects to Turn Food Waste Into Useful Resources</p><p>Native 1080 × 1920 source-rendered frames · 50s provisional timeline at 60fps · sampled frame review, not continuous video · no audio or acoustic alignment. Original conceptual scientific illustrations.</p><section><div><img id="hero" alt="Selected storyboard frame"></div><div><h2 id="label"></h2><p id="narr"></p><div class="bar"><button id="prev">Previous</button><button id="next">Next</button><button id="play">Play sampled states</button></div><input id="slider" type="range" min="0" value="0" aria-label="Storyboard frame"><div id="thumbs"></div></section></main><script>const frames=@@DATA@@,script=@@SCRIPT@@;let i=0,timer=null;const $=x=>document.getElementById(x);frames.forEach((r,j)=>{let b=document.createElement('button');b.innerHTML='<img alt="" src="'+r.data+'">'+r.seconds.toFixed(2)+'s';b.onclick=()=>{stop();show(j)};$('thumbs').append(b)});function show(j){i=Math.max(0,Math.min(j,frames.length-1));let r=frames[i];$('hero').src=r.data;$('label').textContent='Scene '+r.scene+' · '+r.seconds.toFixed(2)+'s';$('narr').textContent=script[r.scene-1];$('slider').value=i;[...$('thumbs').children].forEach((b,j)=>b.setAttribute('aria-current',j===i));}function stop(){clearTimeout(timer);timer=null;$('play').textContent='Play sampled states'}function tick(){if(i>=frames.length-1){stop();return}timer=setTimeout(()=>{show(i+1);tick()},Math.max(70,(frames[i+1].seconds-frames[i].seconds)*1000))}$('prev').onclick=()=>{stop();show(i-1)};$('next').onclick=()=>{stop();show(i+1)};$('slider').max=frames.length-1;$('slider').oninput=e=>{stop();show(+e.target.value)};$('play').onclick=()=>{if(timer)stop();else{if(i===frames.length-1)show(0);$('play').textContent='Pause';tick()}};show(0);</script></body></html>'''
page=page.replace('@@DATA@@',json.dumps(items,separators=(',',':'))).replace('@@SCRIPT@@',json.dumps(R.S));Path('/mnt/data/BM-012-storyboard-v2.html').write_text(page)
qa={'progressColorRasterQA':progress_qa,'nativeDimensions':[1080,1920],'plannedFps':60,'provisionalSeconds':50,'geometryStates':R.N,'textPlacements':placements,'sampleFrames':len(rows),'subjectMotion':motion,'minimumSampledHeadingArtGapPx':min_gap,'captionBackingProgressGapPx':44.5,'fonts':R.META,'audioGenerated':False,'actualAcousticAlignment':False,'continuousVideoRendered':False,'frames':rows};(OUT/'qa.json').write_text(json.dumps(qa,indent=2));(P/'provisional-timing.json').write_text(json.dumps({'sceneDurations':R.D,'sceneStarts':R.START,'timings':R.TIM,'adjustedCueTimes':R.CUE,'provisional':True},indent=2));print(json.dumps({k:v for k,v in qa.items() if k!='frames'}),flush=True)
