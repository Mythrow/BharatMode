# Bharat Mode

**Big Ideas. Real Progress.** Research-led, faceless YouTube Shorts about verified Indian achievements, inventions and measurable progress.

## Start here

Read [AGENTS.md](AGENTS.md), then [current handoff](docs/PROJECT_STATUS.md) and the [registry](content/registry.json). The following is the active documentation index; historical paths are navigation stubs, not instructions. [Machine-readable authority inventory](docs/authority.json).

| Area | Current authority |
|---|---|
| Project and engineering | [Handoff](docs/PROJECT_STATUS.md), [roadmap](docs/ROADMAP.md) |
| Editorial and release gates | [Editorial](docs/EDITORIAL.md), [content pipeline](docs/CONTENT_PIPELINE.md), [currency/number standard](docs/CURRENCY_AND_NUMBER_STANDARD.md) |
| Brand and visuals | [Brand](docs/BRAND.md), [approved template](docs/APPROVED_SHORTS_TEMPLATE.md), [maps](docs/MAP_DIRECTION.md) |
| Production | [Production gates](docs/PRODUCTION.md), [recovery](docs/PRODUCTION_REPRODUCIBILITY.md), [renderer contract](docs/RENDERER_CONTRACT.md), [rights](docs/MEDIA_RIGHTS_PIPELINE.md) |
| Audio | [Voice](docs/VOICE_DIRECTION.md), [music](docs/MUSIC_DIRECTION.md), [alignment](docs/AUDIO_ALIGNMENT.md), [Work audio runbook](docs/WORK_MODE_AUDIO_RUNBOOK.md) |
| Publishing | [Publishing page](docs/PUBLISHING_PAGE.md), [thumbnail/export](docs/THUMBNAIL_AND_EXPORT_DIRECTION.md) |
| Channel | [Setup](docs/CHANNEL_SETUP.md), [banner](docs/CHANNEL_BANNER.md), [calendar](docs/CONTENT_CALENDAR.md), [analytics](docs/ANALYTICS_TRACKING.md) |
| Historical approvals and technical evidence | [Archive index](docs/archive/README.md) |

## Machine-readable sources of truth

Visuals: [palette](src/brand.js), [font roles](src/visual-roles.js), [caption style](src/caption-style.js), [caption layout](src/caption-layout.js), [frame geometry](src/approved-layout.js), [chapter progress colors](src/progress-style.js). Export tokens via `npm run --silent visual:tokens`. Audio: [voice](config/voice.json), [reference](config/narrator-reference.json), [music](config/music.json). Release stages: [registry](content/registry.json), generated [content log](content/CONTENT_LOG.md), per-release JSON in [publishing/](publishing/). Do not copy numeric settings into competing documents; change canonical values and their tests together.

## Maintenance

Node 22 and Python 3.12 recommended. Run `npm run docs:check`, `npm run content:check`, `npm run content:test`, `npm run validate` and `npm run check`. Remotion dependencies are needed for video work, not the dependency-free checks. Historical motion studies and sample commands are not release outputs. Do not regenerate existing Shorts or automatically publish.

## Layout

- `content/`: permanent registry, research and generated log; `stories/`: structured story briefs.
- `production/`: episode manifests and non-sensitive editable source; `src/` and `scripts/`: renderers and validation.
- `public/brand/`: protected original artwork; `public/music/` and `public/sfx/`: historical original demo assets.
- `config/`: audio settings; `publishing/`: release records; `analytics/`: dated evidence.
- `previews/html/`: historical browser demos; `docs/`: current standards and archive pointers.

Private narration, soundtrack, licensed-only media, keys, render outputs and private review HTML do not belong in public Git.
