// Canonical renderer-neutral visual tokens. No duplicated palette or caption values.
import {BRAND,THEMES} from '../src/brand.js';
import * as layout from '../src/approved-layout.js';
import {CAPTION_RADIUS,CAPTION_FONT_WEIGHT,CAPTION_INK,CAPTION_ACTIVE,captionBacking} from '../src/caption-style.js';
import {FONT_ROLES,CAPTION_LAYOUT} from '../src/visual-roles.js';
import {PROGRESS_COLORS} from '../src/progress-style.js';
import {THUMBNAIL_LAYOUT} from '../src/thumbnail-policy.js';
console.log(JSON.stringify({thumbnail:THUMBNAIL_LAYOUT,brand:BRAND,themes:THEMES,fonts:FONT_ROLES,canvas:{width:layout.SHORTS_WIDTH,height:layout.SHORTS_HEIGHT,fps:layout.SHORTS_FPS},content:{offsetY:layout.APPROVED_CONTENT_OFFSET_Y},progress:{gutter:layout.APPROVED_PROGRESS_GUTTER,bottom:layout.APPROVED_PROGRESS_BOTTOM,height:layout.APPROVED_PROGRESS_HEIGHT,gap:layout.APPROVED_PROGRESS_GAP,colors:PROGRESS_COLORS},caption:{...CAPTION_LAYOUT,background:captionBacking(),radius:CAPTION_RADIUS,weight:CAPTION_FONT_WEIGHT,ink:CAPTION_INK,active:CAPTION_ACTIVE}},null,2));
