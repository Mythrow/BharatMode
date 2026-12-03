"""Retiming-only derivative of the exact BM-013 approved storyboard."""
from pathlib import Path
import os,sys,json,math,hashlib,re,subprocess,time
from functools import lru_cache
from PIL import Image,ImageDraw
import numpy as np
W=Path(__file__).resolve().parents[1];O=W/'out'
repo=W/'repo'; visual=repo/'production/source/BM-013/storyboard-v1'
os.environ['BM_FONT_DIR']=str(W/'fonts')
sys.path[:0]=[str(visual),str(repo/'src')]
import render as R
from takeoff import opening_jet
from expansion import extension_assembly, expanded_services, sl
from spatial_layout import inspect_layout
from test_progress_style import validate
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=json.loads((visual/'manifest.json').read_text())
assert manifest['ownerApproved']
for name,digest in manifest['sourceFiles'].items():
 assert sha(visual/name)==digest,(name,'approved source changed')
T=json.loads((O/'timeline.json').read_text());S=T['scenes'];fps=60
R.START=[s['startFrame']/60 for s in S]+[(T['narrationEndFrame']+T['fadeFrames'])/60]
R.D=[s['speechFrames']/60 for s in S];R.D[-1]+=T['fadeFrames']/60
R.CUE=[{k:v['visual'] for k,v in s['cues'].items()} for s in S]
WID,HEIGHT=R.W,R.H
ART_TOP,ART_BOTTOM=610,1530
B=R.B; CAP=R.CAP
@lru_cache(maxsize=8)
def cropped_art(s):
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{WID}" height="{ART_BOTTOM-ART_TOP}" viewBox="0 {ART_TOP} {WID} {ART_BOTTOM-ART_TOP}">{R.g(s,0,R.OFF)}</svg>'
 return R.raster(svg,WID,ART_BOTTOM-ART_TOP,2)
@lru_cache(maxsize=3)
def cached_bg(i):
 f=R.Frame(i,0,False)
 b=Image.new('RGBA',(WID,HEIGHT),f.bg);b.alpha_composite(R.raster(R.svg(f.bgart()),WID,HEIGHT));return b
class Frame(R.Frame):
 def hero(self):
  i,t=self.i,self.t
  if i==0:
   jet,bounds=opening_jet(t,R.D[0],B)
   if bounds:self.artbounds.append((bounds[0],bounds[1]+R.OFF,bounds[2],bounds[3]+R.OFF))
   return jet+self.subject(R.terminal(t,B,540,950,1.03),(142,733,945,1102),slide=23)
  if i==1:
   self.txt('Existing terminal',325,1128,34,color=self.aux,typed=False,lane='label')
   self.txt('Phase II expansion',715,1128,34,color=B['saffronOnDark'],typed=False,lane='label')
   return '<g transform="translate(0 -322) scale(1 1.255)">'+extension_assembly(t,R.D[i],B)+'</g>'
  if i==2:
   cue=R.CUE[i]
   if t>=cue['baseline']:
    self.txt('25 million',540,1213,73,'display',self.ink,cue['baseline'],False,'label')
    self.txt('Phase I annual capacity',540,1328,31,'body',self.aux,cue['baseline'],False,'label')
   return '<g transform="translate(0 -346) scale(1 1.22)">'+expanded_services(t,R.D[i],cue,B)+'</g>'
  if i==3:return super().hero()
  return self.capacity()
 def capacity(self):
  i,t=self.i,self.t
  if i==4:
   delay=R.CUE[4]['target']
   rows=[('Phase I annual capacity',25*sl(t,0,1.35),0,self.aux,self.ink,False), ('Phase II annual capacity target',25+20*sl(t,delay,delay+1.15),delay,B['primary'],B['primary'],False)]
  else:
   delay=R.CUE[5]['actual']
   rows=[('Terminal 2 capacity target',45*sl(t,0,1.35),0,self.aux,self.ink,False), ('Whole airport actual · FY 2025–26',44.47*sl(t,delay,delay+1.28),delay,B['primary'],B['primary'],True)]
  art=''
  for j,(label,value,at,fill,ink,decimal) in enumerate(rows):
   if t<at:continue
   dy=404*j
   text=f'{value:.1f}' if decimal else str(round(value))
   self.txt(label,540,687+dy,33,'body',self.aux,typed=False,lane='label')
   self.txt(f'{text} million',540,790+dy,81,'display',ink,typed=False,lane='label')
   art+=R.r(170,884+dy,740,22,R.mix(self.bg,self.ink,.17),11)
   width=740*value/45
   if width>0:art+=R.r(170,884+dy,width,22,fill,min(11,width/2))
  return art
 def cap(self):
  if self.t>=S[self.i]['wavSeconds']:return
  groups=S[self.i]['groups']; gg=None
  for j,q in enumerate(groups):
   end=groups[j+1]['start'] if j+1<len(groups) else q['end']+.30
   if q['start']<=self.t<end:gg=q['words'];break
  if gg is None:return
  seen=[w for w in gg if w['start']<=self.t]
  active=next((w for w in seen if w['start']<=self.t<w['end']),None)
  if not seen:return
  n=CAP['maxSize'];avail=R.W-2*CAP['gutter']-2*CAP['paddingX']
  while n>CAP['minSize'] and sum(R.measure(w['text'],'body',round(n*CAP['popPeak']))[1] for w in gg)+R.measure(' ','body',n)[1]*(len(gg)-1)>avail-8:n-=1
  items=[]; x=0
  for v in seen:
   q=R.clip((self.t-v['start'])/CAP['popSeconds'])
   pop=CAP['popStart']+(CAP['popPeak']-CAP['popStart'])*q/.55 if q<=.55 else CAP['popPeak']-(CAP['popPeak']-CAP['popSettle'])*(q-.55)/.45
   z=round(n*pop);bb,adv=R.measure(v['text'],'body',z);items.append((v,x,z,bb));x+=adv+R.measure(' ','body',n)[1]
  left=min(x+b[0] for _,x,_,b in items);right=max(x+b[2] for _,x,_,b in items); off=R.W/2-(left+right)/2
  bbs=[R.measure(w['text'],'body',round(n*CAP['popPeak']))[0] for w in gg]
  baseline=CAP['top']+CAP['height']/2-(min(q[1] for q in bbs)+max(q[3] for q in bbs))/2
  top=CAP['top']+(CAP['height']-CAP['backingHeight'])/2; bottom=top+CAP['backingHeight']
  bx=off+left-CAP['paddingX'];ex=off+right+CAP['paddingX'];assert bx>=139 and ex<=941 and 1721-bottom>=40
  if self.render:
   xy=(math.floor(bx),math.floor(top));overlay=Image.new('RGBA',(math.ceil(ex)-xy[0]+1,math.ceil(bottom)-xy[1]+1))
   ImageDraw.Draw(overlay).rounded_rectangle((0,0,overlay.width-1,overlay.height-1),radius=CAP['radius'],fill=R.caption_rgba(CAP['background']));self.im.alpha_composite(overlay,xy);self.dr=ImageDraw.Draw(self.im)
  prev=None
  for v,x,n,bb in items:
   b=(off+x+bb[0],baseline+bb[1],off+x+bb[2],baseline+bb[3])
   assert prev is None or b[0]>=prev-1;prev=b[2];self.bounds.append(('caption',v['text'],b))
   if self.render:self.dr.text((round(off+x),round(baseline)),v['text'],font=R.font('body',n),fill=CAP['active'] if v==active else CAP['ink'],anchor='ls')
 def run(self):
  if self.render:
   # In the approved source, art is constrained to this logical lane on every frame.
   self.im=Image.new('RGBA',(WID,ART_BOTTOM));self.dr=ImageDraw.Draw(self.im)
  art=self.hero()
  self.txt(self.kicker,540,242,31,color=self.aux,delay=0,maxwidth=930)
  for j,h in enumerate(self.head):self.txt(h,540,361+j*104,83,'display',delay=j*.18,maxwidth=930)
  self.art_source=art
  if self.render:
   labels=self.im
   if self.i in (1,2,3):base=cached_bg(self.i).copy()
   else:
    base=Image.new('RGBA',(WID,HEIGHT),self.bg);base.alpha_composite(R.raster(R.svg(self.bgart()),WID,HEIGHT))
   base.alpha_composite(cropped_art(art),(0,ART_TOP))
   base.alpha_composite(labels);self.im=base;self.dr=ImageDraw.Draw(base)
   base.alpha_composite(R.logo,(72,74));self.dr.rounded_rectangle((776,100,1008,166),radius=33,fill=B['ivory'] if self.theme=='midnight' else B['charcoal'])
  self.txt('INFRASTRUCTURE',892,133,29,'topic',B['charcoal'] if self.theme=='midnight' else B['ivory'],typed=False,lane='header',maxwidth=216)
  self.cap()
  if self.render:R.draw_progress(self.im,R.PR,self.theme,R.START,R.D,R.START[self.i]+self.t,frame_lead=1/60)
  self.check()
  return self.im.convert('RGB') if self.render else None
def safe_get(b):
 return [float(v) for v in b]
def union(bs):
 return [min(b[0] for b in bs),min(b[1] for b in bs),max(b[2] for b in bs),max(b[3] for b in bs)]
def sample_check(f,k):
 i=f.i
 source=f.art_source; tile=cropped_art(source).getchannel('A')
 am=tile.point(lambda x:255 if x>=18 else 0); a=am.getbbox();assert a
 assert 48<=a[0]<a[2]<=1032 and a[1]>=0 and a[3]<ART_BOTTOM-ART_TOP
 ab=[a[0],a[1]+ART_TOP,a[2],a[3]+ART_TOP];ns=[];hdr=[]
 for lane,word,b in f.bounds:
  if lane not in ('heading','stat','label'):continue
  x,y,X,Y=(math.floor(b[0]),math.floor(b[1]),math.ceil(b[2]),math.ceil(b[3]))
  assert not am.crop((x,y-ART_TOP,X,Y-ART_TOP)).getbbox(),(i,k,lane,word)
  if lane=='heading':hdr.append(b)
  else:ns.append(b)
 def band(name,bs):return {'id':name,'band':name,'bounds':union(bs)}
 bands=[band('headline',hdr)]
 if i<4:
  bands.append(band('hero',[ab]+(ns if i==1 else [])))
  if ns and i!=1:bands.append(band('baseline-result',ns))
 else:
  for low,high,name in [(610,1095,'first-comparator'),(1095,1500,'second-comparator')]:
   ls=[b for b in ns if low<=b[1]<high]
   a2=am.crop((0,low-ART_TOP,WID,high-ART_TOP)).getbbox()
   if a2:ls.append([a2[0],a2[1]+low,a2[2],a2[3]+low])
   if ls:bands.append(band(name,ls))
 context=f'Scene {i+1} final frame {k}'
 state={'elements':bands,'lane':[265,1530],'context':context};q=inspect_layout(**state)
 if i==0 and q['flags']==['compressed-band:headline:hero'] and q['bandGapsPx'][0]['px']>=100:
  state['exceptions']={q['flags'][0]:'The terminal stays fixed; the rising plane only passes through the upper-right sky temporarily. A measured gap of at least 100 px keeps the jet clear of all headline lettering.'}
 if q['flags'] and len(bands)==2 and i>=4 and f.t<R.CUE[i]['target' if i==4 else 'actual']:
  state['exceptions']={x:'Second comparison remains hidden until the narration cue; its reserved lane becomes balanced at reveal.' for x in q['flags']}
 if q['flags'] and len(bands)==2 and i==2 and f.t<R.CUE[2]['baseline']:
  state['exceptions']={x:'The first-phase capacity is withheld until its acoustic cue; the current terminal cross section anchors the scene.' for x in q['flags']}
 q=inspect_layout(**state);assert q['passed'],q
 return {'frame':k,'seconds':k/60,'scene':i+1,'artBounds':ab,'headlineGap':min(ab[1]-b[3] for b in hdr),'text':[{'band':ll,'text':w,'bounds':safe_get(b)} for ll,w,b in f.bounds],'spatial':state}

def render_segment(i):
 s=S[i];first=s['startFrame'];n=s['speechFrames']+(T['fadeFrames']+T['silentHoldFrames'] if i==5 else 0)
 out=O/f'segment-{i+1:02}.mp4'
 qa=O/'samples';qa.mkdir(exist_ok=True)
 checkset=set(range(0,n,300))|{0,6,12,30,n//2,max(0,s['speechFrames']-22),s['speechFrames']-1,n-1}
 for cue in s['cues'].values():
  x=round(cue['visual']*60);checkset|={max(0,x-3),x,min(n-1,x+12),min(n-1,x+42),min(n-1,x+86)}
 if i==0:checkset|={int(n*q) for q in (.22,.33,.40,.48,.56,.64,.72,.80,.88,.96)}
 if i in (1,2,4,5):checkset|={min(n-1,round(n*q)) for q in (.05,.12,.22,.32,.44,.56,.68,.78,.90,.95)}
 if i==2:checkset|={209,258,266,315,349,409,455}
 if i in (4,5):checkset|={24,48,72}
 if i==3:checkset|={round(n*q) for q in (.38,.48,.58,.70,.80,.90)}
 checks=[];state_count=0;last_pixels=None
 cmd=['ffmpeg','-y','-v','error','-nostdin','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-an','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:v','libx264','-preset','ultrafast','-crf','19','-g','120','-threads','2','-video_track_timescale','60000',str(out)]
 with (O/f'segment-{i+1:02}.log').open('wb') as log:
  with subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=log) as ff:
   for j in range(n):
    motion_frame=min(j,n-1-T['silentHoldFrames']) if i==5 else j
    if j!=motion_frame and last_pixels is not None and j not in checkset:
     ff.stdin.write(last_pixels);continue
    f=Frame(i,motion_frame/60,True);img=f.run();state_count+=1
    if j in checkset:
     o=sample_check(f,first+j);o['referenceJpeg']=f'f{first+j:04}.jpg';img.save(qa/o['referenceJpeg'],quality=91,optimize=True);checks.append(o)
    last_pixels=img.tobytes();ff.stdin.write(last_pixels)
   ff.stdin.close();assert ff.wait()==0,log.name
 (O/f'qa-{i+1:02}.json').write_text(json.dumps({'scene':i+1,'authoredGeometryFrames':state_count,'encodedFrames':n,'sampled':checks},ensure_ascii=False,indent=2))
 return i+1,n,len(checks)

if __name__=='__main__':
 if len(sys.argv)>1:
  i=int(sys.argv[1]);print(render_segment(i),flush=True)
 else:
  from concurrent.futures import ProcessPoolExecutor
  from multiprocessing import get_context
  O.mkdir(exist_ok=True)
  (O/'progress-qa.json').write_text(json.dumps(validate(R.TKS)))
  with ProcessPoolExecutor(max_workers=6,mp_context=get_context('fork')) as ex:
   for row in ex.map(render_segment,range(6)): print('Scene / encoded frames / checked samples',row,flush=True)
