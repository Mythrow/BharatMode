/**
 * Nonrendering regression checks for owner-approved Bharat Mode visual geometry.
 * This checks the exact center and protects HTML, shared Remotion progress and
 * old generic story bars from silently becoming asymmetrical again.
 */
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {PROGRESS_COLORS,progressColors} from '../src/progress-style.js';
import {
  SHORTS_WIDTH, SHORTS_HEIGHT, SHORTS_FPS,
  APPROVED_PROGRESS_GUTTER, APPROVED_CONTENT_OFFSET_Y, APPROVED_PROGRESS_BOTTOM, APPROVED_PROGRESS_HEIGHT, approvedProgressBounds,
} from '../src/approved-layout.js';
import {VISUAL_FINISH,supportingTextSvg,supportingTextCss} from '../src/visual-finish-standard.js';
import {CAPTION_LAYOUT} from '../src/visual-roles.js';
import {captionBacking,captionSurfaceStyle,CAPTION_INK,CAPTION_ACTIVE,CAPTION_ACTIVE_BY_THEME,captionActiveInk,CAPTION_FONT_WEIGHT,CAPTION_RADIUS,CAPTION_BACKING_OPACITY} from '../src/caption-style.js';
import {BRAND,THEME_NAMES,getTheme} from '../src/brand.js';
for (const theme of THEME_NAMES) {
  assert.equal(captionBacking(theme),'rgba(11,16,24,.67)');
  assert.equal(captionSurfaceStyle(theme).background,captionBacking(theme));
  assert.equal(captionSurfaceStyle(theme).borderRadius,24);
  assert.equal(captionSurfaceStyle(theme).boxShadow,'none');
  assert.equal(captionSurfaceStyle(theme).backdropFilter,'none');
}
const expectedProgress={midnight:{fill:'#E8752E',track:'#3B464F'},ivory:{fill:'#E8752E',track:'#D9D4CF'},saffron:{fill:'#FFF7EB',track:'rgba(11,16,24,0.24)'}};
assert.deepEqual(PROGRESS_COLORS,expectedProgress);
for(const theme of THEME_NAMES)assert.deepEqual(progressColors(theme),expectedProgress[theme]);
assert.throws(()=>progressColors('unknown'));
const exported=JSON.parse(execFileSync(process.execPath,['scripts/export-visual-standard.mjs'],{encoding:'utf8'}));
assert.deepEqual(exported.progress.colors,expectedProgress);
assert.equal(CAPTION_BACKING_OPACITY,.67);
assert.equal(exported.caption.backingOpacity,.67);
assert.equal(exported.caption.background,'rgba(11,16,24,.67)');
assert.deepEqual(exported.visualFinish,VISUAL_FINISH);
assert.deepEqual(supportingTextSvg('#117A7A'),{stroke:'#117A7A',strokeWidth:2,paintOrder:'stroke fill'});
assert.equal(supportingTextCss('#117A7A').WebkitTextStroke,'2px #117A7A');
assert.equal(VISUAL_FINISH.majorFigureOutlinePx,0);
assert.equal(VISUAL_FINISH.rasterGuideSupersampling,3);
const motion=readFileSync('src/motion-system.jsx','utf8');
assert.match(motion,/const \{fill:activeColor,track\}=progressColors\(themeName\)/);
assert.doesNotMatch(motion,/#3B464F|#D9D4CF|rgba\(11,16,24,0\.24\)/);
assert.equal(CAPTION_RADIUS,24);
assert.equal(CAPTION_FONT_WEIGHT,600);
assert.equal(CAPTION_INK,BRAND.ivory);
assert.equal(CAPTION_ACTIVE,BRAND.primary);
const expectedActive={ivory:'#FF7018',midnight:'#E8752E',saffron:'#E8752E'};
assert.deepEqual(CAPTION_ACTIVE_BY_THEME,expectedActive);
assert.deepEqual(exported.caption.activeByTheme,expectedActive);
assert.equal(exported.caption.active,BRAND.primary);
for(const theme of THEME_NAMES)assert.equal(captionActiveInk(theme),expectedActive[theme]);
assert.equal(captionActiveInk('unknown'),BRAND.primary);
assert.equal(getTheme('ivory').text,BRAND.graphite);
assert.equal(getTheme('midnight').text,BRAND.ivory);
assert.equal(getTheme('saffron').text,BRAND.charcoal);
const captions=readFileSync('src/aligned-captions.jsx','utf8');
assert.match(captions,/fontFamily:BODY_FONT/);
assert.match(captions,/fontWeight:CAPTION_FONT_WEIGHT/);
assert.match(captions,/const ink = CAPTION_INK/);
assert.match(captions,/const highlight = captionActiveInk\(theme\)/);
assert.doesNotMatch(captions,/opacity:entered/);
assert.equal(SHORTS_WIDTH,1080);
assert.equal(SHORTS_HEIGHT,1920);
assert.equal(SHORTS_FPS,60);
assert.equal(APPROVED_PROGRESS_GUTTER,84);
assert.equal(APPROVED_CONTENT_OFFSET_Y,64);
assert.equal(CAPTION_LAYOUT.top,1533);
assert.ok(CAPTION_LAYOUT.top+CAPTION_LAYOUT.height < SHORTS_HEIGHT-APPROVED_PROGRESS_BOTTOM-APPROVED_PROGRESS_HEIGHT);
const backingBottom=CAPTION_LAYOUT.top+(CAPTION_LAYOUT.height+CAPTION_LAYOUT.backingHeight)/2;
assert.ok(SHORTS_HEIGHT-APPROVED_PROGRESS_BOTTOM-APPROVED_PROGRESS_HEIGHT-backingBottom>=40);
const bounds=approvedProgressBounds();
assert.deepEqual(bounds,{left:84,right:84,width:912,center:540});
const files=[
  'previews/html/bharat-mode-motion-v6-mixed.html',
  'previews/html/bharat-mode-motion-v6-ivory.html',
  'previews/html/bharat-mode-motion-v6-dark.html',
];
for(const file of files){
  const source=readFileSync(file,'utf8');
  assert.match(source,/\.progress\{position:absolute;z-index:73;bottom:250px;left:84px;right:84px;/,
    'Centered 84px / 84px progress bar missing: '+file);
  assert.doesNotMatch(source,/\.progress\{[^}]*right:165px/,
    'Old asymmetric progress bar found in: '+file);
}
const v6=readFileSync('src/motion-v6.jsx','utf8');
assert.match(v6,/ApprovedShortsFrame/);
const shared=readFileSync('src/approved-shorts-template.jsx','utf8');
assert.match(shared,/left=\{APPROVED_PROGRESS_GUTTER\}/);
assert.match(shared,/right=\{APPROVED_PROGRESS_GUTTER\}/);
const legacy=readFileSync('src/short.jsx','utf8');
assert.match(legacy,/left=\{84\}\s*right=\{84\}/);
const production=readFileSync('src/production-short.jsx','utf8');
assert.match(production,/ApprovedShortsFrame/);assert.match(production,/AlignedNarrationCaptions/);assert.match(production,/top:230\+APPROVED_CONTENT_OFFSET_Y/);assert.match(production,/top:290\+APPROVED_CONTENT_OFFSET_Y/);assert.match(production,/translate\(0 \$\{APPROVED_CONTENT_OFFSET_Y\}\)/);
assert.ok(production.includes("l.type==='text'?supportingTextSvg(ink):{}"));
assert.ok(production.includes('...supportingTextCss(theme.text)'));
console.log('APPROVED: 1080x1920 template, centered 84px / 84px chapter progress, total 912px.');
console.log('Visual approval does not certify voice alignment or production render.');
