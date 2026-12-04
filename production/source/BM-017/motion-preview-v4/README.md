# BM-017 silent motion preview V4

Scene 2 was rebuilt to depict what the narration says, not merely to move one illustration. The Oct 30 beat shows an original schematic launch, followed by a ground tracking and orbital checks diagram. The Dec 3 beat shows service return with position, navigation and timing illustrated independently in line with their spoken cues. Art is illustrative; no technical system diagrams, exact trajectories, third-party artwork, footage or official marks are used. Visual reference for the high-level launch silhouette and NVS-03 artwork: ISRO GSLV-F18/NVS-03 mission brochure. The original timeline labels, script, scene boundaries and other scenes are unchanged. All caption and visual cue timing remains provisional until real voice alignment.

Rebuild the full frame source with motion_export.py, or rebuild the compact chat review via compact_revision.py against the pinned V1 motion master. The latter generates all new scene-two imagery from editable code, then repackages the unchanged spans. Set BM_FONT_DIR to the approved fonts. Requires Python, Pillow, NumPy, FontTools, Shapely, system librsvg/Cairo and FFmpeg/libx264. This archive is source only and omits fonts, voiceover, music and public-release media.

[Review assets](review-assets.json) · [Decoded QA](motion-qa.json) · [Earlier V3](../motion-preview-v3/README.md).
