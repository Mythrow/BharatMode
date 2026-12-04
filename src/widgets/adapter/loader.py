"""Bharat Mode exact-model widget loader. Source objects only, no video reuse.
Candidate review is deliberately separate from production authorization.
The initial adapter exposes tested original defaults; geometry variants need new QA.
"""
from pathlib import Path
from dataclasses import dataclass
import hashlib, importlib, importlib.util, inspect, json, math, re, sys
import xml.etree.ElementTree as ET

# Original V1 defaults used in the 2 December standalone review. Viewports are
# placement aids, not geometry changes. V2 defaults live in its manifest.
SPACE_VIEWS = dict(zip(('earth','satellite','rocket','service-gantry','engine-assembly','factory','orbit-system','rocket-recovery'),
 [(-1.15,-1.15,2.3,2.3),(-250,-125,500,250),(-115,-10,230,470),(-390,-510,780,590),(-440,-160,880,850),(-25,-30,980,460),(0,400,1080,960),(0,350,1080,1100)]))
INFRA = {'office3':((132,260,61,True,.7),(-25,-330,220,360)),
 'factory3':((185,66,126,True),(-35,-350,320,385)),
 'crane3':((177,62,119,True),(-35,-300,300,340)),
 'vehicle3':((52,21,'truck'),(-10,-50,95,70)),
 'road':(None,(-55,-65,990,130)), 'city':(None,(-60,-380,1080,460)),
 'farm3':((),(-25,-180,450,240)), 'quarry3':((),(-25,-115,450,190))}

@dataclass(frozen=True)
class Graphic:
    widget_id: str
    version: int
    body: object  # SVG fragment or source-generated PIL image
    viewbox: tuple | None
    status: str

class WidgetLibrary:
    def __init__(self, repo_root, tokens):
        self.repo = Path(repo_root).resolve()
        self.root = self.repo / 'src/widgets'
        self.tokens = tokens
        self.catalog = json.loads((self.root/'catalog.json').read_text())
        if self.catalog['reuse'] != 'exact-model-and-behavior-match-only':
            raise ValueError('unexpected widget policy')
        self.entries = {}; self.checked = set(); self.modules = {}
        for batch in self.catalog['versions']:
            manifest_path = self._safe(self.repo, batch['manifest'])
            folder = manifest_path.parent
            if not folder.is_relative_to(self.root): raise ValueError('invalid batch directory')
            m = json.loads(manifest_path.read_text())
            if len(m['items']) != batch['count']: raise ValueError('catalog/manifest count mismatch')
            for item in m['items']:
                key = (item['id'], item['version'])
                if key in self.entries: raise ValueError('duplicate model/version')
                self.entries[key] = (item, folder, m['files'])

    @staticmethod
    def _safe(root, name):
        p = (root / name).resolve()
        if not p.is_relative_to(root.resolve()): raise ValueError('path escapes widget directory')
        return p

    def describe(self, widget_id, version):
        item, _, _ = self.entries[(widget_id, version)]
        return dict(item)

    def _verify(self, folder, files):
        if folder in self.checked: return
        # Preview JPEGs are private review evidence, not executable dependencies.
        for name, digest in files.items():
            if Path(name).suffix.lower() not in ('.py','.svg','.json'): continue
            p = self._safe(folder, name)
            if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != digest:
                raise ValueError('missing or changed widget source/dependency: '+name)
        self.checked.add(folder)

    def _module(self, folder, name):
        key = (folder, name)
        if key not in self.modules:
            # Use an isolated package name tied to the exact source directory.
            # This prevents an already imported historical package from shadowing
            # a pinned widget version, including its relative imports.
            tag = '_bm_widget_'+hashlib.sha256(str(folder).encode()).hexdigest()[:16]+'_'+Path(name).stem
            if name.endswith('.py'):
                path = self._safe(folder,name)
                spec=importlib.util.spec_from_file_location(tag,path)
            else:
                path=self._safe(folder,name+'/__init__.py')
                spec=importlib.util.spec_from_file_location(tag,path,submodule_search_locations=[str(path.parent)])
            mod=importlib.util.module_from_spec(spec);sys.modules[tag]=mod
            try: spec.loader.exec_module(mod)
            except BaseException:
                sys.modules.pop(tag,None);raise
            if not Path(mod.__file__).resolve().is_relative_to(folder):
                raise ValueError('widget module loaded from wrong batch')
            self.modules[key] = mod
        return self.modules[key]

    def graphic(self, widget_id, version, *, time, instance_id, purpose='production', theme='midnight', exact_match_evidence=None):
        item, folder, files = self.entries[(widget_id, version)]
        if purpose not in ('production','review'): raise ValueError('unknown purpose')
        if purpose == 'production':
            if item['status'] != 'approved' or not item.get('approvalEvidence'):
                raise PermissionError('widget is not approved for production: '+widget_id)
            if not isinstance(exact_match_evidence,str) or not exact_match_evidence.strip():
                raise PermissionError('episode-specific exact-model/behavior match evidence required')
        elif item['status'] not in ('candidate','approved'):
            raise PermissionError('withdrawn/superseded model is not reviewable via active loader')
        if not re.fullmatch(r'[A-Za-z][A-Za-z0-9_-]*',instance_id): raise ValueError('invalid instance ID')
        if not math.isfinite(time) or not 0 <= time < 8: raise ValueError('initial adapter supports tested 0–8s local time only')
        if theme != item.get('reviewTheme','midnight'): raise ValueError('use the exact tested review theme for this widget')
        self._verify(folder,files)
        pkg,entry = item['package'],item['entry']; th=self.tokens['themes'][theme]; brand=self.tokens['brand']
        if pkg == 'bm_widgets_recent_v1':
            body,view=self._module(folder,pkg).render(entry,time,self.tokens,theme)
        elif pkg == 'bm_widgets_v1':
            body=self._module(folder,pkg).render(entry,time,instance_id=instance_id,teal=th['teal'],accent=th['accent'],ink=th['text']); view=SPACE_VIEWS[entry]
        elif pkg == 'bm_widgets_infrastructure_v1':
            args,view=INFRA[entry]; args=(time,) if entry=='city' else (875,time,7.8,True) if entry=='road' else args
            body=getattr(self._module(folder,pkg).ArtV3(brand,th,time),entry)(*args)
        elif pkg == 'bm_widgets_utility_v1':
            args,view=((120,220),(-15,-250,175,280)) if entry=='building' else ((),(-25,-15,150,215))
            body=getattr(self._module(folder,pkg).UtilityArt(brand,th,time),entry)(*args)
        elif pkg == 'bm_widgets_chip_v1':
            body=self._module(folder,pkg).chip(0,0,300,240,time,True); view=(-195,-170,390,340)
        elif pkg == 'bm_widgets_metro_v1':
            body=self._module(folder,pkg).render(entry,time,self.tokens,theme); view=None
        elif pkg == 'bm_widgets_rail_v1':
            mod=self._module(folder,pkg); body=mod.train_sprite().copy() if entry=='train_sprite' else mod.cutaway(700,420,False).copy(); view=None
        elif pkg.endswith('.svg'):
            root=ET.fromstring(self._safe(folder,pkg).read_text()); body=''.join(ET.tostring(x,encoding='unicode') for x in root); view=item['reviewViewBox']
        else:
            fn=getattr(self._module(folder,pkg),entry); args=list(item['defaultTestArgs'][0]); par=list(inspect.signature(fn).parameters)
            if 't' in par: args[par.index('t')]=time
            body=fn(*args); view=item['reviewViewBox']
        if isinstance(body,str): body=namespace(body,instance_id)
        return Graphic(widget_id,version,body,tuple(view) if view else None,item['status'])

def namespace(fragment, prefix):
    ids=set(re.findall(r'\bid="([A-Za-z][\w-]*)"',fragment))
    for ident in sorted(ids,key=len,reverse=True):
        tag=prefix+'-'+ident
        fragment=fragment.replace(f'id="{ident}"',f'id="{tag}"').replace(f'url(#{ident})',f'url(#{tag})').replace(f'href="#{ident}"',f'href="#{tag}"')
    root=ET.fromstring('<g>'+fragment+'</g>'); seen=[e.attrib['id'] for e in root.iter() if 'id' in e.attrib]
    if len(seen)!=len(set(seen)): raise ValueError('duplicate SVG IDs')
    refs=set(re.findall(r'url\(#([A-Za-z][\w-]*)\)',fragment))
    if not refs<=set(seen): raise ValueError('unresolved SVG references')
    return fragment
