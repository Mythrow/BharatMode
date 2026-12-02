import sys, hashlib, json, pathlib, io, math
from PIL import Image,ImageDraw
import cairosvg
from bm_widgets_v1 import raw,render,names
origin=pathlib.Path(sys.argv[1]).resolve();sys.path.insert(0,str(origin))
import revised_art as old, rocket_art as base, engine_visual as eng
theme=json.loads((origin/'tokens.json').read_text())['themes']['midnight'];teal=theme['teal'];ac=theme['accent'];ink=theme['text'];colors=dict(teal=teal,accent=ac,ink=ink)
expected={'earth':lambda t:old.globe(round(65-t*7.5,3)),'satellite':lambda t:old.satellite(t,teal,ac),'rocket':lambda t:base.rocket(t,ac,teal),'service-gantry':lambda t:base.platform(t,0,0,teal,ac),'engine-assembly':lambda t:eng.engine(t,teal,ac),'factory':lambda t:old.factory(t,teal,ac),'orbit-system':lambda t:old.orbits(t,teal,ac),'rocket-recovery':lambda t:old.cycle(t,teal,ac,ink)}
views={'earth':(-1.1,-1.1,2.2,2.2),'satellite':(-250,-125,500,250),'rocket':(-115,-10,230,470),'service-gantry':(-360,-480,720,550),'engine-assembly':(-400,-120,800,770),'factory':(-10,-10,940,420),'orbit-system':(0,400,1080,960),'rocket-recovery':(0,400,1080,1000)}
# Compare source output at 17 local timestamps per widget; raster parity at three states, including independent namespace handling.
rows=[]; sheet=Image.new('RGB',(960,8*250),'#111b20'); d=ImageDraw.Draw(sheet)
for i,name in enumerate(names):
    times=[j*.5 for j in range(17)]
    for t in times:assert raw(name,t,**colors)==expected[name](t),(name,t)
    view=' '.join(map(str,views[name]));d.text((12,i*250+6),name,fill='white')
    for j,t in enumerate([0,3.5,7.5]):
        def raster(body):return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" width="312" height="220">{body}</svg>'.encode()))).convert('RGBA')
        a=raster(expected[name](t));b=raster(render(name,t,instance_id='sample',**colors))
        assert a.tobytes()==b.tobytes(),(name,t,'raster mismatch')
        sheet.paste(b,(4+j*318,i*250+23),b)
        d.text((12+j*318,i*250+228),f'{t:g}s',fill='white')
    rows.append({'widget':name,'svg_exact_samples':len(times),'raster_pixel_exact_samples':3,'status':'candidate_pending_owner_qualification'})
# Multiple copies in one SVG document: unique IDs and real render.
import xml.etree.ElementTree as ET
s='<svg xmlns="http://www.w3.org/2000/svg" width="600" height="300">'+render('satellite',1,instance_id='left',x=150,y=150,scale=.5,**colors)+render('satellite',2,instance_id='right',x=450,y=150,scale=.5,**colors)+'</svg>'
ids=[n.attrib['id'] for n in ET.fromstring(s).iter() if 'id' in n.attrib];assert len(ids)==len(set(ids));cairosvg.svg2png(bytestring=s.encode())
sheet.save('BM-widget-review.jpg',quality=92);pathlib.Path('QA.json').write_text(json.dumps({'source_fragment_parity':rows,'multi_instance_svg_pass':True,'scope':'standalone sampled-state equivalence; no native 60fps full-motion qualification, no owner widget approval'},indent=2))
print(json.dumps(rows))
