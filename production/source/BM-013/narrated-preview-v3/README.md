# BM-013 Terminal 2 expansion, narrated preview V3

The sole new edits are in scenes 2, 3, 5 and 6. Scene 2 opens with an active
construction zone next to the existing terminal; foundations, frames, windows
and roof assemble over the shot. Scene 3 shows passengers entering the original
terminal, then reveals the added concourse, ducting and systems on narration
cues. These graphics are explanatory schematics, not a site plan or footage.

The two capacity comparisons count upward with their fills. The second
comparison retains the distinction between a terminal's design capacity and an
entire airport's recorded traffic. 44.47 million is displayed as 44.5 million.
Scenes 1 and 4 and all narration/music are unchanged from exact V2. The
render retains the V6 chrome, captions and scene boundaries.

Work from the pinned current main baseline and the private copy of V2 verified
by SHA-256. Recover the original approved font archive and exact timeline
from the private prior preview package. Place repository in `repo/`, these
files in `src/`, fonts in `fonts/`, and recovered timeline in `out/timeline.json`.
For native verification:
```sh
OPENBLAS_NUM_THREADS=1 python3 src/preflight.py
OPENBLAS_NUM_THREADS=1 python3 src/test_capacity_motion.py
OPENBLAS_NUM_THREADS=1 python3 src/render_changed.py
OPENBLAS_NUM_THREADS=1 python3 src/assemble_v3.py /path/to/exact-v2.mp4
```
No audio assets or font binaries are redistributed. This preview is not a final
upload or publication approval.
