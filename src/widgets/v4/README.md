# Bharat Mode candidate widgets V4

Three original BM-016 components for review: coupled Metro pass, abstract factory assembly and elevated station/guideway. The origin story, source hashes, bounds, themes, and tested timing ranges are recorded in the manifest. The executable review adapter returns a native RGBA layer. On suitable projects, use a widget only after exact-model qualification and owner approval.

The factory widget omits the BEML logo and identifying text. The guideway is schematic and must never be presented as an actual route or station. No third-party logos, audio, brand chrome, fonts or finished episodes are bundled. No origin media is modified.

Checks: 18 native comparisons against the pinned V8 artwork with a maximum one RGB code point at partial-alpha edges, 9 checked native placements, and three independently decoded 60fps motion samples. The package requires Pillow, librsvg and Cairo. See qualification.json for exact test scope. Review is not production approval.
