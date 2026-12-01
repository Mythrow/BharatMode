# Production — current workflow

Follow [editorial gates](CONTENT_PIPELINE.md), [approved visual rules](APPROVED_SHORTS_TEMPLATE.md), [recovery contract](PRODUCTION_REPRODUCIBILITY.md), [media rights](MEDIA_RIGHTS_PIPELINE.md), [thumbnail/export](THUMBNAIL_AND_EXPORT_DIRECTION.md), [publishing](PUBLISHING_PAGE.md).

**International currency and number presentation (owner approved 29 November 2026; BM-008 onward):** Follow [the canonical currency and number standard](CURRENCY_AND_NUMBER_STANDARD.md). Verify FX evidence before approving narration. Speak original INR plus approximate USD when pacing allows; otherwise narrate INR and show the USD equivalent visually. Work Mode must follow the exact approved script and may not add conversions.

## Responsibilities

Work Mode is audio-only: pinned Qwen3-TTS 1.7B Base, approved original reference WAV with SHA-256 validation, exact script per scene, offline ASR/pronunciation QA and real WhisperX word alignment. Never task Work with video/graphics/mix placement/encoding. Main ChatGPT conversation owns actual story-specific visuals, approved V6 compositing, music placement and mix, captions, encoding, review and direct media delivery. Do not ask the owner to run code locally.

## Audio

Read [voice direction](VOICE_DIRECTION.md), [music direction](MUSIC_DIRECTION.md), [audio-only runbook](WORK_MODE_AUDIO_RUNBOOK.md) and [alignment](AUDIO_ALIGNMENT.md). Do not regenerate or replace approved narrator identity. Clear international English using the exact approved narrator identity; an Indian accent is not mandatory, but correct Indian pronunciation is mandatory for Indian names, places, institutions, languages, culturally specific words and terms. Verify story-specific pronunciations with authoritative or native-speaker evidence where available; listen separately from ASR and forced alignment. Keep pronunciation-only synthesis input changes separate from canonical approved script/captions, and regenerate audio hashes and actual alignment after any audio change. Do not change narrator identity to obtain an accent. Calm confidence and subtle enthusiasm; exact script QA each story. Use exact private verified MUSIC-06 and current approvedMix from [config/music.json](../config/music.json); do not copy historical faders into new work. These are linear gains, not perceived loudness. Do not let a built-in track outro silence the final phrase; edit beat-aligned passages with seamless crossfades. Music resolves after last narration (~0.8s default), then one second completely silent final composition. No spoken tagline.

Paid voice subscriptions/APIs/expiring credits are not authorized. OpenAI TTS and Kokoro are historical experiments/fallback only, not the approved voice. MUSIC-01–05 and public ambient.wav/SFX belong to historical demos. Existing paid ElevenLabs Music generation reported by owner is not authorization for new spending; exact tier/receipt and asset rights remain to be verified privately. Never redistribute the track.

## AI imagery authorization

AI image generation is prohibited by default. Use source-based renderers and approved assets for thumbnails, storyboard, graphics, maps and video. A request to create, design, preview, show, fix or render is not authorization for AI imagery. Only explicit authorization for the specific task permits it; never recreate protected brand assets with image generation or substitute a generated image for an editable production artifact. Report blockers instead.

## Rendering and QA

Use editable story-specific native source and measured timings; approved frame/caption primitives are reusable, but generic historical renderer/sample and prototype V6 timings are not publishable. Each scene must have unique contextual background and separately animated evidence. Verify actual frame samples before/at/after cues, bounds, safe margins, fonts, captions, chart geometry, continuous motion, scene transitions, progress completion and silent hold. Decode every segment and final video; require exact frame count and consecutive PTS, A/V durations, audio payload/peak/loudness/fade and no unintentional freeze or cutoff. Verify phone/Shorts overlays and audible pronunciation. No upscaled/crop-copy bridge for new production.

Final delivery: byte-identical canonical `BM-###-<slug>.mp4` and `-thumbnail.png`, direct links; no re-encode of approved media. Source, checksums and private recovery package required; published media never regenerated. Audio audition is a private self-contained HTML player with 0–100 fader meters, with usable fallback. Publishing dashboard is chat-first, not ZIP/HTML-only. Do not upload without explicit owner authorization.

## Mandatory production gates — BM-008 lessons, 30 November 2026

This is the operational authority for every new storyboard, silent preview, narrated draft, final render and revision. [Approved visual template](APPROVED_SHORTS_TEMPLATE.md) and [brand](BRAND.md) define the visual values; [recovery standard](PRODUCTION_REPRODUCIBILITY.md) defines storage. Historical QA notes are evidence, not alternate rules. Apply prospectively; never reopen released media or alter the owner-approved BM-008 V17 visual baseline simply to satisfy a new engineering rule.

### 1. Preflight and source control (stop on failure)

- Read current main, approved script, prior owner-approved version, and relevant visual rules before editing. Every renderer, including custom Python/Canvas/SVG renderers, must consume the canonical machine-readable tokens via `npm run --silent visual:tokens` (derived from shared brand, caption and layout modules), or import those modules directly. Record the token snapshot, repo commit, renderer version, scene source and exact font/asset identifiers. Do not maintain independent handwritten palettes or caption settings.
- Verify actual Sora ExtraBold (800), Manrope SemiBold (600), Manrope Medium (500) files/faces, font hashes, glyph coverage (including Indian currency and punctuation), and weights before rendering. A fallback or missing glyph blocks delivery, not merely approval. Source fonts through authorized providers; no font binaries in Git.
- Use one shared caption layout and appearance. A custom runtime must implement the same measured advances, common baseline, natural spaces, pop and safe bounds; demonstrate parity with actual rendered samples, not another independent style. See the visual template for exact values. Estimated timing is allowed only in explicitly silent/provisional previews; final alignment is real and script-complete.
- Save recoverable editable source and exact dependencies before delivery, with a version-specific manifest and immutable previous approved baseline. Never rely on a sandbox path, reconstruct from an MP4 or use pixel-cover patches as the ordinary revision workflow. A missing source/dependency blocks a claimed lossless revision; recover it or report the limitation.

### 2. Scene construction

- Explicit scene graph and draw order: background, contextual environment, terrain/architecture, structural supports/deck, moving objects, intended foreground occluders, editorial text/data, captions, fixed interface. Background/foreground may have additional ordered sublayers. Check intentional occlusion with moving-object extents; never paint an opaque crop across a vehicle merely to simulate a railing. Keep contact anchors (wheel-to-deck/rail, pier-to-foundation or fog, object-to-support) in shared coordinates and verify throughout movement. No floating, clipping, missing wheels or unexplained detachment.
- Use continuous vector paths for small icons, preferably SVG; when rasterized, render at least 4x target size and downsample with antialiasing. Check joins, closed/open paths as intended, gaps, stroke widths and symmetry at native output resolution. Never assemble visually discontinuous arches from separately misaligned strokes. Use coherent form/detail, not added texture as a substitute for design.
- Main subjects, labels and meaningful graphics enter with independent, eased and narration-led motion. A vehicle entering from outside the frame must start fully off-screen and move continuously; check first visible pixels and settled/contact states. Preserve opening hero, prior cue rules and chapter timing. No unexplained pop-in, premature facts or full-frame clipping.
- Use verified factual values, map geometry and source rights; distinguish generalized boundaries and approximate rail links from surveyed routes. Show national context before local zoom when relevant; use India's official territorial depiction when required, with source and any limitations documented. Do not claim unverified geographic or asset-rights clearance.

**First-preview visual gate (owner approved 1 December 2026, BM-010 onward):** Before storyboard and first video delivery, record a per-scene visual plan: primary subject, verified reference and fidelity limit (when relevant), graphical fact/representation, proposed label placement, entry and ongoing functional motion, camera/transition treatment, and reading/settled intervals. Check balanced vertical geometry, recognizable real-world forms, integrated labels where suitable, proportional target graphics or complete geographic/item enumeration when applicable, and information distributed across beats. Do not defer an already-visible design defect to video review. In the actual exported video, inspect moving-subject-only crops or layer states at multiple post-entry times, spanning each narrated hold, in addition to normal full-frame samples. Confirm meaningful perceptible within-hero motion at viewing scale, not merely changed pixels from captions, backgrounds, count-ups or chapter bars. Check functional flow on its path, object contact, transition legibility and factual status. Record justified static-reading exceptions and intentional silent hold separately. Report evidence, not just a pass label; an independent human playback/device check remains distinct. Review each revision against these same criteria without reopening published media.

### 3. Change isolation

Before editing, identify the approved baseline by revision and SHA-256, requested changes, affected scene IDs/frame ranges and permitted pixel/layer regions. Save unaffected source and encoded segments. Reuse unchanged segments without re-encoding where feasible; compare decoded frame hashes or deterministic source pixels outside authorized regions. If timing changes legitimately affect later frames, compare equivalent local timestamps and document why. Compare the whole episode for typography, palette, captions, maps, terrain, icon placements, progress and transitions. Reject unexplained differences; disclose intended differences and measured scope. No new unrelated changes under the guise of a fix.

### 4. Delivery gate — technical AND visual

For every preview or final draft, inspect the exported MP4 start to end (all scenes, not only edited scenes). Inspect decoded native frames at opening, entrance, cue boundaries, mid-motion, settled state, exit/transition and final frame; inspect every affected animation interval and the full caption sequence. Include native-scale crops for fine icons, contact, occlusion and text. Check actual font/weight/ink, numeric endpoints, word spacing/baseline/highlight, caption backing and bounds, progress, map context, motion, color consistency, and all approved changes. Run full-frame bounds/overlap checks for text and moving artwork where measurable. Decode all frames; verify geometry, frame count, consecutive PTS, no missing/duplicate/unintended frozen frames. For audio drafts also verify actual word alignment, pronunciation, music/fade/hold and phone/Shorts overlays.

Before sending, create a revision-specific QA record containing source/preview hashes, token commit, font verification, per-scene inspected frame/time ranges, all check results, comparison baseline and allowed changes, evidence locations, and any blockers/limitations. Use the checklist below. Every applicable item must pass; record a reason for genuinely not-applicable items (e.g. audio in silent preview). Failures or missing evidence are not passes. Do not send a known defective preview as corrected. If blocked, report exactly what remains instead of implying completion. Technical validation and source assertions are not visual approval; owner approval remains separate.

| Mandatory check | Evidence |
|---|---|
| Shared tokens, actual fonts, correct text/graphic colors | Token commit/snapshot, font names/weights/hashes, decoded samples |
| Caption natural spacing, baseline, fit, one active word, 75% backing, pop | All caption groups/animation states, native crop and bounds |
| Graphic sharpness/continuous paths and object contact/occlusion | Native crops and motion interval frames |
| First-preview visual design: balanced layout, recognizable subject, meaningful representation, label placement | Per-scene plan, reference evidence, actual storyboard/native frames |
| Post-entry functional subject motion independent of background/chrome | Subject-only crops/layer states across narrated holds; visible motion review or justified static exception |
| Full scene motion, factual figures/maps, transitions and fixed chrome | Per-scene review, cue checks, source references; inspect all boundary states |
| Change isolation and source recovery | Baseline hash, allowed regions/ranges, regression results, private source reference |
| Technical export | Full decode, frame counts, PTS, native resolution/fps, freeze check |
| Audio/phone/final hold (when applicable) | Listening/alignment, device evidence and measured tail |

Published media are immutable; a silent preview approval is not final audio, release or publication approval.

## Tool status

Node 22, Python 3.12, Remotion/React pinned where possible, FFmpeg and actual fonts. Historical studies are retained as pinned references, not authority. Run `npm run docs:check` for documentation consistency. Run `npm run check`; model inference/phone playback/render QA are distinct from offline checks. See [roadmap](ROADMAP.md) for outstanding integration. [Historical runbooks](archive/README.md).
