# Bharat Mode — Official Brand Kit v1

> **Current theme direction — 30 November 2026:** See [Theme selection](#theme-selection). Earlier scene-mix targets no longer apply.

> Channel description, ten created playlists and deferred channel growth configuration: [CHANNEL_SETUP.md](CHANNEL_SETUP.md). Banner crop corrections: [CHANNEL_BANNER.md](CHANNEL_BANNER.md). Approved palette and logo assets unchanged.


**Status: APPROVED — 22 November 2026.** Palette approved by the owner. This document is the canonical source for brand identity and implementation; see `src/brand.js` for code tokens.

## Brand
- Name: **Bharat Mode**
- Promise: uncover verified Indian inventions, discoveries, builders and measurable progress.
- Tagline: **Big Ideas. Real Progress.**
- Signature: **MODE: ON**
- Character: optimistic, knowledgeable, human, curious, calm; no partisan or government-channel visual cues.

## Five approved brand colors

| Brand role | Name | Hex | Primary application |
| --- | --- | --- | --- |
| Hero | **Classic Saffron** | `#E8752E` | Logo highlight, major figures, markers, graphic flourishes |
| Light canvas | **Warm Ivory** | `#FFF7EB` | Main light video background; avoid pure white as default |
| Secondary accent | **Ocean Teal** | `#117A7A` | Supporting diagrams and charts (not a second headline color) |
| Neutral typography | **Graphite Navy** | `#283039` | Body text and headings over ivory; visually distinct from teal |
| Dark canvas | **Deep Charcoal** | `#0B1018` | Near-black nighttime variant, deliberately much darker than teal |

Only the five above are official primaries. Derived supporting tones may be used **to ensure legibility**: darker saffron `#A63F17` for small text on ivory, light saffron `#FFBE91` for small text on charcoal, light teal `#70D3CC` on charcoal, soft peach `#FFE3CC` for cards, and near-ivory `#FFFCF6` for surfaces.

### Color rules
1. Saffron is the **primary highlight** — Ocean Teal is a supporting accent only.
2. Use Graphite Navy for readable type on Warm Ivory; use Warm Ivory for readable type on Deep Charcoal.
3. Classic Saffron `#E8752E` is the primary for major figures, markers, icons and visual highlights; never replace it with a darker brown. For small normal text on ivory, use Graphite Navy or the approved contrast-support `#A63F17` when needed. Classic Saffron directly on ivory has low contrast; any specific owner-approved exception (such as BM-008 V17) stays episode-specific. Do not recolor an approved video.
4. Ocean Teal on Warm Ivory is ~4.83:1. Graphite Navy on Warm Ivory is ~12.57:1.
5. Deep Charcoal on Warm Ivory is ~17.93:1; Classic Saffron on Deep Charcoal is ~6.37:1.
6. Do not fill the screen with literal flag stripes. Convey Indian character through saffron's warmth, deliberate details and editorial content.
7. Reserve full-screen saffron for brief feature moments; use strong neutral contrast.
8. All examples require a real-phone export review; contrast numbers are computed against color tokens, not guaranteed against photographic backgrounds.

## Theme selection

**Current theme direction — 30 November 2026:** Deep Charcoal is the preferred/default video-scene canvas. Use Warm Ivory for content that benefits from a lighter editorial surface and Classic Saffron selectively for meaningful emphasis. No fixed percentage distribution, required alternation, minimum saffron scene count or omission exception. Choose every scene by narrative purpose and actual contrast; preserve distinct story-specific full-bleed background compositions and all approved foreground/chrome rules. Multiple consecutive dark scenes are allowed; color changes alone are not visual variety. Do not recolor approved or published episodes. Thumbnail selection is independent; see [thumbnail standard](THUMBNAIL_AND_EXPORT_DIRECTION.md).

The earlier 50/30/20 targets and saffron-feature requirement are superseded; original evidence remains in [the preceding revision](https://github.com/Mythrow/BharatMode/blob/8c52ccdf5b5e49468159affe4016a65117812486/docs/BRAND.md). Vary subject-specific art and narrative composition, not colors for their own sake. See [editorial variety rules](EDITORIAL.md).

## Typography
- **Sora ExtraBold (800)**: confirmed production headline and large-stat font; Sora also supports title cards and the brand wordmark. The custom italic BM icon uses vector paths, not generic typed Sora glyphs.
- **Manrope SemiBold (600)**: confirmed reading face for explanations, graphic labels, scene kickers and captions. Starting with BM-016’s approved finish, video explanations, labels and kickers use same-ink reinforcement of 1 px per side at native size; captions remain unreinforced. Fixed topic pill uses Manrope Medium (500), also unreinforced. Lighter weights are available for sources.
- Headline ink: Graphite Navy on ivory, Warm Ivory on charcoal, Deep Charcoal on saffron. Caption appearance is governed by [the current approved visual template](APPROVED_SHORTS_TEMPLATE.md): consistent 67% Deep Charcoal backing and Warm Ivory inactive text. The active word is vivid saffron `#FF7018` on the Ivory theme and Classic Saffron `#E8752E` elsewhere. Vivid saffron is a caption-only token, not a new brand primary. Use the contrast rule above for small text on ivory.
- Both loaded via `@remotion/google-fonts`; font binaries should **never** be checked into this repo.
- Prefer sentence case in narrative; do not use all-caps in entire scripts.

## Video treatment
- 9:16, 1080×1920, native 60 fps for new productions; safe margins for YouTube overlays and subtitles.
- No mandatory intro; surprise and meaning in the first 1–3 seconds.
- Evidence-specific visuals: diagram for how-it-works, credible photo for person-led, validated chart for numbers.
- Preserve the fixed approved brand chrome; end on the completed story composition per the [visual template](APPROVED_SHORTS_TEMPLATE.md), without a spoken tagline or unrelated end card. The brand signature is not an obligatory video outro.
- No generated technical event footage passed off as a real recording.
- Sound: original source and SFX stored in repo; generated narration and exported video excluded.

## Thumbnail / cover
- Typography-first, number-first, data diagram, sourced portrait, verified before/after — five layout families.
- Frame selection is necessary when a channel cannot upload custom Shorts thumbnails.
- The first three seconds of every Short must also carry its own identity and hook.

## Current implementation
- Color tokens: `src/brand.js`
- Three treatments: `getTheme('ivory'|'midnight'|'saffron')`; production scene selection is explicit, with charcoal preferred.
- Production scenes: `src/production-short.jsx`; `src/short.jsx` is legacy.
- Current cover composition: `src/thumbnail.jsx`, with [cover policy](../src/thumbnail-policy.js); previous generic sample is `src/thumbnail-legacy.jsx`.
- Fonts: `src/fonts.js`
- Brand contract check: `npm run brand:check`; cross-renderer token export: `npm run --silent visual:tokens`.

The palette and exact owner-approved vector marks are locked. Native renderer certification and per-episode visual QA are separate; see [current handoff](PROJECT_STATUS.md) and [production gates](PRODUCTION.md).

## Approved SVG brand marks (owner originals)
The approved badge and avatar are `public/brand/bharat-mode-badge.svg` and `public/brand/bharat-mode-avatar.svg`. Their internal saffron `#EE7B29`, ivory `#FDF5EA`, teal `#0A8B8C` and charcoal `#0C141B` are **intentional logo-specific values**, distinct from the five existing channel video UI tokens above. Preserve the owner's artwork exactly, with no attempts to restyle its letters or replace it with typed text. The actual badge contains fully outlined wordmark paths and does not depend on Sora being installed.

## Channel banner
The approved channel cover design is described in [CHANNEL_BANNER.md](CHANNEL_BANNER.md). The final uploaded PNG must be copied without recreation; its source dimensions are 2048×1152. Both the unmodified 2048×1152 original and a 2560×1440 Lanczos-resampled export are now committed in `public/brand/` and protected by `npm run cover:check`. Mobile/desktop cropping still requires YouTube Studio QA. The separate approved SVG badge/avatar are already present in Git.
