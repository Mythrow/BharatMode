from process_motion import *
import subprocess, cv2, time
from PIL import ImageDraw
ROOT=Path(__file__).parent.parent
OUT=ROOT/'segments';files=[OUT/f'{i+1:02}.mp4' for i in range(6)]
V=Path('/mnt/data/BM-012-iit-guwahati-black-soldier-fly-food-waste-review-v4.mp4')
for i,p0 in enumerate(files):
 probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames,width,height,r_frame_rate','-of','json',str(p0)]))['streams'][0]
 assert int(probe['nb_frames'])==round(D[i]*FPS) and probe['width']==W and probe['height']==H and probe['r_frame_rate']=='60/1',probe
lst=OUT/'concat.txt';lst.write_text(''.join(f"file '{p.name}'\n" for p in files));subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(lst),'-c','copy','-movflags','+faststart',str(V)],check=True)
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=codec_name,nb_frames,width,height,avg_frame_rate,time_base,duration:frame=best_effort_timestamp','-show_frames','-of','json',str(V)]))
from fractions import Fraction
st=probe['streams'][0];pts=[int(x['best_effort_timestamp']) for x in probe['frames']];assert len(pts)==N and st['width']==W and st['height']==H and st['avg_frame_rate']=='60/1';unit=Fraction(st['time_base']);assert all((b-a)*unit==Fraction(1,60) for a,b in zip(pts,pts[1:])),st
cv2.setNumThreads(1);cap=cv2.VideoCapture(str(V));count=0;prev=None;identical=0;diffs=[];samples=[[] for _ in range(6)];scenes=[[] for _ in range(6)];color_checks=0;color_maxerr=0
# Decode all 3,000 frames and independently sample source-expected progress interior.
while True:
 ok,im=cap.read()
 if not ok:break
 i=min(5,bisect.bisect_right(START,count/60)-1);local=count-round(START[i]*60)
 small=cv2.resize(im[610:1510,50:1030],(196,180),interpolation=cv2.INTER_AREA)
 if prev is not None and local>0:
  n=int(np.count_nonzero(np.any(prev!=small,axis=2)));diffs.append(n);scenes[i].append(n);identical+=int(n==0)
 prev=small
 if local%30==0 or local==round(D[i]*60)-1 or local in [6,12,29]:
  img=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB));img.thumbnail((270,480));samples[i].append((count,img.copy()))
  track=PR['colors'][PLAN[i][0]]['track'];fill=PR['colors'][PLAN[i][0]]['fill'];from PIL import ImageColor
  w=(W-2*PR['gutter']-PR['gap']*5)/6;y=H-PR['bottom']-PR['height']+6
  for j,d in enumerate(D):
   q=clip((count/60-START[j]+1/60)/d);xx=PR['gutter']+j*(w+PR['gap']);
   for a,b,c in [(0,q,fill),(q,1,track)]:
    if (b-a)*w<26:continue
    x=round(xx+(a+b)*w/2);actual=im[y,x][::-1].astype(int);expect=np.array(ImageColor.getrgb(c));error=int(np.abs(actual-expect).max());color_maxerr=max(error,color_maxerr);assert error<=15,(count,j,actual,expect,error);color_checks+=1
 count+=1
cap.release();assert count==N,(count,N)
# All source geometry checked by renderer on all frames; additionally review decoded samples from every scene.
for i,s in enumerate(samples):
 cols=5;rows=math.ceil(len(s)/cols);out=Image.new('RGB',(cols*270,rows*506),'#252930');d=ImageDraw.Draw(out)
 for j,(k,img) in enumerate(s):x=(j%cols)*270;y=(j//cols)*506;out.paste(img,(x,y));d.text((x+8,y+482),f'{k/60:.2f} s / frame {k}',fill='white')
 out.save(ROOT/f'decoded-scene-{i+1}.jpg',quality=91)
qa={'video':V.name,'sha256':hashlib.sha256(V.read_bytes()).hexdigest(),'size':V.stat().st_size,'frames':count,'width':W,'height':H,'fps':60,'duration':float(st['duration']),'consecutive_pts':True,'all_frames_decoded':True,'source_geometry_checks':N,'scene_frames':[round(d*60) for d in D],'decoded_samples':[len(s) for s in samples],'scene_motion_changed_samples':[sum(n>0 for n in s) for s in scenes],'scene_motion_pairs':[len(s) for s in scenes],'roi_identical_pairs':identical,'max_roi_changed_pixels':[max(s) for s in scenes],'progress_interior_color_checks':color_checks,'max_lossy_rgb_error':color_maxerr,'silent_visual_preview':True,'provisional_captions':True,'source_font_hashes':META,'previous_attempt':'V3 incomplete export/source unrecoverable; V4 reconstructed from verified V2 source, not V3 stills','source_v2_sha256':'3d33d502850bfcce6d1efadbc524fcaa219d0f116f2e24db2d267243c031d95d'}
(ROOT/'qa.json').write_text(json.dumps(qa,indent=2)+'\n');print(json.dumps(qa,indent=2),flush=True)
