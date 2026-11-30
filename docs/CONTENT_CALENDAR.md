# Content calendar

Owner requests a fresh self-contained HTML calendar on every explicit request plus a concise chat view. Read latest [registry](../content/registry.json); it alone defines stages and actual schedule/report dates. Editorial queue supplies ordering only. Release records provide corroborating metadata, not separate state. Display verified publication dates, dated owner reports (not actual release dates), explicit schedule date/time if supplied, uploaded-unscheduled, active production and ideas separately. Do not promote elapsed schedules or invent dates. Display IST snapshot date, all IDs, month navigation, status counts, source/research links and watch URL if verified.

```sh
python scripts/create_content_calendar.py --repo . --as-of YYYY-MM-DD --output out/Bharat-Mode-content-calendar-YYYY-MM-DD.html
```

Deliver direct HTML link (regular browser if chat displays source) and chat summary; store private snapshots, not public generated artifacts. Previous calendar history: [archive](archive/README.md).

## Owner-approved publishing trial — 30 November 2026

- Trial window: **1–14 December 2026 inclusive, Asia/Kolkata**. Target two Shorts per day, 10:00 AM IST and 7:00 PM IST (28 possible release slots); prefer distinct categories. Quality and complete owner/QA/rights gates override volume: leave slots unfilled when no suitable verified and approved story is ready. Maintain a small approved production buffer where feasible.
- BM-008 is already owner-confirmed scheduled for 1 December at 10:00 AM. First available evening target for BM-009 is 1 December at 7:00 PM, proposed only, not assigned or scheduled. Do not add hypothetical releases to the registry. Actual calendar events remain registry-backed; show target cadence separately from confirmed dates. Do not infer publication from elapsed schedule or trial approval.
- Existing Bharat Mode Story Pick automation remains daily around 11:00 AM IST; updated 30 November to recommend two distinct verified stories during the trial, considering existing schedule and avoiding duplicates. It is a research recommendation, not automated publication or selection. Build ahead rather than assuming same-day morning research can fill an earlier release slot.
- Review on 15 December using [analytics tracking](ANALYTICS_TRACKING.md). Revert to one daily target at 10:00 AM unless owner explicitly extends/changes trial; story automation likewise returns to one recommendation after 14 December unless a later owner-approved cadence is documented. Do not cancel existing owner-confirmed scheduled releases automatically.
