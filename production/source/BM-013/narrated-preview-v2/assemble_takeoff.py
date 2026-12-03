"""Splice corrected Scene 1; verify the complete V2 against the exact V1."""
import hashlib, json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
W=Path(__file__).resolve().parents[1]
O=W/'out'
BASE=Path(sys.argv[1]).resolve()
DEST=O/'BM-013-narrated-preview-v2.mp4'
N=365
TOTAL=2703
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def checkrun(*cmd):return subprocess.check_output(cmd,cwd=O)
def ff(*cmd):return checkrun('ffmpeg','-y','-v','error','-nostdin',*cmd)
def probe(*cmd):return json.loads(checkrun('ffprobe','-v','error',*cmd,'-of','json'))
assert sha(BASE)=='4ebcd95352cbf1f0bf1f29a11efd1ef4c6a2c9dc92c489cafa9b3c14adeec9c0'
ff('-ss',f'{N/60:.9f}','-i',BASE,'-map','0:v:0','-c','copy','-video_track_timescale','60000','unchanged-tail.mp4')
(O/'v2-segments.txt').write_text(f'ffconcat version 1.0\nfile segment-01.mp4\nduration {N/60:.9f}\nfile unchanged-tail.mp4\n')
ff('-f','concat','-safe','0','-i','v2-segments.txt','-i',BASE,'-map','0:v:0','-map','1:a:0','-c','copy','-video_track_timescale','60000','-movflags','+faststart',DEST)
def hashes(path, which):
    entries=ff('-i',path,'-map',f'0:{which}:0','-f','framemd5','-').decode().splitlines()
    return [entry.split(',')[-1].strip() for entry in entries if entry and not entry.startswith('#')]
oldv=hashes(BASE,'v')
newv=hashes(DEST,'v')
assert len(oldv)==len(newv)==TOTAL
assert oldv[N:]==newv[N:], 'one or more subsequent decoded video frames changed'
assert all(oldv[i]!=newv[i] for i in (48,110,195,247,304,360))
assert hashes(BASE,'a')==hashes(DEST,'a'), 'decoded audio changed'
def aac_packets(path):
    return [{k:v for k,v in p.items() if k!='pos'} for p in probe('-select_streams','a','-show_packets','-show_data_hash','sha256',path)['packets']]
assert aac_packets(BASE)==aac_packets(DEST), 'AAC packets changed'
data=probe('-show_streams',DEST)['streams']; v,a=data
assert (v['width'],v['height'],v['r_frame_rate'],v['pix_fmt'],v['color_space'])==(1080,1920,'60/1','yuv420p','bt709')
assert v['duration']=='45.050000' and v['time_base']=='1/60000'
assert a['codec_name']=='aac' and a['channels']==2 and a['sample_rate']=='48000'
frames=probe('-select_streams','v','-show_frames','-show_entries','frame=best_effort_timestamp,pkt_duration',DEST)['frames']
assert [f['best_effort_timestamp'] for f in frames]==[i*1000 for i in range(TOTAL)]
assert not any(newv[i-2]==newv[i-1]==newv[i] for i in range(2,N))
sample_ids=[0,48,95,144,175,204,233,262,291,320,349,364]
(O/'opening-decoded').mkdir(exist_ok=True)
ff('-i',DEST,'-an','-vf','select='+ '+'.join(rf'eq(n\,{k})' for k in sample_ids),'-fps_mode','passthrough','-q:v','2','opening-decoded/f%02d.jpg')
width,height=360,640
contact=Image.new('RGB',(4*width,3*(height+24)),'#283039')
d=ImageDraw.Draw(contact)
for j,k in enumerate(sample_ids):
    with Image.open(O/'opening-decoded'/f'f{j+1:02}.jpg') as src:
        assert src.size==(1080,1920)
        x=j%4*width; y=j//4*(height+24)
        contact.paste(src.resize((width,height),Image.Resampling.LANCZOS),(x,y))
        d.text((x+8,y+height+4),f'{k/60:.2f}s  |  frame {k}',fill='#FFF7EB')
contact.save(O/'BM-013-narrated-preview-v2-opening.jpg',quality=93)
qa={
 'baselineV1Sha256':sha(BASE),
 'videoV2':{'name':DEST.name,'sha256':sha(DEST),'bytes':DEST.stat().st_size},
 'motionScope':'Scene 1 only: generic side-view passenger jet climbs up/right, behind unchanged terminal; nose follows climb tangent.',
 'decode':{'frames':TOTAL,'resolution':'1080x1920','fps':60,'seconds':45.05,'fullDecode':True,'exactConsecutivePts':True,'unchangedVideoFramesAfterOpening':TOTAL-N,'unchangedDecodedAudio':True,'unchangedAACPackets':True,'unchangedFinalHold':True},
 'decodedOpeningCheckpoints':sample_ids
}
(O/'v2-qa.json').write_text(json.dumps(qa,indent=2)+'\n')
print(json.dumps(qa,indent=2))
