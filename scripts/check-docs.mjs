import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import {BRAND} from '../src/brand.js';
import {CAPTION_RADIUS,CAPTION_FONT_WEIGHT,CAPTION_ACTIVE,CAPTION_INK,captionBacking} from '../src/caption-style.js';
import {FONT_ROLES} from '../src/visual-roles.js';
import {SHORTS_WIDTH,SHORTS_HEIGHT,SHORTS_FPS} from '../src/approved-layout.js';

// Dependency-free, targeted documentation consistency gate. This is not a
// general semantic linter and does not verify external URLs or native media.
const read=p=>fs.readFileSync(p,'utf8');
const json=p=>JSON.parse(read(p));
const inv=json('docs/authority.json');
const active=new Set(inv.active);
const docs=[...inv.entryPoints,...active,inv.archiveIndex];
assert.equal(active.size,inv.active.length,'Duplicate active guide');
for(const p of [...docs,...Object.values(inv.authorities)])assert.ok(fs.existsSync(p),'Missing canonical path: '+p);
const index=read('README.md');
for(const p of active)assert.ok(index.includes('('+p+')'),'Active guide absent from README: '+p);
const archived=fs.readdirSync('docs').filter(p=>p.endsWith('.md')).map(p=>'docs/'+p).filter(p=>!active.has(p));
for(const p of archived){
 const s=read(p);
 assert.match(s,/Archived; not a current production standard/,'Unclassified historical guide: '+p);
 assert.match(s,/https:\/\/github\.com\/Mythrow\/BharatMode\/blob\/[a-f0-9]{40}\//,'Missing pinned history: '+p);
}
for(const p of [...docs,...archived]){
 const s=read(p);
 for(const m of s.matchAll(/\]\(([^)\s]+)\)/g)){
  const q=m[1].split('#')[0];
  if(!q||/^[a-z]+:/i.test(q))continue;
  const dest=path.posix.normalize(path.posix.join(path.posix.dirname(p),decodeURIComponent(q))).replace(/\/$/,'');
  assert.ok(fs.existsSync(dest),'Broken relative link: '+p+' → '+dest);
  if(active.has(p)||inv.entryPoints.includes(p))
   assert.ok(!archived.includes(dest),'Current guide links to a historical stub rather than canonical/pinned evidence: '+p+' → '+dest);
 }
}
const production=read(inv.authorities.production),visual=read('docs/APPROVED_SHORTS_TEMPLATE.md'),brand=read('docs/BRAND.md');
const pipeline=read('docs/CONTENT_PIPELINE.md'),editorial=read('docs/EDITORIAL.md');
const thumb=read('docs/THUMBNAIL_AND_EXPORT_DIRECTION.md'),music=json(inv.authorities.music).approvedMix;
assert.match(production,/## Mandatory production gates/);
assert.match(production,/First-preview visual gate/);
assert.match(production,/Mandatory visible-text necessity audit/);
// Owner-approved widget policy and catalog are separate from model approval.
const widgetCatalog=json(inv.authorities.widgetCatalog);
assert.equal(widgetCatalog.reuse,'exact-model-and-behavior-match-only');
assert.match(read('docs/RENDERER_CONTRACT.md'),/Exact-model reuse only/);
assert.ok(production.includes('RENDERER_CONTRACT.md#reusable-graphic-widgets-owner-approved-2-december-2026'));
assert.ok(Array.isArray(widgetCatalog.versions)&&widgetCatalog.versions.length>0);
const widgetKeys=new Set();
for(const version of widgetCatalog.versions){
 const manifest=json(version.manifest);
 assert.equal(version.count,manifest.items.length);
 for(const item of manifest.items){
  const key=item.id+'@'+item.version;
  assert.ok(!widgetKeys.has(key),'Duplicate widget identity: '+key);widgetKeys.add(key);
  assert.ok(['candidate','approved','withdrawn','superseded'].includes(item.status),'Unknown widget status');
  if(item.status==='approved')assert.ok(item.approvalEvidence,'Approved widget missing owner evidence');
 }
 assert.equal(version.qualification.approvedCount,manifest.items.filter(item=>item.status==='approved').length);
 assert.match(version.archive.sha256,/^[a-f0-9]{64}$/);
}

// Standalone widget technical evidence is not approval.
if(widgetCatalog.technicalScreen){
 const screen=widgetCatalog.technicalScreen, qa=json(screen.summary);
 assert.equal(screen.modelCount,widgetKeys.size);
 assert.equal(qa.counts.models,screen.modelCount);
 assert.equal(qa.results.length,screen.modelCount);
 assert.equal(new Set(qa.results.map(r=>r.id)).size,screen.modelCount);
 assert.equal(qa.counts.staticPrimitives+qa.counts.animatedSources,screen.modelCount);
 assert.equal(qa.counts.framesDecoded,screen.framesDecoded);
 assert.equal(qa.counts.nativePlacementCases,screen.nativePlacementCases);
 assert.equal(qa.results.reduce((s,r)=>s+r.frames,0),screen.framesDecoded);
 assert.ok(qa.results.every(r=>r.consecutivePTS&&r.placementCasesPassed===3));
 assert.match(screen.archive.sha256,/^[a-f0-9]{64}$/);
}
// Owner-approved BM-011 motion, artifact and revision QA contracts.
assert.match(production,/### Mandatory process and motion fidelity/);
for(const rule of ['Physical process continuity','Purpose-driven camera choreography','Complete constructive animation','Directional accuracy'])assert.ok(production.includes('**'+rule+':**'),'Missing approved motion rule: '+rule);
assert.match(production,/### Delivered artifact verification/);
assert.match(production,/### Complete revision traceability/);
assert.match(production,/\| Physical process continuity, purpose-driven camera choreography, complete constructive animation, directional accuracy \|/);
assert.match(production,/\| Delivered artifact verification and complete revision traceability \|/);
assert.ok(visual.includes('PRODUCTION.md#mandatory-process-and-motion-fidelity-owner-approved-2-december-2026'),'Missing motion fidelity reference');
for(const doc of ['docs/PRODUCTION_REPRODUCIBILITY.md','docs/PUBLISHING_PAGE.md']){
 const s=read(doc);
 assert.ok(s.includes('PRODUCTION.md#delivered-artifact-verification-owner-approved-2-december-2026'),'Missing artifact verification reference: '+doc);
 assert.ok(s.includes('PRODUCTION.md#complete-revision-traceability-owner-approved-2-december-2026'),'Missing revision traceability reference: '+doc);
}
assert.match(visual,/Do not add redundant descriptive or explanatory labels/);
assert.match(visual,/Concept vehicle/);
assert.match(visual,/Engine assembled/);
assert.match(production,/Subject-only crops\/layer states/);
assert.match(visual,/BM-010 first-preview visual refinements/);
assert.match(visual,/Clean cuts between contrasting themes/);
assert.match(read('docs/MAP_DIRECTION.md'),/Geographic enumeration/);
assert.match(read('docs/RENDERER_CONTRACT.md'),/staticArtReason/);
assert.match(read('src/production-short.jsx'),/previous\.theme===scene\.theme/);
assert.match(brand,/Deep Charcoal is the preferred\/default video-scene canvas/);
assert.match(brand,/No fixed percentage distribution/);
assert.match(thumb,/Deep Charcoal is the default cover canvas/);
assert.match(thumb,/No fixed theme percentages/);
assert.match(thumb,/avatar \*\*alone\*\*/);
assert.doesNotMatch(visual,/Aim approximately 50%|Include at least one full saffron feature/);
assert.equal(inv.authorities.thumbnailPolicy,'src/thumbnail-policy.js');
assert.ok(production.includes('config/music.json'));
assert.doesNotMatch(production,/32\s+under speech|fallbacks? permitted/i);
assert.match(read('AGENTS.md'),/Mandatory delivery gate/);
assert.match(pipeline,/fallback glyphs block delivery/);
assert.match(editorial,/ID-###/);assert.match(editorial,/BM-###/);
assert.doesNotMatch(thumb,/BM-####|four-digit permanent/);
assert.ok(thumb.includes('BM-###-<slug>.mp4'));
assert.ok(brand.includes(SHORTS_WIDTH+'×'+SHORTS_HEIGHT));assert.ok(brand.includes(SHORTS_FPS+' fps'));
assert.ok(visual.includes(BRAND.primary));assert.ok(visual.includes(BRAND.charcoal));assert.ok(visual.includes(CAPTION_INK));assert.equal(CAPTION_ACTIVE,BRAND.primary);
assert.ok(visual.includes(captionBacking()));assert.ok(visual.includes(CAPTION_RADIUS+'px'));assert.ok(visual.includes('Manrope SemiBold ('+CAPTION_FONT_WEIGHT+')'));
assert.ok(visual.includes('Sora ExtraBold ('+FONT_ROLES.headline.weight+')'));
assert.doesNotMatch(visual,/light caption backing is required|two-line captions are required/i);
assert.ok(music.voice>=0&&music.voice<=100&&music.musicDuringSpeech>=0&&music.musicDuringSpeech<music.musicBetweenSpeech&&music.musicBetweenSpeech<=100);
assert.ok(Math.abs(music.musicDuckMultiplier-music.musicDuringSpeech/music.musicBetweenSpeech)<1e-10);
assert.ok(Math.abs(music.musicDuckingSignalReductionPct-(1-music.musicDuckMultiplier)*100)<1e-8);
const musicDoc=read('docs/MUSIC_DIRECTION.md');
assert.ok(musicDoc.includes('voice '+music.voice+', music between speech '+music.musicBetweenSpeech+', music during speech '+music.musicDuringSpeech),'Current mix summary disagrees with config');
assert.ok(musicDoc.includes('attack/release '+music.envelopeAttackMs+'/'+music.envelopeReleaseMs+'ms'),'Envelope summary disagrees with config');
const handoff=read(inv.authorities.handoff);
const next=handoff.split('\n').find(l=>l.includes('Next owner-facing step:'));
assert.ok(next,'Missing next action');
const match=next.match(/\b(BM-\d{3})\b/);
if(match){
 const draftPath='production/'+match[1]+'.draft.json';
 if(fs.existsSync(draftPath)){
  const draft=json(draftPath);
  if(draft.storyboard?.revision)assert.ok(next.includes(draft.storyboard.revision),'Handoff does not match current storyboard revision');
  if(draft.storyboard?.approved)assert.doesNotMatch(next,/awaiting (?:visual|storyboard) approval/i,'Stale approval in handoff');
 }
 const row=json(inv.authorities.registry).items.find(x=>x.productionCode===match[1]);
 assert.ok(row,'Handoff episode absent from registry');
 assert.equal(row.stage,'in_progress','Next production must reference an active episode, not a release');
}
console.log('Documentation gate passed: '+active.size+' active guides, '+archived.length+' historical pointers; relative paths and selected canonical values verified.');
