/** Shared production caption layer; final acoustic alignment is mandatory. */
import React from 'react';
import {captionSurfaceStyle,captionInkStyle,CAPTION_INK,captionActiveInk,CAPTION_FONT_WEIGHT} from './caption-style.js';
import {BODY_FONT} from './fonts.js';
import {CAPTION_LAYOUT as C} from './visual-roles.js';
import {layoutCaption} from './caption-layout.js';
import {groupAlignedWords, visibleAlignedCaption} from './aligned-caption-timing.js';

const clamp=value=>Math.max(0,Math.min(1,value));
export function AlignedNarrationCaptions({alignment,timeSec,theme='ivory'}) {
  const visible=visibleAlignedCaption(groupAlignedWords(alignment),timeSec);
  if(!visible||!visible.visibleWords.length)return null;
  const ink = CAPTION_INK;
  const highlight = captionActiveInk(theme);
  const ctx=document.createElement('canvas').getContext('2d');
  if(!ctx)throw Error('Caption font measurement unavailable');
  const measure=(text,size)=>{
    ctx.font=CAPTION_FONT_WEIGHT+' '+size+'px "'+BODY_FONT+'"';
    const m=ctx.measureText(text);
    return {advance:m.width,left:m.actualBoundingBoxLeft,right:m.actualBoundingBoxRight};
  };
  const l=layoutCaption(visible.words,visible.visibleWords,measure);
  return <div style={{position:'absolute',zIndex:60,top:C.top,left:C.gutter,right:C.gutter,
    height:C.height,display:'flex',justifyContent:'center',alignItems:'center',pointerEvents:'none'}}>
    <div style={{width:l.width,height:C.backingHeight,...captionSurfaceStyle(theme)}}>
      <svg width={l.width} height={C.backingHeight} style={{display:'block',fontFamily:BODY_FONT,fontWeight:CAPTION_FONT_WEIGHT,fontSynthesis:'none',...captionInkStyle}}>
        {l.runs.map((w,i)=><text key={w.start+'-'+i} x={w.x} y={l.baseline} fontSize={w.size} fill={w.isActive?highlight:ink} opacity={clamp(w.ageSeconds/.08)}>{w.text}</text>)}
      </svg>
    </div>
  </div>;
}
