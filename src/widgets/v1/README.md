# Bharat Mode — reusable widgets, candidate library V1

Extracted 2 December 2026 from hash-verified episode source, not rendered video pixels. All models are candidates; the origin episode's creative approval is not standalone widget approval. No released episode was changed or rerendered. No fonts, music, narration, proprietary media, or AI-generated images included.

## Usage

The package contains independently importable Python functions/classes. For SVG output, compose the returned fragment into an editable episode SVG, use the current exported canonical brand/theme tokens, supply story-local time from actual narration cues, and apply the existing safe-area, camera, text and motion gates. BM-011 `render` accepts a unique instance ID, position, scale and rotation and namespaces identical SVG definitions to avoid collisions. `raw` reproduces the original source fragment for comparison. Do not confuse the placement transform with a new model. The two composite space widgets retain the original conceptual camera/orbit choreography; any different subject/behavior needs a new version or distinct widget. Model geometry is illustrative, not actual hardware or facility plans.

```python
from bm_widgets_v1 import render
# `theme` comes from the current canonical token export, not handwritten colors.
svg_fragment = render('satellite', t=1.5, instance_id='sat-1',
                      x=540, y=820, scale=1.2,
                      teal=theme['teal'], accent=theme['accent'], ink=theme['text'])
```

- `bm_widgets_v1`: 8 BM-011 V9 widgets, including separate globe, satellite, generic rocket, service gantry, exterior engine sculpture, fabrication hall, orbit system and conceptual reuse animation. Requires NumPy and Shapely for geographic projection; bundled generalized Natural Earth low-resolution geographic polygons (public domain per origin metadata; not political boundary data). Original colors are parameters, and Earth accepts longitude. Original time functions/geometry remain unchanged. Engine assembly and rocket recovery are conceptual editorial depictions only, not technical instructions. Recovery/composite camera is embedded in the original art fragment; external composition must avoid applying another camera unintentionally.
- `bm_widgets_infrastructure_v1.ArtV3(brand, theme, t)`: BM-009 V3 office3, factory3, crane3, vehicle3, road, city, farm3, quarry3. Methods retain original geometry, dimensions and local-time behavior. See the signatures. City is a particular reusable composition, not a universal scene template. No data labels or narration included.
- `bm_widgets_rail_v1`: BM-008 V18 source-generated three-car `train_sprite()` and `cutaway(w,h,light=False)` (including `valley` alias). These are static model/terrain primitives, not complete motion/route widgets. Use `.copy()` before changing cached image instances. Future train path and contact animation is composition-specific.
- `bm_widgets_chip_v1.chip(x,y,w,h,t,dark=True)`: BM-006 V9 original layered chip graphic. Origin used legacy scene colors; preserve exact original appearance or qualify a new version for current theme tokens. No legacy text/font code retained.
- `bm_widgets_utility_v1.UtilityArt(brand,theme,t)`: BM-010 V4 building and pending_pylon (conceptual pending-status animation, not actual grid operation). `pylon` is a helper. No plant/site plan or exact engineering design included.

## Tests and dependencies

Python 3; NumPy, Shapely, Pillow, CairoSVG, native Cairo for sampled raster QA. `test_widgets.py /path/to/BM-011-V9-extracted/src` and `test_earlier.py /path/to/earlier-source-zips` compare against originals. Verify the original archive hashes in manifest.json before extraction. `QA.json`, `QA-historical.json` and contact sheets retain the actual sampled checks; 17 local time states for each of 19 SVG models, and three rendered comparisons per candidate (two static models checked three times, not motion). Exact sampled parity does not prove full native 60fps animation, complete parameter range, device QA, rights clearance, or owner approval. Static objects do not count as continuous subject activity without appropriate story-specific motion or justified static hold. Always perform new-episode production QA. Before adoption, qualify each version against the relevant renderer and obtain owner approval.

The historical backfill is selective. Earlier BM-001–005 and BM-007 remain pending; BM-008 bridge/tunnel, BM-010 other art, and BM-006 other diagrams remain pending candidate assessment. Prefer more recent suitable source; no forced duplicate, no reconstructing from old video pixels.
