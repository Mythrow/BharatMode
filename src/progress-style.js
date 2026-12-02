// Existing owner-approved chapter colors, centralized 2 December 2026.
import {BRAND as B} from './brand.js';
export const PROGRESS_COLORS=Object.freeze({
  midnight:Object.freeze({fill:B.primary,track:'#3B464F'}),
  ivory:Object.freeze({fill:B.primary,track:'#D9D4CF'}),
  saffron:Object.freeze({fill:B.ivory,track:'rgba(11,16,24,0.24)'})
});
export function progressColors(theme){
  if(!Object.hasOwn(PROGRESS_COLORS,theme))throw new Error('Unknown progress theme: '+theme);
  return PROGRESS_COLORS[theme];
}
