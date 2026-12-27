// Version 3: version 1's slides in the red template, with five slides from version 2
const V=require("./lib.js"),{pres,G,H}=V;
const BAR=pres.ChartType.bar,LN=pres.ChartType.line,fs=require("fs"),PH="/mnt/user-data/uploads/Powerpoint/Objects/Visual/photos/";
const SRC="Source: Naver Finance (2026); Samsung Asset Management (2026)",F="Arial",W=13.333,L=0.45,R=12.88;
const slide=V.slide,blank=V.blank;
{const {C,HH,X,rect,circ,line,poly,runs,icon,photo}=V; const mid={valign:"middle"},cen={align:"center",valign:"middle"},wh={color:C.white};
// 1 COVER: full-bleed photo, slanted translucent panel (Polaris 2019 s1, DoubleClick s1)
{const s=blank("Good morning. Our question is simple: when the Korean market falls several days in a row, do retail investors expect it to bounce, and are they right? We answer it with daily trading in Korea's 2x leveraged ETFs from 2016 to 2026.");
 photo(s,"yeouido-night-view",0,0,W,HH,0.35,1,1.04,"Yeouido at night across the Han River, Seoul");
 rect(s,0,0,W,HH,C.black,{tr:72});
 poly(s,[[0,3.55],[9.7,3.55],[8.3,6.5],[0,6.5]],C.red,{tr:14}); poly(s,[[9.9,3.55],[10.15,3.55],[8.75,6.5],[8.5,6.5]],C.white,{tr:15});
 X(s,"Buying the Dip,",0.6,3.8,8,0.75,{fontSize:44,bold:true,...wh,...mid}); X(s,"Shorting the Rally",0.6,4.5,8,0.75,{fontSize:44,bold:true,...wh,...mid});
 X(s,"Retail trading and market timing in Korean leveraged ETFs",0.6,5.38,7.9,0.4,{fontSize:18,...wh,...mid});
 X(s,"[Author names]  |  [Programme, University]  |  Behavioral Finance, December 2026",0.6,5.85,8,0.35,{fontSize:13,...wh,...mid});
 X(s,"Photo: Yeouido, Seoul, by Bryan Dorrough, CC BY 2.0 (cropped)",7.9,7.15,5,0.2,{fontSize:9,...wh,align:"right"});}

}
{const C={band:"CD2E3A",navy:"CD2E3A",ink:"12284C",mid:"EE7F87",light:"F3A8AE",tint:"FBE4E6",panel:"F2F2F2",amber:"0047A0",red:"CD2E3A",text:"1A1A1A",grey:"4A4A4A",g2:"8A8A8A",off:"C9C9C9",white:"FFFFFF"};
const X=(s,t,x,y,w,h,o={})=>s.addText(t,{x,y,w,h,fontFace:F,fontSize:14,color:C.text,margin:0,valign:"top",align:"left",isTextBox:true,...o});
const rect=(s,x,y,w,h,fill,o={})=>s.addShape("rect",{x,y,w,h,fill:fill?{color:fill}:{type:"none"},line:{type:"none"},...o});
const line=(s,x,y,w,h,color=C.navy,width=1,o={})=>s.addShape("line",{x,y,w,h,line:{color,width,...o}});
// **bold** navy runs
const runs=(t,o={})=>String(t).split(/(\*\*[^*]+\*\*)/).filter(Boolean).map(p=>p.startsWith("**")?{text:p.slice(2,-2),options:{bold:true,color:C.navy,...o}}:{text:p,options:{...o}});
// numbered sub-headline: circle chip, navy bold sentence, rule (E-Cluster s4 to s7)
function sub(s,n,t,x,y,w,o={}){ s.addShape("ellipse",{x,y:y+0.03,w:0.31,h:0.31,fill:{color:C.band},line:{type:"none"}});
  X(s,String(n),x,y+0.03,0.31,0.31,{fontSize:13,bold:true,color:C.white,align:"center",valign:"middle"});
  const h=o.h||0.37; X(s,t,x+0.4,y,w-0.4,h,{fontSize:o.pt||15,bold:true,color:C.ink,valign:"middle"});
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
// picture cropped by its frame at original pixels; fx,fy = focus 0..1
function photo(s,f,pw,ph,x,y,w,h,fx=0.5,fy=0.5,alt="",zoom=1){const ar=pw/ph,br=w/h;let iw=ar>br?h*ar:w,ih=ar>br?h:w/ar;iw*=zoom;ih*=zoom;
  s.addImage({path:PH+f,x,y,w:iw,h:ih,sizing:{type:"crop",x:(iw-w)*fx,y:(ih-h)*fy,w,h},altText:alt});}
// 2 EXECUTIVE SUMMARY (E-Cluster s2)
{const s=slide(null,"Executive summary","Korean retail investors bet on market reversals, but the bet earns no reliable timing advantage",SRC,
 "The answer first. Retail investors buy the bullish 2x ETF after falls and the inverse 2x ETF after rallies. The size of the same-day move explains most of this. The order of recent returns adds something on top, as the gambler's fallacy predicts, although part of that may be persistence. The funds do no better than usual afterwards. The same response appears in the new single-stock ETFs.");
 let y=1.45; const hd=(n,t,yy)=>{s.addShape("ellipse",{x:L,y:yy+0.02,w:0.33,h:0.33,fill:{color:C.band},line:{type:"none"}});X(s,String(n),L,yy+0.02,0.33,0.33,{fontSize:14,bold:true,color:C.white,align:"center",valign:"middle"});
   X(s,t,L+0.42,yy,2.4,0.37,{fontSize:16,bold:true,color:C.ink,valign:"middle"}); line(s,L+0.42,yy+0.4,2.2,0,C.navy,1.5);};
 hd(1,"Question",y);
 bul(s,["Do Korean retail investors use leveraged ETFs to bet on market reversals, does this reflect the **gambler's fallacy**, and does it pay?","Daily data for **2016 to 2026** cover a 2× KOSPI 200 ETF, its inverse 2× twin and the unleveraged fund"],3.3,y-0.02,R-3.3,0.95,{valign:"top"});
 const y2=2.5; hd(2,"Findings",y2);
 const rows=[["trending-down","Direction",["After four or more declines they are net buyers of the bullish fund, at **+3.92%** of volume","After four or more gains they are net sellers, at **−3.16%**. The inverse fund shows the mirror image"]],
  ["scale","Size and sequence",["The same-day move explains most of the trading: R² rises from 0.01 to **0.57**","With size fixed, one more day in the run still adds **0.79** points in the bullish fund"]],
  ["arrows-exchange","Leverage",["Each 1% of a fall draws **3.8 times** as much net buying in the 2× fund as in the ordinary fund","Most of that gap reflects heavier retail trading in the leveraged fund"]],
  ["clock","Timing",["After four or more declines the bullish fund returned **0.58%** over five days, exactly its usual return","The inverse fund did worse than usual after rallies"]]];
 const y0=2.98,rh=0.79,g=0.06; rect(s,0.78,y0-0.06,R-0.78,4*(rh+g)+0.06,C.panel);
 rows.forEach((r,i)=>{const yy=y0+i*(rh+g); rect(s,0.86,yy,2.3,rh,C.tint); G.icon(s,r[0],0.98,yy+0.2,0.38,{color:C.navy}); X(s,r[1],1.46,yy,1.66,rh,{bold:true,color:C.ink,valign:"middle",fontSize:14}); bul(s,r[2],3.3,yy,R-3.45,rh,{gap:3});});
 const y3=6.5; hd(3,"Conclusion",y3);
 bul(s,["The trading looks like a **belief in reversals**, not skill at predicting them, and it reappears in the 2026 single-stock leveraged ETFs"],3.3,y3-0.02,R-3.3,0.5,{});
}
// AGENDA (E-Cluster s3)
{const s=blank("Three parts. First the bet: why 2026 makes the question urgent, and what theory predicts. Then the evidence, one question at a time. Then the verdict, and what we cannot see."); photo(s,"kospi-board.jpg",1920,1080,0,0,8.4,7.5,0.49,0.0,"Market board in a Korean dealing room showing KOSDAQ and KOSPI");
 s.addShape("rect",{x:0,y:0,w:8.4,h:7.5,fill:{color:"0A1730"},line:{type:"none"},objectName:"FADE"}); V.poly(s,[[7.0,0],[W,0],[W,7.5],[8.3,7.5]],C.white); V.poly(s,[[6.86,0],[7.0,0],[8.3,7.5],[8.16,7.5]],C.navy);
 X(s,"Agenda",8.75,0.7,4,0.6,{fontSize:32,bold:true,color:C.ink,valign:"middle"}); line(s,8.75,1.4,R-8.75,0,C.navy,1.5);
 const it=[["1","The bet",["Retail flows in six sessions of 2026","Three ways to read a falling market"]],["2","The evidence",["Data and method","Length, size and volatility","Sequence of returns","Leverage, timing and single stocks"]],["3","The verdict",["Which investor fits the evidence","What we can and cannot see"]]];
 let y=1.68; it.forEach(([n,h,ss])=>{X(s,n,8.75,y,0.55,0.6,{fontSize:36,bold:true,color:C.navy,valign:"middle"}); X(s,h,9.4,y,3.4,0.6,{fontSize:20,bold:true,color:C.ink,valign:"middle"}); y+=0.64; X(s,ss.map((t,i)=>({text:t,options:{breakLine:i<ss.length-1}})),9.4,y,3.5,ss.length*0.3,{fontSize:14,color:C.grey,paraSpaceAfter:4}); y+=ss.length*0.3+0.3;});
 X(s,"Appendix",9.4,y,3.4,0.4,{fontSize:16,bold:true,color:C.g2,valign:"middle"});
 X(s,"Archive photo: KBS (bada.kbs.co.kr), KOGL Type 1 (cropped)",0.3,7.15,6,0.2,{fontSize:9,color:C.white});}
}
{const {C,HH,X,rect,circ,line,poly,runs,icon,photo}=V; const mid={valign:"middle"},cen={align:"center",valign:"middle"},wh={color:C.white};
// dividers: giant numeral, sections (Old Driver s3, Neptune s4)
{const s=blank("First, why this question matters now, and what behavioural theory predicts."); s.background={color:"131317"}; photo(s,"casino-dice-chips",3.1,0,W-3.1,HH,0,0.5,1.02,"Two red dice on black"); poly(s,[[0,0],[5.9,0],[3.4,7.5],[0,7.5]],"131317"); poly(s,[[6.02,0],[6.12,0],[3.62,7.5],[3.52,7.5]],C.red);
 X(s,"1",0.6,1.3,2.2,3.2,{fontSize:230,bold:true,color:C.red,...mid}); X(s,"The bet",0.7,4.5,3.4,0.8,{fontSize:38,bold:true,...wh,...mid}); X(s,[{text:"Six sessions of 2026",options:{breakLine:true}},{text:"Three ways to read a fall"}],0.7,5.35,3.3,0.9,{fontSize:15,color:"D9D9D9",paraSpaceAfter:4}); X(s,"Photo: Jonathan Petersson, CC0",9.9,7.15,3,0.2,{fontSize:9,color:C.g,align:"right"});}

}
{const C={band:"CD2E3A",navy:"CD2E3A",ink:"12284C",mid:"EE7F87",light:"F3A8AE",tint:"FBE4E6",panel:"F2F2F2",amber:"0047A0",red:"CD2E3A",text:"1A1A1A",grey:"4A4A4A",g2:"8A8A8A",off:"C9C9C9",white:"FFFFFF"};
const X=(s,t,x,y,w,h,o={})=>s.addText(t,{x,y,w,h,fontFace:F,fontSize:14,color:C.text,margin:0,valign:"top",align:"left",isTextBox:true,...o});
const rect=(s,x,y,w,h,fill,o={})=>s.addShape("rect",{x,y,w,h,fill:fill?{color:fill}:{type:"none"},line:{type:"none"},...o});
const line=(s,x,y,w,h,color=C.navy,width=1,o={})=>s.addShape("line",{x,y,w,h,line:{color,width,...o}});
// **bold** navy runs
const runs=(t,o={})=>String(t).split(/(\*\*[^*]+\*\*)/).filter(Boolean).map(p=>p.startsWith("**")?{text:p.slice(2,-2),options:{bold:true,color:C.navy,...o}}:{text:p,options:{...o}});
// numbered sub-headline: circle chip, navy bold sentence, rule (E-Cluster s4 to s7)
function sub(s,n,t,x,y,w,o={}){ s.addShape("ellipse",{x,y:y+0.03,w:0.31,h:0.31,fill:{color:C.band},line:{type:"none"}});
  X(s,String(n),x,y+0.03,0.31,0.31,{fontSize:13,bold:true,color:C.white,align:"center",valign:"middle"});
  const h=o.h||0.37; X(s,t,x+0.4,y,w-0.4,h,{fontSize:o.pt||15,bold:true,color:C.ink,valign:"middle"});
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
// picture cropped by its frame at original pixels; fx,fy = focus 0..1
function photo(s,f,pw,ph,x,y,w,h,fx=0.5,fy=0.5,alt="",zoom=1){const ar=pw/ph,br=w/h;let iw=ar>br?h*ar:w,ih=ar>br?h:w/ar;iw*=zoom;ih*=zoom;
  s.addImage({path:PH+f,x,y,w:iw,h:ih,sizing:{type:"crop",x:(iw-w)*fx,y:(ih-h)*fy,w,h},altText:alt});}
// 4 2026 FLOWS
{const s=slide("1a","The bet in 2026","in six headline sessions, retail investors traded against the market every time",
 "Note: context from press reports, not the study's sample tests. Sources: fnnews, Seoul Economic Daily and Herald Business, citing Koscom (listed in the references); Financial Services Commission (2026a)",
 "This slide is context from the press, not our sample tests. We picked six headline sessions. On each fall, retail investors bought the bullish fund and sold the inverse fund. On each rebound they did the reverse. At the same time far more people completed the mandatory course for leveraged products. The last strip shows why this matters: a 2x fund loses much more than the index in a swinging market.");
 const y=1.45,w1=7.75; let b=sub(s,1,"Retail flows turned against the market in all six sessions",L,y,w1);
 unit(s,"Retail net purchases on selected headline days","KRW billion",L+0.4,b,4.2); legend(s,[[C.navy,"KODEX Leverage (bullish 2×)",2.35]],5.1,b-0.03); legend(s,[[C.amber,"Inverse 2×",1.2]],5.1,b+0.21);
 const lab=["3 to 4 Mar","16 Jul","28 Jul","5 Mar","15 Jul","31 Jul"];
 chart(s,BAR,[{name:"KODEX Leverage",labels:lab,values:[886.6,197.4,294.1,-201.5,-302.7,-494.2]},{name:"KODEX 200 Futures Inverse 2X",labels:lab,values:[-415.5,-136.3,-144.6,90,115.3,371.5]}],L+0.75,b+0.45,w1-0.75,2.55,{barDir:"col",barGrouping:"clustered",chartColors:[C.navy,C.amber],catAxisLabelPos:"low",dataLabelFormatCode:"+#,##0;−#,##0",barGapWidthPct:45,valAxisMinVal:-620,valAxisMaxVal:1020});
 const ty=b+3.05,cw=(w1-0.75-0.16)/6; X(s,"KOSPI",L,ty,0.75,0.3,{fontSize:12,bold:true,valign:"middle"}); rect(s,L+0.83,ty,w1-0.83,0.3,C.panel);
 ["−18.4%","−6.4%","−10.8%","+9.6%","+6.2%","+17%"].forEach((t,i)=>X(s,t,L+0.83+i*cw,ty,cw,0.3,{fontSize:13,bold:true,align:"center",valign:"middle",color:i<3?C.amber:C.navy}));
 line(s,L+0.83+3*cw,b+0.5,0,2.85,C.g2,1,{dashType:"dash"}); 
 const x2=8.55,w2=R-x2; let b2=sub(s,2,"Course completions more than tripled",x2,y,w2);
 unit(s,"Completions of the leveraged-product course","Thousand investors",x2+0.4,b2,w2-0.4);
 const l2=["2024","2025","1 Jan to 21 May 2026"]; chart(s,BAR,[{name:"Completions, thousand",labels:l2,values:[119.5,205.4,682.7]}],x2+0.1,b2+0.45,w2-0.1,2.9,{barDir:"col",chartColors:[C.light,C.light,C.navy],dataLabelFormatCode:"#,##0",barGapWidthPct:60,valAxisMinVal:0,valAxisMaxVal:760});
 const y3=5.33; let b3=sub(s,3,"A 2× fund magnifies the swings these investors trade",L,y3,R-L);
 points(s,[{icon:"rotate-clockwise",label:"Daily reset",text:"A 30% gain, then a 30% loss, turns 100 into 91 in a 1× fund and **64 in a 2× fund**"},{icon:"alert-triangle",label:"One-day loss",text:"Korea's 30% daily price limit still allows a 2× fund to lose **up to 60%** in one session"},{icon:"cpu",label:"Single-stock funds",text:"ETFs on Samsung Electronics and SK hynix began trading on **27 May**"}],L+0.4,b3,R-L-0.4,7.03-b3);
}
}
{const {C,HH,X,rect,circ,line,poly,runs,icon,photo}=V; const mid={valign:"middle"},cen={align:"center",valign:"middle"},wh={color:C.white};
// 5 THEORY: split arrow (Bain s33) into three personas with quotes (Vaccine s5)
{const s=slide("1b","The theory","after a run of falls, three kinds of investor trade differently","Note: quotes are illustrative. Sources: Tversky and Kahneman (1971); Rabin and Vayanos (2010); Greenwood and Shleifer (2014)",
 "Imagine two markets that both fall 4 percent, one in a day and one over four days. The extrapolator sells in both. The size-only investor buys the same amount in both. Only someone prone to the gambler's fallacy buys more after the four-day fall, because a rebound feels overdue. That difference is our test. Keep these three characters in mind, they come back at the end.");
 rect(s,0.45,1.75,5.5,5.05,null,{name:"BAIN:split"});
 [[0.5,"One-day fall",[[0,0],[0.2,0],[0.45,0.62],[1.2,0.62]]],[2.05,"Four-day fall",[[0,0],[0.15,0],[0.4,0.15],[0.65,0.31],[0.9,0.46],[1.15,0.62]]]].forEach(([x,t,p])=>{X(s,t,x,1.42,1.4,0.26,{fontSize:12,bold:true,color:C.navy,...mid}); line(s,x,2.5,x+1.3,2.5,C.g,1); for(let i=1;i<p.length;i++) line(s,x+p[i-1][0],1.78+p[i-1][1],x+p[i][0],1.78+p[i][1],C.red,2.5);});
 X(s,[{text:"Our test",options:{bold:true,color:C.red,breakLine:true}},{text:"At the same size of fall, does a longer run draw more buying?"}],0.5,5.9,2.6,0.95,{fontSize:14});
 X(s,"The market falls",0.6,3.65,2.5,0.4,{fontSize:17,bold:true,...wh,...mid}); X(s,"4%",0.6,4.0,2.5,0.75,{fontSize:44,bold:true,...wh,...mid}); X(s,"in one day, or over four days in a row",0.6,4.72,2.3,0.5,{fontSize:13,...wh});
 const P=[["trending-down","The extrapolator","“It will keep falling.”","Sells","Sells",C.dg,1.45],["rotate-clockwise","The gambler","“Four falls in a row. A rebound is overdue.”","Buys","Buys more",C.red,3.3],["scale","The bargain hunter","“It is 4% cheaper either way.”","Buys","Buys the same",C.dg,5.15]];
 X(s,"One-day fall",10.2,1.3,1.25,0.28,{fontSize:12,italic:true,color:C.dg,...cen}); X(s,"Four-day fall",11.6,1.3,1.3,0.28,{fontSize:12,italic:true,color:C.dg,...cen});
 P.forEach((p,i)=>{const y=p[6]+0.13,hi=i===1,h=1.6; if(hi) rect(s,5.95,y-0.04,R-5.95,h+0.08,C.pink,{line:{color:C.red,width:1.75,dashType:"dash"}}); 
  circ(s,6.78,y+h/2,1.3,hi?C.red:C.white,{line:{color:hi?C.red:C.g,width:2},shadow:true}); icon(s,p[0],6.43,y+h/2-0.35,0.7,hi?C.white:C.dg,3);
  X(s,p[1],7.65,y+0.2,2.5,0.35,{fontSize:16,bold:true,color:hi?C.red:C.text,...mid}); X(s,p[2],7.65,y+0.58,2.4,0.85,{fontSize:14,italic:true,color:C.dg});
  [[p[3],10.2,1.25],[p[4],11.6,1.18]].forEach(([t,x,w],k)=>{const buy=t!=="Sells",strong=t==="Buys more"; rect(s,x,y+0.45,w,0.7,strong?C.red:buy?C.white:C.dg,{line:{color:buy?C.red:C.dg,width:1.5},shadow:strong}); X(s,t,x,y+0.45,w,0.7,{fontSize:14,bold:true,color:strong||!buy?C.white:C.red,...cen});});});
}
// 6 DIVIDER 2: photo left, slanted red panel right (Polaris 2019 s3)
{const s=blank("Now the evidence. We start with the data, then take the three questions in turn: length or size, leveraged or not, and does it pay."); photo(s,"roulette-wheel-detail",0,0,8.9,HH,0.8,0.5,1.0,"Spinning roulette wheel"); poly(s,[[6.6,0],[W,0],[W,7.5],[8.4,7.5]],C.dred,{name:"grad:redD"}); 
 X(s,"2",8.52,0.7,2,2.2,{fontSize:150,bold:true,...wh,...mid}); X(s,"The evidence",8.6,2.9,4.4,0.7,{fontSize:34,bold:true,...wh,...mid}); line(s,8.6,3.7,12.6,3.7,C.white,1.25);
 X(s,["Data and method","Length of the run","Size of the move","Recent volatility","Sequence of returns","Leverage","Market timing","Single-stock ETFs"].map((t,i,a)=>({text:t,options:{breakLine:i<a.length-1}})),8.6,3.88,4,3.1,{fontSize:15,...wh,paraSpaceAfter:5}); X(s,"Photo: Conor Ogle, CC BY 2.0 (cropped)",0.3,7.15,4,0.2,{fontSize:9,...wh});}

}
{const C={band:"CD2E3A",navy:"CD2E3A",ink:"12284C",mid:"EE7F87",light:"F3A8AE",tint:"FBE4E6",panel:"F2F2F2",amber:"0047A0",red:"CD2E3A",text:"1A1A1A",grey:"4A4A4A",g2:"8A8A8A",off:"C9C9C9",white:"FFFFFF"};
const X=(s,t,x,y,w,h,o={})=>s.addText(t,{x,y,w,h,fontFace:F,fontSize:14,color:C.text,margin:0,valign:"top",align:"left",isTextBox:true,...o});
const rect=(s,x,y,w,h,fill,o={})=>s.addShape("rect",{x,y,w,h,fill:fill?{color:fill}:{type:"none"},line:{type:"none"},...o});
const line=(s,x,y,w,h,color=C.navy,width=1,o={})=>s.addShape("line",{x,y,w,h,line:{color,width,...o}});
// **bold** navy runs
const runs=(t,o={})=>String(t).split(/(\*\*[^*]+\*\*)/).filter(Boolean).map(p=>p.startsWith("**")?{text:p.slice(2,-2),options:{bold:true,color:C.navy,...o}}:{text:p,options:{...o}});
// numbered sub-headline: circle chip, navy bold sentence, rule (E-Cluster s4 to s7)
function sub(s,n,t,x,y,w,o={}){ s.addShape("ellipse",{x,y:y+0.03,w:0.31,h:0.31,fill:{color:C.band},line:{type:"none"}});
  X(s,String(n),x,y+0.03,0.31,0.31,{fontSize:13,bold:true,color:C.white,align:"center",valign:"middle"});
  const h=o.h||0.37; X(s,t,x+0.4,y,w-0.4,h,{fontSize:o.pt||15,bold:true,color:C.ink,valign:"middle"});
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
// picture cropped by its frame at original pixels; fx,fy = focus 0..1
function photo(s,f,pw,ph,x,y,w,h,fx=0.5,fy=0.5,alt="",zoom=1){const ar=pw/ph,br=w/h;let iw=ar>br?h*ar:w,ih=ar>br?h:w/ar;iw*=zoom;ih*=zoom;
  s.addImage({path:PH+f,x,y,w:iw,h:ih,sizing:{type:"crop",x:(iw-w)*fx,y:(ih-h)*fy,w,h},altText:alt});}
// 6 DATA AND METHOD
{const s=slide("2a","Data and method","daily trading in three funds lets us separate the length of a run from its size",
 "Note: standard errors follow Newey and West (1987) with five lags, and Driscoll and Kraay (1998) when funds or stocks are pooled. "+SRC,
 "We use three funds from the same provider. Two are 2x funds that point in opposite directions, and the third is the ordinary fund. Our measure is shares bought minus shares sold by individuals, divided by the fund's total volume. We then add competing explanations one step at a time. If the length of the run still matters after size is controlled, that is the gambler's fallacy signature.");
 const y=1.45,w1=7.3; let b=sub(s,1,"Two 2× funds show both sides of a reversal trade",L,y,w1);
 const o=(t,k={})=>({text:t,options:{fontFace:F,fontSize:13,color:C.text,valign:"middle",...k}}),N={type:"none"},rl=(c,p)=>({type:"solid",color:c,pt:p});
 const hd=(t,a)=>o(t,{bold:true,color:C.ink,align:a||"left",border:[N,N,rl(C.navy,1.5),N]}); const ce=(t,k={})=>o(t,{border:[N,N,rl(C.off,0.75),N],...k});
 X(s,"All samples end on 14 December 2026",L+0.4,b,w1-0.4,0.24,{fontSize:12,italic:true,color:C.grey});
 s.addTable([[hd("Fund"),hd("Daily target"),hd("Sample start"),hd("Days","center")],
  [ce("KODEX Leverage (bullish 2×)",{bold:true}),ce("+2× KOSPI 200"),ce("5 Jan 2016"),ce("2,684",{align:"center"})],
  [ce("KODEX 200 Futures Inverse 2X",{bold:true}),ce("−2× KOSPI 200 futures"),ce("23 Sep 2016"),ce("2,508",{align:"center"})],
  [ce("KODEX 200 (ordinary fund)",{bold:true}),ce("1× KOSPI 200"),ce("5 Jan 2016"),ce("2,684",{align:"center"})]],{x:L+0.4,y:b+0.26,w:w1-0.4,colW:[2.9,2.0,1.2,0.8],rowH:[0.36,0.41,0.41,0.41],margin:[0.03,0.06,0.03,0.04]});
 const x2=8.05,w2=R-x2; let b2=sub(s,2,"Retail imbalance measures net buying",x2,y,w2);
 const fx=x2+0.4,fw=w2-0.4; rect(s,fx,b2+0.02,fw,0.62,C.tint); X(s,"Shares individuals buy − shares they sell",fx+0.05,b2+0.02,fw-0.1,0.62,{bold:true,color:C.ink,align:"center",valign:"middle"});
 line(s,fx,b2+0.74,fw,0,C.navy,2); rect(s,fx,b2+0.84,fw,0.45,C.tint); X(s,"Total daily share volume of the fund",fx+0.05,b2+0.84,fw-0.1,0.45,{bold:true,color:C.ink,align:"center",valign:"middle"});
 bul(s,["Positive values mean **net buying**, in % of volume","The market return is KODEX 200's price return"],fx,b2+1.36,fw,0.72,{fontSize:13,gap:3});
 const y3=3.98; let b3=sub(s,3,"Each step adds a competing explanation for the same trades",L,y3,R-L);
 const st=[["Run length","chart-bar","Imbalance on the number of days in a row the market fell (bullish fund) or rose (inverse fund), up to the day before. The average level may differ by year","Does demand rise with run **length**?"],
  ["Size of the move","scale","Adds how far the market moved over the run and its return on the trading day, with moves of up to 2% and beyond 2% estimated separately","Is length only a stand-in for **size**?"],
  ["All controls","adjustments","Adds the return over the previous five days, volatility over the previous ten, and the previous day's imbalance","Is it only **persistence** in trading?"]];
 const gx=L+0.4,gap=0.5,cw=(R-gx-2*gap)/3; rect(s,gx,b3,R-gx,7.03-b3,C.panel);
 st.forEach((r,i)=>{const cx=gx+i*(cw+gap); G.icon(s,r[1],cx+0.15,b3+0.12,0.38,{color:C.navy}); X(s,"Step "+(i+1)+": "+r[0],cx+0.65,b3+0.1,cw-0.7,0.42,{fontSize:15,bold:true,color:C.ink,valign:"middle"});
  X(s,r[2],cx+0.15,b3+0.6,cw-0.2,1.18,{fontSize:13}); rect(s,cx+0.15,b3+1.83,cw-0.25,0.62,C.tint); X(s,runs(r[3]),cx+0.25,b3+1.83,cw-0.45,0.62,{fontSize:13,valign:"middle",align:"center"});
  if(i<2){const ax=cx+cw+gap/2; line(s,ax,b3+0.15,0,7.03-b3-0.3,C.off,0.75); s.addShape("ellipse",{x:ax-0.16,y:b3+1.0,w:0.32,h:0.32,fill:{color:C.navy},line:{type:"none"}}); s.addShape("chevron",{x:ax-0.06,y:b3+1.08,w:0.13,h:0.16,fill:{color:C.white},line:{type:"none"}});}});
}
// 7 FIGURE 1
{const s=slide("2b","Length of the run","retail investors buy the bullish fund after falls and the inverse fund after rises",
 "Note: error bars are 95% confidence intervals; each group holds 113 to 664 days, and days after an unchanged close are omitted. Unlabelled points are read from the report's Figure 1. "+SRC,
 "This is the headline fact. On the left are days after the market has fallen, on the right days after it has risen. After four or more declines retail net buying of the bullish fund is plus 3.92 percent of volume. After four or more gains it is minus 3.16. The inverse fund is the mirror image. On average each extra day in the run adds about one point in the bullish fund and half a point in the inverse fund.");
 const y=1.45,w1=8.35; let b=sub(s,1,"Net buying flips sign as a run gets longer",L,y,w1);
 unit(s,"Mean retail net buying by days in a row the market fell (−) or rose (+), 2016 to 2026","% of fund volume",L+0.4,b,w1-0.4);
 s.addShape("rect",{x:L+0.1,y:b+0.45,w:w1-0.1,h:7.03-b-0.45,fill:{color:C.panel},line:{type:"none"},objectName:"CHART:fig1"});
 const x2=9.05,w2=R-x2; let b2=sub(s,2,"Every extra day adds demand",x2,y,w2);
 unit(s,"Change per extra day in the run","Percentage points of imbalance",x2+0.4,b2,w2-0.4);
 chart(s,BAR,[{name:"Points per extra day",labels:["Bullish 2×","Inverse 2×"],values:[0.95,0.54]}],x2+0.25,b2+0.45,w2-0.4,1.85,{barDir:"col",chartColors:[C.navy,C.amber],dataLabelFormatCode:"+0.00",barGapWidthPct:80,valAxisMinVal:0,valAxisMaxVal:1.1});
 const y3=b2+2.45; grey(s,["Bullish-fund net buying goes from **+3.92%** after four or more declines to **−3.16%** after as many gains","The inverse fund runs the other way, from **−2.73%** to **+3.42%**","This resembles the gambler's fallacy, but longer runs are also **larger moves**, so size must be tested next"],x2,y3,w2,7.03-y3,{gap:8});
}
// 8 SIZE
{const s=slide("2c","Size of the move","the same-day market move explains most of this trading",
 "Note: response estimates use all controls; t-statistics are in the appendix. "+SRC,
 "Adding the same-day return lifts the R-squared from 0.01 to 0.57. Run length alone only gets to 0.02. On the right, each 1 percent fall of up to 2 percent adds about ten and a half points of net buying in the bullish fund, and the inverse fund mirrors it. Beyond 2 percent the share of trading levels off, but only because total volume jumps.");
 const y=1.45,w1=4.35; let b=sub(s,1,"The same-day return lifts R² to 0.57",L,y,w1,{pt:14.5});
 unit(s,"Variation in bullish-fund imbalance explained","R²",L+0.4,b,w1-0.4);
 const lb=["Before either","Run length added","Same-day return added"]; chart(s,BAR,[{name:"R²",labels:lb,values:[0.01,0.02,0.57]}],L+0.25,b+0.4,w1-0.25,2.95,{barDir:"col",chartColors:[C.light,C.light,C.navy],dataLabelFormatCode:"0.00",barGapWidthPct:60,valAxisMinVal:0,valAxisMaxVal:0.65,dataLabelFontSize:14,dataLabelFontBold:true});
 const x2=5.1,w2=R-x2; let b2=sub(s,2,"Each 1% move up to 2% shifts net buying by 7 to 11 points",x2,y,w2);
 unit(s,"Change in imbalance per 1% of same-day move","Percentage points of fund volume",x2+0.4,b2,4.6); legend(s,[[C.navy,"Bullish 2×",0.95],[C.amber,"Inverse 2×",0.95]],10.1,b2+0.05);
 const l2=["Falls, up to 2%","Falls, beyond 2%","Rises, up to 2%","Rises, beyond 2%"]; chart(s,BAR,[{name:"Bullish 2×",labels:l2,values:[10.55,-2.15,-8.77,1.06]},{name:"Inverse 2×",labels:l2,values:[-8.84,2.06,7.33,-0.59]}],x2+0.35,b2+0.42,w2-0.35,2.93,{barDir:"col",barGrouping:"clustered",chartColors:[C.navy,C.amber],catAxisLabelPos:"low",dataLabelFormatCode:"+0.00;−0.00",barGapWidthPct:50,valAxisMinVal:-11.5,valAxisMaxVal:12.5});
 const y3=5.35; let b3=sub(s,3,"Large falls do not slow the buying once volume is taken into account",L,y3,R-L);
 points(s,[{icon:"trending-down",label:"Up to 2%",text:"Each 1% fall adds **10.55 points** of net buying in the bullish fund and removes 8.84 in the inverse fund"},{icon:"chart-line",label:"Beyond 2%",text:"As a share of the day's trading, net buying **levels off**, with −2.15 points per further 1%"},{icon:"stack-2",label:"Why it levels off",text:"Total volume surges on those days. Measured against **usual volume**, net buying keeps rising"}],L+0.4,b3,R-L-0.4,7.03-b3);
}
// 9 VOLATILITY: version 2's paired charts with the arrow, at full width, numbers inside the charts (Starlight s7)
{const s=slide("2d","Recent volatility","investors judge a move against what they have recently seen",
 "Note: calm and volatile periods have 60-day volatility below and above its median (1.07%). Error bars are 95% confidence intervals; where none shows, the interval is no wider than the marker. Points are read from the report's Figure 2. "+SRC,
 "On the left, in percent, calm and volatile periods look different: 12.9 points of net buying per 1 percent fall in calm markets, 8.3 in volatile ones. On the right we divide the move by a typical daily move, and the two lines fall on top of each other: 12.9 against 12.3. So what counts as a dip depends on what investors have recently seen. A careful trader would scale by volatility too, so this alone does not prove a bias.");
 const y=1.45,gap=0.75,hw=(R-L-gap)/2;
 [[L,1,"In per cent, the lines split","CHART:fig2a","Market return on the day, %"],[L+hw+gap,2,"In typical daily moves, they meet","CHART:fig2b","Market return in typical daily moves"]].forEach(([x,n,t,id,u])=>{const b=sub(s,n,t,x,y,hw,{pt:16});
  X(s,"Retail net buying of the bullish 2× fund, % of volume",x+0.4,b,hw-0.4,0.26,{fontSize:13,italic:true,color:C.grey});
  s.addShape("rect",{x:x-0.05,y:b+0.3,w:hw+0.05,h:3.35,fill:{color:C.white},line:{type:"none"},objectName:id}); X(s,u,x+0.45,b+3.67,hw-0.5,0.26,{fontSize:13,align:"center",valign:"middle"});});
 const ax=L+hw+gap/2,ay=3.72; s.addShape("ellipse",{x:ax-0.27,y:ay-0.27,w:0.54,h:0.54,fill:{color:C.navy},line:{type:"none"},shadow:{...V.SH}}); s.addShape("chevron",{x:ax-0.09,y:ay-0.12,w:0.19,h:0.24,fill:{color:C.white},line:{type:"none"}});
 const py=6.12,tw=(R-L-0.6)/3; [["target","Reference point","Recent moves set the bar for what counts as a dip"],["eye","Attention","A 2% fall stands out only when the market has been calm"],["scale","Not proof of bias","A careful trader would also scale moves by volatility"]].forEach(([ic,t,d],i)=>{const x=L+i*(tw+0.3); s.addShape("ellipse",{x,y:py,w:0.74,h:0.74,fill:{color:C.white},line:{color:C.navy,width:1.75}}); G.icon(s,ic,x+0.17,py+0.17,0.4,{color:C.navy}); X(s,[{text:t,options:{bold:true,fontSize:15,breakLine:true}},{text:d,options:{fontSize:14}}],x+0.9,py-0.03,tw-0.88,0.8,{valign:"middle"});});
}
// 10 SEQUENCE
{const s=slide("2e","Sequence of returns","the order of returns still matters once the size of the move is fixed",
 "Note: the report gives no t-statistic for the first specification. A value of about 2 or more is significant at 5%. "+SRC,
 "This is the key test. Holding size constant, one more day in the run still adds 0.79 points in the bullish fund and 0.48 in the inverse, and both are significant. A second test, holding the five-day return fixed, agrees. The honest caveat is the last pair of bars: once we add the previous day's imbalance the run effect fades, so part of it may simply be that trading persists from one day to the next.");
 const y=1.45,w1=7.6; let b=sub(s,1,"One more day in the run adds demand at the same size of move",L,y,w1);
 unit(s,"Change in imbalance per extra day in the run","Percentage points",L+0.4,b,4.2); legend(s,[[C.navy,"Bullish 2×",0.95],[C.amber,"Inverse 2×",0.95]],5.15,b+0.05);
 const lb=["Run length alone","Same size of move","All controls"]; chart(s,BAR,[{name:"Bullish 2×",labels:lb,values:[0.95,0.79,0.14]},{name:"Inverse 2×",labels:lb,values:[0.54,0.48,0.33]}],L+1.1,b+0.42,w1-1.1,2.3,{barDir:"col",barGrouping:"clustered",chartColors:[C.navy,C.amber],dataLabelFormatCode:"+0.00",barGapWidthPct:70,valAxisMinVal:0,valAxisMaxVal:1.1});
 const ty=b+2.78,cw=(w1-1.1-0.16)/3; [["Bullish t",["N/A","3.40","0.57"]],["Inverse t",["N/A","2.38","1.66"]]].forEach(([k,v],i)=>{const yy=ty+i*0.3; X(s,k,L+0.1,yy,1.05,0.28,{fontSize:12,bold:true,valign:"middle"}); rect(s,L+1.18,yy,w1-1.18,0.28,C.panel); v.forEach((t,j)=>X(s,t,L+1.18+j*cw,yy,cw,0.28,{fontSize:13,bold:j===1,align:"center",valign:"middle"}));});
 ring(s,L+1.18+1.5*cw,ty+0.29,0.85,0.66);
 const x2=8.4,w2=R-x2; let b2=sub(s,2,"A second test of sequence agrees",x2,y,w2);
 unit(s,"One more day in the last five, same five-day return","Percentage points of net buying",x2+0.4,b2,w2-0.4);
 const l2=["Bullish 2×, extra down day","Inverse 2×, extra up day"]; chart(s,BAR,[{name:"Points",labels:l2,values:[0.67,0.75]}],x2+0.25,b2+0.42,w2-0.25,2.42,{barDir:"col",chartColors:[C.navy,C.amber],dataLabelFormatCode:"+0.00",barGapWidthPct:80,valAxisMinVal:0,valAxisMaxVal:1.0});
 rect(s,x2+0.4,b2+2.88,w2-0.4,0.48,C.panel); X(s,"t = 3.21",x2+0.4,b2+2.88,(w2-0.4)/2,0.48,{fontSize:13,bold:true,align:"center",valign:"middle"}); X(s,"t = 3.35",x2+0.4+(w2-0.4)/2,b2+2.88,(w2-0.4)/2,0.48,{fontSize:13,bold:true,align:"center",valign:"middle"});
 const y3=5.4,bh=7.03-y3-0.36; const hw=(R-L-0.3)/2; [["What supports the gambler's fallacy",C.navy,C.white,["Both effects appear with the **size of the move held constant**","They also hold when the same-day return is in typical daily moves (bullish fund: t = **2.78** and **2.60**)"]],["What weakens the reading",C.grey,C.white,["The run-length effect fades once the previous day's imbalance is added, so part may be **persistence**","Some inverse buying may be **hedging**, not a bet on a reversal"]]].forEach(([t,f,tc,it],i)=>{const x=L+i*(hw+0.3); rect(s,x,y3,hw,0.36,f); X(s,t,x,y3,hw,0.36,{fontSize:14,bold:true,color:tc,align:"center",valign:"middle"}); rect(s,x,y3+0.36,hw,bh,C.panel); bul(s,it,x+0.15,y3+0.4,hw-0.3,bh-0.08,{gap:4});});
}
// 11 LEVERAGE
{const s=slide("2f","Leverage","the 2× fund's larger response mostly reflects heavier trading there",
 "Note: standardised response is the imbalance response per 1% fall divided by the fund's own standard deviation of imbalance. "+SRC,
 "Retail investors buy the ordinary fund on falls too. Per 1 percent fall the 2x fund draws 3.8 times as much net buying. But imbalance in the 2x fund is also about three times as variable every day. Divide by that and the gap shrinks to 0.83 against 0.74, small but still significant. So most of the difference is who trades the fund, not how strongly they react.");
 const y=1.45,gap=0.45,cw=(R-L-2*gap)/3; const D=[["The 2× fund reacts far more","Net buying per 1% of a fall of up to 2%","Percentage points of fund volume",[10.55,2.77],"0.00","Raw gap","A ratio of **3.8**, or 7.79 points (t = 20.50). After four or more declines, net buying is 3.92% against 0.71%"],
  ["But it also varies far more","Standard deviation of daily retail imbalance","Percentage points of fund volume",[12.65,3.74],"0.00","Normal variation","Retail imbalance is about **3.4 times** as variable in the 2× fund, so every response looks larger there"],
  ["Scaled, the gap is modest","Response divided by own standard deviation","Standard deviations per 1% fall",[0.83,0.74],"0.00","Scaled gap","The remaining difference is small but still **significant** (t = 2.61)"]];
 const sy=4.62; rect(s,L,sy,R-L,1.12,C.panel);
 D.forEach((d,i)=>{const x=L+i*(cw+gap); const b=sub(s,i+1,d[0],x,y,cw,{pt:14}); unit(s,d[1],d[2],x+0.05,b,cw);
  chart(s,BAR,[{name:d[1],labels:["2× fund","Ordinary fund"],values:d[3]}],x+0.3,b+0.45,cw-0.6,2.15,{barDir:"col",chartColors:[C.navy,C.light],dataLabelFormatCode:d[4],dataLabelFontSize:14,barGapWidthPct:60,valAxisMinVal:0,valAxisMaxVal:[12.5,15,0.98][i]});
  X(s,d[5],x,sy+0.06,cw,0.32,{fontSize:15,bold:true,italic:true,color:C.ink,align:"center",valign:"middle"}); X(s,runs(d[6]),x+0.12,sy+0.4,cw-0.24,0.68,{fontSize:13,align:"center"});
  if(i<2){const ax=x+cw+gap/2; line(s,ax,y+0.1,0,sy+1.02-y-0.1,C.off,0.75); s.addShape("ellipse",{x:ax-0.17,y:sy+0.04,w:0.34,h:0.34,fill:{color:C.navy},line:{type:"none"}}); s.addShape("chevron",{x:ax-0.06,y:sy+0.13,w:0.13,h:0.16,fill:{color:C.white},line:{type:"none"}});}});
 const y4=5.9,bl=1.75; rect(s,L,y4,bl,7.03-y4,C.band); X(s,"A plausible channel: selection",L+0.12,y4,bl-0.24,7.03-y4,{bold:true,color:C.white,valign:"middle"});
 const tw=(R-L-bl-0.2)/3; [["run","Overconfidence","Overconfident investors **trade more** (Barber and Odean, 2000)"],["star","Lottery appeal","Some investors prefer **lottery-like payoffs** (Kumar, 2009)"],["help-circle","What stays open","Our data cannot show if **leverage itself** changes behaviour"]].forEach((t,i)=>{const x=L+bl+0.1+i*(tw+0.05); rect(s,x,y4,tw,7.03-y4,C.panel); G.icon(s,t[0],x+0.12,y4+0.12,0.36,{color:C.navy}); X(s,t[1],x+0.58,y4+0.1,tw-0.65,0.36,{bold:true,valign:"middle"}); X(s,runs(t[2]),x+0.58,y4+0.47,tw-0.65,0.62,{fontSize:13});});
}
// 12 TIMING
{const s=slide("2g","Market timing","betting on reversals earns no reliable timing advantage",
 "Note: returns start at the close of the trading day after the run and measure fund performance, not realised investor returns. "+SRC,
 "Contrarian trading is only a mistake if it does not pay. After four or more declines the bullish fund returned 0.58 percent over five days, exactly its usual return. After three declines it lost money. The inverse fund did worse than usual after rallies. A second test looks at the days of heaviest bullish demand, and the market did no better afterwards. These are fund returns, not what individual investors actually earned.");
 const y=1.45,w1=6.6; let b=sub(s,1,"The funds do not beat their usual return after a run",L,y,w1);
 unit(s,"Average fund return over the next five trading days, 2016 to 2026","%",L+0.4,b,w1-0.4); 
 const lb=["After 3 declines","After 4+ declines","After 4 gains","After 5+ gains"]; chart(s,BAR,[{name:"After the run",labels:lb,values:[-0.41,0.58,-1.50,-1.13]},{name:"All days",labels:lb,values:[0.58,0.58,-0.64,-0.64]}],L+0.2,b+0.72,w1-0.2,2.5,{barDir:"col",barGrouping:"clustered",chartColors:[C.navy,C.light],catAxisLabelPos:"low",dataLabelFormatCode:"+0.00;−0.00",barGapWidthPct:55});
 legend(s,[[C.navy,"After the run",1.15],[C.light,"All days",0.9]],L+0.4,b+0.45);
 ["Bullish 2× fund","Inverse 2× fund"].forEach((t,i)=>{const gx=L+0.45+i*3.1; rect(s,gx,b+3.24,2.95,0.28,C.panel); X(s,t,gx,b+3.24,2.95,0.28,{fontSize:13,bold:true,color:C.ink,align:"center",valign:"middle"});});
 const x2=7.4,w2=R-x2; let b2=sub(s,2,"Formal tests find no advantage either",x2,y,w2);
 const o=(t,k={})=>({text:t,options:{fontFace:F,fontSize:13,color:C.text,valign:"middle",...k}}),N={type:"none"},rl=(c,p)=>({type:"solid",color:c,pt:p});
 const hd=(t,a)=>o(t,{bold:true,color:C.ink,align:a||"left",valign:"bottom",border:[N,N,rl(C.navy,1.5),N]}),ce=(t,k={})=>o(t,{border:[N,N,rl(C.off,0.75),N],...k});
 s.addTable([[hd("Test"),hd("Result"),hd("t","center")],
  [ce("Inverse-fund return as the run of gains lengthens",{bold:true}),ce("Trend is inconclusive"),ce("−1.33",{align:"center"})],
  [ce("Five-day market return after the heaviest fifth of bullish retail demand",{bold:true}),ce("0.34 points below the middle three fifths"),ce("−1.48",{align:"center"})],
  [ce("Single-stock funds the day after the heaviest fifth of buying",{bold:true}),ce("No higher"),ce("−0.20",{align:"center"})],
  [ce("Single-stock funds over five days after the heaviest fifth of buying",{bold:true}),ce("No higher"),ce("−0.02",{align:"center"})]],{x:x2+0.4,y:b2,w:w2-0.4,colW:[2.86,1.5,0.72],rowH:[0.36,0.6,0.85,0.75,0.75],margin:[0.03,0.06,0.03,0.04]});
 const y3=5.52; points(s,[{icon:"rotate-clockwise",label:"Long horizons differ",text:"Past losers beat past winners **over years** (De Bondt and Thaler, 1985), a far longer horizon than five days"},{icon:"world",label:"US evidence differs",text:"US stocks tended to rise after heavy individual buying (Kaniel et al., 2008). **We find no such reward**"}],L,y3,R-L,0.98);
 bar(s,"Therefore this trading looks like a belief in reversals, not skill at predicting them",L,6.58,R-L,0.45);
}
// 13 SINGLE STOCK
{const s=slide("2h","Single-stock ETFs","the same response appears in the new funds of 2026",
 "Sources: Naver Finance (2026); Financial Services Commission (2026a, 2026b); authors' calculations",
 "In May 2026 Korea listed 2x ETFs on two individual stocks, Samsung Electronics and SK hynix. They give us a fresh test on far more volatile assets. The two stocks had as many up days as down days, yet 93.5 percent of retail net buying fell on down days. The size effect is strong. The streak effect has the same size as in the index funds, but this sample is too short to pin it down.");
 const y=1.45,w1=5.2; let b=sub(s,1,"Nearly all net buying fell on down days",L,y,w1);
 unit(s,"Samsung Electronics and SK hynix, 28 May to 30 July 2026","% of total",L+0.4,b,w1-0.4);
 const lb=["Stock-days","Retail net buying"]; chart(s,BAR,[{name:"Down days",labels:lb,values:[50,93.5]},{name:"Up days",labels:lb,values:[50,6.5]}],L+0.1,b+0.42,w1-1.1,3.3,{barDir:"col",barGrouping:"stacked",chartColors:[C.navy,C.light],showValue:false,dataLabelPosition:"ctr",barGapWidthPct:75,valAxisMaxVal:100,valAxisMinVal:0});

 X(s,[{text:"6.5%",options:{bold:true,breakLine:true}},{text:"on up days"}],L+w1-1.1,b+0.4,1.1,0.45,{fontSize:13}); X(s,"on down days",L+w1-1.1,b+1.75,1.1,0.45,{fontSize:13});
 grey(s,["Down days were only **half** of the 88 stock-days in this window","Yet **93.5%** of retail net buying of the 14 bullish 2× funds came on down days"],L,b+3.85,w1,7.03-b-3.85);
 const x2=5.95,w2=R-x2; let b2=sub(s,2,"The new funds put the pattern to a harder test",x2,y,w2);
 // dated steps on a horizontal line (Bain s41)
 const ev=[["27 May","**14 bullish** and 2 inverse 2× ETFs list on Samsung Electronics and SK hynix"],["31 July","Minimum deposit triples to **KRW 30 million**, in cash"],["14 December","Sample ends after **272 stock-days**"]];
 const ex=x2+0.4,ew=(R-ex)/3,ly=b2+0.66; s.addShape("rightArrow",{x:ex,y:ly-0.1,w:R-ex,h:0.2,fill:{color:C.light},line:{type:"none"}});
 ev.forEach((e,i)=>{const cx=ex+i*ew; s.addShape("ellipse",{x:cx,y:ly-0.14,w:0.28,h:0.28,fill:{color:C.navy},line:{color:C.white,width:2}}); X(s,e[0],cx,b2+0.12,ew-0.1,0.34,{fontSize:15,bold:true,color:C.ink,valign:"middle"}); X(s,runs(e[1]),cx,ly+0.26,ew-0.2,1.0,{fontSize:13.5});});
 const y3=3.98; let b3=sub(s,3,"The size effect is clear, the streak effect is imprecise",x2,y3,w2);
 const o=(t,k={})=>({text:t,options:{fontFace:F,fontSize:13,color:C.text,valign:"middle",...k}}),N={type:"none"},rl=(c,p)=>({type:"solid",color:c,pt:p});
 const hd=(t,a)=>o(t,{bold:true,color:C.ink,align:a||"left",border:[N,N,rl(C.navy,1.5),N]}),ce=(t,k={})=>o(t,{border:[N,N,rl(C.off,0.75),N],...k}),c={align:"center"};
 s.addTable([[hd("Retail imbalance response"),hd("Single-stock funds","center"),hd("t","center"),hd("Index 2× fund","center")],
  [ce("1% fall in the underlying",{bold:true}),ce("+1.13 points",c),ce("−9.38",c),ce("+10.55, up to 2%",c)],
  [ce("One more down day in the run, no other controls",{bold:true}),ce("+0.78 points",c),ce("0.97",c),ce("+0.95 points",c)]],{x:x2+0.4,y:b3,w:w2-0.4,colW:[2.76,1.55,0.72,1.5],rowH:[0.36,0.5,0.5],margin:[0.03,0.06,0.03,0.04]});
 const y4=b3+1.6; grey(s,["The size effect holds **with all controls**, including the new deposit rule","Returns were **no higher** one and five days after heavy buying"],x2,y4,w2,7.03-y4);
}
}
{const {C,HH,X,rect,circ,line,poly,runs,icon,photo}=V; const mid={valign:"middle"},cen={align:"center",valign:"middle"},wh={color:C.white};
// DIVIDER 3 (TrueNorth 2021 s3, Polaris 2019 s3)
{const s=blank("So what do we make of it?"); photo(s,"red-casino-die",4.6,0,W-4.6,HH,0.62,0.5,1.0,"A red die showing three"); poly(s,[[0,0],[7.1,0],[5.0,7.5],[0,7.5]],C.red,{name:"grad:redD"}); poly(s,[[7.25,0],[7.4,0],[5.3,7.5],[5.15,7.5]],C.red);
 X(s,"3",0.62,0.75,2.6,2.5,{fontSize:170,bold:true,...wh,...mid}); X(s,"The verdict",0.7,3.3,5,0.8,{fontSize:38,bold:true,...wh,...mid}); line(s,0.7,4.2,4.7,4.2,C.white,1.25); X(s,[{text:"Which investor fits the evidence",options:{breakLine:true}},{text:"What we can and cannot see"}],0.7,4.4,4.6,0.9,{fontSize:16,...wh,paraSpaceAfter:5}); X(s,"Photo: Anemonemma, CC BY-SA 4.0 (cropped)",9.4,7.15,3.5,0.2,{fontSize:9,color:C.dg,align:"right"});}
}
{const C={band:"CD2E3A",navy:"CD2E3A",ink:"12284C",mid:"EE7F87",light:"F3A8AE",tint:"FBE4E6",panel:"F2F2F2",amber:"0047A0",red:"CD2E3A",text:"1A1A1A",grey:"4A4A4A",g2:"8A8A8A",off:"C9C9C9",white:"FFFFFF"};
const X=(s,t,x,y,w,h,o={})=>s.addText(t,{x,y,w,h,fontFace:F,fontSize:14,color:C.text,margin:0,valign:"top",align:"left",isTextBox:true,...o});
const rect=(s,x,y,w,h,fill,o={})=>s.addShape("rect",{x,y,w,h,fill:fill?{color:fill}:{type:"none"},line:{type:"none"},...o});
const line=(s,x,y,w,h,color=C.navy,width=1,o={})=>s.addShape("line",{x,y,w,h,line:{color,width,...o}});
// **bold** navy runs
const runs=(t,o={})=>String(t).split(/(\*\*[^*]+\*\*)/).filter(Boolean).map(p=>p.startsWith("**")?{text:p.slice(2,-2),options:{bold:true,color:C.navy,...o}}:{text:p,options:{...o}});
// numbered sub-headline: circle chip, navy bold sentence, rule (E-Cluster s4 to s7)
function sub(s,n,t,x,y,w,o={}){ s.addShape("ellipse",{x,y:y+0.03,w:0.31,h:0.31,fill:{color:C.band},line:{type:"none"}});
  X(s,String(n),x,y+0.03,0.31,0.31,{fontSize:13,bold:true,color:C.white,align:"center",valign:"middle"});
  const h=o.h||0.37; X(s,t,x+0.4,y,w-0.4,h,{fontSize:o.pt||15,bold:true,color:C.ink,valign:"middle"});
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
// picture cropped by its frame at original pixels; fx,fy = focus 0..1
function photo(s,f,pw,ph,x,y,w,h,fx=0.5,fy=0.5,alt="",zoom=1){const ar=pw/ph,br=w/h;let iw=ar>br?h*ar:w,ih=ar>br?h:w/ar;iw*=zoom;ih*=zoom;
  s.addImage({path:PH+f,x,y,w:iw,h:ih,sizing:{type:"crop",x:(iw-w)*fx,y:(ih-h)*fy,w,h},altText:alt});}
// VERDICT: three investors run through three tests (Bain s77 arrow through filters, Vaccine s8 personas)
{const s=slide("3a","Who fits","three investors face three tests, and only the gambler passes the last","Note: a dash means the theory makes no specific prediction. R² is for the bullish fund, with the same-day market move added. "+SRC,
 "Back to our three investors. Each one has to get through three tests. Test one is direction: people buy after falls and sell after rises. The extrapolator would do the opposite, so he is out. Test two is size: bigger moves draw more trading. The bargain hunter passes, and explains most of the trading. The gambler's fallacy makes no specific prediction here. Test three is the sequence: at the same size of move, one more day in the run still adds 0.79 points. The bargain hunter would not care, so he stops here. Only the gambler gets through, with the caveat that part of this effect may be persistence. And none of it buys a timing advantage.");
 const mid={valign:"middle"},cen={align:"center",valign:"middle"},gx=[4.85,7.2,9.55],x0=3.35,LN3=[3.3,4.4,5.5],vx=10.72,vw=R-vx;
 const el=(x,y,w,h,f,name,o={})=>s.addShape("ellipse",{x,y,w,h,fill:{color:f},line:o.line||{type:"none"},...(name?{objectName:name}:{}),...(o.sh?{shadow:{...V.SH}}:{})});
 const bx=(x,y,w,h,f,name)=>s.addShape("rect",{x,y,w,h,fill:{color:f},line:{type:"none"},...(name?{objectName:name}:{})});
 // tests above the gates
 [["1","Direction","Net buying after falls,\nthen after rises",[["+3.92%",1],[" / ",0],["−3.16%",1]]],["2","Size","Variation explained by\nthe size of the move",[["R² = 0.57",1]]],["3","Sequence","Points per extra day in\nthe run, at the same size",[["+0.79",1],["  t = 3.40",0]]]].forEach(([n,t,d,v],i)=>{const x=gx[i]-1.12,w=2.24;
  X(s,[{text:"Test "+n+": ",options:{color:C.navy}},{text:t,options:{color:C.ink}}],x,1.38,w,0.3,{fontSize:15,bold:true,...cen}); X(s,d,x,1.68,w,0.44,{fontSize:12,color:C.grey,...cen}); X(s,v.map(([q,k])=>({text:q,options:k?{bold:true,fontSize:20,color:C.navy}:{fontSize:13,color:C.grey}})),x-0.1,2.12,w+0.2,0.4,cen);});
 // gates: back rim, then front rim
 gx.forEach(x=>{el(x-0.1,2.62,0.42,3.5,"8A8A8A","grad:greyH"); el(x-0.2,2.62,0.4,3.5,"DCDCDC");});
 const P=[["trending-down","The extrapolator","Expects more falls",C.g2,"grad:greyV",0.5,[0],C.grey],["scale","The bargain hunter","Sees only the lower price",C.ink,"grad:navyV",0.5,[1,1,0],C.ink],["rotate-clockwise","The gambler","Feels a rebound is due",C.navy,"grad:redV",0.58,[1,-1,1],C.navy]];
 bx(L,LN3[2]-0.52,x0-L+0.02,1.04,C.tint);
 P.forEach((p,i)=>{const cy=LN3[i],h=p[5],hi=i===2,n=p[6].length;
  el(L+0.08,cy-0.36,0.72,0.72,hi?C.navy:C.white,hi?"grad:redC":null,{line:hi?undefined:{color:p[7],width:1.75},sh:true}); G.icon(s,p[0],L+0.25,cy-0.19,0.38,{color:hi?C.white:p[7],width:2.25});
  X(s,[{text:p[1],options:{bold:true,fontSize:15,color:hi?C.navy:C.text,breakLine:true}},{text:p[2],options:{fontSize:12,italic:true,color:C.grey}}],L+0.92,cy-0.42,1.98,0.84,mid);
  // the run: stops at the gate it fails, or ends in an arrow
  const stop=hi?null:gx[n-1]; bx(x0,cy-h/2,(hi?gx[2]+0.25:stop)-x0,h,p[3],p[4]);
  if(hi) s.addShape("rightArrow",{x:gx[2]+0.2,y:cy-0.58,w:vx-gx[2]-0.26,h:1.16,fill:{color:C.navy},line:{type:"none"},objectName:"grad:redV",adjust:undefined});
  // what is left of the lane after a stop
  if(!hi&&i===0) line(s,gx[1]+0.3,cy,vx-gx[1]-0.4,0,C.off,1.25,{dashType:"dash"});
  p[6].forEach((v,k)=>{const x=gx[k]; el(x-0.29,cy-0.29,0.58,0.58,v===0?C.grey:C.white,null,{line:{color:v===0?C.white:v<0?C.g2:p[7],width:2.25},sh:true}); if(v<0) X(s,"–",x-0.29,cy-0.32,0.58,0.58,{fontSize:20,bold:true,color:C.g2,...cen}); else G.icon(s,v?"check":"x",x-0.19,cy-0.19,0.38,{color:v?p[7]:C.white,width:3.5});});
 });
 X(s,"Would sell after\na fall, not buy",5.28,LN3[0]-0.26,1.66,0.52,{fontSize:13,italic:true,color:C.grey,...cen});
 // verdicts
 [["Ruled out","on direction",C.panel,C.grey],["Fits most trading","but not the sequence",C.panel,C.ink],["Best fit","for the sequence, though part may be persistence",C.navy,C.white]].forEach(([t,d,f,c],i)=>{const h=i===2?1.16:0.84,cy=LN3[i]; bx(vx,cy-h/2,vw,h,f,i===2?"grad:redD":null); X(s,[{text:t,options:{bold:true,fontSize:i===2?17:15,color:c,breakLine:true}},{text:d,options:{fontSize:12.5,color:i===2?C.white:C.grey}}],vx+0.14,cy-h/2,vw-0.2,h,mid);});
 const ty=6.3; rect(s,L,ty,R-L,0.62,C.panel); G.icon(s,"clock",L+0.2,ty+0.12,0.38,{color:C.navy}); X(s,[{text:"And the bet does not reliably pay: ",options:{bold:true}},...runs("after four or more falls the bullish fund returned its usual **0.58%** over five days")],L+0.78,ty,R-L-0.95,0.62,{fontSize:14,valign:"middle"});
}

}
{const {C,HH,X,rect,circ,line,poly,runs,icon,photo}=V; const mid={valign:"middle"},cen={align:"center",valign:"middle"},wh={color:C.white};
// 17 ICEBERG: what we observe and what stays hidden (Bain s79)
{const s=blank("This is the limit of our study, and the right place to stop. Above the water is what we can see: the trades, and the fact that they earn no timing advantage. Below the water are the beliefs. The gambler's fallacy fits, but persistence, hedging and sensible volatility scaling could each explain part of it. We observe trades, not beliefs.");
 rect(s,0,0,W,2.95,"CFE0F1",{name:"grad:sky"}); rect(s,0,2.95,W,HH-2.95,"0B3A73",{name:"grad:sea"});
 poly(s,[[5.15,2.95],[9.95,2.95],[10.3,3.7],[9.75,4.6],[9.9,5.3],[8.95,6.25],[8.3,6.95],[7.55,6.5],[6.9,6.75],[6.15,5.75],[5.55,5.2],[5.4,4.3],[4.85,3.6]],"8FC3EA",{tr:55}); poly(s,[[6.1,2.95],[9.2,2.95],[9.35,3.9],[8.8,4.9],[8.5,5.9],[7.9,6.3],[7.3,5.6],[6.6,4.9],[6.3,3.9]],"D4EBFA",{tr:60}); poly(s,[[7.5,2.95],[8.5,2.95],[8.3,4.2],[7.95,5.5],[7.6,4.4]],C.white,{tr:65});
 s.addShape("rect",{x:4.75,y:1.02,w:5.35,h:2.0,fill:{color:C.white},line:{type:"none"},objectName:"BAIN:iceberg"}); rect(s,0,2.9,W,0.1,C.white,{tr:35});
 X(s,[{text:"The limit: ",options:{bold:true,color:C.red}},{text:"we observe trades, not beliefs"}],L,0.22,11.9,0.55,{fontSize:28,...mid}); poly(s,[[W-0.95,0],[W,0],[W,0.95]],C.navy); X(s,"3b",W-0.5,0.08,0.42,0.32,{fontSize:13,bold:true,...wh,...cen});
 X(s,"What we see",L,1.15,3.4,0.45,{fontSize:22,bold:true,color:C.navy,...mid}); X(s,runs("Net buying of **+3.92%** after falls and **−3.16%** after rises",C.red),L,1.65,3.75,0.56,{fontSize:14}); X(s,runs("**No reliable timing advantage** over the next five days",C.red),10.15,1.62,2.75,0.6,{fontSize:14});
 [[5.75,2.35,4.2,1.9],[8.9,2.2,10.1,1.9]].forEach(([a,b,c,d])=>{circ(s,a,b,0.34,null,{line:{color:C.navy,width:1.75}});}); line(s,4.3,1.93,5.16,1.93,C.navy,1.25,{dashType:"sysDot"}); line(s,5.16,1.93,5.62,2.24,C.navy,1.25,{dashType:"sysDot"}); line(s,9.04,2.09,9.4,1.93,C.navy,1.25,{dashType:"sysDot"}); line(s,9.4,1.93,10.05,1.93,C.navy,1.25,{dashType:"sysDot"});
 X(s,"What stays hidden",L,3.2,3.8,0.45,{fontSize:22,bold:true,...wh,...mid});
 [["The gambler's fallacy","After a run of falls, a rebound is due",L,4.0,5.7,4.25,1],["Persistence","Today's trades may follow yesterday's",L,5.35,6.35,5.6,1],["Hedging","Some inverse buying may protect other holdings",10.35,3.55,9.35,3.8,0],["Sensible scaling","A careful trader also judges a fall against volatility",10.35,4.95,8.95,5.2,0]].forEach(([t,d,x,y,cx,cy,left])=>{X(s,[{text:t,options:{bold:true,fontSize:17,breakLine:true}},{text:d,options:{fontSize:13.5}}],x,y,left?3.4:2.6,0.95,wh); circ(s,cx,cy,0.36,null,{line:{color:C.white,width:2}}); if(left) line(s,[3.95,3.95][0],cy,cx-0.18,cy,C.white,1.25,{dashType:"sysDot"}); else line(s,cx+0.18,cy,x-0.08,cy,C.white,1.25,{dashType:"sysDot"});});
 rect(s,0,6.72,W,0.78,C.red,{name:"grad:redR"}); X(s,"Korean retail investors buy the dip and short the rally, and it does not reliably pay",L,6.72,12,0.78,{fontSize:19,bold:true,...wh,...mid});
}
}
{const C={band:"CD2E3A",navy:"CD2E3A",ink:"12284C",mid:"EE7F87",light:"F3A8AE",tint:"FBE4E6",panel:"F2F2F2",amber:"0047A0",red:"CD2E3A",text:"1A1A1A",grey:"4A4A4A",g2:"8A8A8A",off:"C9C9C9",white:"FFFFFF"};
const X=(s,t,x,y,w,h,o={})=>s.addText(t,{x,y,w,h,fontFace:F,fontSize:14,color:C.text,margin:0,valign:"top",align:"left",isTextBox:true,...o});
const rect=(s,x,y,w,h,fill,o={})=>s.addShape("rect",{x,y,w,h,fill:fill?{color:fill}:{type:"none"},line:{type:"none"},...o});
const line=(s,x,y,w,h,color=C.navy,width=1,o={})=>s.addShape("line",{x,y,w,h,line:{color,width,...o}});
// **bold** navy runs
const runs=(t,o={})=>String(t).split(/(\*\*[^*]+\*\*)/).filter(Boolean).map(p=>p.startsWith("**")?{text:p.slice(2,-2),options:{bold:true,color:C.navy,...o}}:{text:p,options:{...o}});
// numbered sub-headline: circle chip, navy bold sentence, rule (E-Cluster s4 to s7)
function sub(s,n,t,x,y,w,o={}){ s.addShape("ellipse",{x,y:y+0.03,w:0.31,h:0.31,fill:{color:C.band},line:{type:"none"}});
  X(s,String(n),x,y+0.03,0.31,0.31,{fontSize:13,bold:true,color:C.white,align:"center",valign:"middle"});
  const h=o.h||0.37; X(s,t,x+0.4,y,w-0.4,h,{fontSize:o.pt||15,bold:true,color:C.ink,valign:"middle"});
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
// picture cropped by its frame at original pixels; fx,fy = focus 0..1
function photo(s,f,pw,ph,x,y,w,h,fx=0.5,fy=0.5,alt="",zoom=1){const ar=pw/ph,br=w/h;let iw=ar>br?h*ar:w,ih=ar>br?h:w/ar;iw*=zoom;ih*=zoom;
  s.addImage({path:PH+f,x,y,w:iw,h:ih,sizing:{type:"crop",x:(iw-w)*fx,y:(ih-h)*fy,w,h},altText:alt});}
// 15 APPENDIX table 1
const tb=()=>{const o=(t,k={})=>({text:t,options:{fontFace:F,fontSize:13,color:C.text,valign:"middle",...k}}),N={type:"none"},rl=(c,p)=>({type:"solid",color:c,pt:p});
 return {N,hd:(t,a)=>o(t,{bold:true,color:C.ink,align:a||"left",valign:"bottom",border:[N,N,rl(C.navy,1.5),N]}),ce:(t,k={})=>o(t,{border:[N,N,rl(C.off,0.75),N],...k}),sec:(t,n)=>[o(t,{bold:true,italic:true,color:C.ink,colspan:n,fill:{color:C.panel},border:[N,N,N,N]})]};};
{const s=slide("A1","Appendix","response of retail imbalance to market moves",
 "Note: “same size of move” controls for the cumulative run return and same-day return; “all controls” adds the five-day return, volatility and the previous day's imbalance. Panel A uses all controls. "+SRC,"Backup for the three results slides: the full regression table from the report.");
 const {hd,ce,sec}=tb(),c={align:"center"},cb={align:"center",bold:true};
 const r=(a,...v)=>[ce(a,{bold:true}),ce(v[0],c),ce("("+v[1]+")",c),ce(v[2],c),ce("("+v[3]+")",c)];
 X(s,[{text:"Change in retail imbalance, 2016 to 2026. ",options:{}},{text:"Percentage points of fund volume; positive means more net buying of the fund; t-statistics in brackets, about 2 or more in absolute size is significant at 5%",options:{italic:true,color:C.grey}}],L,1.42,R-L,0.48,{fontSize:13});
 s.addTable([[hd(""),hd("Bullish 2×","center"),hd("t-statistic","center"),hd("Inverse 2×","center"),hd("t-statistic","center")],
  sec("A. Size of the same-day market move: change in imbalance per 1% move",5),
  r("Market falls: each 1% up to 2%","10.55","24.07","−8.84","−18.26"),r("Market falls: each further 1% beyond 2%","−2.15","−5.35","2.06","5.50"),r("Market rises: each 1% up to 2%","−8.77","−18.74","7.33","16.28"),r("Market rises: each further 1% beyond 2%","1.06","2.29","−0.59","−1.33"),
  sec("B. Length and sequence of recent moves: change in imbalance per extra day",5),
  r("One more day in the run, same size of move","0.79","3.40","0.48","2.38"),r("One more day in the run, all controls","0.14","0.57","0.33","1.66"),r("One more up day in the last five, same five-day return","−0.67","−3.21","0.75","3.35")],
  {x:L,y:1.95,w:R-L,colW:[5.43,1.75,1.75,1.75,1.75],rowH:[0.45,0.42,0.51,0.51,0.51,0.51,0.42,0.51,0.51,0.51],margin:[0.03,0.1,0.03,0.1]});
}
// 16 APPENDIX definitions
{const s=slide("A2","Appendix","variables, samples and tests used in the analysis",SRC,"Backup: how each variable is defined and which standard errors we use.");
 const {hd,ce}=tb(); const r=(a,b1,c1)=>[ce(a,{bold:true,fill:{color:C.tint},color:C.ink}),ce(b1),ce(c1)];
 s.addTable([[hd("Item"),hd("Definition"),hd("Detail")],
  r("Retail imbalance","Shares individuals buy minus shares they sell, divided by total daily share volume","Positive values indicate net buying"),
  r("Run length","Consecutive market declines (bullish fund) or gains (inverse fund) up to the day before","Days after an unchanged close are omitted in the run-length figure"),
  r("Market return","Price return of KODEX 200","Moves of up to 2% and larger moves are estimated separately"),
  r("Typical daily move","Standard deviation of daily returns over the previous 60 days","Calm and volatile periods split at the median of 1.07%"),
  r("All controls","Run return, same-day return, five-day return, ten-day volatility, previous day's imbalance","Average level may differ by year"),
  r("Standard errors","Newey and West (1987) with five lags","Driscoll and Kraay (1998) when two funds or two stocks are pooled"),
  r("Index samples","2,684 days for KODEX Leverage and KODEX 200; 2,508 days for the inverse fund","To 14 December 2026"),
  r("Single-stock sample","272 stock-days for Samsung Electronics and SK hynix","Also controls for the stock and the deposit required from 31 July 2026")],
  {x:L,y:1.5,w:R-L,colW:[2.2,5.6,4.63],rowH:[0.4,0.62,0.62,0.62,0.62,0.62,0.62,0.62,0.62],margin:[0.03,0.1,0.03,0.1]});
}
// 17 REFERENCES
{const s=slide("A3","Appendix","references",null,"Reference list from the report, plus the press and image sources used only in this presentation.");
 const A=["Barber, B. M., & Odean, T. (2000). Trading is hazardous to your wealth. *Journal of Finance, 55*(2), 773–806.","Barber, B. M., & Odean, T. (2008). All that glitters. *Review of Financial Studies, 21*(2), 785–818.","De Bondt, W. F. M., & Thaler, R. (1985). Does the stock market overreact? *Journal of Finance, 40*(3), 793–805.","Driscoll, J. C., & Kraay, A. C. (1998). Consistent covariance matrix estimation with spatially dependent panel data. *Review of Economics and Statistics, 80*(4), 549–560.","Financial Services Commission. (2026a, May 26). *Notice on investment precautions for single-stock leveraged products.*","Financial Services Commission. (2026b, July 24). *FSC announces early implementation of strengthened deposit requirement.*","Greenwood, R., & Shleifer, A. (2014). Expectations of returns and expected returns. *Review of Financial Studies, 27*(3), 714–746.","Jang, G. (2026, July 14). *Market trends and implications around the launch of single-stock leveraged and inverse ETFs.* Korea Capital Market Institute.","Kahneman, D., & Tversky, A. (1979). Prospect theory. *Econometrica, 47*(2), 263–291."];
 const B=["Kaniel, R., Saar, G., & Titman, S. (2008). Individual investor trading and stock returns. *Journal of Finance, 63*(1), 273–310.","Kumar, A. (2009). Who gambles in the stock market? *Journal of Finance, 64*(4), 1889–1933.","Newey, W. K., & West, K. D. (1987). A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. *Econometrica, 55*(3), 703–708.","Rabin, M., & Vayanos, D. (2010). The gambler's and hot-hand fallacies. *Review of Economic Studies, 77*(2), 730–778.","Tversky, A., & Kahneman, D. (1971). Belief in the law of small numbers. *Psychological Bulletin, 76*(2), 105–110.","Naver Finance. (2026). *Historical ETF prices, trading volumes and net purchases by investor category* [Data set].","Samsung Asset Management. (2026). *KODEX ETF product information and benchmark indices* [Data set]."];
 const N=["fnnews, 9 March 2026, article 202603091815501425","Seoul Economic Daily, 17 July 2026, “Retail Investors Bet Against Market With Contrarian ETF Trades”","Herald Business, 28 July, 29 July and 3 August 2026, articles 10823183, 10825302 and 10829353"];
 const it=(arr)=>arr.flatMap((t,i)=>{const p=t.split(/(\*[^*]+\*)/).filter(Boolean); return p.map((q,j)=>({text:q.replace(/^\*|\*$/g,""),options:{italic:q.startsWith("*"),...(j===p.length-1&&i<arr.length-1?{breakLine:true}:{})}}));});
 const hw=(R-L-0.4)/2; const all=A.concat(B.slice(0,5)); X(s,it(all.slice(0,7)),L,1.5,hw,5.5,{fontSize:13,paraSpaceAfter:9}); X(s,it(all.slice(7)),L+hw+0.4,1.5,hw,5.5,{fontSize:13,paraSpaceAfter:9});
 const s2=slide("A4","Appendix","data, press and picture sources",null,"Sources for the data, the 2026 press context and the photos.");
 const bl=(t,arr,x,y,h)=>{X(s2,t,x,y,hw,0.34,{fontSize:15,bold:true,color:C.ink,valign:"middle"}); line(s2,x,y+0.38,hw,0,C.navy,1.5); X(s2,it(arr),x,y+0.5,hw,h,{fontSize:13,paraSpaceAfter:9});};
 bl("Data sources from the report",B.slice(5).map((t,i)=>t+[" Retrieved December 15, 2026, from finance.naver.com"," Retrieved December 15, 2026, from samsungfund.com/etf"][i]),L,1.5,1.6);
 bl("Press reports, used only for the 2026 context slide",["fnnews. (2026, March 9). Retail flows in KODEX Leverage and Inverse 2X, 3 to 5 March. en.fnnews.com/news/202603091815501425","Seoul Economic Daily. (2026, July 17). *Retail investors bet against market with contrarian ETF trades.* en.sedaily.com","Herald Business. (2026, July 28, July 29 and August 3). Retail ETF flows on 28 and 31 July. mbiz.heraldcorp.com, articles 10823183, 10825302 and 10829353","Course completions, the 91 and 64 example and the 60% one-day loss are from the Financial Services Commission (2026a)"],L+hw+0.4,1.5,4.6);
 bl("Photos, from Wikimedia Commons, all cropped",["Yeouido at night: Bryan Dorrough, CC BY 2.0. Market board: KBS (bada.kbs.co.kr), KOGL Type 1","Two dice: Jonathan Petersson, CC0. Single die: Anemonemma, CC BY-SA 4.0","Roulette: Conor Ogle, CC BY 2.0","Icons: Tabler Icons, MIT. Split arrow and iceberg: adapted from the Bain concept diagrams in our template library"],L,4.1,2.3);
}
}
(async()=>{await pres.writeFile({fileName:"stage1.pptx"});await H.finalize("stage1.pptx");console.log("ok");})();
