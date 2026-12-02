# Bharat Mode — engineering roadmap

Release state is maintained exclusively in the [registry](../content/registry.json). This page is the engineering/operational backlog.

| Milestone | Status / acceptance |
|---|---|
| Brand and official avatar/banner | Approved; retain exact bytes, verify phone/TV crop separately. |
| Narrator and MUSIC-06 B | Approved identity and reference mix per current config; story-specific QA and private rights proof remain separate. |
| Editorial gates and permanent ID registry | In use; release-state reconciliation and validation hardening in audit PR #6. |
| Reusable native renderer | Incomplete until actual 60fps production render with verified acoustic alignment, independent story motion, exact timeline, visual and audio QA. See [issue #5](https://github.com/Mythrow/BharatMode/issues/5). |
| Reusable graphic widgets | Exact-model reuse and selective historical backfill approved 2 Dec. V1: 21 extracted candidates from five hash-verified episode sources, sampled parity checks passed, private archive recovery verified. Standalone native motion, parameter ranges, renderer compatibility, rights and owner approval pending; historical BM-001–005 and BM-007 and additional suitable graphics remain to assess. See [widget catalog](../src/widgets/catalog.json) and [renderer policy](RENDERER_CONTRACT.md#reusable-graphic-widgets-owner-approved-2-december-2026). |
| Cross-renderer visual gate | Mandatory BM-008 rules documented; canonical token export and shared caption layout tests added. Validate native font load/glyph coverage, custom-runtime parity, object-contact/occlusion, and full-video regression evidence on each actual production; automate further where feasible. |
| Recoverable production packages | Require source, structured script, cue maps, alignment, assets/checksums, render environment and QA for each new Short. Recover prior bundles without regenerating releases. |
| Publishing | Chat-first dashboard; owner controls YouTube; record factual release evidence. |
| Analytics and cadence | First 24h/7d comparable windows, retention when available, one editorial variable per test. Follow the [calendar trial and review](CONTENT_CALENDAR.md); Home tab remains deferred until ~10 published Shorts. |
| Dependency reproducibility | Generate/verify dependency lock in an authorized networked environment; no fake lockfile. Run full test suite and renderer integration checks. |

Documentation consolidation completed; maintain canonical references and run the documentation validator on changes. Native visual and full CI validation remain separate.

Never modify earlier videos to satisfy a new template change. [Prior milestone decisions](archive/README.md).
