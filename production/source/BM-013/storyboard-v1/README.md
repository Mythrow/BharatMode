# BM-013 • Storyboard V1

Silent native source-rendered storyboard for approved narration V1. Sampled frames on
a 60 fps, 49.0 s provisional timeline. No continuous video, audio, acoustic alignment,
or assertions of owner acceptance of the storyboard.

From the repo root, set BM_FONT_DIR to the verified original font directory documented
in docs/PRODUCTION_REPRODUCIBILITY.md. Run `npm run --silent visual:tokens` and compare
against tokens.json, then use:

```sh
BM_FONT_DIR=/path/to/approved/ttfs BM_BOARD_OUT=/path/to/empty/output \
python3 production/source/BM-013/storyboard-v1/review.py
```

Needs Python 3.12, Pillow, fontTools, NumPy, librsvg and Cairo; no image, video,
or audio source file from a previous episode. The existing episode renderer's
validated generic caption/progress primitives are retained, with current canonical
tokens. Original editable airport vectors in airport.py; references informed the
recognizable roof, glass façade and hanging garden details but no third-party
assets are reproduced or embedded. The expansion and apron are not as-built plans.

- Reference: https://www.som.com/projects/kempegowda-international-airport-bengaluru-terminal-2/
- Landscape design: https://grant-associates.uk.com/news/airport-terminal-in-a-garden-in-india-welcomes-first-international-passengers
- Evidence: content/research/ID-030.md. Comparator bars share a 45-million scale;
  chart geometry uses actual reported 44.47 million, displayed as rounded 44.5 million.
- Figures, apron geometry, services and construction are illustrative or verified
  as qualified in the claim ledger. The graphic's physical progression does not
  assert that construction took place at the time of the contract announcement.
- Checkpoint motion: use front terminal and aircraft on the opening frame, construct
  the schematic extension supports before its roof, reveal service paths in order,
  follow aircraft guide-line tangent around the apron turn, settle the two comparisons
  for reading. Hard cuts between scenes; chrome stays fixed. Data rests once revealed.
