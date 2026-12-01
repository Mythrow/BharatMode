# BM-009 — Work Mode audio handoff

**Episode:** India's GDP Growth Hits 7.9%, Beating RBI Forecast
**Idea ID:** ID-021
**Approved script:** V2 (123 words)
**Approved storyboard:** V1 (53.5 seconds provisional)
**Owner approval:** 1 December 2026. Owner: I approve the BM-009 visual storyboard V1. Proceed to the next production stage.

## Scope and authority

Audio-only task. Read latest main in https://github.com/Mythrow/BharatMode: AGENTS.md, README.md, docs/PROJECT_STATUS.md, docs/authority.json, docs/WORK_MODE_AUDIO_RUNBOOK.md, docs/VOICE_DIRECTION.md, docs/AUDIO_ALIGNMENT.md, docs/PRODUCTION.md, config/voice.json, config/narrator-reference.json, production/BM-009.draft.json, production/source/BM-009/script-v2.json, and this handoff. Follow the pinned historical Base run for compatible offline inference as directed by the current runbook. Do not generate video, graphics, music mix or publication artifacts. No new paid services or metered inference. No alternative narrator.

Use Qwen/Qwen3-TTS-12Hz-1.7B-Base at revision fd4b254389122332181a7c3db7f27e918eec64e3 and the private original approved reference WAV with SHA-256 0e7f4d17e9d16f3ddb5ded7dbde68a6b774af19cb04a479debedb8811355f94c. Recover and verify reference and pinned model/tokenizer assets; use existing authorized local CPU environment. If unavailable report the actual blocker, not a substituted voice or estimated timestamps. Verify current runner CLI, use scripts/qwen_reference.py and scripts/qwen_base_voice_test.py per scene for this script schema; validate with scripts/validate_qwen_base_output.py. Exact wording, original synthetic identity, clear international English, calm confident warm documentary delivery and natural medium pace. Indian accent optional; correct Indian pronunciation mandatory. Check India, Reserve Bank of India, twenty twenty-six, percentage phrases, manufacturing, quarrying and outpaced. Keep any pronunciation-only input changes separate from canonical transcript. No paraphrasing or tagline. The 53.5-second storyboard and its 9/10/9/9/6/10.5-second scene durations are provisional, not hard constraints; retain natural pacing and every word.

## Exact approved V2 narration

### Scene 01
India’s economy grew by seven point nine percent between July and September twenty twenty-six, compared with the same period last year.

### Scene 02
The Reserve Bank of India had forecast seven point two percent. The latest figure measures growth in economic output after accounting for inflation.

### Scene 03
Factories, construction and services were among the strongest performers, with manufacturing and construction both growing by more than nine percent.

### Scene 04
Investment in buildings, machinery and other fixed assets rose by more than ten percent, while household spending and exports also expanded.

### Scene 05
But growth was uneven. Agriculture grew more slowly, while mining and quarrying contracted.

### Scene 06
Growth in the first half of the financial year has now outpaced the same period last year, reflecting strong momentum across much of India’s economy.

## Generation, alignment and QA

Generate six separate final mono PCM16 WAVs at 24 kHz. Inspect sample rate, channels, duration, SHA-256, peak, silence, clipping, complete speech and tail. Independently transcribe and listen to every scene; record actual offline ASR and pronunciation findings (forced alignment alone is not proof of speech accuracy). Regenerate only defective scenes with unchanged approved identity. Use scripts/align_qwen_words.py with each final WAV and exact approved text, real WhisperX alignment, source final-audio-acoustic-alignment. Require exact word coverage, finite ordered nonoverlapping in-range timestamps and matching WAV hash; do not invent missing times. Any audio change invalidates alignment and hash. Record engine/checkpoint/dependency versions, seed, synthesis and alignment parameters, exact durations, individual hashes and QA findings. Keep private reference and generated media out of public Git.

## Required actual deliverables

- BM-009-narration.zip containing scene-01.wav through scene-06.wav, corresponding per-scene alignment JSONs, script.json (exact approved V2), checksums.sha256, generation-manifest.json, transcript-qa.jsonl, alignment-qa.log, QA-notes.txt, measured scene and total durations.
- BM-009-narration-review.html: private self-contained audio-only player with all six individual scenes and full sequence; direct audio fallback. Use approved audio review conventions; no music or video. Verify links and file contents.
- Direct working links to the actual ZIP and HTML in the completion response, plus measured durations and any failed/unverified checks. Save recoverable private artifacts and report IDs/checksums. No claim of audio approval or publication authorization before owner review.

Main conversation will accept the verified audio bundle, retime the approved storyboard against real acoustic cues, mix the approved MUSIC-06 and render video. Full-font parity, recovery replay, native motion and device QA remain main-chat gates; do not modify storyboard assets in Work.
