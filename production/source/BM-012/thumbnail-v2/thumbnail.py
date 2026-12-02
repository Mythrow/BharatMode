"""BM-012 standalone source-rendered cover; no video frame input.
Uses pinned narrated V1 artwork and canonical tokens, exact verified fonts.
"""
import sys, os, json, hashlib, math, random
from pathlib import Path
from PIL import Image, ImageDraw
from spatial_layout import require_layout, inspect_layout
import numpy as np
P=Path(__file__).parent
sys.path.insert(0,str(P/'src'))
from render import TKS,B,font,measure,META,logo_bytes,svg,raster,mix
from process_motion import material,larva,veg,p,e,g
W,H=1080,1920
L=TKS['thumbnail'];theme='midnight';th=TKS['themes'][theme]
assert L['headerTop']==120 and L['contentTop']==296 and L['contentBottom']==1616
base=Image.new('RGBA',(W,H),th['bg']);ink=th['text'];aux=th['teal'];ac=B['primary'];bounds={}
# subtle full-frame soil contour lines, no plate behind editorial elements
bg=''
for j in range(13):
 y=j*166+12;bg+=p(f'M-60 {y}C230 {y+61} 710 {y-74} 1140 {y+37}','none',mix(th['bg'],aux,.095 if j%3 else .14),1.7)
rng=random.Random(123)
for i in range(130):bg+=e(rng.uniform(0,W),rng.uniform(0,H),1.8,1.8,mix(th['bg'],aux,.12))
base.alpha_composite(raster(svg(bg),W,H,1))
# Original editable biological models. New camera/layout composition.
art=material(3.0,540,884,1.86,q=.16)+larva(2.1,565,802,3.03,4)
art+=veg('leaf',120,825,.49,-26)+veg('carrot',204,821,.43,-35)+veg('tomato',278,839,.36,12)
a=raster(svg(art),W,H,2);bb=a.getbbox();bounds['hero']=list(bb);base.alpha_composite(a)
# Fixed brand header: exact logo, pill center match, right inset 72.
size=L['avatarSize'];top=L['headerTop'];gutter=L['gutter'];center=top+size/2
base.alpha_composite(raster(logo_bytes.decode(),size,size,3),(gutter,top));dr=ImageDraw.Draw(base)
ph=L['pillHeight'];pw=236;py=round(center-ph/2);px=W-gutter-pw;dr.rounded_rectangle((px,py,px+pw,py+ph),radius=ph//2,fill=B['ivory']);bounds['avatar']=[gutter,top,gutter+size,top+size];bounds['pill']=[px,py,px+pw,py+ph]
def text(s,x,y,n,role,col,maxwidth):
 while measure(s,role,n)[0][2]-measure(s,role,n)[0][0]>maxwidth:n-=1
 bb,_=measure(s,role,n);xx=round(x-(bb[0]+bb[2])/2);yy=round(y-(bb[1]+bb[3])/2)
 dr.text((xx,yy),s,font=font(role,n),fill=col,anchor='ls');bounds[s]=[xx+bb[0],yy+bb[1],xx+bb[2],yy+bb[3]];return n
text('SCIENCE',px+pw/2,center,31,'topic',B['charcoal'],pw-30)
text('IIT GUWAHATI',540,326,39,'body',aux,930)
text('Insects recycle',540,445,88,'display',ink,936)
text('food waste',540,554,102,'display',ink,936)
text('94.1%',540,1318,212,'display',ac,930)
text('Waste reduction',540,1496,58,'body',ink,920)
text('Vegetable-only trial',540,1590,37,'body',aux,920)
# check actual visible content bounds, header alignment, all text/art gaps
assert abs((bounds['pill'][1]+bounds['pill'][3])/2-center)<=1
order=['IIT GUWAHATI','Insects recycle','food waste','hero','94.1%','Waste reduction','Vegetable-only trial']
gaps={a+' -> '+b:bounds[b][1]-bounds[a][3] for a,b in zip(order,order[1:])}
groups=['kicker','headline','headline','hero','result','result','result']
elements=[{'id':key,'band':group,'bounds':bounds[key]} for key,group in zip(order,groups)]
spatial=require_layout(elements,[L['contentTop'],L['contentBottom']],context='BM-012 thumbnail V2 settled')
for k in order:
 x,y,X,Y=bounds[k];assert y>=L['contentTop'] and Y<=L['contentBottom'],(k,bounds[k]);assert k=='hero' or (x>=gutter and X<=W-gutter),(k,bounds[k])
out=Path(sys.argv[1]) if len(sys.argv)>1 else P/'thumbnail.png';base.convert('RGB').save(out,optimize=True)
qa={'filename':out.name,'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'bytes':out.stat().st_size,'width':W,'height':H,'theme':theme,'bounds':bounds,'verticalGapsPx':gaps,'spatialComposition':spatial,'fonts':META,'headerCenterDeltaPx':abs((bounds['pill'][1]+bounds['pill'][3])/2-center),'factualEvidence':'ID-028 paper abstract: T0 vegetable waste alone 94.1% reduction. Not a combined maximum.','art':'Original BM-012 larva, substrate and vegetable SVG primitives, independently composed; no video raster input.','ownerApproval':False,'limitations':'Actual YouTube account crop and device inspection pending; no commercial deployment claim.'}
(P/'thumbnail-qa.json').write_text(json.dumps(qa,indent=2)+'\n');print(json.dumps(qa,indent=2))
