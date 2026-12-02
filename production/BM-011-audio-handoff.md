# BM-011 — Work Mode audio handoff

**Episode:** India’s Astrobase Raises $75 Million for Reusable Rockets
**Idea ID:** ID-025
**Approved script:** V1 (111 words)
**Approved visual/music preview:** V9 (53 seconds provisional)
**Owner approval:** 2026-12-02. Owner: okay video is approved now, lets proceed

## Scope and authority

Audio only. Read latest main at https://github.com/Mythrow/BharatMode: AGENTS.md, README.md, docs/PROJECT_STATUS.md, docs/authority.json, docs/WORK_MODE_AUDIO_RUNBOOK.md, docs/VOICE_DIRECTION.md, docs/AUDIO_ALIGNMENT.md, docs/PRODUCTION.md, config/voice.json, config/narrator-reference.json, production/BM-011.draft.json, production/source/BM-011/script-v1.json, and this handoff. Follow the pinned historical Base run referenced by the current runbook. No graphics, video, music mix or publishing artifacts. No new paid services, metered inference or alternative narrator.

Use Qwen/Qwen3-TTS-12Hz-1.7B-Base at revision fd4b254389122332181a7c3db7f27e918eec64e3, with original private owner-approved reference WAV SHA-256 0e7f4d17e9d16f3ddb5ded7dbde68a6b774af19cb04a479debedb8811355f94c. Verify original reference, checkpoint and tokenizer; use authorized offline unmetered inference. If unavailable, report actual blocker; no substitutes or estimated alignment. Verify runner CLI; use scripts/qwen_reference.py, scripts/qwen_base_voice_test.py and scripts/validate_qwen_base_output.py as applicable to this schema. Preserve original synthetic narrator identity: mature warm resonant documentary delivery, clear international English, calm confidence, subtle enthusiasm and natural medium pace. Indian accent optional; accurate Indian pronunciation mandatory. Specifically check Astrobase, Bengaluru, Everest, Andhra Pradesh, crore, tonnes, full-scale integrated firing and twenty twenty-nine. Verify names with authoritative/native pronunciation evidence where available; do not guess a brand-specific pronunciation as verified. Record pronunciation-only synthesis input separately from the exact script and caption spelling. No paraphrase, additions or tagline. The 53-second visual preview and 47–54-second speech estimate are provisional; do not force durations, rush words or introduce artificial gaps. Preserve natural scene breaks and complete words. The main conversation will retime the source animation and captions to actual audio. Funding, planned payload, planned production and launch-target qualifications must not be changed.

## Exact approved V1 narration

### Scene 01
Bengaluru-based Astrobase has raised seventy-five million US dollars, around seven hundred crore rupees, to develop reusable rockets.

### Scene 02
Recovering and flying a rocket booster again could lower launch costs, instead of discarding it after a single mission.

### Scene 03
Its domestically developed Everest engine has been assembled, with component testing underway and full-scale integrated firing still ahead.

### Scene 04
The proposed rocket is designed to carry eight tonnes to orbit without recovery, or three tonnes with booster recovery.

### Scene 05
Astrobase plans to expand manufacturing in Bengaluru, targeting forty engines a year, while testing continues in Andhra Pradesh.

### Scene 06
The company is targeting its first orbital launch in early twenty twenty-nine. Successful flight and reuse remain the milestones ahead.

## Generation, alignment and QA

Generate six separate final 24 kHz mono PCM16 WAVs. Inspect measured sample rate, channels, duration, SHA-256, peak, silence, clipping, truncation and tail; independently transcribe and listen to each scene. Record actual offline ASR, pronunciation and voice consistency evidence; do not confuse forced alignment with independent spoken accuracy. Avoid unnatural gaps, especially within phrases. Correct defective scenes only, using unchanged original reference. Explicitly report any unverifiable listening or ASR discrepancies; do not claim a check not performed.

Run scripts/align_qwen_words.py using each final WAV and exact approved transcript; real WhisperX source final-audio-acoustic-alignment, exact word coverage, finite ordered nonoverlapping in-range timestamps and matching WAV hash. No invented missing timestamps. Re-align any changed WAV. Record engine/checkpoint/tokenizer/dependency versions, seed, synthesis/alignment parameters, measured scene durations, individual hashes and QA evidence. Keep private reference and generated audio out of public Git.

## Required actual deliverables

- BM-011-narration.zip: scene-01.wav through scene-06.wav, matching per-scene alignment JSONs, script.json (exact approved V1), checksums.sha256, generation-manifest.json, transcript-qa.jsonl, alignment-qa.log, QA-notes.txt, measured scene and total durations.
- BM-011-narration-review.html: private self-contained audio-only player for each scene and the complete sequence; direct audio fallback.
- Direct working links to the actual ZIP and HTML, measured durations, private recovery references/checksums, and any failed or unverified checks. No audio approval or publication authorization inferred.

Main conversation will review the audio, retime the approved V9 editable animation to real acoustic cues, retain approved visuals and typography, apply MUSIC-06 at canonical 88/55/24 voice/music-normal/music-ducked gains and render the narrated video. No music, visual or video production in Work. Final visual/audio/rights/device QA, thumbnail approval and publication authorization remain separate.
