# BM-014 · narration-only handoff

**Episode:** AIDS-Related Deaths in India Fall 89%
**Idea:** ID-024
**Approved narration:** V1, 96 written words, five scenes
**Status:** Handoff prepared. No audio generation started.

Read the latest [project handoff](../docs/PROJECT_STATUS.md), [audio runbook](../docs/WORK_MODE_AUDIO_RUNBOOK.md), [voice direction](../docs/VOICE_DIRECTION.md), [alignment rules](../docs/AUDIO_ALIGNMENT.md), [voice config](../config/voice.json), [reference manifest](../config/narrator-reference.json) and [exact narration V1](source/BM-014/script-v1.json). The narration JSON is canonical. Preserve the five scenes, all words and all qualifiers; do not pad or pace against the provisional visual timing.

Use `Qwen/Qwen3-TTS-12Hz-1.7B-Base` revision `fd4b254389122332181a7c3db7f27e918eec64e3` and the original private approved WAV (SHA-256 `0e7f4d17e9d16f3ddb5ded7dbde68a6b774af19cb04a479debedb8811355f94c`). Verify reference, checkpoint and tokenizer hashes; use offline unmetered inference only. No alternate voice or paid synthesis. Keep the approved mature documentary voice at a natural medium pace. Indian accent is optional; correct Indian pronunciation is mandatory. Read HIV as separate letters and AIDS as one word. Verify both percentage figures, the fiscal-year phrase, and 'viral suppression.' Any pronunciation-only synthesis adjustment must preserve the canonical scene text. No tagline.

## Exact approved narration

### Scene 01

India’s annual AIDS-related deaths fell by eighty-nine point one percent between twenty ten and twenty twenty-six, according to new government estimates.

### Scene 02

Over the same period, annual new HIV infections fell by sixty point six percent.

### Scene 03

HIV testing also expanded. India went from about twenty-seven million tests a year to nearly sixty-four million in the financial year ending March twenty twenty-six.

### Scene 04

Testing helps people learn their HIV status. Staying on treatment can keep the virus under control.

### Scene 05

India met the national target for viral suppression among people on treatment, but fell short on diagnosis and treatment coverage.

## QA and deliverables

- Five mono PCM16 WAVs at 24 kHz. Independently transcribe and listen to each scene; verify pronunciation, exact wording, narrator consistency, measured durations, hashes, clipping, truncation and tails. Regenerate only defective scenes; preserve reference identity.
- Genuine WhisperX acoustic alignment against the accepted WAV for every scene, with canonical word coverage, finite ordered timestamps, in-range spans and matching audio hashes. Re-align after any audio replacement; never substitute estimates. Retain model, dependency, seed and synthesis/alignment metadata.
- `BM-014-narration.zip`: five scene WAVs and their alignments, exact script, measured durations, checksums, generation manifest and transcript, pronunciation, alignment and technical QA.
- `BM-014-narration-review.html`: private self-contained player with separate scene playback and continuous playback, measured durations and usable audio fallback.
- No visuals, video, music mixing, publishing, changes to approved wording, or repository changes by the audio task. Flag genuine blockers. The next production step after audio approval is to retime the unchanged visual direction to verified cues and render the narrated review.
