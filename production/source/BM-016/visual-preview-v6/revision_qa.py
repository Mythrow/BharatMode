import hashlib,json,subprocess as s,sys
from pathlib import Path
import numpy as np
from storyboard import Frame
P=Path(__file__).resolve().parent
V=P/'BM-016-Chennai-Metro-silent-preview-V6.mp4'
old=Path(sys.argv[1])
H=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert H(old)=='e006da6e587a5ccf19756e755aef1b66b32b570b64e2e04cfc320ec3b6464355'
def hashframes(p):
 return s.check_output(['ffmpeg','-v','error','-xerror','-threads','2','-i',str(p),'-frames:v','1920','-map','0:v','-f','framemd5','-'],text=True)
a,b=(hashframes(p).splitlines() for p in (old,V))
def frames(rows):return [ln.split(',')[-1].strip() for ln in rows if not ln.startswith('#')]
aa,bb=frames(a),frames(b)
assert len(aa)==len(bb)==1920
unchanged=sum(x==y for x,y in zip(aa,bb))
assert unchanged==1920,(unchanged,[i for i,(x,y) in enumerate(zip(aa,bb)) if x!=y][:20])
f=Frame(36*60); im=f.render(measure=True);head,art=f.measured
assert head[3]+36<art[1] and art[3]<1500
p=np.asarray(im)
roof=(166,199,180)
assert (p[940:1120,730:1020]==roof).all(axis=2).sum()>450
assert (p[1050:1190,760:1015]==(171,204,192)).all(axis=2).sum()>50
q=P/'preview-qa.json';o=json.loads(q.read_text());o.update({'baselinePreviewSha256':H(old),'decodedFramesBeforeClosingExactlyUnchanged':unchanged,'firstClosingFrame':1920,'stationCount':1,'stationIsConceptOnly':True,'stationPlacement':'after final bend, tangent-aligned with unchanged V4 route; projected roof and concrete faces','closingLayoutBounds':[head,art]})
q.write_text(json.dumps(o,indent=2)+'\n')
print(json.dumps(o))
