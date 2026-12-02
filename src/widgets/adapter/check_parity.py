"""Compare loader output against the existing independently reviewed model functions.
Same viewBox for both paths: checks geometry/appearance, not placement certification.
"""
import sys,json,hashlib
from pathlib import Path
from PIL import Image
import argparse
p=argparse.ArgumentParser();p.add_argument('previous_qualification_root');p.add_argument('repo');p.add_argument('report');cli=p.parse_args()
root=Path(cli.previous_qualification_root).resolve();sys.path.insert(0,str(root));import qualify as q,qualify_backfill as h
from loader import WidgetLibrary
import xml.etree.ElementTree as ET,inspect
lib=WidgetLibrary(cli.repo,q.TOK)
rows=[]
for m in q.models+h.M['items']:
 id=m['id'] if isinstance(m,dict) else m[0]
 for t in (0,3.5,7.5):
  a=lib.graphic(id,1,time=t,instance_id='a',purpose='review')
  if isinstance(m,dict):
   if id=='bm001-server-rack':
    root=ET.fromstring((h.P/m['package']).read_text());b=''.join(ET.tostring(x,encoding='unicode') for x in root)
   else:
    fn=getattr(h.load(m['package']),m['entry']);args=list(m['defaultTestArgs'][0]);par=list(inspect.signature(fn).parameters)
    if 't' in par:args[par.index('t')]=t
    b=fn(*args)
  else:b=q.body(m,t)
  if a.viewbox:
   def im(s):return q.raster(f'<svg xmlns="http://www.w3.org/2000/svg" width="500" height="390" viewBox="{" ".join(map(str,a.viewbox))}">{s}</svg>',500,390,1)
   aa,bb=im(a.body),im(b)
  else:aa,bb=a.body,b
  assert aa.size==bb.size and aa.mode==bb.mode and aa.tobytes()==bb.tobytes(),(id,t)
  rows.append({'id':id,'time':t,'pixelSHA256':hashlib.sha256(aa.tobytes()).hexdigest()})
Path(cli.report).write_text(json.dumps({'pixelExactComparisons':len(rows),'scope':'Same-viewBox raster comparison against previous reviewed default source model functions; not full scene QA.', 'rows':rows},indent=2)+'\n');print('pixel exact parity',len(rows))
