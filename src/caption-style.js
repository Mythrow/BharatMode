// Owner correction 30 Nov 2026: one caption palette for every scene theme.
// Pure alpha backing: no sampled backdrop, blur, shadow, or colored tint.
import {BRAND as B} from './brand.js';
export const CAPTION_RADIUS=24;
export const CAPTION_FONT_WEIGHT=600;
export const CAPTION_INK=B.ivory;
export const CAPTION_ACTIVE=B.primary;
export const CAPTION_BACKING_OPACITY=.67;
export const captionBacking=()=> 'rgba(11,16,24,'+String(CAPTION_BACKING_OPACITY).slice(1)+')';
export const captionSurfaceStyle=theme=>({borderRadius:CAPTION_RADIUS,background:captionBacking(theme),boxShadow:'none',backdropFilter:'none'});
export const captionInkStyle=Object.freeze({textShadow:'none'});
