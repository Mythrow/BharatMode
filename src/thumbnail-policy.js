// Current source-based cover policy. Brand colors and type roles are imported, not copied.
import {BRAND,THEME_NAMES,THEMES} from './brand.js';
import {SHORTS_WIDTH,SHORTS_HEIGHT} from './approved-layout.js';
export const THUMBNAIL_LAYOUT=Object.freeze({width:SHORTS_WIDTH,height:SHORTS_HEIGHT,defaultTheme:'midnight',gutter:72,avatarSize:138,headerTop:84,pillHeight:65,contentTop:260,contentBottom:1580,dividerWidth:280});
const require=(ok,msg)=>{if(!ok)throw Error(msg)};
const nonempty=x=>typeof x==='string'&&x.trim().length>0;
function validateAsset(a){
 require(a&&typeof a.path==='string'&&/^[a-zA-Z0-9_./-]+\.(svg|png|webp|jpe?g)$/i.test(a.path)&&!a.path.startsWith('/')&&!a.path.split('/').some(x=>x==='..'||x==='.'||!x),'Cover artwork must be a local image asset');
 require(/^[a-f0-9]{64}$/.test(a.sha256||'')&&nonempty(a.provenance)&&nonempty(a.rights),'Cover asset hash, provenance and rights evidence required');
 require(a.aiGenerated!==true||nonempty(a.ownerAuthorization),'AI-generated cover art requires explicit task-specific owner authorization');
 return a;
}
export function coverTheme(name=THUMBNAIL_LAYOUT.defaultTheme){
 require(THEME_NAMES.includes(name),'Unknown thumbnail theme');
 const t=THEMES[name];
 return {...t,stat:name==='saffron'?BRAND.charcoal:BRAND.primary,pillBg:name==='midnight'?BRAND.ivory:BRAND.charcoal,pillInk:name==='midnight'?BRAND.charcoal:BRAND.ivory};
}
export function validateCover(cover){
 require(cover&&nonempty(cover.headline)&&nonempty(cover.topic),'Cover headline and topic required');
 const theme=cover.theme??THUMBNAIL_LAYOUT.defaultTheme;
 require(theme===THUMBNAIL_LAYOUT.defaultTheme||nonempty(cover.themeReason),'Explain non-dark cover theme selection');
 const colors=coverTheme(theme);
 const stats=cover.stats??[];
 require(Array.isArray(stats)&&stats.length<=2,'At most two supporting figures in standard cover');
 for(const s of stats)require(s&&nonempty(s.value)&&typeof(s.label??'')==='string'&&nonempty(s.evidence),'Cover statistic and factual evidence required');
 require(new Set(stats.map(s=>s.value.trim().toLowerCase())).size===stats.length,'Repeated cover figure');
 if(cover.art)validateAsset(cover.art);
 if(cover.backgroundArt)validateAsset(cover.backgroundArt);
 require(cover.art||nonempty(cover.layoutReason),'Subject artwork or typography-led layout rationale required');
 return {...cover,theme,colors,stats};
}
