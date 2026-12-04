# BM-017 silent motion preview V3

Owner approved making the second scene more dynamic. The scene now has three illustrated beats: arrival along a curved track, moving in-orbit scan arcs, and a service signal reaching the December 3 timeline marker. The path is an editorial diagram, not actual orbital telemetry. The timeline, approved script, provisional captions, scene boundaries and artwork in scenes 1 and 3–5 are otherwise unchanged.

The revised scene renders from editable code. The chat delivery copy packages unchanged spans from the same hash-verified V1 master used by V2 and independently encodes the final hold. See compact_revision.py and motion_qa.py. BM017_V1_BASELINE can name an authorized copy of the original verified MP4. To render all V3 frames independently from editable artwork, use motion_export.py. Set BM_FONT_DIR to the approved fonts; requires Pillow, NumPy, FontTools, Shapely, system librsvg/Cairo and FFmpeg/libx264. No audio, fonts, or video are stored in this editable archive.

[Review assets](review-assets.json) · [Decoded QA](motion-qa.json) · [V2 baseline](../motion-preview-v2/README.md).
