"""Original Bharat Mode BM-014 standalone cover. Run from the editable source tree."""
from pathlib import Path
from PIL import Image,ImageDraw
import hashlib, os, sys, json
HERE=Path(__file__).resolve().parent
REPO=Path(os.environ['BM_REPO']) if 'BM_REPO' in os.environ else next(p for p in HERE.parents if (p/'src/spatial_layout.py').is_file())
sys.path[:0]=[str(REPO/'production/source/BM-014/visual-preview-v5'),str(REPO/'src')]
os.environ.setdefault('BM_FONT_DIR',str(REPO/'fonts'))
import render as R
from spatial_layout import inspect_layout
W,H=1080,1920
mid=R.TKS['themes']['midnight']; B=R.B
bg,iv,teal,saf=mid['bg'],B['ivory'],mid['teal'],B['primary']
im=Image.new('RGBA',(W,H),bg)
s=''
for j in range(14):
 for i in range(10):
  s+=R.el(45+i*110,290+j*116,2,2,R.mix(bg,teal,.16 if (i+j)%3==0 else .065))
im.alpha_composite(R.raster(R.svg(s),W,H))
# Oversized original testing and care symbols, editorial only. No patient image
# and no connector suggesting a causal estimate, test result, or treatment instructions.
ink=iv; surface='#182A2E'; inset='#1A3233'; light=teal
left=R.r(236,806,219,414,surface,44,ink,8)+R.r(291,876,109,118,inset,24,light,6)
left+=R.l(316,917,376,917,light,7)+R.l(316,951,376,951,light,7)
left+=R.r(324,1056,43,65,bg,22,ink,6)+R.l(306,1155,385,1155,light,6)+R.l(322,1173,369,1173,light,4)
right=R.r(630,886,220,302,surface,42,ink,8)+R.r(641,826,198,72,inset,19,ink,7)
for x in range(667,826,23):right+=R.l(x,846,x,879,light,4)
right+=R.r(651,950,178,141,inset,15,light,5)+R.p('M740 980v81m-40 -40h80',stroke=iv,w=12)
link=R.l(480,1017,603,1017,R.mix(bg,iv,.5),4)+R.p('M581 1000l20 17-20 17',stroke=iv,w=4)
for x in (497,523,549):link+=R.el(x,1017,5.5,5.5,saf)
hero=R.raster(R.svg(left+right+link),W,H,2); hb=hero.getchannel('A').point(lambda u:255 if u>=24 else 0).getbbox()
assert hb
im.alpha_composite(hero)
im.alpha_composite(R.raster(R.logo_bytes.decode(),118,118,3),(72,120))
d=ImageDraw.Draw(im)
d.rounded_rectangle((748,146,1008,212),radius=33,fill=iv)
bounds={}
def put(key,label,cy,size,role,color,cx=540,cap=910):
 while True:
  (a,b,c,e),_=R.measure(label,role,size)
  if c-a<=cap:break
  size-=1
 x,y=round(cx-(a+c)/2),round(cy-(b+e)/2)
 d.text((x,y),label,font=R.font(role,size),fill=color,anchor='ls')
 bounds[key]=[x+a,y+b,x+c,y+e]
put('pill','PUBLIC HEALTH',179,30,'topic',bg,878,229)
put('kicker','INDIA',372,44,'body',teal)
put('title_1','HIV',486,123,'display',iv)
put('title_2','Progress',607,114,'display',iv)
put('stat','89.1%',1409,155,'display',saf)
put('qualifier','FEWER AIDS-RELATED DEATHS',1527,39,'body',iv)
put('baseline','SINCE 2010',1577,28,'body',teal)
def union(keys):return [min(bounds[k][0] for k in keys),min(bounds[k][1] for k in keys),max(bounds[k][2] for k in keys),max(bounds[k][3] for k in keys)]
state={'context':'BM-014 cover native glyph and artwork bounds','lane':[296,1616],'elements':[{'id':'heading','band':'heading','bounds':union(['kicker','title_1','title_2'])},{'id':'care-art','band':'hero','bounds':list(hb)},{'id':'outcome','band':'metric','bounds':union(['stat','qualifier','baseline'])}]}
for b in bounds.values():assert 72<=b[0]<b[2]<=1008
assert (120+59)==(146+33)
for t in ('kicker','title_1','title_2','stat','qualifier','baseline'):
 assert not hero.getchannel('A').crop(tuple(bounds[t])).getbbox()
qa=inspect_layout(**state);assert qa['passed'],qa
def hashfile(p):return hashlib.sha256(p.read_bytes()).hexdigest()
cover=HERE/'BM-014-india-hiv-progress-thumbnail.png'; im.convert('RGB').save(cover,optimize=True)
with Image.open(cover) as i:
 assert i.mode=='RGB' and i.size==(1080,1920)
 i.resize((360,640),Image.Resampling.LANCZOS).save(HERE/'BM-014-thumbnail-mobile-preview.jpg',quality=95)
manifest={'states':[state]}
(HERE/'cover-layout.json').write_text(json.dumps(manifest,indent=2)+'\n')
(HERE/'cover-evidence.json').write_text(json.dumps({'filename':cover.name,'sha256':hashfile(cover),'bytes':cover.stat().st_size,'ownerApproved':False,'platformCropVerified':False,'textBounds':bounds,'heroBounds':hb,'fonts':R.META},indent=2)+'\n')
