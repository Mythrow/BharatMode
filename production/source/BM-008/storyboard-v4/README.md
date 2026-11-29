# BM-008 V4 close-corridor preview

Owner requested zoomed-in map. Scene 5 begins close (2180 projection scale) and settles at 2450 by 0.70s, replacing the V3 wide overview. Route reveal .75–4.4s; labels settle and hold until cut at 8s. Geographic data and limitations unchanged. Exact approved script unchanged. Native 1080×1920 60fps silent preview: 480 map frames rendered and checked for text bounds and mutual intersections; 2700 other packets identical to V3. Full decode and continuous PTS checked.

Run `python render_revision.py` with checksum-matched V3 preview at the documented path, or `python render_video.py` to render all scenes from source. Requires Pillow, CairoSVG, Inter fallback and FFmpeg. No surveyed alignment, final audio, final transition, or publication QA claim.
