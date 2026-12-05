# Bharat Mode — permanent content registry and editorial workflow

## Authority

[registry.json](../content/registry.json) is the canonical content and release ledger; [CONTENT_LOG.md](../content/CONTENT_LOG.md) and calendar are generated views. [queue.json](../publishing/queue.json) is only editorial order. Release-page JSON stores exact proposed publishing fields, media hashes and episode-specific approval/evidence. Never maintain a competing list of counts in workflow docs.

Every candidate receives one permanent sequential ID-###, a distinct storyKey, topicKey, actual event date, source date, primary source, aliases and dedicated research sheet. Assign lowest unused BM-### only when the owner selects it; legacy BM-#### aliases are read-only. Never reuse IDs or delete old items. For a related but distinct event link relatedIds and explain distinguishingUpdate. Check all stages, canonical source URLs, title/aliases and actual research, not just matching words.

**International currency and number presentation (owner approved 29 November 2026; BM-008 onward):** Follow [the canonical currency and number standard](CURRENCY_AND_NUMBER_STANDARD.md). Preserve original amounts, verify dated FX evidence before scripting, and use internationally familiar non-monetary numbers. Review conversion and qualifiers in the claim ledger; do not alter previous releases.

Apply [editorial standards](EDITORIAL.md) for sourcing, story scoring, originality and rotation.

Publishing cadence follows the [owner-approved calendar policy](CONTENT_CALENDAR.md). Research and recommend fresh topics only at the start of an owner-requested production session; no automated story-pick runs or advance topic assignments. Re-evaluate existing ideas against current news rather than treating the queue as a predetermined release sequence. Never bypass research, approval, QA or rights gates to meet a target.

## Freshness-first research

Start at the current IST calendar date. Check actual event date separately from reporting date; a republication is not a new event. If today's verified candidates are insufficiently compelling widen to yesterday, then earlier dates (seven days by default; older only with explicit justification). Prefer verified substantive achievement, measurable stakes, original primary sources, meaningful visual potential and clear planned/deployed distinctions. Register only distinct verified ideas; explain the widened search. Before presenting any idea to the owner, assign its permanent ID in the canonical registry, create its research sheet, sync the Content Log and verify the entry. Report only logged options using the ranked ten-at-a-time format in the editorial standards. Present the actual evidence and news hook, not a rendering plan.

## Mandatory owner review sequence — 24 November 2026

1. Actual verified news, primary sources, claim ledger, caveats and editorial angle → owner selection/review.
2. Complete narration script (no spoken Bharat Mode tagline; follow the [positive-only public storytelling rule](EDITORIAL.md#positive-only-public-storytelling)) → explicit owner approval.
3. Produce and verify music-free narration from the approved script, using verified Dot/local offline narration when available or Work as the audio-only fallback. Check the exact transcript, pronunciation, technical audio and genuine WhisperX alignment; send the voice for explicit owner listening approval before starting the visual storyboard.
4. Prepare the actual native 1080×1920 source-rendered visual storyboard, timed to the approved narration and its verified speech cues. Deliver a clickable viewer or HTML/PNG fallback; missing approved fonts or fallback glyphs block delivery. No image-generated imitation or text-only substitute. Obtain explicit owner storyboard approval.
5. The main production conversation renders approved source with actual aligned captions, cue-led story motion and approved music. Deliver the draft MP4 for feedback. Final render and thumbnail approval, QA, rights, publishing package and explicit publication authorization remain separate.

**Voice-first review (owner approved 5 December 2026; BM-018 onward):** After script approval, produce and verify the narration, then send a music-free listening preview. Wait for the owner to approve the voice before preparing or rendering the visual storyboard. Use the approved takes and verified speech timings to plan the storyboard and cue the visuals. This changes the sequence, not the existing audio, visual, or release approval standards.

**Storyboard delivery cadence (owner instruction, 4 December 2026):** The main review sequence shows one native frame at exactly 0:00, 0:04, 0:08, 0:12, and so on, in chronological order. Select actual source frames at those timestamps, stopping at the last grid timestamp that has a frame; never round a neighboring checkpoint onto the grid. Keep off-grid entrances, cues, transitions, settled comparisons, and any final-state supplements separate from the main sequence. Continue capturing and validating all meaningful states internally. Use four-second increments for new storyboard reviews and revisions (supersedes the prior five-second grid); off-grid motion checks stay separate.

Do not skip or combine gates without owner direction. See [production](PRODUCTION.md), [template](APPROVED_SHORTS_TEMPLATE.md), [recovery](PRODUCTION_REPRODUCIBILITY.md) and [publishing](PUBLISHING_PAGE.md). Never reopen existing published videos.

## Release stages

| Stage | Evidence |
|---|---|
| idea | Registered verified candidate; no production code. |
| in_progress | Explicit owner selection; production code assigned. |
| uploaded | Owner reports upload, dated record; not proof of schedule or public visibility. |
| scheduled | Dated owner report confirms scheduling/upload. Record explicit schedule date and time only if supplied; when absent, retain null date/time and explicit `scheduleDateUnknown: true`, with the dated report. Upload date may remain null only when explicitly unknown. |
| published_owner_reported | Dated explicit owner report of public visibility; URL and actual publication date may remain null. |
| published | Real public YouTube video URL, actual publication date, explicit owner sign-off and independent verification evidence/date. |

Stages advance, never regress; historical reports may legitimately skip unknown intermediate stages. A scheduled date passing does not imply publication. Release reports are not separate approval of render, thumbnail, rights or device checks. Record only actual evidence; a report date is not a publication date.

## Maintainer commands (owner need not run locally)

```sh
npm run content:check
npm run content:test
npm run content:find -- "topic or ID"
npm run content:add -- --title "Verified title" --slug unique-slug --story-key unique-event-key --topic-key topic-key --primary-source https://example.org/source --event-date YYYY-MM-DD --source-date YYYY-MM-DD
npm run content:move -- ID-XXX in_progress --note "Owner selected"
npm run content:move -- ID-XXX uploaded --reported-on YYYY-MM-DD --uploaded-at YYYY-MM-DD --note "Owner reports upload"
npm run content:move -- ID-XXX scheduled --reported-on YYYY-MM-DD --uploaded-at YYYY-MM-DD --scheduled-at YYYY-MM-DD --schedule-time HH:MM --note "Owner reports schedule"
# Owner explicitly confirms scheduling but gives no actual upload/schedule dates:
npm run content:move -- ID-XXX scheduled --reported-on YYYY-MM-DD --upload-date-unknown --schedule-date-unknown --note "Owner confirms scheduled; actual dates not supplied"
npm run content:move -- ID-XXX published_owner_reported --reported-on YYYY-MM-DD --note "Owner confirms public"
npm run content:move -- ID-XXX published --published-at YYYY-MM-DD --youtube-url REAL_URL --approved-by-owner --verified-on YYYY-MM-DD --verification-evidence "Actual independent observation" --note "Evidence reconciled"
npm run content:sync
npm run check
```

After final video approval, complete the [reusable-widget checkpoint](RENDERER_CONTRACT.md#mandatory-reusable-widget-checkpoint-before-the-upload-draft) before creating the upload draft. This preserves new reusable candidates; it is not approval to reuse them in production.

For a release transition reconcile the matching release-page JSON in the same commit and preserve all QA flags. Calendar reflects registry only; see [calendar](CONTENT_CALENDAR.md). Collect comparable analytics; see [analytics](ANALYTICS_TRACKING.md). Historical migration decisions: [archive](archive/README.md).

For verified publication, mirror `publishApprovedByOwner` and `publicationVerification` into release-page publication metadata (preserve any earlier owner report separately). New release stages require the completed private-source manifest; historical BM-001–005 are recovery backlog only. A scheduled release is never auto-promoted.
