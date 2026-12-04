"""Read only the expected static SVG geometry, then crop transparent margins."""
import hashlib,re,sys
from pathlib import Path
from lxml import etree
from fastsvg import raster
from PIL import Image
EXPECTED='b10c8a1113a4e50eb891df94c35c740c8ba6d67a79c5d9dce5ee9b5bcf0dadc8'
p=Path(__file__).resolve().parent
data=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(data).hexdigest()==EXPECTED
assert not re.search(rb'<!\s*(?:DOCTYPE|ENTITY)',data,re.I)
x=etree.fromstring(data,etree.XMLParser(resolve_entities=False,load_dtd=False,no_network=True,remove_comments=True,remove_pis=True))
ns='http://www.w3.org/2000/svg'; assert x.tag==f'{{{ns}}}svg'
attrs={'clip-path','d','fill','fill-rule','height','id','stroke','stroke-miterlimit','stroke-width','transform','viewBox','width'}
ids={e.get('id') for e in x.iter() if e.get('id')}
for e in x.iter():
 q=etree.QName(e);assert q.namespace==ns and q.localname in {'svg','defs','clipPath','g','path'} and not (e.text or '').strip()
 for k,v in e.attrib.items():
  assert k in attrs
  if 'url(' in v.lower():assert k=='clip-path' and re.fullmatch(r'url\(#[\w.-]+\)',v) and v[5:-1] in ids
  assert not any(s in v.lower() for s in ('javascript:', 'data:', 'http:', 'https:'))
x.set('width','939');x.set('height','393')
im=raster(etree.tostring(x,encoding='unicode'),939,393)
area=im.getbbox();assert area and area[2]-area[0]>150
im=im.crop(area); im.thumbnail((264,84),Image.Resampling.LANCZOS)
im.save(p/'beml-review.png')
print(im.size,EXPECTED)
