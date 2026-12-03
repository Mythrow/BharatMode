# BM-014 · Storyboard V1

Silent original source-rendered frames for approved narration V1. The five scenes
occupy a 45-second provisional 1080×1920 timeline at 60 fps. No continuous video,
narration audio, or acoustic timing has been generated. Later production must
bind each reveal and caption to verified alignment, not these estimates.

Run from the Bharat Mode repository root with the verified Sora ExtraBold,
Manrope SemiBold and Manrope Medium files. The renderer rejects any font hash,
family, weight, or glyph mismatch. Install Pillow, fonttools, NumPy, librsvg and
Cairo. No external imagery, font, media, or network is fetched at run time.

```sh
npm run --silent visual:tokens | cmp - production/source/BM-014/storyboard-v1/tokens.json
BM_FONT_DIR=/path/to/verified-fonts BM_BOARD_OUT=/path/to/review-output \
python3 production/source/BM-014/storyboard-v1/review.py
```

The approved logo, caption geometry, theme and progress tokens are used unchanged.
The reusable historical catalog was considered; none of its archived candidates
is a qualified exact match for these comparisons or care pathway. Original vectors
and comparison primitives live in `art.py` and `render.py`. The care artwork is
a schematic without an identified facility, actual patients, treatment protocol,
or specific medical product. Methods and numeric evidence: [claim ledger](../../../../content/research/ID-024.md).
No stock or third-party art, footage, or audio reused.

## Scene plan and label purpose

1. Estimated annual AIDS-related deaths: subject begins with the 2010 baseline
   in the opening frame; reduce the 2026 bar on a fixed index once introduced.
2. Estimated annual new HIV infections: repeat the same y-positions and scale
   so viewers can compare the separate percentage declines. Bars show two
   periods, not a reconstructed time series. Headline, years, estimate status
   and change figure are essential category, scope and time labels.
3. Testing: ivory cut for contrast. Shared baseline makes 26.7M vs 63.9M
   comparable; labels are fiscal years, not date or people counts. Reveal
   each exact count at its cue and hold the settled chart for reading.
4. Care pathway: test cassette, person, and unbranded medication icon.
   Motion follows the connector; the directional route is conceptual, not
   the movement of a sample or a diagnosis. Labels identify the three
   distinct steps; no health status is attributed to the person.
5. Three milestone bars share 0–100 and a fixed 95% marker. Exact estimates
   and conditional denominators qualify the headline; only suppression
   clears the marker. No cutoff or truncated axis amplifies the gaps.
   Reveal suppression first, followed by diagnosis and coverage per narration.
   
All scenes retain story-specific background texture, fixed chrome and exact
approved script displayed as timed phrase captions, with standard numeric
normalization. No invented intermediate years, extraneous institutional logos,
source names in the frame, generic status labels, or word timing claims.
The journaled QA manifest gives native samples, font/raster evidence and
measured spatial bounds. Final acoustic, continuous playback and device QA
remain pending.
