# Bharat Mode — Performance tracking

First baseline: [26 November 2026](../analytics/snapshots/2026-11-26.json). Source: owner-supplied Studio screenshots (channel overview + Overview/Reach/Engagement/Audience for each published Short). No raw screenshots, private account identifiers, or credentials committed.

## Repeatable collection

- Append dated snapshots; preserve earlier observations rather than overwrite them. Record the reporting period, actual video age, source, and missing/processing fields. Prefer comparable first-24-hour, first-7-day and optionally first-28-day windows; label late snapshots honestly. Use Studio Advanced mode exports when practical. A channel 48-hour total is not a lifetime sum.
- Track views, engaged views, stayed/swiped percentages, average view duration, reported average percentage viewed (or explicitly labelled estimate), watch time, likes, shares, net subscribers, traffic mix, device watch-time mix, audience geography and retention graph availability. Record unavailable metrics as null, not zero. Retain rounded source values and distinguish processing placeholders.
- Show a chat-first comparative dashboard with age, raw counts, hook/retention measures, traffic sources and actionable observations. Do not claim automatic Studio access or monitoring. Owner provides screenshots/exports when reviewing.
- Compare equal-age windows and sufficient sample sizes. Keep approved brand and follow the [calendar cadence](CONTENT_CALENDAR.md); test one editorial variable at a time, e.g. stronger result-first hooks, specific searchable company/institution names, concrete stakes. Do not change template or delete/reupload existing Shorts based on initial results. Review after approximately ten published Shorts; Home tab still deferred.

## First observations (provisional)

L&T leads reach (227 views, 63 engaged) and has two shares; PARAM has higher stayed-to-watch (76.2%, only 29 total views), and one attributed subscriber; ICMR has 75s displayed average viewing time on a 58.08s video, based on five engaged views only. Search contributes 44.1%, 51.7%, and 43.8% respectively. All have insufficient retention graph data. These are distinct-age snapshots, not fair first-day rankings. No evidence yet to justify a topic or theme change. Next: collect the same metrics for BM-004 after approximately 24 hours, refresh early videos at seven days, and capture retention curves once available.

## Comparable-window records

Use [analytics/windows](../analytics/windows/README.md) and the [template](../analytics/window-template.json); `npm run check` validates window identity, time boundaries, source and missing metrics. As of the audit there are no verified exact first-24h/168h exports. Retain the unequal-age baseline separately; do not convert it into a first-window record.

## 14-day frequency trial
Owner approved 30 November 2026; dates and slot policy in [content calendar](CONTENT_CALENDAR.md). Review on 15 December: compare daily engaged views and subscribers gained, per-video engaged views, stayed-to-watch, average view duration/percentage viewed and shares at matched 24h/7d windows; compare 10 AM vs 7 PM cohorts with topic/age/sample size caveats. Track production hours, revision counts, missed slots and QA issues. No fabricated baseline or fixed growth guarantee; late releases may need follow-up for complete 7-day windows. Maintain or adjust cadence only by owner decision.
