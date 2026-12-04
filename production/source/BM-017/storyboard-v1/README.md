# BM-017 NavIC · native storyboard V1

Owner-approved [narration V1](../script-v1.json), visual review pending. This is a silent storyboard, not a motion-export or audio-approval artifact. Five scenes, nominal 48 seconds plus one second of final hold; editorial timing and word-pop cues are provisional. The main grid is 0:00 through 0:48 every four seconds on the 1080×1920, 60 fps source clock. No previous encoded video used as input.

## Layout and provenance

1. Animated orbital ensemble: NVS-03 joins three other schematic satellites.
2. Separate launch and service dates, connected by a progressing timeline.
3. Travelling signals and an illustration of clock mismatch.
4. Four independently drawn signal paths, then position and clock readouts.
5. A growing civilian navigation route and smoothly moving vessel.

Satellite visual reference: [ISRO mission brochure](https://www.isro.gov.in/media_isro/image/index/GSLVF18_NVS03/GSLV_F18_NVS03_Mission_Brouchure_27102026.pdf), page 3. Original stylized SVG uses recognisable solar wings, reflector and instrument bus, rather than mission photography or a technical replica. The globe uses a schematic graticule without implying geographic boundaries. The vessel route and signal paths are illustrative, not real navigation or orbit data. No ISRO marks, mission art or third-party footage included.

## Reproduce

Use Python with Pillow, NumPy, FontTools and system librsvg/Cairo. Copy the project-approved `avatar.svg` from `production/source/BM-012/storyboard-v2/` (Git blob `70f6f62c122b2c98045f5f2a98f5081c0c9ea822`) into this renderer directory. Copy the matching approved `script-v1.json` from the parent directory into this renderer directory, or place both in a scratch replica. Set `BM_FONT_DIR` to the approved private font bundle directory. Run `python export.py`; it creates the frame and checks directories. Fonts and media are not included in the repository.

[QA inventory](storyboard-qa.json): exact-grid PNG decode and comparison, layout and artwork lanes, caption/chapter colors, representative cue and transition frames. No phone playback or final per-frame audio/video QA claimed.
