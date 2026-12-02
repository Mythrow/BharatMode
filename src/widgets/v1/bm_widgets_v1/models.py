"""Deterministic source widgets from BM-011 V9. Output is an editable SVG fragment, not a video raster."""
from . import base, space, engine
import re, math
names=('earth','satellite','rocket','service-gantry','engine-assembly','factory','orbit-system','rocket-recovery')
def raw(name,t=0,*,teal,accent,ink,longitude=None,boost=False):
    if name not in names: raise ValueError(name)
    if not math.isfinite(t) or t<0: raise ValueError('nonnegative finite local time required')
    if name=='earth': return space.globe(round(65-t*7.5,3) if longitude is None else longitude)
    if name=='satellite': return space.satellite(t,teal,accent)
    if name=='rocket': return base.rocket(t,accent,teal,boost)
    if name=='service-gantry': return base.platform(t,0,0,teal,accent)
    if name=='engine-assembly': return engine.engine(t,teal,accent)
    if name=='factory': return space.factory(t,teal,accent)
    if name=='orbit-system': return space.orbits(t,teal,accent)
    return space.cycle(t,teal,accent,ink)
def render(name,t=0,*,instance_id,x=0,y=0,scale=1,rotation=0,**kwargs):
    """Place the exact underlying model; instance_id unique per composition prevents SVG ID clashes between instances."""
    if not re.fullmatch(r'[A-Za-z][A-Za-z0-9_-]*',instance_id): raise ValueError('invalid instance ID')
    if not all(map(math.isfinite,(x,y,scale,rotation))) or scale<=0: raise ValueError('invalid transform')
    s=raw(name,t,**kwargs)
    # Original composed orbit/recovery fragments repeat identical gradient IDs. Preserve their original definitions;
    # namespace all local references to avoid collisions across independently placed widgets.
    ids=set(re.findall(r'\bid="([A-Za-z][\w-]*)"',s))
    for id in sorted(ids,key=len,reverse=True):
        pref=instance_id+'-'+id
        s=s.replace(f'id="{id}"',f'id="{pref}"').replace(f'url(#{id})',f'url(#{pref})').replace(f'href="#{id}"',f'href="#{pref}"')
    # Deduplicate repeated identical definition IDs only (and reject inconsistent definitions).
    import xml.etree.ElementTree as ET
    root=ET.fromstring('<g>'+s+'</g>');seen={}
    for parent in list(root.iter()):
        for child in list(parent):
            ident=child.attrib.get('id')
            if ident is not None:
                serial=ET.tostring(child,encoding='unicode')
                if ident in seen:
                    if serial!=seen[ident]:raise ValueError('conflicting SVG definitions: '+ident)
                    parent.remove(child)
                else:seen[ident]=serial
    return f'<g transform="translate({x} {y}) rotate({rotation}) scale({scale})">'+''.join(ET.tostring(c,encoding='unicode') for c in root)+'</g>'
