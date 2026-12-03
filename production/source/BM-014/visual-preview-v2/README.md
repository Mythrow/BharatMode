# BM-014 · Ivory HIV Care visual preview V2

The owner approved the rest of storyboard V1 and requested ivory rather than teal
illustrations over the dark HIV Care scene, followed by a playable preview.
This version changes only the care artwork strokes in Scene 4 to the canonical
Warm Ivory token. Dark background, approved colored text, saffron path pulse,
layout, timing, captions and all other scenes remain as in storyboard V1.

This is a silent native 1080×1920 60 fps visual preview. It preserves the 45-second
provisional timing plus a one-second visual hold. The text is from approved
narration V1; the word highlights are provisional. There is no narration or music.
No existing export is an input to rendering.

From the repository root, with the approved original fonts:
```sh
npm run --silent visual:tokens | cmp - production/source/BM-014/visual-preview-v2/tokens.json
export BM_FONT_DIR=/path/to/verified-fonts
export BM_VIDEO_OUT=/path/to/review-output
export BM_V1_OUT=/path/to/unchanged-storyboard-v1-review-files
python3 production/source/BM-014/visual-preview-v2/video.py
python3 production/source/BM-014/visual-preview-v2/qa.py
```

The storyboard V1 review output can be regenerated with its `review.py` if
missing. `qa.py` uses those frames only for comparison. FFmpeg and ffprobe are
required for native rendering and decode verification. The final narrated render
requires the approved narrator, measured timing and actual WhisperX alignment.
