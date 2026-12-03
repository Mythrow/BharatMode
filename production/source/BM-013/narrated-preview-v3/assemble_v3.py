"""Splice only changed native-source scenes and compare V3 to exact V2."""
from pathlib import Path
import hashlib,json,subprocess,sys
from PIL import Image,ImageDraw
import numpy as np
from render_preview import S,T,R,sl
O=Path(__file__).resolve().parents[1]/'out'
BASE=Path(sys.argv[1]).resolve()
F=O/'BM-013-terminal-2-expansion-review-v3.mp4'
E=O/'inspected'
N=T['frames']
CHANGED=(2,3,5,6)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def exe(*argv):return subprocess.check_output(argv,cwd=O)
def ff(*argv):return exe('ffmpeg','-threads','4','-y','-nostdin','-v','error',*map(str,argv))
def fp(*argv):return json.loads(exe('ffprobe','-v','error',*map(str,argv),'-of','json'))
def md5(path,stream):
    return [l.split(',')[-1].strip() for l in ff('-i',path,'-map','0:'+stream+':0','-f','framemd5','-').decode().splitlines() if l and not l.startswith('#')]
assert sha(BASE)=='453f833dae68349735fe9b62f488e810123b28d44c803c2a8796e0b18899e215'
starts=[s['startFrame'] for s in S]+[N]
for n in (1,4):
    a,z=starts[n-1:n+1]
    ff('-ss',f'{a/60:.9f}','-i',BASE,'-t',f'{(z-a)/60:.9f}','-map','0:v:0','-c','copy','-video_track_timescale',60000,f'segment-{n:02}.mp4')
for n,(a,z) in enumerate(zip(starts,starts[1:]),1):
    s=fp('-select_streams','v','-show_streams',f'segment-{n:02}.mp4')['streams'][0]
    assert int(s['nb_frames'])==z-a,(n,s['nb_frames'],z-a)
concat=O/'v3-segments.txt'
concat.write_text('ffconcat version 1.0\n'+''.join(f'file segment-{n:02}.mp4\nduration {(z-a)/60:.9f}\n' for n,(a,z) in enumerate(zip(starts,starts[1:]),1)))
ff('-f','concat','-safe',0,'-i',concat,'-i',BASE,'-map','0:v:0','-map','1:a:0','-c','copy','-video_track_timescale',60000,'-movflags','+faststart',F)
streams=fp('-show_streams',F)['streams']
v,a=streams
assert (v['width'],v['height'],v['r_frame_rate'],v['pix_fmt'],v['color_space'],v['time_base'])==(1080,1920,'60/1','yuv420p','bt709','1/60000')
assert (v['duration'],a['duration'],a['codec_name'],a['sample_rate'],a['channels'])==('45.050000','45.050000','aac','48000',2)
frames=fp('-select_streams','v:0','-show_frames','-show_entries','frame=best_effort_timestamp',F)['frames']
assert [f['best_effort_timestamp'] for f in frames]==[i*1000 for i in range(N)]
def aac(path):
    return [{k:v for k,v in p.items() if k!='pos'} for p in fp('-select_streams','a','-show_packets','-show_data_hash','sha256',path)['packets']]
assert aac(F)==aac(BASE) and md5(F,'a')==md5(BASE,'a')
old=md5(BASE,'v'); new=md5(F,'v')
assert len(new)==len(old)==N
for n,(a,z) in enumerate(zip(starts,starts[1:]),1):
    if n not in CHANGED:assert new[a:z]==old[a:z],f'untouched scene {n} was altered'
    else:assert sum(x!=y for x,y in zip(new[a:z],old[a:z]))>.25*(z-a)
hold=N-T['silentHoldFrames']
run=0; longest=0
for k in range(1,hold):
    run=run+1 if new[k]==new[k-1] else 0
    longest=max(longest,run)
assert longest<=3,longest
def decode(path,*argv):return ff(*argv,'-i',path,'-an','-f','rawvideo','-pix_fmt','yuv420p','-')
tail=np.frombuffer(decode(F,'-ss',f'{hold/60:.9f}'),np.uint8).reshape(-1,1080*1920*3//2)
assert len(tail)==T['silentHoldFrames']
tail_ref=tail[-1].astype(np.int16)
hold_max=0
hold_mean=0
for row in tail:
    diff=np.abs(row.astype(np.int16)-tail_ref)
    hold_max=max(hold_max,int(diff.max()))
    hold_mean=max(hold_mean,float(diff.mean()))
assert hold_max<=3 and hold_mean<=.002,(hold_max,hold_mean)
source_qa=[json.loads((O/f'qa-{i:02}.json').read_text()) for i in CHANGED]
spatial=[row['spatial'] for q in source_qa for row in q['sampled']]
(O/'spatial-states.json').write_text(json.dumps({'states':spatial},separators=(',',':')))
subprocess.run([sys.executable,str(R.P.parents[3]/'src/spatial_layout.py'),str(O/'spatial-states.json'),'--report',str(O/'spatial-results.json')],check=True)
samples={1:[0,175,265,364],2:[0,40,115,205,278,345,410,479],3:[0,94,182,249,282,350,410,460,518],4:[0,128,264,450],5:[0,24,54,85,199,229,277,339],6:[0,24,60,85,148,175,224,260,450,487,547]}
wanted=sorted(starts[i-1]+k for i,f in samples.items() for k in f)
E.mkdir(exist_ok=True)
ff('-i',F,'-an','-vf','select='+ '+'.join(rf'eq(n\,{k})' for k in wanted),'-fps_mode','passthrough','-q:v',2,E/'output-%03d.jpg')
files=sorted(E.glob('output-*.jpg'))
assert len(files)==len(wanted)
imgs=dict(zip(wanted,files))
def contact(i):
    f=samples[i]
    w=250; h=444; cols=4
    im=Image.new('RGB',(w*cols,(h+25)*((len(f)+cols-1)//cols)),'#283039')
    d=ImageDraw.Draw(im)
    for j,k in enumerate(f):
        x=w*(j%cols);y=(h+25)*(j//cols)
        with Image.open(imgs[starts[i-1]+k]) as shot:
            assert shot.size==(1080,1920)
            im.paste(shot.resize((w,h),Image.Resampling.LANCZOS),(x,y))
        d.text((x+8,y+h+4),f'Scene {i} | {k/60:.2f}s',fill='white')
    im.save(E/f'scene-{i:02}.jpg',quality=94)
for i in samples:contact(i)
def barwidth(im,y,palette):
    scan=np.asarray(im)[y,170:910,:].astype(int)
    rgb=np.array([int(palette[k:k+2],16) for k in (1,3,5)])
    close=np.max(np.abs(scan-rgb),axis=1)<42
    return int(close.sum())
bar_checks=[]
for scene,cap in [(5,25),(6,45)]:
    i=scene-1
    delay=R.CUE[i]['target' if scene==5 else 'actual']
    b0=np.diff([barwidth(Image.open(imgs[starts[i]+k]),959,R.TKS['themes']['midnight']['teal']) for k in samples[scene][:4]])
    assert all(b0>12),b0
    for k in samples[scene]:
        t=k/60
        y1=959; y2=1363
        im=Image.open(imgs[starts[i]+k])
        upper=cap*sl(t,0,1.35)
        lower=(25+20*sl(t,delay,delay+1.15) if scene==5 else 44.47*sl(t,delay,delay+1.28)) if t>=delay else 0
        expected=[int(740*x/45) for x in (upper,lower)]
        sampled=[barwidth(im,y1,R.TKS['themes']['midnight']['teal']),barwidth(im,y2,R.B['primary'])]
        assert all(abs(x-y)<=6 for x,y in zip(expected,sampled)),(scene,k,expected,sampled)
        bar_checks.append({'scene':scene,'frame':k,'widthExpected':expected,'widthObserved':sampled})
q={'revision':'V3','baselineSha256':sha(BASE),'video':{'name':F.name,'sha256':sha(F),'bytes':F.stat().st_size},'frames':N,'durationSeconds':N/60,'fps':60,'dimensions':[1080,1920],'changedScenes':list(CHANGED),'verifiedPixelIdenticalScenes':[1,4],'sameAacPacketsAndAudioPcm':True,'fullDecode':True,'exactConsecutivePts':True,'maximumUnintendedRepeatRun':longest,'holdFrames':len(tail),'holdPixelDriftMax':hold_max,'holdPixelDriftMean':hold_mean,'nativeDecodeSamples':len(wanted),'authoredSpatialSamples':len(spatial),'countUpBarWidthChecks':bar_checks,'progressRaster':json.loads((O/'progress-qa.json').read_text()),'limitations':'Private review only; device listening and Shorts overlay/playback are not asserted.'}
(O/'v3-qa.json').write_text(json.dumps(q,indent=2)+'\n')
print(json.dumps({k:v for k,v in q.items() if k not in ('countUpBarWidthChecks','progressRaster')},indent=2))
