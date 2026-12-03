# BM-015 silent visual preview V2

V2 carries forward the approved script, timing, chrome, facts, and removed standalone years label. It adds two opening beats, independently animated charts/icons/figures throughout, and the BM-014 right-to-left background transitions (20 native frames each). There is no global transition rule change. Intentional settled data holds enable reading. Acoustic alignment, music and device playback remain pending.

Rebuild with Python, Pillow, fontTools, NumPy, librsvg/Cairo and FFmpeg. Copy script-v2.json, tokens.json, opening-motion-standard.json, avatar.svg, fastsvg.py and progress_style.py as referenced by the storyboard/V1 source. Set BM_FONT_DIR to the approved font directory and PYTHONPATH to repository src for shared spatial checks. Run python export.py, python qa.py and python motion_qa.py. See both QA JSON records. No private assets were placed in Git.
