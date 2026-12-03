# BM-013 narrated preview V2: opening takeoff

Corrects only the first-scene airplane. An editorially drawn side-profile jet
moves right and upward, with its nose aligned to the climb. The jet begins
behind the original terminal artwork and emerges over the roof; the terminal,
text, captions, scene boundaries, timeline and other art are unchanged.

Baseline: the exact BM-013 narrated preview V1 from commit
`17f2af3eeb94be5abf16779a0b6b6aaff8000385`. The stored V1 remains immutable.
Audio is the unchanged V1 narration R2 and music mix, remuxed without re-encode.
Scene 2 onwards is stream-copied from V1 and verified frame-by-frame.

To reproduce, use the same Python, library and system dependencies as V1.
Set up the repository as `repo/`, the current source files in `src/`, and
original checked fonts in `fonts/`. Recover the exact V1 MP4 using the
authorized private artifact. Use V1's exact acoustic timeline in
`out/timeline.json` from its recovery package or the exact V2 recovery package.
No standalone audio assets are included.

```sh
OPENBLAS_NUM_THREADS=1 python3 src/render_preview.py 0
OPENBLAS_NUM_THREADS=1 python3 src/verify_takeoff_geometry.py
OPENBLAS_NUM_THREADS=1 python3 src/assemble_takeoff.py /path/to/exact-v1.mp4
```

V2 remains a private narrated preview, not final video or publication approval.
