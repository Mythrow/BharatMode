# BM-013 narrated preview V1

The visual baseline is the exact owner-approved BM-013 storyboard V1. Narration
R2 was owner-approved on 2026-12-03 IST. No artwork, scene order, colors, typography,
approved narration wording, or overlay layout changed. This derivative retimes
events and captions from real WhisperX inputs; it adds the approved music mix,
the natural fade and one second of silent final hold. Private review, not a final
upload master or a publication approval.

To reproduce, use Python 3.12 with Pillow, NumPy, fontTools, librsvg and Cairo,
Node and FFmpeg with libx264. Use a workspace with the repository as `repo/` and
these scripts as `src/`. Recover original fonts to `fonts/` and checked approved
narration WAVs and alignment JSONs to `narration/` from the recorded private files.
Verify the approved MUSIC-06 source checksum and put it at
`inputs/techno-thriller-final.mp3`. The private recovery package does not
redistribute the soundtrack or the original fonts; see the repository guidance
for authorized recovery. No audio or private alignments are committed.

Run from workspace root:

```sh
mkdir -p out
node src/timeline.mjs
OPENBLAS_NUM_THREADS=1 python3 src/mix_preview.py
OPENBLAS_NUM_THREADS=1 python3 src/render_preview.py
OPENBLAS_NUM_THREADS=1 python3 src/verify_preview.py
```

Use the evidence manifest to verify exact reviewed bytes. The caption grouping uses
the shared acoustic grouping helper, with numeric display variants retaining the
source acoustic word coverage. The one-second output hold repeats the same
authored composition; decoding adds a maximum three-code-value rounding difference
with mean difference below 0.002. Physical phone and Shorts controls, independent
listening of the mix and receipt/plan verification remain distinct release gates.
