"""Generate inspectable native checkpoints and travel/geometry QA for BM-013."""
import os,json,math,hashlib,base64,io,sys,platform
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
import render as R
from test_progress_style import validate
sys.path.insert(0,str(R.P.parents[3]/'src'))
from spatial_layout import inspect_layout
OUT=Path(os.environ['BM_BOARD_OUT']); OUT.mkdir(parents=True,exist_ok=True)
FR=OUT/'frames'; FR.mkdir(exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def pngbuf(im,quality=84):
 b=io.BytesIO();im.save(b,format='JPEG',quality=quality,optimize=True);return b.getvalue()
progress=validate(R.TKS); geometric=0
for k in range(R.N):
 _,f=R.frame(k,False);geometric+=len(f.bounds)
print('Checked frame states:',R.N,flush=True)
samples=set(range(0,R.N,300));samples.add(R.N-1)
for i,d in enumerate(R.D):
 start=R.START[i]
 for rel in [0,.1,.2,.5,1.25,d/2,d-.66,d-.12,(d-1/60)]:samples.add(min(R.N-1,round((start+rel)*60)))
 for c in R.CUE[i].values():
  for rel in [max(0,c-.05),min(d-.05,c+.15),min(d-.05,c+.65),min(d-.05,c+1.3)]:samples.add(min(R.N-1,round((start+rel)*60)))
# Add travel, turning and gate-contact states for the apron.
for rel in (2.15,3.15,4.15,5.15,6.15,7.15):
 samples.add(round((R.START[3]+rel)*60))
rows=[]; states=[]; min_gap=1e9; min_cap=1e9
def union(boxes):
 return [min(b[0] for b in boxes),min(b[1] for b in boxes),max(b[2] for b in boxes),max(b[3] for b in boxes)]
def el(i,b):return {'id':i,'band':i,'bounds':b}
for k in sorted(samples):
 im,f=R.frame(k)
 art=R.raster(R.svg(R.g(f.hero(),0,R.OFF)),R.W,R.H,2)
 alpha=art.getchannel('A')
 ab=alpha.point(lambda x:255 if x>=18 else 0).getbbox()
 assert ab and 48<=ab[0]<ab[2]<=1032 and 610<=ab[1]<ab[3]<1530,(k,ab)
 hdr=[]; ed=[]
 # f.hero() stages its labels a second time; the QA pass uses only recorded painted text.
 unique={}
 for band,s,bb in f.bounds:
  unique[(band,s,bb)]=(band,s,bb)
 for lane,s,bb in unique.values():
  if lane=='caption':
   min_cap=min(min_cap,1721-(R.CAP['top']+(R.CAP['height']+R.CAP['backingHeight'])/2))
  if lane not in ('heading','stat','label'):continue
  x,y,X,Y=(math.floor(bb[0]),math.floor(bb[1]),math.ceil(bb[2]),math.ceil(bb[3]))
  mask=alpha.crop((x,y,X,Y)).point(lambda x:255 if x>=18 else 0)
  assert not mask.getbbox(),(k,s,mask.getbbox())
  if lane=='heading': hdr.append(bb);min_gap=min(min_gap,ab[1]-Y)
  else: ed.append(bb)
 els=[el('headline',union(hdr))]
 if f.i<4:
  els.append(el('hero',ab))
  if ed:els.append(el('baseline-result',union(ed)))
 else:
  for low,high,name in [(600,1095,'first-comparator'),(1095,1500,'second-comparator')]:
   region=alpha.crop((0,low,1080,high)).point(lambda x:255 if x>=18 else 0).getbbox()
   hits=[b for b in ed if low<=b[1]<high]
   if region:
    region=(region[0],region[1]+low,region[2],region[3]+low);hits.append(region)
   if hits:els.append(el(name,union(hits)))
 ctx=f'Scene {f.i+1} / frame {k} ({f.t:.2f}s local)'
 lane=[265,1530]
 state={'elements':els,'lane':lane,'context':ctx}
 report=inspect_layout(**state)
 if report['flags'] and f.t<1.0 and f.i>=4:
  # Data reveal cadence intentionally leaves the as-yet-unspoken comparison lane empty.
  flags={x:'The lower result is intentionally not visible before the relevant narration cue; see the settled comparison state for complete composition.' for x in report['flags']}
  if len(els)==2:state['exceptions']=flags
 if report['flags'] and f.i>=4 and len(els)==2 and f.t<R.CUE[f.i]['target' if f.i==4 else 'actual']:
  state['exceptions']={x:'The second comparison is deliberately withheld until its cue; the first result uses the same fixed scale and top rail as the settled state.' for x in report['flags']}
 if report['flags'] and f.i==2 and len(els)==2 and f.t<R.CUE[2]['baseline']:
  state['exceptions']={x:'The Phase I result is withheld until its spoken cue; the terminal cross-section stays fixed as the visual anchor.' for x in report['flags']}
 states.append(state)
 fn=FR/f'frame-{k:04}.png';im.save(fn,optimize=False)
 rows.append({'frame':k,'seconds':k/60,'scene':f.i+1,'name':fn.name,'sha256':sha(fn),'artBounds':ab,'visibleText':[{'role':ln,'value':s,'bounds':b} for ln,s,b in unique.values()]})
print('Rasterized checkpoints:',len(rows),flush=True)
dump(OUT/'spatial-states.json',{'states':states})
reports=[inspect_layout(**q) for q in states]
dump(OUT/'spatial-results.json',{'states':reports,'passed':all(r['passed'] for r in reports)})
for row in reports:
 if not row['passed']:print('SPATIAL',row['context'],row['hardErrors'],row['unresolved'],row['bandGapsPx'],row['outerSlackPx'])
assert all(r['passed'] for r in reports),'Fix flagged spatial states before delivery'
# Independently sample real moving pixels on subject-only layers, exclude chart holds.
motion=[]
for i,first,last in [(0,2.8,5.2),(1,R.CUE[1]['build']+.4,R.CUE[1]['build']+1.6),(2,7.15,8.3),(3,3.9,5.3),(4,R.CUE[4]['target']+.25,R.CUE[4]['target']+1.15),(5,R.CUE[5]['actual']+.25,R.CUE[5]['actual']+1.15)]:
 a,b=(R.Frame(i,v,False) for v in (first,last))
 imgs=[np.asarray(R.raster(R.svg(R.g(f.hero(),0,R.OFF)),R.W,R.H)) for f in (a,b)]
 changed=int(np.count_nonzero(np.max(np.abs(imgs[0].astype('int16')-imgs[1].astype('int16')),axis=2)>18))
 assert changed>420,(i,changed)
 motion.append({'scene':i+1,'localSeconds':[first,last],'changedSubjectPixels':changed})
overview=Image.new('RGB',(1080,1344),R.B['graphite']);di=ImageDraw.Draw(overview)
contactdir=OUT/'qa-contact';contactdir.mkdir(exist_ok=True)
for i in range(6):
 own=[r for r in rows if r['scene']==i+1]
 rr=min(own,key=lambda r:abs(r['seconds']-(R.START[i+1]-.66)))
 im=Image.open(FR/rr['name']).resize((360,640),Image.Resampling.LANCZOS)
 x=i%3*360;y=i//3*672;overview.paste(im,(x,y));di.text((x+10,y+648),f"SCENE {i+1}   |   {rr['seconds']:.2f}s",fill=R.B['ivory'])
 for index in range(0,len(own),12):
  group=own[index:index+12]; board=Image.new('RGB',(4*200,3*378),R.B['graphite']);d=ImageDraw.Draw(board)
  for j,frame in enumerate(group):
   im=Image.open(FR/frame['name']).resize((200,356),Image.Resampling.LANCZOS);x=j%4*200;y=j//4*378;board.paste(im,(x,y));d.text((x+4,y+359),f"{frame['seconds']:.2f}s · f{frame['frame']}",fill=R.B['ivory'])
  board.save(contactdir/f'scene-{i+1}-{index//12+1}.jpg',quality=92)
overview.save(OUT/'BM-013-storyboard-v1-overview.jpg',quality=95)
embedded=[]
for row in rows:
 im=Image.open(FR/row['name']); embedded.append(dict(t=row['seconds'],s=row['scene'],f=row['frame'],img='data:image/jpeg;base64,'+base64.b64encode(pngbuf(im)).decode()))
page=(R.P/'viewer.html').read_text().replace('__FRAME_DATA__',json.dumps(embedded,separators=(',',':'))).replace('__SCRIPT_DATA__',json.dumps(R.S,ensure_ascii=False))
(OUT/'BM-013-storyboard-v1.html').write_text(page)
assert len(embedded)==len(rows)
dump(OUT/'provisional-timing.json',{'durationSeconds':sum(R.D),'sceneDurationsSeconds':R.D,'sceneStartsSeconds':R.START,'scriptWordEstimates':R.TIM,'cueMetadata':R.CUE,'provisional':True})
dump(OUT/'qa.json',{'productionCode':'BM-013','revision':'V1','scriptRevision':'V1','frameSize':[R.W,R.H],'targetFps':60,'nativeCheckpoints':len(rows),'geometryStates':R.N,'textPlacements':geometric,'fonts':R.META,'progressColorRaster':progress,'subjectRasterChanges':motion,'editorialMinimumHeadingToArtGap':min_gap,'captionBackingToProgressGap':min_cap,'frames':rows,'spatialPassed':True,'audioGenerated':False,'acousticAlignment':False,'continuousVideoRendered':False,'toolVersions':{'Python':platform.python_version(),'Pillow':Image.__version__,'numpy':np.__version__},'outputs':{n:sha(OUT/n) for n in ('BM-013-storyboard-v1.html','BM-013-storyboard-v1-overview.jpg')}})
print('Storyboard artifacts ready',flush=True)
