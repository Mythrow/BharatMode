// Owner approval 4 Dec 2026: vivid active ink on ivory only; shared backing across themes.
// Pure alpha backing: no sampled backdrop, blur, shadow, or colored tint.
import {BRAND as B} from './brand.js';
export const CAPTION_RADIUS=24;
export const CAPTION_FONT_WEIGHT=600;
export const CAPTION_INK=B.ivory;
export const CAPTION_ACTIVE=B.primary;
export const CAPTION_ACTIVE_BY_THEME=Object.freeze({ivory:'#FF7018',midnight:CAPTION_ACTIVE,saffron:CAPTION_ACTIVE});
export const captionActiveInk=theme=>Object.hasOwn(CAPTION_ACTIVE_BY_THEME,theme)?CAPTION_ACTIVE_BY_THEME[theme]:CAPTION_ACTIVE;
export const CAPTION_BACKING_OPACITY=.67;
export const captionBacking=()=> 'rgba(11,16,24,'+String(CAPTION_BACKING_OPACITY).slice(1)+')';
export const captionSurfaceStyle=theme=>({borderRadius:CAPTION_RADIUS,background:captionBacking(theme),boxShadow:'none',backdropFilter:'none'});
export const captionInkStyle=Object.freeze({textShadow:'none'});
