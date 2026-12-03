"""Directional springs study, first scene only. Keeps A/B and production unchanged."""
import json,math,subprocess
from PIL import Image,ImageDraw
import numpy as np
import study as S

R=S.R
OUT=S.OUT
SIZE=(S.W,S.H)
NAME='BM-014-scene-1-C-together.mp4'
LOGO_CUE=.035
PILL_CUE=.105
LABEL_CUE=.38
LABEL_DURATION=.34
TRACK_CUES=[.23 for _ in R.D]
SETTLED=1.02
Y=S.H-R.PR['bottom']-R.PR['height']
G=R.PR['gutter']; GAP=R.PR['gap']; SEG=(S.W-2*G-GAP*(len(R.D)-1))/len(R.D)
X=[(round(G+i*(SEG+GAP)),round(G+i*(SEG+GAP)+SEG)) for i in range(len(R.D))]
def residual(t,frequency,damping,settle):
 if t<=0:return 1
 if t>=settle:return 0
 w=math.sqrt(frequency*frequency-damping*damping)
 osc=math.exp(-damping*t)*(math.cos(w*t)+damping/w*math.sin(w*t))
 v=R.clip((t-settle*.72)/(settle*.28))
 return osc*(1-v*v*(3-2*v))
def logo_dx(t):return -64*residual(t-LOGO_CUE,30,15,.44)
def pill_geometry(t):
 left=R.PILL[0];right=R.PILL[2]
 q=residual(t-PILL_CUE,27,15,.45)
 center=R.PILL_X+112*q
 width=(right-left)-153*q
 return center,width
def dy(t,j):return 38*residual(t-TRACK_CUES[j],31,17,.43)
def logo(dst,t):
 u=R.ease((t-LOGO_CUE)/.17)
 if u<=0:return
 dx=logo_dx(t)
 if not dx and u==1:dst.alpha_composite(R.logo,(72,74));return
 tile=R.logo.copy()
 dst.alpha_composite(S.opacity(tile,u),(round(72+dx),74))
def label_progress(t):
 u=R.clip((t-LABEL_CUE)/LABEL_DURATION)
 return u*u*(3-2*u)
def label_layer(t,center,left,right):
 q=label_progress(t)
 if q<=0:return None
 msg='PUBLIC HEALTH';bb,_=R.measure(msg,'topic',29)
 xx=center-(bb[0]+bb[2])/2
 yy=133-(bb[1]+bb[3])/2+28*(1-q)
 assert xx+bb[0]>=left+10 and xx+bb[2]<=right-10,(t,bb,left,right)
 letters=Image.new('RGBA',(right-left+1,67))
 ImageDraw.Draw(letters).text((round(xx)-left,round(yy)-R.PILL[1]),msg,font=R.font('topic',29),fill=R.B['charcoal'],anchor='ls')
 # Recede behind the lower interior boundary while the capsule itself is already visible.
 mask=letters.getchannel('A')
 if q<1:
  ImageDraw.Draw(mask).rectangle((0,54,right-left,66),fill=0)
 letters.putalpha(mask.point(lambda a:round(a*q)))
 return letters
def pill(dst,t):
 u=R.ease((t-PILL_CUE)/.20)
 if u<=0:return
 center,width=pill_geometry(t)
 left,right=round(center-width/2),round(center+width/2)
 assert 590<=left<right<=1054,(t,left,right)
 layer=Image.new('RGBA',(right-left+1,67))
 ImageDraw.Draw(layer).rounded_rectangle((0,0,right-left,66),radius=33,fill=R.B['ivory'])
 dst.alpha_composite(S.opacity(layer,u),(left,R.PILL[1]))
 letters=label_layer(t,center,left,right)
 if letters is not None:dst.alpha_composite(letters,(left,R.PILL[1]))
def progress(dst,t):
 if t>=SETTLED:
  R.draw_progress(dst,R.PR,'midnight',R.START,R.D,t,frame_lead=1/S.FPS);return
 if t<TRACK_CUES[0]:return
 colors=Image.new('RGBA',SIZE)
 R.draw_progress(colors,R.PR,'midnight',R.START,R.D,t,frame_lead=1/S.FPS)
 for j,(l,r) in enumerate(X):
  u=R.ease((t-TRACK_CUES[j])/.18)
  if u<=0:continue
  seg=colors.crop((l,Y,r+1,Y+R.PR['height']+1))
  py=Y+round(dy(t,j))
  assert py>1690 and py+R.PR['height']<1800
  dst.alpha_composite(S.opacity(seg,u),(l,py))
def frame(t):
 im=S.title_and_story(t)
 progress(im,t);pill(im,t);logo(im,t)
 return im.convert('RGB')
def get_positions():
 poses=[]
 for k in range(round(SETTLED*S.FPS)+2):
  t=k/S.FPS
  c,w=pill_geometry(t)
  poses.append({'frame':k,'time':t,'logo_dx':logo_dx(t),'pill_center':c,'pill_width':w,'chapter_dy':[dy(t,j) for j in range(len(X))]})
 return poses
def encode_and_verify():
 assert np.array_equal(np.asarray(frame(0)),np.asarray(R.frame(0)[0]))
 assert np.array_equal(np.asarray(frame(1.1)),np.asarray(R.frame(66)[0]))
 p=OUT/NAME
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-video_size',f'{S.W}x{S.H}','-framerate',str(S.FPS),'-i','pipe:0','-an','-c:v','libx264','-threads','3','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709','-movflags','+faststart',str(p)]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 try:
  for k in range(S.N):
   proc.stdin.write(frame(k/S.FPS).tobytes())
   if k%150==0:print('Option C frame',k,flush=True)
 finally:
  proc.stdin.close()
  assert proc.wait()==0
 verify()

def verify():
 p=OUT/NAME
 ff=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)]))
 st=ff['streams'];assert len(st)==1 and st[0]['width']==S.W and st[0]['height']==S.H and st[0]['avg_frame_rate']=='60/1' and abs(float(ff['format']['duration'])-9.5)<.002
 dec=subprocess.check_output(['ffmpeg','-v','error','-xerror','-i',str(p),'-pix_fmt','yuv420p','-f','framemd5','-']).decode()
 pts=[int(l.split(',')[2]) for l in dec.splitlines() if not l.startswith('#')]
 assert pts==list(range(S.N))
 q=get_positions()
 assert logo_dx(LOGO_CUE)==-64 and logo_dx(.15)>logo_dx(.08)
 assert max(v['logo_dx'] for v in q)>8 and logo_dx(.52)==0
 assert pill_geometry(PILL_CUE)[0]>R.PILL_X and pill_geometry(.18)[0]<pill_geometry(.13)[0]
 assert pill_geometry(.65)==(R.PILL_X,R.PILL[2]-R.PILL[0])
 # Motion may only change inside the pill or the bottom rail lane.
 import variant_c_revised as old
 for t in (0,.10,.18,.25,.37,.49,.60,.85,1.13,3.0,9.0):
  a=np.asarray(frame(t)); b=np.asarray(old.frame(t))
  assert np.array_equal(a[170:1690,:],b[170:1690,:]),t
  assert np.array_equal(a[:170,:580],b[:170,:580]),t
  if t>=1.02:assert np.array_equal(a,b),t
 assert max(v['pill_width'] for v in q)>266
 for j in range(len(X)):assert min(v['chapter_dy'][j] for v in q)<-4
 assert all(len(set(v['chapter_dy']))==1 for v in q)
 samples=[]
 for t,expected in ((.20,0),(.23,0),(.28,5),(.39,5),(.52,5)):
  layer=Image.new('RGBA',SIZE);progress(layer,t)
  counts=[int(np.count_nonzero(np.asarray(layer.crop((a,1690,b+1,1800)).getchannel('A'))>12)) for a,b in X]
  assert sum(v>30 for v in counts)==expected,(t,counts)
  samples.append({'time':t,'chapterTrackPixels':counts})
 labels=[]
 for t in (.30,.42,.48,.53,.58,.64,.73,.85):
  c,w=pill_geometry(t);l,r=round(c-w/2),round(c+w/2)
  im=label_layer(t,c,l,r);bb=im.getbbox() if im is not None else None
  labels.append({'time':t,'plannedTextOffsetPx':28*(1-label_progress(t)),'visibleTextBounds':bb})
 assert labels[0]['visibleTextBounds'] is None
 rendered=[x['visibleTextBounds'] for x in labels if x['visibleTextBounds']]
 assert len(rendered)>=4 and rendered[0][1]-rendered[-1][1]>=18
 out={'variant':'C together','headerDirection':'logo from left; pill from right','status':'study only, not integrated','baseSourceCommit':'c38185986abe30a2e6e37bb1c86d6fa3df829c57','decodedFrames':len(pts),'durationSeconds':9.5,'silent':True,'frameSize':[S.W,S.H],'fps':S.FPS,'sha256':S.sha(p),'bytes':p.stat().st_size,'positions':q,'synchronizedRailQA':samples,'labelEntranceQA':labels,'scope':'Original logo and pill surface motion preserved; pill label and chapter arrival only.'}
 (OUT/'qa.json').write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps({k:out[k] for k in ('variant','decodedFrames','bytes','sha256')}),flush=True)
if __name__=='__main__':encode_and_verify()
