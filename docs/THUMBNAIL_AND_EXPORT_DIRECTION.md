# Thumbnail design and export — current standard

Owner approved programmatic cover composition on 24 November 2026, with subsequent header and no-progress corrections. Generate native 1080×1920 PNG from editable source, using exact brand assets, approved fonts and verified story facts. A thumbnail is a standalone editorial cover, not a random video still; optional rights-cleared subject imagery (AI-generated imagery only with explicit task-specific authorization) must not masquerade as documentary evidence or replace source-controlled typography and authentic marks.

AI image generation is prohibited unless explicitly authorized for this particular task. Programmatic source-based composition with approved artwork is the default, including frame-derived covers; retain editable layout and provenance. Never use generated branding or type.

## Thumbnail design rules

- Communicate the specific achievement and principal subject at a glance; use a concise strong headline, one dominant verified fact and only useful supporting evidence. Vary composition and visual family; use [editorial](EDITORIAL.md), [brand](BRAND.md), [currency and number standard](CURRENCY_AND_NUMBER_STANDARD.md) and [media rights](MEDIA_RIGHTS_PIPELINE.md). Use one concise rounded USD figure for monetary-led covers by default, with INR-first domestic-context exceptions as defined by the number standard.
- Use the exact approved BM avatar **alone** on the left; do not add adjacent BHARAT MODE text or a separate wordmark on Shorts thumbnails. Align the avatar center and topic pill center within 1px. Pill top = round(logo center y minus pill height/2); retain 72px right inset, uppercase topic (not playlist name), Manrope Medium, rounded shape and approved theme contrast (ivory on midnight, charcoal on ivory/saffron). Check native header crop and full composition. Historical covers with a separate wordmark are not a precedent for new thumbnails. This owner correction applies to thumbnails, not channel banner or protected original wordmark assets.
- No narration captions, chapter progress bars, decorative progress-style strokes or other video-only playback interface. Ordinary data/diagram lines remain allowed. Keep clear crop-safe margins; inspect native-scale typography, color, collision, device legibility and actual account/platform crop. Use custom cover where supported; if only frame selection is offered, seek owner approval for the fallback. Do not alter or re-encode approved video to fix a cover.
- Correct editable source only; compare unrelated pixels, retain source, hash and review evidence. Do not silently substitute fallback fonts or image-generated text/branding. Owner approval required for individual cover. Follow [production gates](PRODUCTION.md).

## Background selection and open-canvas layout — 30 November 2026

- Deep Charcoal is the default cover canvas; Warm Ivory and Classic Saffron are selective alternatives when they improve subject suitability and readability. Choose the cover theme independently of the opening scene. No fixed theme percentages or forced rotation; review the recent thumbnail grid for composition and subject variety, not color quotas. Owner reports that the first cover was light and later covers dark; preserve these prior approvals, not a retroactive recoloring plan.
- Use the three canonical backgrounds in [BRAND.md](BRAND.md#theme-selection). Contextual gradients and story-specific artwork can extend across the canvas using approved supporting tones; do not replace the base brand color with unrelated colors or add generic decoration. Keep text readable over actual artwork.
- Open canvas: no unnecessary boxes, cards or plates behind headlines, stats or graphics. The fixed topic pill remains the approved exception. Keep the principal artwork prominent, avoid excessive empty space, and vary the composition with the story. Use only relevant rights-cleared imagery and verified data; no generic dummy shapes or before/after placeholders.
- If multiple supporting statistics genuinely add value, center the secondary figures and use consistent spacing and a thin, restrained divider between rows when appropriate (not a decorative progress stroke). Avoid repeating the headline or duplicating units/figures; preserve one dominant fact. Keep important text in crop-safe lanes away from platform overlays; the actual account crop/device check remains required. The BM-008 V7 divided footer is a precedent for this treatment, not a mandatory layout for every cover.
- Use Sora ExtraBold for headlines/major figures, Manrope SemiBold for supporting text, Manrope Medium for the topic pill, with the theme-specific ink from [brand](BRAND.md). Never silently fall back. Rebuild the edited region from its original editable background and layout rather than stacking opaque patches or new text over old text. Check unchanged regions against the approved baseline.
- Production cover implementation: [thumbnail policy](../src/thumbnail-policy.js) and [current composition](../src/thumbnail.jsx) are the source-based starting point; custom source-rendered covers must meet the same rules. Legacy sample is historical, not a production fallback. Native crop/contrast/font/rights and owner review are mandatory even when a contract test passes.

## Canonical deliverable naming

Use selected three-digit production code `BM-###` and stable lowercase kebab-case slug, distinct from permanent idea ID `ID-###`. Existing legacy filenames are immutable.

- Final video: `BM-###-<slug>.mp4`; thumbnail: `BM-###-<slug>-thumbnail.png`.
- Review only: `BM-###-<slug>-review-vN.mp4`; optional description, sources and publish HTML use the same stem.
- Once approved, copy/rename without re-encoding; verify hashes, direct links and private Library recovery. See [publishing standard](PUBLISHING_PAGE.md) for delivery, not another publishing checklist here.

Original cover approval, BM-003 source/release hashes and historical proof: [pinned thumbnail history](https://github.com/Mythrow/BharatMode/blob/316bb2dccf1f31e6a667efc3c21ff0a797b0cfbb/docs/THUMBNAIL_AND_EXPORT_DIRECTION.md).
