"""Audio-only assembly from approved, hash-matched inputs. No standalone music output."""
import json,hashlib,subprocess,wave,math
from pathlib import Path
import numpy as n
W=Path(__file__).resolve().parents[1];O=W/'out'
T=json.loads((O/'timeline.json').read_text());setting=json.loads((W/'repo/config/music.json').read_text()); cfg=setting['approvedMix'];assert setting['id']=='MUSIC-06'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def pcm(path,nchan):
 raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-vn','-ar','48000','-ac',str(nchan),'-f','f32le','-'])
 return n.frombuffer(raw,dtype='<f4').reshape(-1,nchan).copy()
M=W/'inputs/techno-thriller-final.mp3';assert sha(M)==setting['sha256']
sr=48000; frame=800; total=T['frames']*frame; narration=T['narrationEndFrame']*frame; fade_end=narration+T['fadeFrames']*frame
speech=n.zeros(total,n.float32);control=n.zeros(total,n.float32)
for s in T['scenes']:
 w=W/'narration'/f"scene-{s['scene']:02}.wav";assert sha(w)==s['wavSha']
 x=pcm(w,1)[:,0]; begin=s['startFrame']*frame;assert len(x)==round(s['wavSeconds']*sr);speech[begin:begin+len(x)]=x
 for word in s['raw']:
  a=max(begin,begin+round((word['start']-.035)*sr));b=min(begin+len(x),begin+round((word['end']+.028)*sr));control[a:b]=1
# Use a single continuous passage selected at an actual strong onset, well before source outro.
music=pcm(M,2); chunk=480
r=n.sqrt(n.mean(music[:int(5.3*sr)].reshape(-1,chunk,2)**2,axis=(1,2)))
rise=r[4:]-r[:-4]; on=round(int(n.argmax(rise[340:450]))+340+4);offset=on*chunk
assert len(music)>=offset+fade_end
bed=n.zeros((total,2),n.float32);bed[:fade_end]=music[offset:offset+fade_end]
block=240; nb=math.ceil(total/block); index=n.arange(0,total,block); target=n.array([n.max(control[j:j+block]) for j in index])
arr=n.empty(len(target),n.float32);state=0.
for j,z in enumerate(target):
 tc=(cfg['envelopeAttackMs'] if z>state else cfg['envelopeReleaseMs'])/1000
 k=math.exp(-block/(sr*tc));state=state*k+float(z)*(1-k);arr[j]=state
duck=n.interp(n.arange(total),index,arr).astype('float32')
normal=cfg['musicBetweenSpeech']/100;lower=cfg['musicDuringSpeech']/100
gain=normal+(lower-normal)*duck
gain[:int(.22*sr)]*=n.sin(n.linspace(0,math.pi/2,int(.22*sr),endpoint=False,dtype='float32'))**2
gain[narration:fade_end]*=n.cos(n.linspace(0,math.pi/2,fade_end-narration,endpoint=False,dtype='float32'))**2
gain[fade_end:]=0
voice_gain=cfg['voice']/100; v=speech*voice_gain; m=bed*gain[:,None]; mix=m+v[:,None];peak=float(n.abs(mix).max())
assert len(mix)==total and n.isfinite(mix).all() and peak<.98 and not n.any(mix[fade_end:])
p=O/'mix.wav'
with wave.open(str(p),'wb') as f:
 f.setparams((2,2,sr,0,'NONE','not compressed'));f.writeframes(n.rint(mix*32767).astype('<i2').tobytes())
active=control>0;db=lambda x:float(20*n.log10(n.sqrt(n.mean(x.astype('float64')**2))))
qa={'durationSeconds':total/sr,'audibleFadeEndSeconds':fade_end/sr,'firstProvablySilentSample':fade_end,'exactPcmSilentEndSeconds':(total-fade_end)/sr,'musicSourceSha256':sha(M),'continuousMusicStartSeconds':offset/sr,'continuousMusicEndSeconds':(offset+fade_end)/sr,'musicSequence':'One contiguous passage starting on measured energy onset, no internal cut or loop. Private combined mix only.','approvedGains':[cfg['voice'],cfg['musicBetweenSpeech'],cfg['musicDuringSpeech']],'attackReleaseMilliseconds':[cfg['envelopeAttackMs'],cfg['envelopeReleaseMs']],'peakPreEncode':peak,'speechActiveVoiceRmsDbfs':db(v[active]),'speechActiveMusicRmsDbfs':db(m[active]),'mixedWavSha256':sha(p)}
(O/'mix-qa.json').write_text(json.dumps(qa,indent=2)+'\n');print(json.dumps(qa,indent=2))
