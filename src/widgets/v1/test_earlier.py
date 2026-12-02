from pathlib import Path
import zipfile,ast,sys,types,json,math,io
from PIL import Image,ImageDraw
import cairosvg
from bm_widgets_infrastructure_v1 import ArtV3
from bm_widgets_rail_v1 import train_sprite,cutaway,valley
from bm_widgets_chip_v1 import chip
from bm_widgets_utility_v1 import UtilityArt
root=Path(sys.argv[1]);sheet=Image.new('RGB',(960,250*13),'#0B1018');d=ImageDraw.Draw(sheet);rows=[]
def module(source,name,ns=None):
 m=types.ModuleType(name);m.__dict__.update(ns or {});exec(compile(source,name,'exec'),m.__dict__);return m
z=zipfile.ZipFile(root/'BM-009-narrated-preview-V3-source.zip');token=json.loads(z.read('tokens.json'));B=token['brand'];theme=token['themes']['midnight'];old_art=module(z.read('art.py'),'art');prev=sys.modules.get('art');sys.modules['art']=old_art;old=module(z.read('art_v3.py'),'old');
if prev is None:del sys.modules['art']
else:sys.modules['art']=prev
models=[('office','office3',(132,260,61,True,.7),(-15,-310,200,330)),('factory','factory3',(185,66,126,True),(-15,-230,260,260)),('crane','crane3',(177,62,119,True),(-20,-290,270,320)),('vehicle','vehicle3',(52,21,'truck'),(-5,-45,80,60)),('road','road',(875,4.5,7.8,True),(-45,-55,940,105)),('city','city',None,(-50,-350,1020,425)),('farm','farm3',(),(-15,-165,420,200)),('quarry','quarry3',(),(-15,-100,410,155))]
def svg_img(body,view):return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" width="312" height="220" viewBox="{" ".join(map(str,view))}">{body}</svg>'.encode()))).convert('RGBA')
def render_row(name,pairs,view=None):
 i=len(rows);d.text((12,i*250+6),name,fill='white')
 for j,(a,b) in enumerate(pairs):
  if view:a=svg_img(a,view);b=svg_img(b,view)
  assert a.tobytes()==b.tobytes(),name
  b=b.copy();b.thumbnail((312,220),Image.Resampling.LANCZOS);sheet.paste(b,(4+j*318+(312-b.width)//2,i*250+23+(220-b.height)//2),b);d.text((12+j*318,i*250+228),f'{[0,3.5,7.5][j]:g}s',fill='white')
 rows.append({'widget':name,'pixel_exact_samples':len(pairs),'status':'candidate_pending_owner_qualification'})
for label,method,args,view in models:
 def get(c,t):return getattr(c(B,theme,t),method)(*((t,) if args is None else ((875,t,7.8,True) if method=="road" else args)))
 for t in [i*.5 for i in range(17)]:assert get(old.ArtV3,t)==get(ArtV3,t),label
 render_row('BM009 '+label,[(get(old.ArtV3,t),get(ArtV3,t)) for t in [0,3.5,7.5]],view)
# extract original train function without importing episode font/audio setup; no episode rerender.
z=zipfile.ZipFile(root/'BM-008-V18-private-source.zip');s=z.read('render_v17.py').decode();node=next(n for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name=='train_sprite');oldtrain=module(ast.get_source_segment(s,node),'train',{'Image':Image,'ImageDraw':ImageDraw});render_row('BM008 train model (static)',[(oldtrain.train_sprite(),train_sprite())]*3)
oldterrain=module(z.read('terrain.py'),'terrain');render_row('BM008 mountain terrain (static)',[(oldterrain.cutaway(700,420,False),cutaway(700,420,False))]*3)
# extract exact source function definitions for independent parity baseline, no episode initialization.
z=zipfile.ZipFile(root/'BM-006-V9-upload-source.zip');s=z.read('render_storyboard.py').decode();code='\n'.join(ast.get_source_segment(s,n) for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name in {'rect','path','line','chip'});oldchip=module(code,'chip',{'TEAL':'#117A7A','PEACH':'#FFBE91'});get=lambda f,t:f(0,0,300,240,t,True)
for t in [i*.5 for i in range(17)]:assert get(oldchip.chip,t)==get(chip,t)
render_row('BM006 chip',[(get(oldchip.chip,t),get(chip,t)) for t in [0,3.5,7.5]],(-195,-170,390,340))
z=zipfile.ZipFile(root/'BM-010-V4-editable-source.zip');token=json.loads(z.read('src/tokens.json'));B=token['brand'];theme=token['themes']['midnight'];a=module(z.read('src/art.py'),'art');s=z.read('src/nuclear_art.py').decode();cls=next(n for n in ast.parse(s).body if isinstance(n,ast.ClassDef) and n.name=='NuclearArt');# original class code for exact method comparison
n=module(ast.get_source_segment(s,cls),'orig_utility',{**a.__dict__,'math':math});
for label,method,args,view in [('building','building',(120,220),(-10,-240,160,260)),('pending-pylon','pending_pylon',(),(-20,-10,135,205))]:
 def get(c,t):return getattr(c(B,theme,t),method)(*args)
 for t in [i*.5 for i in range(17)]:assert get(n.NuclearArt,t)==get(UtilityArt,t)
 render_row('BM010 '+label,[(get(n.NuclearArt,t),get(UtilityArt,t)) for t in [0,3.5,7.5]],view)
sheet.crop((0,0,960,len(rows)*250)).save('BM-historical-widget-review.jpg',quality=92)
Path('QA-historical.json').write_text(json.dumps({'rows':rows,'svg_exact_samples_per_animated_model':17,'svg_model_count':11,'scope':'standalone sampled equivalence only; no release media modified, full motion qualification pending'},indent=2));print(json.dumps(rows))
