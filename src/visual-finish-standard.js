// Canonical, prospective video polish approved from BM-016.
export const VISUAL_FINISH=Object.freeze({
  supportingTextEdgePx:1,
  rasterGuideSupersampling:3,
  trainMotionSubpixel:true,
  majorFigureOutlinePx:0,
});
export const supportingTextSvg=ink=>({stroke:ink,strokeWidth:VISUAL_FINISH.supportingTextEdgePx*2,paintOrder:'stroke fill'});
export const supportingTextCss=ink=>({WebkitTextStroke:(VISUAL_FINISH.supportingTextEdgePx*2)+'px '+ink,paintOrder:'stroke fill'});
