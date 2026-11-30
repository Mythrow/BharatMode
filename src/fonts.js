// Bharat Mode confirmed fonts. Do not commit font binaries.
import {loadFont as loadSora} from '@remotion/google-fonts/Sora';
import {loadFont as loadManrope} from '@remotion/google-fonts/Manrope';
const display=loadSora('normal',{weights:['400','600','700','800'],subsets:['latin']});
const reading=loadManrope('normal',{weights:['400','500','600','700','800'],subsets:['latin']});
export const DISPLAY_FONT=display.fontFamily;
export const BODY_FONT=reading.fontFamily;
export const waitForFonts=async()=>Promise.all([display.waitUntilDone(),reading.waitUntilDone()]);

// Production face preflight: wait for the registered faces, then reject a
// missing/failed face rather than trusting document.fonts.check (which can
// report success for a fallback). Per-glyph coverage remains a separate QA gate.
export async function verifyProductionFonts(){
 await waitForFonts();
 const faces=document.fonts;
 const checks=[[DISPLAY_FONT,800],[BODY_FONT,600],[BODY_FONT,500]];
 const normalize=s=>String(s).replace(/["']/g,'').trim();
 for(const [family,weight] of checks){
  const name=normalize(family);
  const loaded=await faces.load(weight+' 48px "'+name+'"','Bharat Mode 0123456789');
  const matches=loaded.some(face=>{
   const weights=String(face.weight).split(/\s+/).map(Number);
   return normalize(face.family)===name&&face.status==='loaded'&&
    (weights.length===1?weights[0]===weight:weights[0]<=weight&&weight<=weights[1]);
  });
  if(!matches)throw Error('Approved font face not loaded: '+name+' '+weight);
 }
}
