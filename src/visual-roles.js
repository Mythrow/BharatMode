import {APPROVED_CONTENT_OFFSET_Y} from './approved-layout.js';
// Shared role and geometry tokens. Keep historical study values out of production.
export const FONT_ROLES=Object.freeze({headline:{family:'Sora',weight:800},statistic:{family:'Sora',weight:800},support:{family:'Manrope',weight:600},kicker:{family:'Manrope',weight:600},topic:{family:'Manrope',weight:500},caption:{family:'Manrope',weight:600}});
export const CAPTION_LAYOUT=Object.freeze({top:1469+APPROVED_CONTENT_OFFSET_Y,height:175,gutter:140,backingHeight:112,paddingX:24,maxSize:57,minSize:30,popSeconds:.2,popStart:.6,popPeak:1.12,popSettle:1});
