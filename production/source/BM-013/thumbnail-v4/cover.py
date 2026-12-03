"""Build the proposed BM-013 standalone cover from approved original vectors."""
import hashlib,json,os,sys,math
from pathlib import Path
from PIL import Image,ImageDraw

W=Path(__file__).resolve().parents[1]
REPO=W/'repo'
SB=REPO/'production/source/BM-013/storyboard-v1'
sys.path[:0]=[str(SB),str(REPO/'src')]
os.environ['BM_FONT_DIR']=str(W/'fonts')
import render as R
from takeoff import opening_jet
from spatial_layout import inspect_layout
C=json.loads((Path(__file__).parent/'cover-tokens.json').read_text())
layout,theme=C['layout'],C['theme']; b=R.B
width,height=layout['width'],layout['height']
out=W/'out';out.mkdir(exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def svg(a):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">{a}</svg>'
im=Image.new('RGBA',(width,height),theme['bg'])
lines=''
for j in range(7):
    y=267+j*206
    lines+=R.p(f'M-30 {y}Q374 {y+125} 712 {y+22}T1110 {y-36}',stroke=R.mix(theme['bg'],theme['teal'],.098 if j%3==0 else .053),w=1.6)
im.alpha_composite(R.raster(svg(lines),width,height))
art=R.terminal(2.2,b,538,1084,1.17)
jet,_=opening_jet(3.5,6.083333333,b)
art+=R.g(jet,177,129,.94)
layer=R.raster(svg(art),width,height,2)
busy=layer.getchannel('A').point(lambda x:255 if x>18 else 0)
art_box=busy.getbbox();assert min(art_box[0],width-art_box[2])>=layout['gutter']
im.alpha_composite(layer)
d=ImageDraw.Draw(im)
head=layout['headerTop'];size=layout['avatarSize'];gx=layout['gutter']
im.alpha_composite(R.raster(R.logo_bytes.decode(),size,size,3),(gx,head))
d=ImageDraw.Draw(im)
cy=head+size/2; ph=layout['pillHeight']; py=round(cy-ph/2)
d.rounded_rectangle((width-gx-247,py,width-gx,py+ph),radius=33,fill=theme['pillBg'])
bounds={}
def put(key,text,cx,cy,n,role,color,maxwidth=888):
    while True:
        box,_=R.measure(text,role,n)
        if box[2]-box[0]<=maxwidth:break
        n-=1
    a,y,X,Y=box
    x=round(cx-(a+X)/2); z=round(cy-(y+Y)/2)
    d.text((x,z),text,font=R.font(role,n),fill=color,anchor='ls')
    bounds[key]=[x+a,z+y,x+X,z+Y]
    return n
put('topic','INFRASTRUCTURE',width-gx-247/2,cy,30,'topic',theme['pillInk'],218)
put('kicker','BENGALURU AIRPORT',width/2,378,39,'body',theme['teal'])
put('headline_1','Terminal 2',width/2,492,112,'display',theme['text'])
put('headline_2','Expansion',width/2,605,112,'display',theme['text'])
put('figure','45 MILLION',width/2,1425,136,'display',theme['stat'])
put('unit','Annual capacity target',width/2,1564,43,'body',theme['text'])
def union(keys):return [min(bounds[k][0] for k in keys),min(bounds[k][1] for k in keys),max(bounds[k][2] for k in keys),max(bounds[k][3] for k in keys)]
state={'elements':[{'id':'heading','band':'heading','bounds':union(['kicker','headline_1','headline_2'])},{'id':'terminal','band':'terminal','bounds':art_box},{'id':'stat','band':'stat','bounds':union(['figure','unit'])}],'lane':[layout['contentTop'],layout['contentBottom']],'context':'BM-013 cover V4 decoded art and actual font bounds'}
for key,(x,y,z,w) in bounds.items():
    assert x>=gx and z<=width-gx
    assert not busy.crop((x,y,z,w)).getbbox()
    if key!='topic':assert y>=layout['contentTop'] and w<=layout['contentBottom']
assert abs((py+ph/2)-cy)<=1
q=inspect_layout(**state)
assert q['passed'],q
img_bounds={'avatar':[gx,head,gx+size,head+size],
            'pill':[width-gx-247,py,width-gx,py+ph],
            'artwork':art_box,**bounds}
scenarios=[]
for label,first,last in [('Grid-style 360px scale; light top/bottom crop',108,1836),('Body-only crop stress test',240,1635),('Body-only higher crop stress test',261,1611)]:
    target=img_bounds if first==108 else {k:v for k,v in img_bounds.items() if k not in ('avatar','pill','topic')}
    upper=min(b[1] for b in target.values())
    lower=max(b[3] for b in target.values())
    assert upper>=first+10 and lower<=last-24,(label,upper-first,last-lower)
    scenarios.append({'label':label,'yCrop':[first,last],'checkedElements':list(target),'contentTopClearPx':upper-first,'contentBottomClearPx':last-lower})
p=out/'BM-013-terminal-2-expansion-thumbnail-review-v4.png'
im.convert('RGB').save(p,optimize=True)
with Image.open(p) as check:
    assert check.size==(1080,1920) and check.mode=='RGB';check.load()
    snap=check.resize((360,640),Image.Resampling.LANCZOS);snap.save(out/'thumbnail-v4-mobile.jpg',quality=94)
qa={'revision':'V4','png':{'filename':p.name,'bytes':p.stat().st_size,'sha256':sha(p)},'fontEvidence':R.META,'avatarVerified':True,'avatarAndPillCenterDeltaPx':abs((py+ph/2)-cy),'sourceAssets':'BM-013 original terminal vectors, generic takeoff vector, original brand avatar and approved fonts; no third-party imagery or generated raster artwork.','nativeDimensions':[width,height],'textBounds':bounds,'spatial':state,'spatialResult':q,'ownerApproved':False,'platformCropVerified':False,'visibleCoverBounds':img_bounds,'simulatedGridCrops':scenarios,'bottomSpaceFullCanvasPx':height-max(b[3] for b in img_bounds.values())}
(out/'cover-v4-qa.json').write_text(json.dumps(qa,indent=2)+'\n')
print(json.dumps(qa['png']))
