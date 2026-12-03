# BM-014 · Full silent visual preview V6

The owner approved the Scene 1 chart-typewriter study and directed that its
motion become the default for all new Bharat Mode videos. V6 uses the same
editable intro renderer. The background-only first frame, opposing header
springs, wider pill and simultaneous chapter rise play once. The pill stays
anchored after scene cuts. Kicker, headline and graphical labels type without
a cursor in the full piece. Numeric count-ups, chart data, captions, artwork,
colors and scene timing are retained.

Native 1080×1920 / 60fps, 46 seconds including the existing final hold.
This is a silent video with provisional caption timing; no narration or music.

```sh
export BM_FONT_DIR=/path/to/verified-fonts
export BM_VIDEO_OUT=/path/to/preview-output
python3 production/source/BM-014/visual-preview-v6/render_full.py
python3 production/source/BM-014/visual-preview-v6/qa.py
```

Uses the preserved editable V5 renderer with versioned opener and label
overrides. The renderer reads no prior video export as input. The source
archive preserves the original V5 dependency and the approved animation
values, and the frame sheet samples the decoded MP4 every five seconds.
