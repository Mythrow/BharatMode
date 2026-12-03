import json,subprocess as sp,math,hashlib
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from storyboard import Frame,TRANSITIONS,START,FPS,font,T
P=Path(__file__).resolve().parent
V=P/'BM-015-human-development-visual-preview-v2.mp4'
def source_transition():
 result=[]
 for dest,start in TRANSITIONS:
  bg=[]
  for n in [2,5,10,15,18]:
   f=Frame(start+n);f.background();tr=np.array(f.im)
   old=Frame(int(START[dest]*60)-1);old.native_background()
   new=Frame(int(START[dest]*60));new.native_background()
   # Quantify right-first reveals using top strip for color sweep, and the active
   # diagonal highlight for the same-palette cut.
   left=np.mean(np.abs(tr[80:120,30:160,:3].astype(float)-np.asarray(old.im)[80:120,30:160,:3]))
   right=np.mean(np.abs(tr[80:120,920:1050,:3].astype(float)-np.asarray(old.im)[80:120,920:1050,:3]))
   bg.append({'frame':start+n,'leftAnchorChange':round(float(left),3),'rightAnchorChange':round(float(right),3)})
  result.append({'from':dest,'to':dest+1,'kind':'Diagonal Reveal' if dest==3 else 'Silk Sweep','firstFrame':start,'direction':'right-to-left','frames':20,'anchors':bg})
 assert all(max(x['rightAnchorChange']-x['leftAnchorChange'] for x in e['anchors'])>10 for e in result if e['kind']=='Silk Sweep')
 return result
def inspect():
 motion=[(.35,1.15,3.35,4.55,5.55,7.25,8.7),(10.35,12.6,15.9,18.7,20.3),(22.65,23.6,24.4,26.4,28.05,28.65,29.5,30.6),(34.65,35.8,37.35,39.75),(45.45,46.7,47.6,48.65,50.4,52.4)]
 group=[[round(t*FPS) for t in row] for row in motion]
 transitions=[[a-1,a+4,a+10,a+16,a+20] for _,a in TRANSITIONS]
 frames=sorted({n for row in group+transitions for n in row})
 # One decode, small inspection copies from the exact packaged MP4.
 filt='select='+'+'.join(f'eq(n\\,{n})' for n in frames)+',scale=216:384:flags=lanczos'
 buf=sp.check_output(['ffmpeg','-v','error','-threads','4','-i',str(V),'-vf',filt,'-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','pipe:1'])
 assert len(buf)==len(frames)*216*384*3
 snaps={n:Image.frombytes('RGB',(216,384),buf[j*216*384*3:(j+1)*216*384*3]) for j,n in enumerate(frames)}
 for name,rows in [('motion-details.jpg',group),('transition-details.jpg',transitions)]:
  mx=max(map(len,rows));w=166;h=295;sx=180;sy=331;d=Image.new('RGB',(mx*sx+30,len(rows)*sy+40),'#161c25');dr=ImageDraw.Draw(d)
  for i,row in enumerate(rows):
   for j,n in enumerate(row):
    x=15+j*sx;y=10+i*sy;dr.text((x,y),f'{n/60:05.2f}s',font=font('body',16),fill='#fff7eb')
    d.paste(snaps[n].resize((w,h),Image.Resampling.LANCZOS),(x,y+23))
  d.save(P/name,quality=90)
 # Evidence crops specifically exclude captions, chrome and headlines; count
 # salient pixel changes between within-scene beats after visual introduction.
 bands=[(18,140,198,275),(18,143,198,253),(24,135,192,272),(18,142,198,275),(18,134,198,271)]
 sal=[]
 for row,box in zip(group,bands):
  vals=[]
  for a,b in zip(row,row[1:]):
   arr=np.asarray(snaps[a].crop(box),dtype=np.int16);cur=np.asarray(snaps[b].crop(box),dtype=np.int16)
   vals.append(int((np.max(np.abs(arr-cur),axis=2)>=32).sum()))
  assert max(vals)>100,vals;sal.append(vals)
 return {'reviewFrames':len(frames),'salientEvidencePixelsByBeat':sal,'workingNotes':'Threshold marker and line chart / icon strokes, count-up and arrow / threshold and rank reveal / honest gap gauge. Settled labels hold for reading.'}
if __name__=='__main__':
 o=source_transition();q=inspect()
 q['transitions']=o
 (P/'motion-qa.json').write_text(json.dumps(q,indent=2)+'\n')
 print(q['reviewFrames'],q['salientEvidencePixelsByBeat'])
