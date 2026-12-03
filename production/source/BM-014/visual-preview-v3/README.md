# BM-014 · Silent visual preview V3

Corrected the empty-looking opening and missing entrances in owner feedback.
The complete scene-one title and date are readable at 0:00 with a gentle
position ease. Supporting scene labels and figures ease in at the same cues
where they previously appeared immediately. In "Two gaps remain", the three
visual rows and 95% markers enter separately before any percentage fill begins.
The established chart scales, numbers, narration text and ivory care art are
unchanged.

Native 1080×1920, 60 fps, 46 seconds including one-second final hold. Silent;
caption and graphic timing is provisional, not acoustically aligned.
No prior exports, placeholders or third-party footage are used as inputs.

From the repository root, with approved original fonts and FFmpeg:
```sh
export BM_FONT_DIR=/path/to/verified-fonts
export BM_VIDEO_OUT=/path/to/silent-review-output
npm run --silent visual:tokens | cmp - production/source/BM-014/visual-preview-v3/tokens.json
python3 production/source/BM-014/visual-preview-v3/video.py
python3 production/source/BM-014/visual-preview-v3/qa.py
```

Review frames are sampled every five seconds from the actual decoded MP4.
Additional opening and row-entrance samples stay separate for inspection.
