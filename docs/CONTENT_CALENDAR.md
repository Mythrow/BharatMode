# Content calendar

Owner requests a fresh self-contained HTML calendar on every explicit request plus a concise chat view. Read latest [registry](../content/registry.json); it defines formal stages and actual publication dates. The matching release record can supply public-observation and explicit owner-schedule evidence under the rule below. Editorial queue supplies ordering only. Display verified publication dates, dated owner reports (not actual release dates), explicit schedule date/time if supplied, confirmed schedules with date unknown (future list only, no day-grid placement), uploaded-unscheduled, active production and ideas separately. Do not promote elapsed schedules or invent dates. Display IST snapshot date, all IDs, month navigation, status counts, source/research links and watch URL if verified.

```sh
python scripts/create_content_calendar.py --repo . --as-of YYYY-MM-DD --output out/Bharat-Mode-content-calendar-YYYY-MM-DD.html
```

Deliver direct HTML link (regular browser if chat displays source) and chat summary; store private snapshots, not public generated artifacts. Previous calendar history: [archive](archive/README.md).

## Owner-approved publishing trial — 30 November 2026

- Trial window: **1–14 December 2026 inclusive, Asia/Kolkata**. Target two Shorts per day, 10:00 AM IST and 7:00 PM IST (28 possible release slots); prefer distinct categories. Quality and complete owner/QA/rights gates override volume: leave slots unfilled when no suitable verified and approved story is ready. Maintain a small approved production buffer where feasible.
- The initial trial slots were BM-008 at 10:00 AM and BM-009 at 7:00 PM on 1 December. Owner reports on 1 December confirm both BM-008 and BM-009 live; BM-010 is owner-reported scheduled for 2 December, with 10 AM IST inferred from the preceding upload draft. Consult the registry for current evidence. Do not add hypothetical releases to the registry. Actual calendar events remain registry-backed; show target cadence separately from confirmed dates. Do not infer publication from elapsed schedule or trial approval.
- Owner clarification 30 November: review the strongest fresh stories only when starting the next production session. Existing story-pick automation paused and must not resume without explicit owner request. No advance story pre-selection or episode assignments; target slots do not imply bookings. Retain existing idea records as historical candidates, re-evaluate freshness at actual selection.
- Review on 15 December using [analytics tracking](ANALYTICS_TRACKING.md). Revert to one daily target at 10:00 AM unless owner explicitly extends/changes trial. Do not cancel existing owner-confirmed scheduled releases automatically.

## Separate public visibility from archive completeness (owner approved 5 December 2026)

- Once the exact Short is independently visible on the public Bharat Mode channel, record the canonical Shorts URL and dated IST observation with evidence in the matching release record's `publication.publicVisibilityObservation`. Update the calendar from that record and notify the owner in the originating Dot conversation without asking again. The calendar labels it **Live on YouTube · independently observed**, dates it to the check (not an inferred publication date), and displays archive verification separately. This does not authorize publishing or changing anything on YouTube.
- The calendar may display an explicit dated owner schedule from `publication.ownerReport` while the registry remains in production. Keep it labeled **Scheduled · owner reported** until independent evidence exists. An elapsed schedule, missing search result, or access error is not evidence. A canonical published date, if independently established under the formal registry gate, takes precedence without duplicate entries.
- The registry remains the authority for formal stage and exact publication metadata. The calendar can overlay only a matching release record's independently verified public evidence or explicitly dated owner schedule. Do not relax production-manifest validation or invent upload/publication timestamps. A live observation does not certify the archive.
