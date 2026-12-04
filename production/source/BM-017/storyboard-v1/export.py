"""Native 4 s review grid and supplementary native animation probes."""
import hashlib,json,platform,zipfile
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from storyboard import Frame
from chrome import W,H,FPS,T,D,START,THEMES,TRANSITIONS, CUES,K,FILES,FD
from progress_style import draw_progress
P=Path(__file__).resolve().parent
N=(T+1)*FPS
for directory in ['frames','checks']:(P/directory).mkdir(exist_ok=True)
grid=list(range(0,N,4*FPS))
supp=sorted({6,12,30,45,75,*[round((s+q)*FPS) for s,d in zip(START,D) for q in (1.0,d*.52,d-.25)],*[n+o for _,n in TRANSITIONS for o in (-1,4,10,15,20)]})
assert grid==[k*240 for k in range(13)] and grid[-1]==2880
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def tag(k):
 s=k//60
 return f'{s//60}:{s%60:02}+{k%60:02}f'
def render(k):
 f=Frame(k); im=f.render(measure=True)
 if k==0:
  assert im.getextrema()==((11,11),(16,16),(24,24))
 else:
  head,art=f.measured
  if head and art:assert art[1]-head[3]>=26,(k,head,art)
  if art: assert art[1]>=615 and art[3]<=1505,(k,art)
 assert im.size==(1080,1920)
 return im

def sheet(paths,times,dest,cols=4,w=243):
 h=w*16//9; g=16; top=22; bar=31
 out=Image.new('RGB',(cols*(w+g)+g,top+((len(paths)+cols-1)//cols)*(h+bar+g)), '#111b21')
 d=ImageDraw.Draw(out); font=ImageFont.truetype(str(FD/'manrope-semibold.ttf'),19)
 for j,(p,k) in enumerate(zip(paths,times)):
  x=g+(j%cols)*(w+g); y=g+top+(j//cols)*(h+bar+g)-10
  with Image.open(p) as im:
   out.paste(im.resize((w,h),Image.Resampling.LANCZOS),(x,y))
  label=f'{k//3600}:{k//60%60:02}' if k in grid else tag(k)
  d.text((x+w/2,y+h+15),label,fill='#FFF7EB',font=font,anchor='mm')
 out.save(dest,quality=92,subsampling=0)

def main():
 (P/'frames').mkdir(exist_ok=True); (P/'checks').mkdir(exist_ok=True)
 paths={}
 for k in sorted(set(grid+supp+list(range(0,N,23))+[N-1])):
  im=render(k)
  if k in grid or k in supp:
   folder='frames' if k in grid else 'checks'
   file=P/folder/f'BM-017-{k//60:02}s-{k%60:02}f.png'
   im.save(file,compress_level=2);paths[k]=file
   with Image.open(file) as got: got.load();assert got.size==(W,H) and got.tobytes()==im.tobytes()
 for theme,(fill,track,bg) in {'midnight':('#E8752E','#3B464F','#0B1018'),'ivory':('#E8752E','#D9D4CF','#FFF7EB'),'saffron':('#FFF7EB','#B35D29','#E8752E')}.items():
  from PIL.ImageColor import getrgb
  for p in (0,.5,1):
   img=Image.new('RGBA',(W,H),bg)
   draw_progress(img,K['progress'],theme,[0],[1],p,frame_lead=0)
   at=lambda x:img.getpixel((x,1727))[:3]
   assert at(220)==getrgb(track if p==0 else fill),(theme,p,at(220))
   assert at(820)==getrgb(track if p<1 else fill),(theme,p,at(820))
 assert render(N-1).tobytes()==render(T*FPS).tobytes()
 sheet([paths[k] for k in grid],grid,P/'BM-017-storyboard-V1-every-4-seconds.jpg')
 check_for_sheet=[6,12,30,45,75,*[round((s+q)*FPS) for s,d in zip(START,D) for q in (1.,d*.52,d-.25)]]
 sheet([paths[k] for k in check_for_sheet],check_for_sheet,P/'checks'/'motion-probes.jpg',5,189)
 qa={'productionCode':'BM-017','artifact':'silent storyboard, not motion export','dimensions':[W,H],'fps':'60 (source clock only)','totalSourceFrames':N,'gridFrames':grid,'gridSeconds':[k/60 for k in grid],'sceneStartsSeconds':START,'sceneDurationsSeconds':D,'sceneThemes':THEMES,'backgroundDesigns':['orbital starfield','signal-trace rails','moving wave field','timing dot matrix','full-width swell lines'],'transitionProbes':[{'enteringScene':i+1,'startFrame':n,'type':'diagonal reveal' if THEMES[i-1]==THEMES[i] else 'silk sweep','direction':'right-to-left','frames':20} for i,n in TRANSITIONS],'captionTiming':'provisional heuristic only; no approved audio or acoustic alignment','openingFrame':'uniform Deep Charcoal, verified','artSafeLaneY':[615,1505],'chromeAndTypography':'BM V6 and current opening/67% caption tokens, verified font weight and SHA-256, runtime bounds and sampled pixels','fontHashes':{k:v[3] for k,v in FILES.items()},'sampleCount':len(set(grid+supp+list(range(0,N,23))+[N-1])),'independentPhoneReview':'not performed','finalAudio':'not produced','python':platform.python_version(),'frames':{tag(k):digest(paths[k]) for k in grid},'sheetSha256':digest(P/'BM-017-storyboard-V1-every-4-seconds.jpg')}
 (P/'storyboard-qa.json').write_text(json.dumps(qa,indent=2)+'\n')
 with zipfile.ZipFile(P/'BM-017-storyboard-V1-native-frames.zip','w',zipfile.ZIP_DEFLATED,compresslevel=4) as z:
  for k in grid:z.write(paths[k],f'frames/{paths[k].name}')
  z.write(P/'storyboard-qa.json','storyboard-qa.json')
 print(json.dumps({k:qa[k] for k in ('gridSeconds','sampleCount','sheetSha256')}))
if __name__=='__main__':main()
