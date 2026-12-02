"""Orthographic rotation of editable Natural Earth geographic polygons, no political borders."""
import json,math,functools
from pathlib import Path
import numpy as np
from shapely.geometry import shape,box
from shapely.affinity import translate
from shapely.ops import unary_union
BASE=Path(__file__).parent
@functools.lru_cache(maxsize=1)
def land():
 data=json.loads((BASE/'global-land.json').read_text());g=shape(data['geometry']);return unary_union([translate(g,xoff=-360),g,translate(g,xoff=360)])
def project(coords,lon):
 a=np.asarray(coords,dtype=float);parts=[]
 for i in range(len(a)-1):
  n=max(1,math.ceil(float(np.max(np.abs(a[i+1]-a[i])))/1.2));parts.append(a[i]+(a[i+1]-a[i])*np.arange(n)[:,None]/n)
 if not parts:return ''
 v=np.radians(np.concatenate(parts));x=np.cos(v[:,1])*np.sin(v[:,0]-math.radians(lon));y=-np.sin(v[:,1]);return 'M'+' L'.join(f'{xx:.5f},{yy:.5f}' for xx,yy in zip(x,y))+'Z'
@functools.lru_cache(maxsize=700)
def rotating_land(lon):
 clipped=land().intersection(box(lon-90,-89.99,lon+90,89.99));out=[]
 for g in getattr(clipped,'geoms',[clipped]):
  if g.geom_type!='Polygon' or g.area<.12:continue
  out.append(project(g.exterior.coords,lon)+''.join(project(r.coords,lon) for r in g.interiors))
 return tuple(out)
