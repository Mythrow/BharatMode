# BM-012 — Work Mode audio handoff

**Episode:** IIT Guwahati Uses Insects to Turn Food Waste Into Useful Resources
**Idea ID:** ID-028
**Approved script:** V3 (114 words)
**Approved visual preview:** V7 (50 seconds provisional; silent)
**Owner visual approval:** 2026-12-02. Owner: yes now it looks good we can proceed

## Scope and authority

Audio only. Read latest main at https://github.com/Mythrow/BharatMode: AGENTS.md, README.md, docs/PROJECT_STATUS.md, docs/authority.json, docs/WORK_MODE_AUDIO_RUNBOOK.md, docs/VOICE_DIRECTION.md, docs/AUDIO_ALIGNMENT.md, docs/PRODUCTION.md, config/voice.json, config/narrator-reference.json, production/BM-012.draft.json, production/source/BM-012/script-v3.json, and this handoff. Follow the pinned historical Base run referenced by the current runbook. No graphics, video, music mix or publishing artifacts. No new paid services, metered inference or alternative narrator.

Use Qwen/Qwen3-TTS-12Hz-1.7B-Base at revision fd4b254389122332181a7c3db7f27e918eec64e3, with original private owner-approved reference WAV SHA-256 0e7f4d17e9d16f3ddb5ded7dbde68a6b774af19cb04a479debedb8811355f94c. Verify reference, checkpoint and tokenizer; reuse authorized offline unmetered inference. If unavailable, report blocker, no substitutes or estimated alignment. Verify runner CLI and follow the current runbook. Preserve mature warm resonant documentary identity, clear international English, calm confidence, subtle enthusiasm and natural medium pace. Indian accent optional; correct Indian pronunciation mandatory. Specifically verify IIT (letters I-I-T), Guwahati (natural Indian pronunciation), black soldier fly, larvae, frass, crude protein, sawdust, cow dung, compost and fertilisers. Verify both percentages and eleven days; do not combine distinct treatments. Check authoritative/native pronunciation evidence where available. Keep pronunciation-only synthesis inputs separate from exact canonical script/captions. No paraphrase, additions or tagline. The 50-second visual preview and 46–54-second speech estimate are provisional; do not force matching scene durations or introduce unnatural pauses. The main conversation will retime visuals and captions to actual acoustic cues. Keep the final impact scene conditional (could), not a demonstrated large-scale result.

## Exact approved V3 narration

### Scene 01
Researchers at IIT Guwahati have demonstrated how insects can turn discarded vegetables into two valuable resources.

### Scene 02
Black soldier fly larvae feed on organic matter, growing into protein-rich biomass and leaving behind a material called frass.

### Scene 03
With vegetable waste alone, the researchers recorded a waste reduction of ninety-four point one percent.

### Scene 04
In a separate experiment, adding sawdust to vegetable waste produced larvae containing up to forty-five point five percent crude protein.

### Scene 05
A third mixture of vegetable waste, cow dung and sawdust took just eleven days to compost, producing nutrient-rich residue.

### Scene 06
At scale, this approach could reduce landfill waste, dependence on chemical fertilisers and demand for conventional fish feed, turning discarded food into valuable agricultural resources.

## Generation, alignment and QA

Generate six separate final 24 kHz mono PCM16 WAVs. Check sample rate, channels, measured durations, hashes, peak, silence, clipping, truncation and tail; independently transcribe and listen to each scene. Record actual offline ASR, pronunciation and narrator consistency evidence; do not treat forced alignment as independent spoken accuracy. Regenerate only defective scenes with unchanged reference. Report failed or unverified checks truthfully.

Run scripts/align_qwen_words.py on each final WAV and exact canonical transcript; real WhisperX source final-audio-acoustic-alignment, exact word coverage, finite ordered nonoverlapping in-range timestamps and matching WAV hash. No invented timestamps. Realign after any audio change. Record model/checkpoint/tokenizer and dependency versions, seed, synthesis/alignment settings, measured durations and individual hashes. Keep private reference and audio outside public Git.

## Required actual deliverables

- BM-012-narration.zip: scene-01.wav through scene-06.wav, matching per-scene alignment JSONs, script.json (exact approved V3), checksums.sha256, generation-manifest.json, transcript-qa.jsonl, alignment-qa.log, QA-notes.txt, measured scene and total durations.
- BM-012-narration-review.html: private self-contained audio-only player for each scene and complete sequence, with direct audio fallback.
- Direct working links, measured durations, private recovery references/checksums and failed/unverified checks. No audio approval or publication authorization inferred.

Main conversation will review audio, retime approved V7 source animation and captions to actual acoustic cues, add MUSIC-06 at canonical 88/55/24 voice/music-normal/music-ducked gains and render the narrated review. Do not do music, visual or video production in Work. Preserve V7 full-bleed soil and ingredient/nutrient labels; final media, thumbnail, rights/device and publication gates separate.
