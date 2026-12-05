# Production reproducibility and recovery

For every new Short, create a versioned structured story brief under stories/ and a per-story production manifest under production/ using [the example](../production/manifest.example.json). Record permanent ID and production code, approved script revision, per-scene measured WAV/alignment, original/adjusted cue map, source-rendered storyboard, unique backgrounds and editable visual source, all assets/provenance/rights/hashes, native render config (tool versions, fonts, encoder flags, fps, resolution, frame counts and silent hold), output hashes, and gate evidence. Commit non-sensitive source/metadata only. Private-only sources containing media must be packaged privately with a checksum and recoverable reference; never include audio, licensed media or MP4 in public Git.

For every delivered revision (including silent reviews), retain an immutable baseline and revision-specific source bundle, manifest with source and media hashes, actual token snapshot, font/provider versions and hashes, renderer dependencies, approved change scope, per-scene QA evidence and recovery references. Validate recovery before claiming reproducibility; never rely only on a temporary runtime. See [mandatory production gates](PRODUCTION.md#mandatory-production-gates--bm-008-lessons-30-november-2026). Do not commit font binaries or private media.

Use `production/BM-###.draft.json` during story/storyboard/audio preparation to register real evidence and explicitly pending fields. The canonical `production/BM-###.json` is created only when all required final manifest evidence exists; never bypass or weaken the release validator. The draft is not release evidence.

## Revision history and delivered media

Apply the [complete revision traceability gate](PRODUCTION.md#complete-revision-traceability-owner-approved-2-december-2026) and [delivered artifact verification](PRODUCTION.md#delivered-artifact-verification-owner-approved-2-december-2026) to every delivered revision, including intermediate, withdrawn and defective previews. Maintain individually identifiable revision records with baseline, authorized and actual changes, original output hash/filename, recoverable editable source, QA and approval status; retain historical records and replacement references. Explain and measure necessary changes outside the authorized scope; unresolved differences or missing evidence must remain explicit and cannot be certified as resolved.

## Reusable widget recovery

Follow the [approved reusable graphic widget policy](RENDERER_CONTRACT.md#reusable-graphic-widgets-owner-approved-2-december-2026). Read the [widget catalog](../src/widgets/catalog.json), recover the exact version archive from its private Library reference, verify the archive SHA-256 and each manifest-listed file before use. The committed non-sensitive V1 Python source is under `src/widgets/v1/`, and V2 historical source under `src/widgets/v2/`; each batch has its own immutable manifest and private archive. The catalog also pins the separate 35-model technical screen/QA archive and self-contained motion-review HTML; recover and verify those when reviewing qualification evidence, not as render inputs.  restore the exact `bm_widgets_v1/global-land.json` dependency from the verified private archive for the globe/orbit modules. Preview sheets are review evidence, not render inputs. Use current canonical tokens and keep the original approved model immutable. Preserve new reusable model source, version metadata, parameters and QA separately from story-specific scenes. Record candidate versus approved status explicitly; pin versions in each episode. Do not infer approval from origin episode acceptance or sampled replay.

## Recovery in a new chat

1. Read latest registry and matching research/release records. Locate private source bundle/asset by Library ID or exact filename/path recorded in manifest. Use authorized Library/file lookup; do not assume a prior sandbox path exists.
2. Recover the original file bytes to a private workspace, compare SHA-256 with manifest; verify archive paths before extracting (reject traversal). Recover approved narrator reference and MUSIC-06 using config hashes. Obtain exact final scene WAVs, alignments, licensed art and original/adjusted cue maps; verify each against manifest. Do not regenerate an already approved/published episode.
3. Inspect locked tool/font versions and render command, confirm story source and dimensions. Only the main production conversation renders video. Use verified offline Dot narration when available; Work is audio-only fallback. Missing private source, hash mismatch, expired/unavailable access, rights gaps or missing fonts are blockers; ask owner to supply the exact asset rather than silently substitute it.
4. For new episodes save editable source bundle and QA report to private Library, record checksum and recovery metadata in manifest, preserve final delivered bytes. Never claim that a Library identifier has been recovered without materialization and hash validation.

## Approved complete font recovery (2 December 2026)

Use the complete original owner-supplied static TTFs for all new video and cover renders; never reconstruct outline subsets or silently fall back. Recover private Library archive `/BharatMode/Fonts/approved-fonts-private.zip` (Library ID `libfile_9096cbadb02c81918ce406bb0759d1ca`, file ID `file_000000000afc81f582a737778c6cfc2f`, SHA-256 `a550af97074a81ffb4cd16062408ddd7932ab6f44998ec106bbbf4cfa7b338b1`). Archive was independently materialized and hash-verified on 2 Dec; individual TTF materialization is unsupported, so prefer the ZIP. No binaries in Git.

| Original filename | Family/weight | SHA-256 | Upstream Git blob SHA-1 |
|---|---|---|---|
| Sora-ExtraBold.ttf | Sora 800 | `2b2522064ff47e780d404fdc7e83bfffca82cfdf0377d9be7eff43598026b926` | `9f526a11b5211c7722c046366f4cb5fcaae39f10` |
| manrope-semibold.ttf | Manrope 600 | `f43edb46a08e1538413ea2383ef01ed93cdab191a2c57d2489d9590985858cf7` | `b045e51fef4906ffc49b7d80b5aef927a5ce95d3` |
| manrope-medium.ttf | Manrope 500 | `502ee33a6e140ad6ef10ef8b762a8e5cf01f33316f318800795725f4cfd539d9` | `ccc421b77e874aa979dc7c06b1725f1bf340459a` |

Embedded license metadata identifies SIL OFL 1.1. Verify archive and individual hashes, typographic family (OpenType name ID 16, falling back to name ID 1 only if absent), OS/2 weight, complete character coverage for rendered strings and no fallback. Apply shared role mapping in `src/visual-roles.js`; preserve episode-specific shaping settings when revising. Record actual font hashes for video and cover. If unavailable, stop and report blocker; do not reopen published episodes. Historical subset evidence remains historical. BM-011 narrated review V2 demonstrates full-font rendering; it is not a certification of every generic renderer.

## Historical recovery pointers (recorded, not freshly recovered)

- BM-001: ID-001 research records music-fixed source ZIP and exact release media.
- BM-002: ID-002 research and release-page identify private episode artifacts.
- BM-003: ID-003 research, legacy release record and private release ZIP; do not use the old bridge for new renders.
- BM-004: ID-005 research records V6 source bundle, QA and canonical video.
- BM-005: ID-006 research records V7 editable source, exact media, QA and unchanged audio payload.

Legacy structured briefs exist for BM-001–003; BM-004/005 have private source and research pointers but no structured story JSON in Git. Do not reconstruct or mark fully reproducible without recovering actual source/approved scripts and verifying bundle integrity. Never edit the existing rendered videos. The recovery index is evidence of recorded locations, not proof of access.

## Automated gate

`node scripts/check-production-manifests.mjs` checks each manifest and requires a completed record at `production/BM-###.json` before any new production enters a release stage. BM-001–005 are explicitly grandfathered only for historical missing manifests; this does not certify their recovery. Per-scene `narration`, `alignment`, `cueMap`, each asset, `source.privateBundle`, `qa.technicalReport`, and `output` require a private Library ID, filename and SHA-256. Assets also require provenance and rights evidence. Owner approvals must retain their real evidence; a file inventory is not approval. Tracked media/path lint guards obvious private files but cannot prove absence of all secrets or licensing restrictions.

## Exact narrated-export handoff checkpoint (5 December 2026)

Before handing over the final upload draft, save the **exact** narrated revision's editable renderer, final cue map (caption offsets, scene boundaries, art cue anchors and audio mix), final per-scene WAVs and acoustic alignments, source references, QA report and final output. Do this in the render session before teardown, including when the approved silent visuals were retimed or combined with audio by a temporary script. Maintain a single recovery index in the release record: private Library IDs, SHA-256 hashes and archive member paths. Do not substitute a prior silent source bundle or stand-alone voice review timing.

Reopen the Library copies in a clean directory, validate archive integrity, bind each WAV hash to both its acoustic alignment and final cue map, and bind the render report to the exact MP4 hash. Test a sample render/mix from the recovered sources when supported; record what was and was not replayed. If exact files are not retrievable, stop before the final handoff and repair or report the gap; do not call it recovery-verified. This checkpoint is separate from the canonical production manifest, rights/device review, and actual public status. A Short already live stays live in the calendar even if a historical archive is incomplete.
