import fs from 'node:fs';
import crypto from 'node:crypto';
import {groupAlignedWords,validateAlignedWords} from '../repo/src/aligned-caption-timing.js';
const base=new URL('../',import.meta.url);
const p=(s)=>new URL(s,base);
const load=s=>JSON.parse(fs.readFileSync(p(s),'utf8'));
const sha=s=>crypto.createHash('sha256').update(fs.readFileSync(p(s))).digest('hex');
const text=load('repo/production/source/BM-013/script-v1.json');
const board=load('repo/production/source/BM-013/storyboard-v1/manifest.json');
if(!text.scriptApproved||!board.ownerApproved||sha('repo/production/source/BM-013/script-v1.json')!==board.approvedScriptSha256)throw Error('Unapproved or changed script/storyboard');
const format={'forty-four and a half million':'44.5 million','twenty-five million':'25 million','forty-five million':'45 million','twenty twenty-six':'2026','terminal two':'Terminal 2','december second':'2 December','l and t':'L&T'};
const cueSpec=[{}, {build:'expand'}, {baseline:'twenty-five million',duct:'building services',data:'airport systems'},{taxi:'apron'},{target:'forty-five million'},{actual:'forty-four and a half million'}];
const norm=s=>s.toLowerCase().replace(/[.,;:!?]$/g,'');
let startFrame=0,count=0;
const scenes=text.scenes.map(({scene,narration},i)=>{
 const n='scene-'+String(scene).padStart(2,'0'),a=load('narration/'+n+'.alignment.json');
 const wavSha=sha('narration/'+n+'.wav');
 if(a.transcript!==narration||a.audio.sha256!==wavSha)throw Error(n+' canonical transcript/hash mismatch');
 const raw=validateAlignedWords(a);count+=raw.length;
 if(raw.at(-1).end>a.audio.durationSeconds)throw Error('End outside WAV');
 const display=[];
 for(let j=0;j<raw.length;){
  let did=false;
  for(const [key,value] of Object.entries(format)){
   const length=key.split(' ').length;
   const trial=raw.slice(j,j+length);
   if(trial.map(w=>norm(w.text)).join(' ')===key){
    const end=trial.at(-1);const punctuation=end.text.match(/[.,;:!?]$/)?.[0]??'';
    display.push({text:value+punctuation,start:trial[0].start,end:end.end,acousticTokens:trial.map(w=>w.text)});j+=length;did=true;break;
   }
  }
  if(!did){display.push({...raw[j++],acousticTokens:[]});}
 }
 const groups=groupAlignedWords({...a,words:display,qa:{...a.qa,alignedWords:display.length}});
 const cues={};for(const[key,word] of Object.entries(cueSpec[i])){
  const parts=word.split(' ');const k=raw.findIndex((r,j)=>raw.slice(j,j+parts.length).map(w=>norm(w.text)).join(' ')===word);if(k<0)throw Error('Missing cue '+word);
  cues[key]={phrase:word,acoustic:raw[k].start,visual:Math.max(0,raw[k].start-.35)};
 }
 const speechFrames=Math.ceil(60*a.audio.durationSeconds-1e-8);const o={scene,startFrame,speechFrames,wavSeconds:a.audio.durationSeconds,wavSha,raw,groups,cues};startFrame+=speechFrames;return o;
});
if(count!==110)throw Error('Expected 110 verified acoustic words');
const fadeFrames=48,silentHoldFrames=60;
fs.writeFileSync(p('out/timeline.json'),JSON.stringify({fps:60,scenes,rawAlignedWords:count,narrationEndFrame:startFrame,fadeFrames,silentHoldFrames,frames:startFrame+fadeFrames+silentHoldFrames},null,2)+'\n');
console.log(scenes.map(s=>[s.scene,s.startFrame,s.speechFrames,s.cues]),startFrame+fadeFrames+silentHoldFrames);
