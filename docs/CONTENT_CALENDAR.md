# Content calendar

Owner requests a fresh self-contained HTML calendar on every explicit request plus a concise chat view. Read latest [registry](../content/registry.json); it alone defines stages and actual schedule/report dates. Editorial queue supplies ordering only. Release records provide corroborating metadata, not separate state. Display verified publication dates, dated owner reports (not actual release dates), explicit schedule date/time if supplied, confirmed schedules with date unknown (future list only, no day-grid placement), uploaded-unscheduled, active production and ideas separately. Do not promote elapsed schedules or invent dates. Display IST snapshot date, all IDs, month navigation, status counts, source/research links and watch URL if verified.

```sh
python scripts/create_content_calendar.py --repo . --as-of YYYY-MM-DD --output out/Bharat-Mode-content-calendar-YYYY-MM-DD.html
```

Deliver direct HTML link (regular browser if chat displays source) and chat summary; store private snapshots, not public generated artifacts. Previous calendar history: [archive](archive/README.md).

## Owner-approved publishing trial — 30 November 2026

- Trial window: **1–14 December 2026 inclusive, Asia/Kolkata**. Target two Shorts per day, 10:00 AM IST and 7:00 PM IST (28 possible release slots); prefer distinct categories. Quality and complete owner/QA/rights gates override volume: leave slots unfilled when no suitable verified and approved story is ready. Maintain a small approved production buffer where feasible.
- The initial trial slots were BM-008 at 10:00 AM and BM-009 at 7:00 PM on 1 December. Owner reports on 1 December confirm both BM-008 and BM-009 live; BM-010 is owner-reported scheduled for 2 December, with 10 AM IST inferred from the preceding upload draft. Consult the registry for current evidence. Do not add hypothetical releases to the registry. Actual calendar events remain registry-backed; show target cadence separately from confirmed dates. Do not infer publication from elapsed schedule or trial approval.
- Owner clarification 30 November: review the strongest fresh stories only when starting the next production session. Existing story-pick automation paused and must not resume without explicit owner request. No advance story pre-selection or episode assignments; target slots do not imply bookings. Retain existing idea records as historical candidates, re-evaluate freshness at actual selection.
- Review on 15 December using [analytics tracking](ANALYTICS_TRACKING.md). Revert to one daily target at 10:00 AM unless owner explicitly extends/changes trial. Do not cancel existing owner-confirmed scheduled releases automatically.
