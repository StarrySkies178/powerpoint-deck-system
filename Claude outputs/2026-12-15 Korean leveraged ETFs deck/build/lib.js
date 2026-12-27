const path=require("path");const GEN="/home/claude/PP/Generators/";
const pptxgen=require("/opt/npm-tools/node_modules/pptxgenjs");
const G=require(GEN+"patterns.js"),P=require(GEN+"patterns_story.js"),H=G.HOUSE;
G.useStyle(JSON.parse(require("fs").readFileSync(__dirname+"/deck.profile.json","utf8")));
const pres=H.newDeck(pptxgen,"Buying the Dip, Shorting the Rally");
const C={band:"202C4E",navy:"10366C",mid:"63A4CC",light:"C1DBEB",tint:"DFECF5",panel:"F1F1F1",amber:"E8A000",red:"CC0000",text:"000000",grey:"585858",g2:"7E7E7E",off:"BEBEBE",white:"FFFFFF"};
const F="Arial",L=0.36,R=12.97,W=13.333;
const X=(s,t,x,y,w,h,o={})=>s.addText(t,{x,y,w,h,fontFace:F,fontSize:14,color:C.text,margin:0,valign:"top",align:"left",isTextBox:true,...o});
const rect=(s,x,y,w,h,fill,o={})=>s.addShape("rect",{x,y,w,h,fill:fill?{color:fill}:{type:"none"},line:{type:"none"},...o});
const line=(s,x,y,w,h,color=C.navy,width=1,o={})=>s.addShape("line",{x,y,w,h,line:{color,width,...o}});
// **bold** navy runs
const runs=(t,o={})=>String(t).split(/(\*\*[^*]+\*\*)/).filter(Boolean).map(p=>p.startsWith("**")?{text:p.slice(2,-2),options:{bold:true,color:C.navy,...o}}:{text:p,options:{...o}});
// numbered sub-headline: circle chip, navy bold sentence, rule (E-Cluster s4 to s7)
function sub(s,n,t,x,y,w,o={}){ s.addShape("ellipse",{x,y:y+0.03,w:0.31,h:0.31,fill:{color:C.band},line:{type:"none"}});
  X(s,String(n),x,y+0.03,0.31,0.31,{fontSize:13,bold:true,color:C.white,align:"center",valign:"middle"});
  const h=o.h||0.37; X(s,t,x+0.4,y,w-0.4,h,{fontSize:o.pt||15,bold:true,color:C.navy,valign:"middle"});
  line(s,x+0.4,y+h+0.03,w-0.4,0,C.navy,1.5); return y+h+0.1; }
// exhibit heading: what it shows, then the unit in italics (E-Cluster s4)
const unit=(s,t,u,x,y,w,o={})=>X(s,[{text:t,options:{breakLine:true}},{text:u,options:{italic:true,color:C.grey}}],x,y,w,0.42,{fontSize:12,...o});
// bullets: one box, real bullets
function bul(s,items,x,y,w,h,o={}){ const a=[]; items.forEach((t,i)=>{const r=runs(t,{}); r.forEach((q,j)=>{ if(j===0) q.options={...q.options,bullet:{indent:13}}; if(j===r.length-1&&i<items.length-1) q.options={...q.options,breakLine:true}; a.push(q);}); });
  X(s,a,x,y,w,h,{fontSize:14,paraSpaceAfter:o.gap??6,valign:"middle",...o}); }
const grey=(s,items,x,y,w,h,o={})=>{rect(s,x,y,w,h,C.panel); bul(s,items,x+0.15,y+0.06,w-0.3,h-0.12,o);};
// icon points in a grey strip with thin dividers (E-Cluster s4 panel 3)
function points(s,items,x,y,w,h,o={}){ rect(s,x,y,w,h,C.panel); const n=items.length,cw=w/n; items.forEach((it,i)=>{const cx=x+i*cw; if(i) line(s,cx,y+0.14,0,h-0.28,C.off,0.75);
   G.icon(s,it.icon,cx+0.16,y+0.1,0.36,{color:C.navy}); X(s,it.label,cx+0.62,y+0.09,cw-0.75,0.36,{bold:true,fontSize:14,valign:"middle"});
   X(s,runs(it.text),cx+0.62,y+0.46,cw-0.72,h-0.5,{fontSize:o.pt||13}); }); }
const bar=(s,t,x,y,w,h)=>{rect(s,x,y,w,h,C.band); X(s,t,x+0.2,y,w-0.4,h,{fontSize:15,bold:true,color:C.white,align:"center",valign:"middle"});};
const ring=(s,cx,cy,w=0.75,h=0.36)=>s.addShape("ellipse",{x:cx-w/2,y:cy-h/2,w,h,fill:{type:"none"},line:{color:C.red,width:1.75}});
const chart=(s,type,data,x,y,w,h,o={})=>s.addChart(type,data,{x,y,w,h,showLegend:false,showTitle:false,catAxisLabelFontFace:F,catAxisLabelFontSize:12,catAxisLabelColor:C.text,valAxisHidden:true,valAxisLineShow:false,valGridLine:{style:"none"},catGridLine:{style:"none"},showValue:true,dataLabelFontFace:F,dataLabelFontSize:12,dataLabelColor:C.text,dataLabelPosition:"outEnd",barGapWidthPct:55,...o});
const legend=(s,items,x,y,o={})=>{let cx=x; items.forEach(([c,t,w])=>{rect(s,cx,y+0.06,0.22,0.14,c); X(s,t,cx+0.3,y,w,0.26,{fontSize:12,valign:"middle"}); cx+=w+0.45;});};
const SECT=["Question","Data and method","Results","Conclusion"];
function slide(sec,topic,title,source,notes,extra){ const s=pres.addSlide({masterName:H.LAYOUT.titleOnly});
  const items=SECT.map((t,i)=>i===sec&&topic?t+": "+topic:t);
  G.frame(pres,s,{title,crumb:sec==null?undefined:{items,current:sec},source}); if(notes) s.addNotes(notes); return s; }
module.exports={pres,G,P,H,C,F,L,R,W,X,rect,line,runs,sub,unit,bul,grey,points,bar,ring,chart,legend,slide,SECT};
