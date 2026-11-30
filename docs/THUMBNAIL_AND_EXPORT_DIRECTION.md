# Thumbnail design and export — current standard

Owner approved programmatic cover composition on 24 November 2026, with subsequent header and no-progress corrections. Generate native 1080×1920 PNG from editable source, using exact brand assets, approved fonts and verified story facts. A thumbnail is a standalone editorial cover, not a random video still; optional rights-cleared subject imagery (AI-generated imagery only with explicit task-specific authorization) must not masquerade as documentary evidence or replace source-controlled typography and authentic marks.

AI image generation is prohibited unless explicitly authorized for this particular task. Programmatic source-based composition with approved artwork is the default, including frame-derived covers; retain editable layout and provenance. Never use generated branding or type.

## Thumbnail design rules

- Communicate the specific achievement and principal subject at a glance; use a concise strong headline, one dominant verified fact and only useful supporting evidence. Vary composition and visual family; use [editorial](EDITORIAL.md), [brand](BRAND.md), [currency and number standard](CURRENCY_AND_NUMBER_STANDARD.md) and [media rights](MEDIA_RIGHTS_PIPELINE.md). Use one concise rounded USD figure for monetary-led covers by default, with INR-first domestic-context exceptions as defined by the number standard.
- Use exact avatar and wordmark; measure visible wordmark glyph bounds and align its vertical center, avatar center and topic pill center within 1px. Pill top = round(logo center y minus pill height/2); retain 72px right inset, uppercase topic (not playlist name), Manrope Medium, rounded shape and approved theme contrast (ivory on midnight, charcoal on ivory/saffron). Historical BM-002 dimensions are not universal y-coordinates. Check the actual native header crop and full composition.
- No narration captions, chapter progress bars, decorative progress-style strokes or other video-only playback interface. Ordinary data/diagram lines remain allowed. Keep clear crop-safe margins; inspect native-scale typography, color, collision, device legibility and actual account/platform crop. Use custom cover where supported; if only frame selection is offered, seek owner approval for the fallback. Do not alter or re-encode approved video to fix a cover.
- Correct editable source only; compare unrelated pixels, retain source, hash and review evidence. Do not silently substitute fallback fonts or image-generated text/branding. Owner approval required for individual cover. Follow [production gates](PRODUCTION.md).

## Canonical deliverable naming

Use selected three-digit production code `BM-###` and stable lowercase kebab-case slug, distinct from permanent idea ID `ID-###`. Existing legacy filenames are immutable.

- Final video: `BM-###-<slug>.mp4`; thumbnail: `BM-###-<slug>-thumbnail.png`.
- Review only: `BM-###-<slug>-review-vN.mp4`; optional description, sources and publish HTML use the same stem.
- Once approved, copy/rename without re-encoding; verify hashes, direct links and private Library recovery. See [publishing standard](PUBLISHING_PAGE.md) for delivery, not another publishing checklist here.

Original cover approval, BM-003 source/release hashes and historical proof: [pinned thumbnail history](https://github.com/Mythrow/BharatMode/blob/316bb2dccf1f31e6a667efc3c21ff0a797b0cfbb/docs/THUMBNAIL_AND_EXPORT_DIRECTION.md).
