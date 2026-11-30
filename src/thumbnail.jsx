// Current still, not the legacy thumbnail sample. Per-story assets remain editable.
import React,{useEffect,useState} from 'react';
import {AbsoluteFill,Img,staticFile,delayRender,continueRender,cancelRender} from 'remotion';
import {DISPLAY_FONT,BODY_FONT,verifyProductionFonts} from './fonts.js';
import {BrandAvatar} from './brand-assets.jsx';
import {BRAND} from './brand.js';
import {FONT_ROLES} from './visual-roles.js';
import {THUMBNAIL_LAYOUT as L,validateCover} from './thumbnail-policy.js';

function fit(text,family,weight,maxSize,minSize,width,maxLines=1){
 const ctx=document.createElement('canvas').getContext('2d');
 if(!ctx)throw Error('Cover text measurement unavailable');
 for(let size=maxSize;size>=minSize;size--){
  ctx.font=weight+' '+size+'px "'+family+'"';
  const lines=[];let line='';
  for(const word of text.trim().split(/\s+/)){
   const next=line?line+' '+word:word;
   if(ctx.measureText(next).width>width&&line){lines.push(line);line=word;}else line=next;
  }
  if(line)lines.push(line);
  if(lines.length<=maxLines&&lines.every(s=>ctx.measureText(s).width<=width))return {lines,size};
 }
 throw Error('Cover text does not fit safe lane: '+text);
}
function Cover({cover}){
 const c=validateCover(cover),t=c.colors,w=L.width-2*L.gutter;
 const topic=fit(c.topic.toUpperCase(),BODY_FONT,FONT_ROLES.topic.weight,28,21,w-L.avatarSize-110);
 const headline=fit(c.headline,DISPLAY_FONT,FONT_ROLES.headline.weight,112,70,w,3);
 const headHeight=Math.ceil(headline.lines.length*headline.size*1.12);
 const artTop=L.contentTop+headHeight+35;
 const footerHeight=c.stats.length===2?380:c.stats.length===1?185:0;
 const footerTop=L.contentBottom-footerHeight;
 if(c.art&&footerTop-artTop<320)throw Error('Insufficient subject artwork lane; author custom cover');
 return <AbsoluteFill style={{background:t.bg,color:t.text,fontFamily:BODY_FONT,fontSynthesis:'none',overflow:'hidden'}}>
  {c.backgroundArt&&<Img src={staticFile(c.backgroundArt.path)} style={{position:'absolute',inset:0,width:L.width,height:L.height,objectFit:'cover'}}/>}
  <div style={{position:'absolute',left:L.gutter,right:L.gutter,top:L.headerTop,height:L.avatarSize,display:'flex',alignItems:'center',justifyContent:'space-between'}}>
   <BrandAvatar size={L.avatarSize}/>
   <div style={{height:L.pillHeight,display:'flex',alignItems:'center',padding:'0 24px',borderRadius:L.pillHeight/2,background:t.pillBg,color:t.pillInk,fontSize:topic.size,fontWeight:FONT_ROLES.topic.weight,whiteSpace:'nowrap'}}>{topic.lines[0]}</div>
  </div>
  <div style={{position:'absolute',left:L.gutter,right:L.gutter,top:L.contentTop,fontFamily:DISPLAY_FONT,fontSize:headline.size,fontWeight:FONT_ROLES.headline.weight,lineHeight:1.12}}>{headline.lines.map((s,i)=><div key={i}>{s}</div>)}</div>
  {c.art&&<Img src={staticFile(c.art.path)} style={{position:'absolute',left:L.gutter,top:artTop,width:w,height:footerTop-artTop-20,objectFit:'contain'}}/>}
  {c.stats.length>0&&<div style={{position:'absolute',left:L.gutter,right:L.gutter,top:footerTop,bottom:L.height-L.contentBottom,display:'flex',flexDirection:'column',alignItems:'center',justifyContent:'space-evenly',textAlign:'center'}}>
   {c.stats.map((s,i)=>{
    const value=fit(s.value,DISPLAY_FONT,FONT_ROLES.statistic.weight,110,56,w);
    const label=s.label?fit(s.label,BODY_FONT,FONT_ROLES.support.weight,44,28,w,1):null;
    return <React.Fragment key={i}>
     {i>0&&<div style={{height:2,width:L.dividerWidth,background:t.text,opacity:.24,flexShrink:0}}/>}
     <div style={{fontFamily:DISPLAY_FONT,fontWeight:FONT_ROLES.statistic.weight,fontSize:value.size,lineHeight:1.05,color:t.stat}}>{value.lines[0]}</div>
     {label&&<div style={{fontFamily:BODY_FONT,fontWeight:FONT_ROLES.support.weight,fontSize:label.size,lineHeight:1.15}}>{label.lines[0]}</div>}
    </React.Fragment>;
   })}
  </div>}
 </AbsoluteFill>;
}
function CoverFontGate({cover}){
 const [handle]=useState(()=>delayRender('Verify approved cover font faces'));
 const [ready,setReady]=useState(false);
 useEffect(()=>{let active=true;verifyProductionFonts().then(()=>{if(active)setReady(true)}).catch(e=>{if(active)cancelRender(e)});return()=>{active=false}},[]);
 useEffect(()=>{if(ready)continueRender(handle)},[ready,handle]);
 return ready?<Cover cover={cover}/>:null;
}
export const BharatThumbnail=({cover})=>cover?<CoverFontGate cover={cover}/>:<AbsoluteFill style={{background:BRAND.charcoal,color:BRAND.ivory,justifyContent:'center',alignItems:'center'}}>Explicit cover props required — not a production cover</AbsoluteFill>;
