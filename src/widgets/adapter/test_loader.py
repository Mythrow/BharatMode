"""Run against a checkout with the verified private geographic dependency restored.
Pass the current canonical visual tokens JSON, not a hand-written palette.
"""
import argparse, hashlib, json, sys, tempfile, shutil, subprocess
from pathlib import Path
from PIL import Image
from loader import WidgetLibrary

p=argparse.ArgumentParser();p.add_argument('repo');p.add_argument('tokens');p.add_argument('--report');args=p.parse_args()
root=Path(args.repo);tokens=json.loads(Path(args.tokens).read_text());lib=WidgetLibrary(root,tokens)
assert lib.entries
results=[]
for (id,version),(item,folder,files) in lib.entries.items():
    try: lib.graphic(id,version,time=1,instance_id='blocked')
    except PermissionError: pass
    else: raise AssertionError('production without exact model evidence must fail')
    theme=item.get('reviewTheme','midnight')
    rows=[]
    for t in (0,1,3.5,7.5,479/60):
        a=lib.graphic(id,version,time=t,instance_id='a',purpose='review',theme=theme)
        b=lib.graphic(id,version,time=t,instance_id='b',purpose='review',theme=theme)
        if isinstance(a.body,str):
            assert a.viewbox and all(x>0 for x in a.viewbox[2:]);
            import xml.etree.ElementTree as ET
            e=ET.fromstring('<g>'+a.body+b.body+'</g>');ids=[x.attrib['id'] for x in e.iter() if 'id' in x.attrib];assert len(ids)==len(set(ids)),id
            digest=hashlib.sha256(a.body.encode()).hexdigest()
        else:
            assert isinstance(a.body,Image.Image) and a.body is not b.body and a.body.size==b.body.size
            digest=hashlib.sha256(a.body.tobytes()).hexdigest()
        rows.append({'time':t,'digest':digest})
    for bad in (-1,8,float('nan')):
        try:lib.graphic(id,version,time=bad,instance_id='a',purpose='review',theme=theme)
        except ValueError:pass
        else:raise AssertionError('unsupported time accepted')
    results.append({'id':id,'version':version,'productionGatePassed':True,'reviewStates':rows,'duplicateInstanceIDsTested':True})
# Source mutation check: copy only a single batch, corrupt a hashed executable,
# and ensure verification fails before importing it. No production assets edited.
with tempfile.TemporaryDirectory() as d:
    dest=Path(d)/'src/widgets';dest.mkdir(parents=True)
    batch=lib.catalog['versions'][0];folder=root/batch['manifest'];shutil.copytree(folder.parent,dest/folder.parent.name)
    (dest/'catalog.json').write_text(json.dumps({'reuse':lib.catalog['reuse'],'versions':[batch]}))
    bad=dest/folder.parent.name/'bm_widgets_v1/models.py';bad.write_text(bad.read_text()+'\n# deliberate test corruption\n')
    other=WidgetLibrary(d,tokens)
    try:other.graphic('bm011-earth',1,time=1,instance_id='x',purpose='review')
    except ValueError as e:assert 'missing or changed widget source' in str(e)
    else:raise AssertionError('corrupted source accepted')
report={'models':len(results),'reviewStates':sum(len(x['reviewStates']) for x in results),'productionMissingEvidenceRejections':len(results),'corruptionRejected':True,'results':results,'scope':'Source adapter test, exact default model and five local times; not full video integration, owner approval or rights clearance.'}
if args.report:Path(args.report).write_text(json.dumps(report,indent=2)+'\n')
print({k:v for k,v in report.items() if k!='results'})
