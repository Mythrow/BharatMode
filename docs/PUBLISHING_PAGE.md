# Publishing page — current standard

Owner approved the chat-first publishing dashboard on 24 November 2026. Release metadata is the per-story JSON under [publishing/](../publishing/); registry is release-state authority. Follow [content pipeline](CONTENT_PIPELINE.md), [thumbnail/export](THUMBNAIL_AND_EXPORT_DIRECTION.md), [production gates](PRODUCTION.md), [media rights](MEDIA_RIGHTS_PIPELINE.md) and [currency and number standard](CURRENCY_AND_NUMBER_STANDARD.md).

Before preparing upload copy or the release package, complete the [mandatory reusable-widget checkpoint](RENDERER_CONTRACT.md#mandatory-reusable-widget-checkpoint-before-the-upload-draft) after final video approval. Record the widget IDs or explicit no-new-widget decision in the release checklist.

Before the final upload handoff, pass the [exact narrated-export recovery checkpoint](PRODUCTION_REPRODUCIBILITY.md#exact-narrated-export-handoff-checkpoint-5-december-2026). Calendar observations do not certify this gate.

## Delivery and fields

Deliver in chat: actual approved thumbnail preview, plain direct canonical MP4 and PNG links, exact title, full description including hashtags, separate hashtags, tags, playlist(s), category, language, audience, altered/synthetic content disclosure, license, visibility, comment settings, sources and factual caveats, and completion checklist. Provide individual copy controls where supported with plain-text fallback; checklist interaction is local UI state, not evidence of registry or platform change. Use actual playlist names from [channel setup](CHANNEL_SETUP.md). Do not depend on embedded HTML playback/download support. Optional self-contained HTML/ZIP is private offline backup, not the primary workflow.

Descriptions are editorial-only: actual news, verified facts, significance, material caveats, primary source links and relevant hashtags. No generic production-method or self-referential boilerplate about schematic visuals, AI narration, soundtrack or generic artwork; use designated platform disclosures and required specific public credits/disclosures. Do not remove substantive factual qualifications. Monetary titles use a single rounded USD figure by default and descriptions show original amount plus approximate USD when applicable; exceptions in the number standard. Do not silently edit published descriptions.

## Final checks and authorization

Check the exact upload title against the [mobile Shorts title-fit rule](EDITORIAL.md#editorial-variety-and-originality) in the collapsed player. Use a recent device reference for an estimate, then check the real layout before publication. The full upload form and expanded title are not substitutes.

Verify exact media hashes, native dimensions, completed QA and owner acceptance of final video/thumbnail, source and rights evidence, device/platform checks and approved metadata. Apply [delivered artifact verification](PRODUCTION.md#delivered-artifact-verification-owner-approved-2-december-2026) to the actual linked canonical files and [complete revision traceability](PRODUCTION.md#complete-revision-traceability-owner-approved-2-december-2026) to the approved source/history. Verify the canonical copy hash against the exact approved revision, not a prior preview. Owner controls upload and publication; record only actual reports/evidence in registry and release page, never auto-promote a scheduled date. No re-encoding approved media. Preserve private source, review and output. No new publication or modification without explicit authorization.

## Optional offline package

Use `scripts/create_release_page.py --metadata <release-page.json> --video <approved.mp4> --thumbnail <approved.png> --output <publish.html>`. Use the canonical stem in the thumbnail/export standard; legacy examples stay unchanged. Verify HTML parse, JS syntax, embedded media hashes and browser interactions when available; do not imply syntax validation proves clipboard/download support. Keep private media/HTML out of public Git.

Historical BM-003 release page and delivery proof: [pinned publishing history](https://github.com/Mythrow/BharatMode/blob/316bb2dccf1f31e6a667efc3c21ff0a797b0cfbb/docs/PUBLISHING_PAGE.md). Historical description sample: [pinned example](https://github.com/Mythrow/BharatMode/blob/316bb2dccf1f31e6a667efc3c21ff0a797b0cfbb/docs/SAMPLE_YOUTUBE_DESCRIPTION.md); its generic synthetic-narrator boilerplate is superseded by the current disclosure rule.
