// Renderer-independent word layout; measure() must return actual glyph metrics in px.
import {CAPTION_LAYOUT as C} from './visual-roles.js';
export function captionPop(age){
 const x=Math.max(0,Math.min(1,age/C.popSeconds));
 return x<.55?C.popStart+(C.popPeak-C.popStart)*x/.55:C.popPeak-(C.popPeak-C.popSettle)*(x-.55)/.45;
}
export function layoutCaption(words,visible,measure,available=800){
 const run=(items,size,scaleFor)=>{
  const space=measure(' ',size).advance;let x=0,left=Infinity,right=-Infinity;
  const runs=items.map((w,i)=>{
   const px=size*scaleFor(w),m=measure(w.text,px);
   const r={...w,x,size:px};left=Math.min(left,x-m.left);right=Math.max(right,x+m.right);
   x+=m.advance+(i<items.length-1?space:0);return r;
  });
  return {runs,left,right,width:right-left};
 };
 let size=C.maxSize;
 while(size>=C.minSize&&run(words,size,()=>C.popPeak).width+2*C.paddingX+4>available)size--;
 if(size<C.minSize)throw Error('Caption phrase cannot fit safely; regroup words without changing timing');
 const r=run(visible,size,w=>captionPop(w.ageSeconds));
 const width=Math.ceil(r.width)+2*C.paddingX+4;
 if(width>available)throw Error('Caption exceeds safe width');
 return {size,width,baseline:C.backingHeight/2+size*.34,runs:r.runs.map(w=>({...w,x:w.x+(width-r.width)/2-r.left}))};
}
