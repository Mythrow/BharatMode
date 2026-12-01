# BM-010 — Work Mode audio handoff

**Episode:** India’s 700 MW Nuclear Reactor Reaches First Criticality
**Idea ID:** ID-022
**Approved script:** V1 (117 words)
**Approved visual storyboard:** V3 (53 seconds provisional)
**Owner approval:** 1 December 2026. Owner: okay visual storyboard approved next changes would have to be based on the video, so provide the narration based on the rules for the Work chat

## Scope and authority

Audio only. Read latest main in https://github.com/Mythrow/BharatMode: AGENTS.md, README.md, docs/PROJECT_STATUS.md, docs/authority.json, docs/WORK_MODE_AUDIO_RUNBOOK.md, docs/VOICE_DIRECTION.md, docs/AUDIO_ALIGNMENT.md, docs/PRODUCTION.md, config/voice.json, config/narrator-reference.json, production/BM-010.draft.json, production/source/BM-010/script-v1.json, and this handoff. Follow the pinned historical Base run referenced by the current runbook. No video, graphics, music mix or publishing artifacts. No new paid services, metered inference or alternative narrator.

Use Qwen/Qwen3-TTS-12Hz-1.7B-Base at revision fd4b254389122332181a7c3db7f27e918eec64e3 with original private approved reference WAV SHA-256 0e7f4d17e9d16f3ddb5ded7dbde68a6b774af19cb04a479debedb8811355f94c. Recover and verify original reference and pinned checkpoint/tokenizer, use authorized local offline CPU inference. If unavailable report actual blocker; no substitutions or estimated alignment. Verify runner CLI, use scripts/qwen_reference.py and scripts/qwen_base_voice_test.py per scene for the approved script schema; validate with scripts/validate_qwen_base_output.py. Original synthetic identity, mature warm resonant documentary delivery, clear international English, calm confidence, subtle optimism and natural medium pace. Indian accent optional; correct Indian pronunciation mandatory. Specifically verify Rawatbhata, Rajasthan, RAPP-8 (spoken RAPP eight, verify against authoritative/native usage), megawatt, nuclear fission, indigenous, gigawatts and 2047. Record pronunciation-only input separately, never change canonical script or caption spelling. No paraphrase or spoken tagline. Scene durations 7.8 / 9 / 9 / 9.6 / 7.1 / 10.5 seconds are provisional, not targets to force. Retain every word, natural pace. NPCIL, PHWR and 8.78 GW are visual-only evidence in the approved storyboard, not additions to the approved spoken script.

## Exact approved V1 narration

### Scene 01
On November thirtieth, India’s new seven hundred megawatt nuclear reactor in Rawatbhata, Rajasthan, achieved first criticality.

### Scene 02
This means the reactor sustained a controlled nuclear chain reaction for the first time, marking a crucial step towards electricity generation.

### Scene 03
Nuclear fission releases heat, which is used to produce steam. The steam spins a turbine connected to an electrical generator.

### Scene 04
Known as RAPP-8, it is the fourth reactor of India’s indigenous seven hundred megawatt design, part of a planned series of sixteen.

### Scene 05
Grid connection, further testing and regulatory clearances remain ahead before the reactor enters commercial operation.

### Scene 06
The milestone supports India’s ambition to expand dependable, low-carbon electricity, with a national nuclear capacity target of one hundred gigawatts by twenty forty-seven.

## Generation, alignment and QA

Generate six separate final 24 kHz mono PCM16 WAVs. Inspect sample rate, channels, duration, SHA-256, peak, silence, clipping, complete speech and tail. Independently transcribe and listen to each scene; record actual offline ASR, pronunciation and voice consistency evidence (forced alignment alone does not establish spoken accuracy). Resolve or explicitly flag discrepancies; regenerate only defective scenes with unchanged original reference. Use scripts/align_qwen_words.py with each final WAV and exact approved transcript, real WhisperX, source final-audio-acoustic-alignment. Require exact word coverage, finite ordered nonoverlapping in-range timestamps and matching WAV hash; never manufacture missing timestamps. Any audio change invalidates alignment and hash. Record engine/checkpoint/tokenizer/dependency versions, seed, synthesis and alignment parameters, measured durations, individual hashes and QA. Keep private reference and generated media out of public Git.

## Required actual deliverables

- BM-010-narration.zip containing scene-01.wav through scene-06.wav, matching per-scene alignment JSONs, script.json (exact approved V1), checksums.sha256, generation-manifest.json, transcript-qa.jsonl, alignment-qa.log, QA-notes.txt, measured scene and total durations.
- BM-010-narration-review.html: private self-contained audio-only player with all six scenes and full sequence, direct audio fallback. Verify links and contents.
- Direct working links to actual ZIP and HTML, measured durations and any failed/unverified checks. Save recoverable private artifacts and report IDs/checksums. No audio approval or publication authorization inferred.

Main conversation will review the audio, retime V3 to real acoustic cues, restore approved Sora/Manrope fonts before video preview, mix approved MUSIC-06, and render the actual video. No changes to storyboard or narration in Work. Further creative changes only after reviewing video.
