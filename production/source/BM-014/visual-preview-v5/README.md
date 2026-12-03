# BM-014 · Silent visual preview V5

Frame zero draws only the existing moving background. Branding, date,
headline, chapter rail, labels and baseline graphic then animate in.
The baseline fills from left to right and has no decorative end line.
The subject pill is 28 px wider, giving its text 14 px more padding
on each side while retaining the same right edge, font size and colors.
The later scene artwork and timing are unchanged.

Native 1080×1920, 60 fps, 46-second silent video, including the existing
end hold. Caption timing is provisional; no narration or music added.
Render from editable source, with no prior export as a render input.

```sh
export BM_FONT_DIR=/path/to/verified-fonts
export BM_VIDEO_OUT=/path/to/preview-output
python3 production/source/BM-014/visual-preview-v5/video.py
python3 production/source/BM-014/visual-preview-v5/qa.py
```

The primary frame sheet samples the actual decoded video exactly every five
seconds. Sub-second opening samples are kept separate for QA.
