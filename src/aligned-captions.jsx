/**
 * Approved V6 positioned caption overlay driven by *measured word timestamps*.
 * Use as <ApprovedShortsFrame caption={<AlignedNarrationCaptions ... />} />.
 * This is deliberately separate from the immutable approved V6 template.
 */
import React from 'react';
import {captionSurfaceStyle,captionInkStyle,CAPTION_INK,CAPTION_ACTIVE,CAPTION_FONT_WEIGHT} from './caption-style.js';
import {BODY_FONT} from './fonts.js';
import {groupAlignedWords, visibleAlignedCaption} from './aligned-caption-timing.js';

const clamp = value => Math.max(0,Math.min(1,value));
export function AlignedNarrationCaptions({alignment,timeSec,theme='ivory'}) {
  const groups = groupAlignedWords(alignment);
  const visible = visibleAlignedCaption(groups,timeSec);
  if (!visible || !visible.visibleWords.length) return null;
  const ink = CAPTION_INK;
  const highlight = CAPTION_ACTIVE;
  const length = visible.words.reduce((s,w)=>s+w.text.length,0);
  const size = Math.max(30,Math.min(57,Math.floor(730/(Math.max(1,length)*.68+visible.words.length*.25))));
  return <div style={{position:'absolute',zIndex:60,top:1469,left:140,right:140,
    height:175,display:'flex',justifyContent:'center',alignItems:'center',pointerEvents:'none'}}>
    <div style={{display:'inline-flex',justifyContent:'center',alignItems:'center',
      width:'max-content',maxWidth:'100%',minHeight:112,boxSizing:'border-box',
      padding:'18px 24px',...captionSurfaceStyle(theme),
      gap:10,whiteSpace:'nowrap'}}>
      {visible.visibleWords.map((w,i)=>{
        // Owner-approved 0.2s word pop: 60% → 112% → 100%, never shifts caption box.
        const x=clamp(w.ageSeconds/.20);
        const scale = x<.55 ? .60+(.52*x/.55) : 1.12-(.12*(x-.55)/.45);
        return <span key={`${w.start}-${i}`} style={{fontFamily:BODY_FONT,
          fontSize:size,fontWeight:CAPTION_FONT_WEIGHT,lineHeight:1.25,whiteSpace:'nowrap',
          color:w.isActive?highlight:ink,
          opacity:clamp(w.ageSeconds/.08),
          ...captionInkStyle,
          transform:`scale(${scale})`,transformOrigin:'center 65%'}}>{w.text}</span>;
      })}
    </div>
  </div>;
}