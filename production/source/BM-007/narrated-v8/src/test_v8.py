import unittest,xml.etree.ElementTree as ET
from shapely.geometry import box
import build_v5 as v
from test_v5 import texts
import render_storyboard as r
from itertools import combinations

class V8(unittest.TestCase):
 def test_map_heading_and_geometry(self):
  l,top,rr,bot=r.LAND.bounds;count=0;min_top=1920;max_bot=0
  for k in range(1023,1388):
   t=k/60;i,dt,bg,op=v.state(t)
   if i!=2:continue
   local=v.n.vt(i,dt);z,fx,fy=r.map_camera(local)
   y0=920+(top-fy)*z-2*z;y1=920+(bot-fy)*z+2*z
   min_top=min(min_top,y0);max_bot=max(max_bot,y1)
   self.assertGreater(y0,590);self.assertLess(y1,1550)
   root=ET.fromstring(v.frame_svg(k));h=next(e for e in root.iter() if e.get('id')=='editorial-heading');self.assertEqual(float(h.get('opacity')),1)
   self.assertNotIn('map-top-fade',v.frame_svg(k));self.assertNotIn('map-bottom-fade',v.frame_svg(k))
   count+=1
  print('Map persistent heading states:',count,'land Y bounds:',min_top,max_bot)
 def test_factory_lanes_and_opacity(self):
  boxes=[box(x,y,x+34,y+38) for x,y in v.ICON_POS]
  for a,b in combinations(boxes,2):self.assertGreater(a.distance(b),0)
  self.assertGreater(min(a.bounds[1] for a in boxes),1028)
  self.assertGreater(v.ICON_START,2.13)
  for j,(x,y) in enumerate(v.ICON_POS):
   t=v.ICON_START+j*v.ICON_STEP+v.ICON_ENTRY+.005
   a=ET.fromstring(v.n.svg(v.msme_units(t,0)));b=ET.fromstring(v.n.svg(v.msme_units(8.48,8.48)))
   get=lambda e:next(z for z in e.iter() if z.get('id')==f'msme-unit-{j}')
   self.assertEqual(get(a).attrib,get(b).attrib)
 def test_background_and_caption_tokens(self):
  for i in range(6):
   bg=v.full_background(i,3.0);self.assertIn('1920',bg if i not in (2,4) else bg.replace('1940','1920'))
   dt=2.0;t=v.BOUNDS[i]+dt;s=v.chrome(i,dt,t)
   self.assertTrue(v.cap_layout(i,dt,t));self.assertIn(f'fill="{r.OR if i in (0,3,5) else r.BROWN}"',s)
   self.assertNotIn(r.PEACH,s)
if __name__=='__main__':unittest.main()
