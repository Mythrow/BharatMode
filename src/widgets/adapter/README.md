# Exact-version widget source adapter

Use the catalog to find a genuinely identical model and behavior, never merely a similar subject. This Python adapter wraps candidate graphics in all catalogued batches; it does not change their editable geometry or certify any model or the generic video renderer. The policy remains in `docs/RENDERER_CONTRACT.md`.

Recover the exact version's private dependencies using the catalog and verify archive hashes. Use canonical current visual tokens exported by `npm run --silent visual:tokens`. The adapter validates source/dependency hashes before loading, isolates Python modules by source directory, returns SVG fragments with instance-specific IDs (or editable-source-generated PIL images for raster primitives and chart layers), and rejects missing approved status/evidence and missing episode-specific exact-model evidence in production mode. The adapter exposes only original default model settings, the listed source-tested theme (midnight for V1–V2), and local times in [0, 8) seconds. V3 adds a few exact ivory defaults without widening earlier batches. The composition owns placement, camera, timing, data and captions. Wider parameter ranges, themes, modified behavior and geometry are not certified. An exact-model assertion is not proof: verify the actual subject and story context and record supporting evidence. `purpose='review'` is for isolated tests only, not publication or production bypass. Static models need scene-specific movement or justified static holds.

```python
from loader import WidgetLibrary
import json
library = WidgetLibrary('/path/to/BharatMode', json.load(open('tokens.json')))
metadata = library.describe('bm011-earth', 1)
review = library.graphic('bm011-earth', 1, time=2.0,
                         instance_id='earth-a', purpose='review')
# review.body: SVG fragment, review.viewbox: original model viewport
```

Production usage is the default and refuses every current candidate. Do not alter the model manifests to bypass qualification. The first actual new-episode use must verify factual fit, rights, owner widget acceptance, scene composition, and complete native export QA.

## Test commands

From this directory, `python test_loader.py /path/to/BharatMode /path/to/tokens.json --report /tmp/widget-adapter-qa.json` exercises model resolution, source integrity, default motion states, separate instance IDs, production rejection and invalid settings. `python check_parity.py /path/to/recovered/qualification-package /path/to/BharatMode /tmp/widget-adapter-parity.json` independently compares 105 same-viewport source raster samples using the prior screening functions (private QA package referenced by catalog; dependencies Pillow, Shapely, NumPy, librsvg and Cairo). This is not a whole-episode render. The initial tests used recovered original source trees, exact catalog manifest paths/counts and the prior approved token snapshot; current brand/theme values were checked against the GitHub source. The full repository suite and browser/phone review remain unverified. See `QA-summary.json` for test counts and scope.

For the BM-012–015 backfill, run `python src/widgets/v3/check.py` from the repository root. See [V3 provenance and motion QA](../v3/README.md).
