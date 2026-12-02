from pathlib import Path
import ast, zipfile, sys, json, hashlib
earlier=Path(sys.argv[1]); pkg=Path(sys.argv[2]); pkg.mkdir(parents=True,exist_ok=True)
expected={'BM-009-narrated-preview-V3-source.zip':'19f183a2a5e53f171ea0c6e90028ae174bd13a93babaa12b48ff1215828fac87','BM-008-V18-private-source.zip':'69ace673d94e717f6484bef8474c222e8751b13f3f4754240ca974f41faf30c8','BM-006-V9-upload-source.zip':'42b765613a094b9ba00df80ab690ad3c497ed61835dbf16de80c32d82360892d','BM-010-V4-editable-source.zip':'2fa2ab5fba504d03d7f75e5d9ca05c78de4a350253fa255c96ab3f4410d2d0fa'}
def open_source(name):
 p=earlier/name;assert hashlib.sha256(p.read_bytes()).hexdigest()==expected[name];return zipfile.ZipFile(p)
def source(z,name):return z.read(name).decode('utf-8')
def nodes(s,select):
 lines=s.splitlines(keepends=True);result=[]
 for n in ast.parse(s).body:
  if isinstance(n,(ast.FunctionDef,ast.ClassDef)) and n.name in select:
   result.append(''.join(lines[min([n.lineno]+[d.lineno for d in n.decorator_list])-1:n.end_lineno]))
 assert len(result)==len(select);return '\n'.join(result)+'\n'
z=open_source('BM-009-narrated-preview-V3-source.zip');s=source(z,'art.py');a=next(n for n in ast.parse(s).body if isinstance(n,ast.ClassDef) and n.name=='Art');init=next(n for n in a.body if isinstance(n,ast.FunctionDef) and n.name=='__init__');base=s[:s.index('class Art:')]+'class Art:\n'+''.join(s.splitlines(keepends=True)[init.lineno-1:init.end_lineno]);d=pkg/'bm_widgets_infrastructure_v1';d.mkdir(exist_ok=True);(d/'base.py').write_text(base);(d/'models.py').write_text(source(z,'art_v3.py').replace('from art import *','from .base import *'));(d/'__init__.py').write_text('from .models import ArtV3\n');
z=open_source('BM-008-V18-private-source.zip');s=source(z,'render_v17.py');d=pkg/'bm_widgets_rail_v1';d.mkdir(exist_ok=True);(d/'train.py').write_text('import functools\nfrom PIL import Image,ImageDraw\n'+nodes(s,['train_sprite']));(d/'terrain.py').write_text(source(z,'terrain.py'));(d/'__init__.py').write_text('from .train import train_sprite\nfrom .terrain import cutaway,valley\n')
z=open_source('BM-006-V9-upload-source.zip');s=source(z,'render_storyboard.py');d=pkg/'bm_widgets_chip_v1';d.mkdir(exist_ok=True);(d/'__init__.py').write_text("TEAL='#117A7A'; PEACH='#FFBE91'\n"+nodes(s,['rect','line','path','chip']))
# Generalized building from the most recent approved BM-010; no story-specific plant, process claims or engineering configuration.
z=open_source('BM-010-V4-editable-source.zip');s=source(z,'src/nuclear_art.py');a=next(n for n in ast.parse(s).body if isinstance(n,ast.ClassDef) and n.name=='NuclearArt');print('BM010 init:',ast.get_source_segment(s,a.body[0]));print('BM010 building:',ast.get_source_segment(s,a.body[-1]));
print('Extracted earlier standalone candidates (BM009, BM008, BM006).')
d=pkg/'bm_widgets_utility_v1';d.mkdir(exist_ok=True);(d/'art.py').write_text(source(z,'src/art.py'));chosen={'__init__','pylon','pending_pylon','building'};lines=s.splitlines(keepends=True);body=''.join(''.join(lines[n.lineno-1:n.end_lineno]) for n in a.body if isinstance(n,ast.FunctionDef) and n.name in chosen);(d/'__init__.py').write_text('import math\nfrom .art import mix,R,L,C,P,G\nclass UtilityArt:\n'+body)
