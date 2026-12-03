# BM-013 — audio-only handoff

**Episode:** Bengaluru Airport’s Terminal 2 Targets 45 Million a Year
**Idea:** ID-030
**Approved narration:** V1 · 110 words · six scenes
**Approved visual basis:** Silent storyboard V1 (101 native checkpoints on a provisional 49-second timeline), approved without changes on 3 December 2026 IST.
**Status:** Prepared; audio generation not started.

Read the latest [project handoff](../docs/PROJECT_STATUS.md), [audio runbook](../docs/WORK_MODE_AUDIO_RUNBOOK.md), [voice direction](../docs/VOICE_DIRECTION.md), [alignment rules](../docs/AUDIO_ALIGNMENT.md), [voice config](../config/voice.json), [reference manifest](../config/narrator-reference.json) and [exact narration V1](source/BM-013/script-v1.json). The narration JSON is canonical. Preserve the six scenes, all words and all qualifiers; do not pad or pace against the provisional visual timing.

Use `Qwen/Qwen3-TTS-12Hz-1.7B-Base` revision `fd4b254389122332181a7c3db7f27e918eec64e3` and the original private approved WAV (SHA-256 `0e7f4d17e9d16f3ddb5ded7dbde68a6b774af19cb04a479debedb8811355f94c`). Verify reference, checkpoint and tokenizer hashes; use offline unmetered inference only. No alternate voice or paid synthesis. Keep the approved mature documentary voice at a natural medium pace. Indian accent is optional; correct Indian pronunciation is mandatory. Check Bengaluru and Kempegowda with reliable audio references, read L and T as separate letters, verify apron, the capacity figures and the final date. Any pronunciation-only synthesis adjustment must preserve the canonical scene text. No tagline.

## Exact approved narration

### Scene 01

Bengaluru’s garden terminal is getting an expansion designed to handle almost twice as many passengers.

### Scene 02

On December second, L and T announced it had won the contract to expand Terminal Two at Kempegowda International Airport.

### Scene 03

The first phase was designed for twenty-five million passengers a year. Phase Two adds terminal space, building services and airport systems.

### Scene 04

That work extends outside to the apron: the area where aircraft park, passengers board and ground crews service planes.

### Scene 05

Once expanded, Terminal Two alone is designed to handle forty-five million passengers a year.

### Scene 06

For scale, the entire airport handled about forty-four and a half million passengers in the financial year ending March twenty twenty-six.

## QA and deliverables

- Six mono PCM16 WAVs at 24 kHz. Independently transcribe and listen to each scene; verify pronunciation, exact wording, narrator consistency, measured durations, hashes, clipping, truncation and tails. Regenerate only defective scenes; preserve reference identity.
- Genuine WhisperX acoustic alignment against the accepted WAV for every scene, with canonical word coverage, finite ordered timestamps, in-range spans and matching audio hashes. Re-align after any audio replacement; never substitute estimates. Retain model, dependency, seed and synthesis/alignment metadata.
- `BM-013-narration.zip`: six scene WAVs and their alignments, exact script, measured durations, checksums, generation manifest and transcript, pronunciation, alignment and technical QA.
- `BM-013-narration-review.html`: private self-contained player with separate scene playback and continuous playback, measured durations and usable audio fallback.
- No visuals, video, music mixing, publishing, changes to approved wording, or repository changes by the audio task. Flag genuine blockers. The next production step after audio approval is to retime the unchanged visual direction to verified cues and render the narrated review.
