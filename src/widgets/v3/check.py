"""Smoke-test the V3 adapter through the public candidate entry point.

From the repo root: python src/widgets/v3/check.py
Requires Pillow. The source-driven full-motion qualification is recorded separately.
"""
import json,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(HERE.parent/'adapter'))
from loader import WidgetLibrary
pkg=HERE/'bm_widgets_recent_v1'
tokens=json.loads((pkg/'brand_tokens.json').read_text())
lib=WidgetLibrary(ROOT,tokens)
manifest=json.loads((HERE/'manifest.json').read_text())
assert len(manifest['items'])==25
for item in manifest['items']:
    i=item['id']; theme=item['reviewTheme']
    good=lib.graphic(i,1,time=3.5,theme=theme,instance_id='review',purpose='review')
    assert good.status=='candidate' and good.body and good.viewbox==tuple(item['reviewViewBox'])
    try: lib.graphic(i,1,time=3.5,theme=theme,instance_id='review',purpose='production',exact_match_evidence='validation')
    except PermissionError:pass
    else:raise AssertionError(i)
print('25 candidate lookups and production vetoes passed.')
