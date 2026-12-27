const GEN="/home/claude/PP/Generators/",fs=require("fs");
const pptxgen=require("/opt/npm-tools/node_modules/pptxgenjs");
const G=require(GEN+"patterns.js"),H=G.HOUSE; G.useStyle(JSON.parse(fs.readFileSync(__dirname+"/deck.profile.json","utf8")));
const pres=H.newDeck(pptxgen,"Buying the Dip, Shorting the Rally");
const C={red:"CD2E3A",dred:"8E1B25",blue:"0047A0",mid:"2F6DB5",navy:"12284C",pink:"FBE4E6",rose:"F3A8AE",ice:"DCE6F3",sky:"8FB0DA",panel:"F2F2F2",line:"C9C9C9",g:"8A8A8A",dg:"4A4A4A",text:"1A1A1A",white:"FFFFFF",black:"121216"};
const F="Arial",W=13.333,HH=7.5,L=0.45,R=12.88,PH="/mnt/user-data/uploads/Powerpoint/Objects/Visual/photos/";
const X=(s,t,x,y,w,h,o={})=>s.addText(t,{x,y,w,h,fontFace:F,fontSize:14,color:C.text,margin:0,valign:"top",align:"left",isTextBox:true,...o});
const SH={type:"outer",color:"000000",opacity:0.28,blur:5,offset:2.5,angle:45};
const shape=(s,k,x,y,w,h,fill,o={})=>s.addShape(k,{x,y,w,h,fill:fill?{color:fill,transparency:o.tr||0}:{type:"none"},line:o.line||{type:"none"},...(o.shadow?{shadow:{...SH}}:{}),...(o.name?{objectName:o.name}:{}),...(o.rotate?{rotate:o.rotate}:{}),...(o.r!=null?{rectRadius:o.r}:{}),...(o.flipH?{flipH:true}:{}),...(o.flipV?{flipV:true}:{})});
const rect=(s,x,y,w,h,f,o)=>shape(s,"rect",x,y,w,h,f,o), circ=(s,cx,cy,d,f,o)=>shape(s,"ellipse",cx-d/2,cy-d/2,d,d,f,o);
const line=(s,x1,y1,x2,y2,color=C.g,width=1,o={})=>s.addShape("line",{x:Math.min(x1,x2),y:Math.min(y1,y2),w:Math.abs(x2-x1),h:Math.abs(y2-y1),flipV:(x2-x1)*(y2-y1)<0,line:{color,width,...o}});
const poly=(s,pts,fill,o={})=>{const xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]),x=Math.min(...xs),y=Math.min(...ys),w=Math.max(...xs)-x,h=Math.max(...ys)-y; s.addShape("custGeom",{x,y,w,h,points:[...pts.map((p,i)=>({x:p[0]-x,y:p[1]-y,...(i?{}:{moveTo:true})})),{close:true}],fill:fill?{color:fill,transparency:o.tr||0}:{type:"none"},line:o.line||{type:"none"},...(o.name?{objectName:o.name}:{})});};
const runs=(t,col=C.red)=>String(t).split(/(\*\*[^*]+\*\*)/).filter(Boolean).map(p=>p.startsWith("**")?{text:p.slice(2,-2),options:{bold:true,...(col?{color:col}:{})}}:{text:p,options:{}});
const bul=(s,items,x,y,w,h,o={})=>{const a=[];items.forEach((t,i)=>{const r=runs(t,o.key===undefined?C.red:o.key);r.forEach((q,j)=>{if(!j)q.options={...q.options,bullet:{indent:12}};if(j===r.length-1&&i<items.length-1)q.options={...q.options,breakLine:true};a.push(q);});});const {key,...p}=o;X(s,a,x,y,w,h,{paraSpaceAfter:5,...p});};
const icon=(s,n,x,y,z,color=C.red,width)=>G.icon(s,n,x,y,z,{color,...(width?{width}:{})});
// photo cropped by its frame, original pixels
const DIM={"yeouido-night-view":[5616,3744],"casino-dice-chips":[3008,2000],"roulette-wheel-detail":[3000,2093],"yeouido-han-river":[4912,3264],"calm-sea":[4080,3060],"rough-sea":[5829,3886],"bull-and-bear-frankfurt":[3008,2000],"semiconductor-wafer-dies":[4000,3000],"red-casino-die":[6240,4160]};
function photo(s,f,x,y,w,h,fx=0.5,fy=0.5,zoom=1,alt=""){const [pw,ph]=DIM[f],ar=pw/ph,br=w/h;let iw=ar>br?h*ar:w,ih=ar>br?h:w/ar;iw*=zoom;ih*=zoom;s.addImage({path:PH+f+".jpg",x,y,w:iw,h:ih,sizing:{type:"crop",x:(iw-w)*fx,y:(ih-h)*fy,w,h},altText:alt||f.replace(/-/g," ")});}
const chart=(s,type,data,x,y,w,h,o={})=>s.addChart(type,data,{x,y,w,h,showLegend:false,showTitle:false,catAxisLabelFontFace:F,catAxisLabelFontSize:12,catAxisLabelColor:C.text,valAxisHidden:true,valAxisLineShow:false,valGridLine:{style:"none"},catGridLine:{style:"none"},showValue:true,dataLabelFontFace:F,dataLabelFontSize:12,dataLabelColor:C.text,barGapWidthPct:55,...o});
const chip=(s,n,x,y,d=0.32,f=C.red)=>{rect(s,x,y,d,d,f);X(s,String(n),x,y,d,d,{fontSize:14,bold:true,color:C.white,align:"center",valign:"middle"});};
const head=(s,n,t,x,y,w,o={})=>{if(n!=null)chip(s,n,x,y+0.02);const dx=n!=null?0.42:0;X(s,t,x+dx,y,w-dx,0.36,{fontSize:15,bold:true,valign:"middle",...o});line(s,x,y+0.42,x+w,y+0.42,C.red,1.25);};
// content slide: lead-in word in red, black sentence, corner triangle with the section tag (TrueNorth 2021)
function slide(tag,title,foot,n){const s=pres.addSlide({masterName:H.LAYOUT.titleOnly});
  s.addText(title.split(/(\*\*[^*]+\*\*)/).filter(Boolean).map(p=>p.startsWith("**")?{text:p.slice(2,-2),options:{bold:true,color:C.red}}:{text:p,options:{}}),{placeholder:"title"});
  if(foot)X(s,foot,L,7.03,11.45,0.44,{fontSize:9,color:"6A6A6A"});
  if(tag){poly(s,[[W-0.95,0],[W,0],[W,0.95]],C.navy); X(s,tag,W-0.5,0.08,0.42,0.32,{fontSize:13,bold:true,color:C.white,align:"center",valign:"middle"});}
  s.addNotes(NOTES[n]); return s;}
function live(title,foot,n){const s=slide(null,title,null,n); if(foot)X(s,foot,L,7.0,11.5,0.46,{fontSize:10,color:"5F5F5F"}); return s;}
const NOTES=JSON.parse(fs.readFileSync(__dirname+"/notes.json","utf8"));
const blank=(n)=>{const notes=NOTES[n];const s=pres.addSlide({masterName:H.LAYOUT.blank}); if(notes)s.addNotes(notes); return s;};
module.exports={pres,G,H,C,F,W,HH,L,R,X,shape,rect,circ,line,poly,runs,bul,icon,photo,chart,chip,head,slide,live,blank,SH};
