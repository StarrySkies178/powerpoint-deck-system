// Version 3: version 1's slides in the red template, with five slides from version 2
const V=require("./lib.js"),{pres,G,H}=V;
const BAR=pres.ChartType.bar,LN=pres.ChartType.line,fs=require("fs"),PH="/mnt/user-data/uploads/Powerpoint/Objects/Visual/photos/";
const SRC="Source: Naver Finance (2026); Samsung Asset Management (2026)",F="Arial",W=13.333,L=0.45,R=12.88;
const slide=V.slide,blank=V.blank;
const N6=(()=>{const {C,HH,X,rect,circ,line,poly,runs,icon,photo,bul,shape,chart}=V,DO=pres.ChartType.doughnut; const mid={valign:"middle"},cen={align:"center",valign:"middle"},wh={color:C.white};
// ---- version 6 analysis slides: one skeleton each
const HP=(s,x,y,w,h,t,f,o={})=>{s.addShape(o.first?"homePlate":"chevron",{x,y,w,h,fill:{color:f},line:{type:"none"},...(o.name?{objectName:o.name}:{})}); X(s,t,x+(o.first?0.1:0.3),y,w-(o.first?0.35:0.6),h,{fontSize:o.pt||15,bold:true,color:o.c||C.white,...cen});};
const corners=(s,x,y,w,h)=>{poly(s,[[x,y],[x+0.26,y],[x,y+0.26]],C.red); poly(s,[[x+w,y+h],[x+w-0.26,y+h],[x+w,y+h-0.26]],C.red);};
const S5=()=>{const s=slide("1a","The bet in 2026","in six headline sessions, retail investors traded against the market every time","Note: selected headline days from press reports, not the study's sample. Sources: fnnews, Seoul Economic Daily and Herald Business, citing Koscom (see appendix); Financial Services Commission (2026a)",
 "This slide is context from the press, not our sample tests. On the three falls, retail investors bought the bullish fund and sold the inverse fund. On the three rises they did the opposite. Look at how the colours swap sides. On the right, people who completed the mandatory course for these products more than tripled in under five months. And the bottom chart shows why it matters: after a 30 percent gain and a 30 percent loss, 100 becomes 91 in an ordinary fund and 64 in a 2x fund.");
 HP(s,L,1.4,8.25,0.42,"What retail investors traded, KRW billion",C.dg,{first:true}); HP(s,8.5,1.4,R-8.5,0.42,"Who joins, and the risk",C.red,{name:"grad:redR"});
 const cx0=3.15,cx1=4.75,sc=3.08/887,gy=[2.3,4.72],zh=2.28;
 [[0,C.ice,C.blue,"Market falls"],[1,C.pink,C.red,"Market rises"]].forEach(([k,f,c,t])=>{rect(s,L,gy[k],8.0,zh,f); X(s,t,L+0.12,gy[k]+0.06,1.7,0.3,{fontSize:14,bold:true,color:c,...mid});});
 X(s,"Sold",cx0-1.3,1.95,1.0,0.28,{fontSize:13,bold:true,color:C.dg,align:"right",...mid}); shape(s,"leftArrow",cx0-0.24,1.99,0.26,0.2,C.dg); shape(s,"rightArrow",cx1-0.02,1.99,0.26,0.2,C.dg); X(s,"Bought",cx1+0.3,1.95,1.2,0.28,{fontSize:13,bold:true,color:C.dg,...mid});
 rect(s,6.3,2.0,0.2,0.16,C.red); X(s,"Bullish 2×",6.55,1.95,0.9,0.26,{fontSize:12,...mid}); rect(s,7.45,2.0,0.2,0.16,C.blue); X(s,"Inverse 2×",7.7,1.95,0.9,0.26,{fontSize:12,...mid});
 [["3 to 4 Mar","−18.4%",415.5,886.6],["16 Jul","−6.4%",136.3,197.4],["28 Jul","−10.8%",144.6,294.1],["5 Mar","+9.6%",201.5,90],["15 Jul","+6.2%",302.7,115.3],["31 Jul","+17%",494.2,371.5]].forEach((d,i)=>{const g=i<3?0:1,y=gy[g]+0.38+(i%3)*0.62,h=0.5,wl=d[2]*sc,wr=d[3]*sc;
  rect(s,cx0-wl,y,wl,h,g?C.red:C.blue,{name:g?"grad:redL":"grad:blueL"}); rect(s,cx1,y,wr,h,g?C.blue:C.red,{name:g?"grad:blueR":"grad:redR"}); X(s,String(Math.round(d[2])),cx0-wl-0.6,y,0.52,h,{fontSize:13,bold:true,align:"right",...mid}); X(s,String(Math.round(d[3])),cx1+wr+0.08,y,0.6,h,{fontSize:13,bold:true,...mid});
  rect(s,cx0,y,cx1-cx0,h,C.white); X(s,[{text:d[0],options:{fontSize:12,color:C.dg,breakLine:true}},{text:"KOSPI "+d[1],options:{fontSize:13,bold:true,color:g?C.red:C.blue}}],cx0,y,cx1-cx0,h,cen);});
 const x=8.85,w=R-x; X(s,"Leveraged-product course completions, thousand",x,1.95,w,0.26,{fontSize:12,italic:true,color:C.dg});
 chart(s,BAR,[{name:"Completions, thousand",labels:["2024","2025","1 Jan to 21 May 2026"],values:[119.5,205.4,682.7]}],x-0.05,2.2,w+0.1,2.0,{barDir:"col",chartColors:[C.line,C.line,C.red],dataLabelFormatCode:"#,##0",dataLabelFontSize:13,dataLabelFontBold:true,barGapWidthPct:60,valAxisMinVal:0,valAxisMaxVal:800});
 line(s,x+1.75,3.12,x+2.75,2.5,C.text,1.75,{endArrowType:"triangle"}); s.addShape("ellipse",{x:x+1.82,y:2.6,w:0.82,h:0.4,fill:{color:C.white},line:{color:C.text,width:1.25}}); X(s,"×3.3",x+1.82,2.6,0.82,0.4,{fontSize:14,bold:true,...cen});
 corners(s,x,4.34,w,0.78); X(s,[{text:"“Buy when it falls, sell when it rises”",options:{italic:true,bold:true,fontSize:15,color:C.red,breakLine:true}},{text:"Seoul Economic Daily on retail ETF trades",options:{fontSize:12,color:C.dg}}],x+0.15,4.36,w-0.3,0.74,cen);
 X(s,"Value of 100 after +30%, then −30%",x,5.25,w,0.26,{fontSize:12,italic:true,color:C.dg});
 chart(s,LN,[{name:"1× fund",labels:["Start","After +30%","After −30%"],values:[100,130,91]},{name:"2× fund",labels:["Start","After +30%","After −30%"],values:[100,160,64]}],x-0.05,5.45,w-0.55,1.6,{chartColors:[C.g,C.red],lineSize:3,lineDataSymbol:"circle",lineDataSymbolSize:8,valAxisMinVal:35,valAxisMaxVal:198,showValue:false});
 s._mark=1; };
const S8=()=>{const s=slide("2a","Data and method","daily trading in three funds lets us separate the length of a run from its size","Note: standard errors follow Newey and West (1987) with five lags, and Driscoll and Kraay (1998) when funds or stocks are pooled. All samples end on 14 December 2026. "+SRC,
 "Top row, the data: three funds on the same index. Two are 2x funds that point in opposite directions, the third is the ordinary fund. Middle row, the measure: shares bought minus shares sold by individuals, divided by the fund's total volume. Bottom row, the method: we add competing explanations one step at a time. If the length of the run still matters after size is controlled, that is the signature of the gambler's fallacy.");
 const rw=1.75,bx=L+rw+0.3; [["database","Three funds",1.45,1.5],["scale","One measure",3.1,1.2],["adjustments","Three steps",4.45,2.5]].forEach(([ic,t,y,h],i)=>{rect(s,L,y,rw,h,C.red,{name:"grad:redD"}); icon(s,ic,L+rw/2-0.28,y+h/2-0.5,0.56,C.white,2); X(s,t,L,y+h/2+0.1,rw,0.36,{fontSize:16,bold:true,...wh,...cen}); if(i) line(s,bx,y-0.075,R,y-0.075,C.line,1,{dashType:"dash"});});
 const fw=(R-bx)/3; [["+2×","Bullish fund","KODEX Leverage","2,684 trading days\nfrom 5 January 2016","grad:redC",C.red],["−2×","Inverse fund","KODEX 200 Futures Inverse 2X","2,508 trading days\nfrom 23 September 2016","grad:blueC",C.blue],["1×","Ordinary fund","KODEX 200","2,684 trading days\nfrom 5 January 2016","grad:greyC",C.dg]].forEach(([m,n,k,d,g,c],i)=>{const x=bx+i*fw; circ(s,x+0.6,2.2,1.14,c,{shadow:true,name:g}); X(s,m,x,1.9,1.2,0.6,{fontSize:26,bold:true,...wh,...cen}); X(s,[{text:n,options:{bold:true,fontSize:16,color:c,breakLine:true}},{text:k,options:{fontSize:12.5,breakLine:true}},{text:d,options:{fontSize:12.5,color:C.dg}}],x+1.3,1.5,fw-1.32,1.4,mid);});
 let q=bx; [["Retail imbalance",1.84,C.navy],["=",0],["(",-1],["Shares individuals buy",2.33,C.red],["−",0],["Shares individuals sell",2.33,C.blue],[")",-1],["÷",0],["Total fund volume",1.84,C.g]].forEach(([t,w,c],i)=>{if(w===-1){X(s,t,q-0.02,3.28,0.18,0.8,{fontSize:40,color:C.navy,...cen}); q+=0.17;} else if(!w){circ(s,q+0.24,3.7,0.42,C.navy); X(s,t,q,3.47,0.48,0.46,{fontSize:20,bold:true,...wh,...cen}); q+=0.48+0.035;} else {const f=i===0; rect(s,q,3.35,w,0.7,f?c:C.white,{line:{color:c,width:2},shadow:true}); X(s,t,q+0.05,3.35,w-0.1,0.7,{fontSize:14.5,bold:true,color:f?C.white:c===C.g?C.dg:c,...cen}); q+=w+0.035;}});
 const sw=(R-bx+0.36)/3; [["1  Run length","rose","Days in a row the market fell or rose, up to the day before","Does **length** matter?"],["2  + Size of the move","E0737B","The market's move over the run and on the trading day itself","Or is it only **size**?"],["3  + All controls","red","Five-day return, ten-day volatility and the previous day's imbalance","Or only **persistence**?"]].forEach(([t,f,d,qn],i)=>{const x=bx+i*(sw-0.18),c=C[f]||f; HP(s,x,4.47,sw,0.62,t,c,{first:i===0,pt:16,c:i===0?C.navy:C.white}); X(s,d,x+(i?0.28:0.05),5.2,sw-0.5,0.75,{fontSize:14}); corners(s,x+(i?0.28:0.05),6.12,sw-0.5,0.72); X(s,runs(qn),x+(i?0.28:0.05)+0.12,6.12,sw-0.74,0.72,{fontSize:17,italic:true,...cen});});
};
const S10=()=>{const s=slide("2c","Size of the move","the same-day move explains most of this trading","Note: columns are implied by the Table 1 estimates with all controls, against a day with no market move. "+SRC,
 "What drives it? Run length alone explains 2 percent of the variation in the bullish fund. Add the market's move on the day and that jumps to 57 percent. The columns on the right show the response. Each 1 percent fall of up to 2 percent adds about ten and a half points of net buying, and each 1 percent rise removes almost nine. Beyond 2 percent the pale columns level off, but only because total volume surges on those days. Against usual volume, buying keeps rising.",{sx:4.85,sw:7.1});
 const pw=4.45; rect(s,0,1.32,pw,HH-1.32,C.navy,{name:"grad:navy"}); X(s,"How much of retail trading is explained?",0.45,1.5,3.8,0.6,{fontSize:17,bold:true,...wh}); X(s,"R² of retail imbalance, bullish fund",0.45,2.12,3.8,0.25,{fontSize:12,italic:true,color:"C9D3E6"});
 const don=(v,x,y,z,hs)=>s.addChart(DO,[{name:"R2 "+v,labels:["Explained","Other"],values:[v,100-v]}],{x,y,w:z,h:z,holeSize:hs,chartColors:[C.red,"3B4F78"],showLegend:false,showValue:false,showPercent:false,showLabel:false,showTitle:false,dataBorder:{pt:0,color:C.navy},dataNoEffects:true});
 don(57,0.75,2.38,2.95,64); X(s,"0.57",0.75,3.5,2.95,0.75,{fontSize:38,bold:true,...wh,...cen}); X(s,"with the same-day move",0.4,5.3,3.65,0.28,{fontSize:14,bold:true,...wh,...cen});
 [[0.45,1,"0.01","before"],[2.35,2,"0.02","with run length"]].forEach(([x,n,v,t])=>{don(n,x,5.85,1.1,66); X(s,[{text:v,options:{bold:true,fontSize:18,breakLine:true}},{text:t,options:{fontSize:12}}],x+1.12,6.02,0.95,0.75,{...wh,...mid});});
 const x=4.85,w=R-x; X(s,"How net buying of the bullish fund answers the day's move",x,1.43,w,0.35,{fontSize:17,bold:true,...mid}); X(s,"Percentage points of fund volume",x,1.78,w,0.25,{fontSize:12,italic:true,color:C.dg});
 const lb=["−4%","−3%","−2%","−1%","+1%","+2%","+3%","+4%"]; chart(s,BAR,[{name:"Net buying, points",labels:lb,values:[16.8,18.95,21.1,10.55,-8.77,-17.54,-16.48,-15.42]}],x-0.05,2.0,w+0.1,3.95,{barDir:"col",chartColors:[C.rose,C.rose,C.red,C.red,C.blue,C.blue,C.sky,C.sky],invertedColors:[C.rose,C.rose,C.red,C.red,C.blue,C.blue,C.sky,C.sky],dataLabelFormatCode:"+0.00;−0.00",dataLabelFontSize:14,dataLabelFontBold:true,catAxisLabelPos:"low",catAxisLabelFontSize:13,barGapWidthPct:28,valAxisMinVal:-21,valAxisMaxVal:24.5});
 X(s,[{text:"+10.55",options:{bold:true,fontSize:22,color:C.red}},{text:" per 1% fall",options:{fontSize:14}}],9.15,2.45,3.3,0.4,mid); X(s,"for moves of up to 2%",9.15,2.83,3.3,0.28,{fontSize:12,color:C.dg}); X(s,[{text:"−8.77",options:{bold:true,fontSize:22,color:C.blue}},{text:" per 1% rise",options:{fontSize:14}}],5.2,4.6,3.2,0.4,mid); X(s,"for moves of up to 2%",5.2,4.98,3.2,0.28,{fontSize:12,color:C.dg});
 rect(s,x,6.08,w,0.86,C.pink); icon(s,"stack-2",x+0.17,6.28,0.46,C.red); X(s,runs("Beyond 2% the columns level off only because **total volume surges**. Against usual volume, net buying keeps rising. The inverse fund is the mirror image"),x+0.82,6.08,w-0.95,0.86,{fontSize:14,...mid});
};
const S12=()=>{const s=slide("2e","Sequence of returns","the order still matters at the same size of move, but fades once all controls are added","Note: the report gives no t-statistic for the first step. A value of about 2 or more is significant at 5%. Drops are differences between the report's estimates. "+SRC,
 "This is the key test. Start on the left: one more day in the run adds 0.95 points in the bullish fund. Hold the size of the move fixed and only a small part disappears. 0.79 points survive, and that is clearly significant. The inverse fund shows the same thing. That is what the gambler's fallacy predicts. But in the last step we add the previous day's imbalance, and most of the rest goes. So part of the effect may simply be that trading persists from one day to the next.");
 const hx=[2.05,4.02,5.99],lw=1.5; X(s,"Points of net buying per extra day",L,1.4,1.5,0.62,{fontSize:12,italic:true,color:C.dg,...mid});
 HP(s,2.05,1.42,2.3,0.58,"Run length alone",C.rose,{first:true,pt:13.5,c:C.navy}); HP(s,4.17,1.42,2.5,0.58,"+ Size of the move",  "E0737B",{pt:13.5}); HP(s,6.49,1.42,2.5,0.58,"+ All controls",C.red,{pt:13.5});
 [["Bullish\nfund",C.red,2.15,[0.95,0.79,0.14],"W1",C.pink],["Inverse\nfund",C.blue,4.68,[0.54,0.48,0.33],"W2",C.ice]].forEach(([t,c,y,v,n,f])=>{rect(s,L,y,lw-0.1,2.35,c,{name:c===C.red?"grad:redD":"grad:blueV"}); X(s,t,L,y,lw-0.1,2.35,{fontSize:17,bold:true,...wh,...cen}); 
  const d1=+(v[0]-v[1]).toFixed(2),d2=+(v[1]-v[2]).toFixed(2); chart(s,BAR,[{name:n+" base",labels:["a","b","c","d","e"],values:[0,v[1],0,v[2],0]},{name:"Effect",labels:["a","b","c","d","e"],values:[v[0],0,v[1],0,v[2]]},{name:"Drop",labels:["a","b","c","d","e"],values:[0,d1,0,d2,0]}],2.0,y,6.95,2.35,{barDir:"col",barGrouping:"stacked",chartColors:[C.white,c,C.line],showValue:false,catAxisHidden:true,dataLabelPosition:"ctr",barGapWidthPct:22,valAxisMinVal:0,valAxisMaxVal:c===C.red?1.22:0.74});});
 line(s,L,4.59,8.95,4.59,C.line,1,{dashType:"dash"});
 s.addShape("chevron",{x:9.1,y:3.95,w:0.3,h:0.9,fill:{color:C.red},line:{type:"none"}});
 const x=9.55,w=R-x; [["check","Supports the fallacy",C.red,C.pink,["Survives at the **same size of move**","Also holds in typical daily moves (t = **2.78**, **2.60**)","Second test: with the five-day return fixed, a down day adds **0.67** and an up day **0.75** (t = 3.21, 3.35)"],1.42,3.1],["x","Weakens it",C.dg,C.panel,["Fades once the previous day's imbalance is added, so part may be **persistence**","Some inverse buying may be **hedging**"],4.68,2.35]].forEach(([ic,t,c,f,it,y,h])=>{rect(s,x,y,w,h,f); rect(s,x,y,w,0.46,c); icon(s,ic,x+0.12,y+0.09,0.28,C.white,4); X(s,t,x+0.5,y,w-0.55,0.46,{fontSize:14.5,bold:true,...wh,...mid}); bul(s,it,x+0.14,y+0.54,w-0.26,h-0.62,{fontSize:14,paraSpaceAfter:5,...mid});});
};
const S13=()=>{const s=slide("2f","Leverage","the 2× fund's larger response mostly reflects heavier trading there","Note: bubble areas are proportional to the numbers within each column. The last column is in standard deviations. "+SRC,
 "Retail investors also buy the ordinary fund on falls, but the 2x fund draws 3.8 times as much. Is that leverage? Look at how much retail imbalance normally varies in each fund. The 2x fund is about 3.4 times as variable every day. Divide one by the other and the two bubbles are nearly the same size. The gap that remains is small but significant. So the difference is mostly who trades the fund, not how strongly they react.");
 const cx=[2.75,5.7,8.4],ry=[3.0,5.5]; const hd=["Net buying per 1% fall","Normal daily variation","Scaled response"],sb=["points of volume, falls up to 2%","standard deviation, points","response ÷ variation"];
 hd.forEach((t,i)=>X(s,[{text:t,options:{bold:true,fontSize:15,color:i===2?C.red:C.text,breakLine:true}},{text:sb[i],options:{fontSize:12,italic:true,color:C.dg}}],cx[i]-1.4,1.38,2.8,0.55,cen));
 rect(s,cx[2]-1.2,1.98,2.4,4.95,C.pink,{line:{color:C.red,width:1.5,dashType:"dash"}});
 const dia=(v,m,D)=>D*Math.sqrt(v/m); [[["10.55",10.55,12.65,2.05],["12.65",12.65,12.65,2.05],["0.83",0.83,0.83,1.75]],[["2.77",2.77,12.65,2.05],["3.74",3.74,12.65,2.05],["0.74",0.74,0.83,1.75]]].forEach((row,r)=>row.forEach(([t,v,m,D],i)=>{const d=dia(v,m,D); circ(s,cx[i],ry[r],d,r?C.g:C.red,{shadow:true,name:r?"grad:greyC":"grad:redC"}); X(s,t,cx[i]-1,ry[r]-0.35,2,0.7,{fontSize:d>1.3?30:20,bold:true,...wh,...cen});}));
 [["2× fund",C.red],["Ordinary fund",C.dg]].forEach(([t,c],r)=>X(s,t,L,ry[r]-0.35,1.15,0.7,{fontSize:15,bold:true,color:c,...mid}));
 ry.forEach(y=>{[["÷",4.23],["=",7.0]].forEach(([t,x])=>{X(s,t,x-0.35,y-0.4,0.7,0.8,{fontSize:40,bold:true,color:C.navy,...cen});});}); line(s,L,4.25,7.15,4.25,C.line,1,{dashType:"dash"});
 [[cx[0],"×3.8"],[cx[1],"×3.4"]].forEach(([c,t])=>{rect(s,c-0.5,4.07,1.0,0.36,C.navy); X(s,t,c-0.5,4.07,1.0,0.36,{fontSize:14,bold:true,...wh,...cen});}); rect(s,cx[2]-0.95,4.09,1.9,0.36,C.red); X(s,"Small gap, t = 2.61",cx[2]-0.95,4.09,1.9,0.36,{fontSize:12,bold:true,...wh,...cen});
 const x=10.0,w=R-x; HP(s,x-0.1,1.42,w+0.1,0.56,"Who picks it?",C.navy,{pt:16}); 
 [["run","The overconfident","They trade more (Barber and Odean, 2000)"],["star","Lottery seekers","They like long shots (Kumar, 2009)"],["help-circle","Still open","Whether leverage itself changes behaviour"]].forEach(([ic,t,d],i)=>{const y=2.2+i*1.6; if(i) line(s,x,y-0.1,R,y-0.1,C.line,1,{dashType:"dash"}); circ(s,x+0.36,y+0.45,0.7,C.white,{line:{color:C.red,width:1.75}}); icon(s,ic,x+0.17,y+0.26,0.38,C.red); X(s,[{text:t,options:{bold:true,fontSize:14.5,breakLine:true}},{text:d,options:{fontSize:13,color:C.dg}}],x+0.88,y,w-0.88,1.35,mid);});
};
const S15=()=>{const s=slide("2h","Single-stock ETFs","the same response appears in the new funds of 2026","Sources: Naver Finance (2026); Samsung Asset Management (2026); Financial Services Commission (2026a, 2026b)",
 "In May 2026 Korea listed 2x ETFs on two individual stocks, Samsung Electronics and SK hynix. They give us a fresh test on far more volatile assets. The two stocks had as many up days as down days, yet 93.5 percent of retail net buying fell on down days. The scorecard compares them with the index funds. The size effect holds with all controls, though it is smaller per 1 percent. The streak effect is about as large, but this sample is too short to pin it down. And once again there is no reward afterwards.",{sx:L,sw:9});
 const w=8.75,x=L; X(s,"When did retail investors buy the bullish funds?",x,1.42,w,0.35,{fontSize:17,bold:true,...mid}); X(s,"28 May to 30 July 2026, % of total",x,1.77,w,0.24,{fontSize:12,italic:true,color:C.dg});
 const bx=x+1.35,bw=w-1.35,b1=2.1,b2=3.28,h=0.66; poly(s,[[bx,b1+h],[bx+bw/2,b1+h],[bx+bw*0.935,b2],[bx,b2]],C.ice); rect(s,bx,b1,bw/2,h,C.blue,{name:"grad:blueV"}); rect(s,bx+bw/2,b1,bw/2,h,C.rose); rect(s,bx,b2,bw*0.935,h,C.blue,{name:"grad:blueV"}); rect(s,bx+bw*0.935,b2,bw*0.065,h,C.rose); line(s,bx+bw/2,b1+h,bx+bw*0.935,b2,C.blue,1,{dashType:"dash"});
 X(s,"Stock-days",x,b1,1.3,h,{fontSize:15,bold:true,...mid}); X(s,"Net buying",x,b2,1.3,h,{fontSize:15,bold:true,...mid}); X(s,"44 down days",bx,b1,bw/2,h,{fontSize:16,bold:true,...wh,...cen}); X(s,"44 up days",bx+bw/2,b1,bw/2,h,{fontSize:16,bold:true,...cen}); X(s,"93.5% on down days",bx,b2,bw*0.935,h,{fontSize:24,bold:true,...wh,...cen}); X(s,"6.5%",bx+bw*0.935-0.1,b2+h+0.02,bw*0.065+0.15,0.25,{fontSize:12,bold:true,...cen});
 const N={type:"none"},o=(t,k={})=>({text:t,options:{fontFace:F,fontSize:14,color:C.text,valign:"middle",align:"center",...k}}),hd=(t,k={})=>o(t,{bold:true,color:C.white,fill:{color:C.red},...k}),ln={type:"solid",color:C.line,pt:0.75},ce=(t,k={})=>o(t,{border:[N,N,ln,N],...k});
 s.addTable([[hd("Does the pattern repeat?",{align:"left"}),hd("Index 2× fund"),hd("Single-stock funds"),hd("Verdict")],
  [ce("Net buying per 1% fall",{bold:true,align:"left"}),ce("+10.55, up to 2%"),ce("+1.13 (t = −9.38)"),ce("Yes, but smaller",{bold:true,color:C.red,fill:{color:C.pink}})],
  [ce("One more down day",{bold:true,align:"left"}),ce("+0.95"),ce("+0.78 (t = 0.97)"),ce("Similar, imprecise",{bold:true,color:C.dg,fill:{color:C.panel}})],
  [ce("Reward after heavy buying",{bold:true,align:"left"}),ce("None (t = −1.48)"),ce("None (t = −0.20, −0.02)"),ce("Yes, still no reward",{bold:true,color:C.red,fill:{color:C.pink}})]],{x,y:4.4,w,colW:[2.75,1.7,2.25,2.05],rowH:[0.46,0.68,0.68,0.68],margin:[0.03,0.08,0.03,0.08]});
 const px=9.65,pw=W-px; rect(s,px,1.32,pw,HH-1.32,C.red,{name:"grad:redD"}); circ(s,px+0.85,2.1,0.95,C.white); icon(s,"cpu",px+0.54,1.79,0.62,C.red,2); X(s,"Two stocks,\n2× each",px+1.5,1.65,2.05,0.9,{fontSize:17,bold:true,...wh,...mid});
 [["Stocks","Samsung Electronics and SK hynix"],["Listed","27 May 2026: 14 bullish and 2 inverse ETFs"],["Deposit","KRW 30 million in cash from 31 July, up from 10 million"],["Sample","272 stock-days to 14 December"]].forEach(([a,b],i)=>{const y=2.85+i*1.08; line(s,px+0.35,y,W-0.45,y,"E9A3A9",0.75); X(s,[{text:a,options:{bold:true,fontSize:15,breakLine:true}},{text:b,options:{fontSize:13.5}}],px+0.35,y+0.06,pw-0.75,0.98,{...wh,...mid});});
};
const S9=()=>{const s=slide("2b","Length of the run","retail investors buy the bullish fund after falls and the inverse fund after rises","Note: error bars are 95% confidence intervals; groups of 113 to 664 days; days after an unchanged close are omitted; unlabelled points are read from the report's Figure 1. Photo: Eva K., CC BY-SA 2.5. "+SRC,
 "Here is the headline fact. Red is the bullish fund, blue is the inverse fund. After four or more falls, net buying of the bullish fund is plus 3.92 percent of volume. After four or more rises it is minus 3.16. The inverse fund is the mirror image. Each extra day adds about one point in the bullish fund and half a point in the inverse fund.");
 const x0=L,x2=R,xm=(x0+x2)/2; rect(s,x0,1.38,xm-x0-0.04,1.15,C.blue,{name:"grad:blueL"}); rect(s,xm+0.04,1.38,x2-xm-0.04,1.15,C.red,{name:"grad:redL"}); photo(s,"bull-and-bear-frankfurt",x0,1.38,1.9,1.15,0.32,0.795,2.63,"Bear statue at the Frankfurt stock exchange"); photo(s,"bull-and-bear-frankfurt",x2-1.9,1.38,1.9,1.15,0.935,0.40,2.63,"Bull statue at the Frankfurt stock exchange");
 X(s,[{text:"After falls",options:{fontSize:22,bold:true,breakLine:true}},{text:"+0.95 points per extra day, bullish fund",options:{fontSize:15}}],x0+2.1,1.38,4.0,1.15,{...wh,...mid}); X(s,[{text:"After rises",options:{fontSize:22,bold:true,breakLine:true}},{text:"+0.54 points per extra day, inverse fund",options:{fontSize:15}}],xm+0.25,1.38,x2-xm-2.35,1.15,{...wh,...mid,align:"right"});
 rect(s,x0,2.53,xm-x0-0.04,4.5,"EEF3F9"); rect(s,xm+0.04,2.53,x2-xm-0.04,4.5,"FDF1F2");
 X(s,"Retail net buying, % of fund volume",x0+0.15,2.58,4,0.25,{fontSize:12,italic:true,color:C.dg});
 s.addShape("rect",{x:x0,y:2.75,w:x2-x0,h:4.28,fill:{color:C.white},line:{type:"none"},objectName:"CHART:fig1"});
};
const S14=()=>{const s=slide("2g","Market timing","betting on reversals earns no reliable timing advantage","Note: returns start at the close of the trading day after the run and measure fund performance, not realised investor returns. "+SRC,
 "Does it pay? After four or more falls the bullish fund returned 0.58 percent over the next five days. On any day it returns 0.58 percent. Exactly the same. After three falls it lost money, and the inverse fund did worse than usual after rallies. Every formal test says the same. Other studies find reversals over years, and US individuals seem to be rewarded for stepping in. We find nothing like that here.");
 rect(s,0,1.32,5.1,3.55,C.red,{name:"grad:redD"}); X(s,"0.58%",0.45,1.55,4.4,1.1,{fontSize:66,bold:true,...wh,...mid}); X(s,"after four or more falls, bullish fund",0.5,2.6,4.4,0.3,{fontSize:14,...wh,...mid}); line(s,0.5,3.05,4.6,3.05,C.white,1); X(s,"0.58%",0.45,3.15,4.4,1.0,{fontSize:66,bold:true,color:"F7C9CD",...mid}); X(s,"on any day, bullish fund",0.5,4.2,4.4,0.3,{fontSize:14,...wh,...mid});
 const ax=8.45,aw=3.95,v2x=v=>ax+(v+1.6)/2.4*aw; X(s,"Average fund return over the next five trading days, %",5.5,1.42,7.3,0.3,{fontSize:13,italic:true,color:C.dg}); circ(s,8.1,1.92,0.17,C.red); X(s,"After the run",8.28,1.79,1.3,0.26,{fontSize:12,...mid}); circ(s,9.75,1.92,0.17,C.white,{line:{color:C.dg,width:2}}); X(s,"All days",9.93,1.79,1.2,0.26,{fontSize:12,...mid});
 line(s,v2x(0),2.15,v2x(0),4.72,C.g,1,{dashType:"dash"}); X(s,"0",v2x(0)-0.2,4.68,0.4,0.2,{fontSize:11,align:"center",color:C.dg});
 [["Bullish fund, 3 falls",-0.41,0.58],["Bullish fund, 4+ falls",0.58,0.58],["Inverse fund, 4 rises",-1.50,-0.64],["Inverse fund, 5+ rises",-1.13,-0.64]].forEach(([t,a,b],i)=>{const y=2.42+i*0.62; if(i%2===0) rect(s,5.5,y-0.28,R-5.5,0.6,C.panel,{}); X(s,t,5.6,y-0.25,2.4,0.5,{fontSize:14,bold:true,...mid}); if(a!==b){line(s,v2x(a),y,v2x(b),y,C.rose,6);} circ(s,v2x(b),y,0.3,C.white,{line:{color:C.dg,width:2.25}}); circ(s,v2x(a),y,a===b?0.17:0.26,C.red); const f=v=>(v>0?"+":"−")+Math.abs(v).toFixed(2); if(a!==b) X(s,f(a),v2x(a)-0.75,y-0.15,0.55,0.3,{fontSize:13,bold:true,color:C.red,align:"right",...mid}); X(s,f(b),v2x(b)+0.2,y-0.15,0.6,0.3,{fontSize:13,bold:true,...mid});});
 line(s,v2x(0),2.15,v2x(0),4.72,C.g,1,{dashType:"dash"});
 const y=5.1,cw=2.95,g=0.21; X(s,"",0,0,0.1,0.1); [["Longer runs of rises, inverse fund","Trend inconclusive","t = −1.33"],["Heaviest fifth of bullish buying, market","0.34 points lower","t = −1.48"],["Heaviest fifth, single-stock, next day","No higher","t = −0.20"],["Heaviest fifth, single-stock, five days","No higher","t = −0.02"]].forEach(([a,b,t],i)=>{const x=L+i*(cw+g); rect(s,x,y,cw,1.05,C.white,{line:{color:C.line,width:1},shadow:true}); circ(s,x+0.45,y+0.52,0.56,C.dg); icon(s,"x",x+0.25,y+0.32,0.4,C.white,4); X(s,[{text:a,options:{fontSize:12,color:C.dg,breakLine:true}},{text:b,options:{fontSize:14,bold:true,breakLine:true}},{text:t,options:{fontSize:12,color:C.red,bold:true}}],x+0.88,y+0.04,cw-0.95,0.97,mid);});
 X(s,runs("**Others find more:** past losers win over years (De Bondt and Thaler, 1985), and US stocks tended to rise after heavy individual buying (Kaniel et al., 2008). We find no such reward within five days."),L,6.35,R-L,0.6,{fontSize:13.5,...mid});
};
return {S5,S8,S9,S10,S12,S13,S14,S15};})();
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
{const s=blank("This is the Hana Bank dealing room on 6 May 2026, when the KOSPI jumped 6.45 percent and closed above 7,000 for the first time. After a day like this, do retail investors ride the rally or bet against it? Three parts. First the bet: why 2026 makes the question urgent, and what theory predicts. Then the evidence, one question at a time. Then the verdict, and what we cannot see."); {const ih=7.5,iw=ih*1200/803,w=8.65; s.addImage({path:__dirname+"/kospi-7000.png",x:0,y:0,w:iw,h:ih,sizing:{type:"crop",x:(iw-w)*0.53,y:0,w,h:ih},altText:"Hana Bank dealing room in Seoul on 6 May 2026, when the KOSPI closed above 7,000 for the first time"});}
 s.addShape("rect",{x:0,y:6.3,w:8.65,h:1.2,fill:{color:"0A1730"},line:{type:"none"},objectName:"FADE"}); V.poly(s,[[7.3,0],[W,0],[W,7.5],[8.45,7.5]],C.white); V.poly(s,[[7.16,0],[7.3,0],[8.45,7.5],[8.31,7.5]],C.navy);
 X(s,"Agenda",8.75,0.7,4,0.6,{fontSize:32,bold:true,color:C.ink,valign:"middle"}); line(s,8.75,1.4,R-8.75,0,C.navy,1.5);
 const it=[["1","The bet",["Retail flows in six sessions of 2026","Three ways to read a falling market"]],["2","The evidence",["Data and method","Length, size and volatility","Sequence of returns","Leverage, timing and single stocks"]],["3","The verdict",["Which investor fits the evidence","What we can and cannot see"]]];
 let y=1.68; it.forEach(([n,h,ss])=>{X(s,n,8.75,y,0.55,0.6,{fontSize:36,bold:true,color:C.navy,valign:"middle"}); X(s,h,9.4,y,3.4,0.6,{fontSize:20,bold:true,color:C.ink,valign:"middle"}); y+=0.64; X(s,ss.map((t,i)=>({text:t,options:{breakLine:i<ss.length-1}})),9.4,y,3.5,ss.length*0.3,{fontSize:14,color:C.grey,paraSpaceAfter:4}); y+=ss.length*0.3+0.3;});
 X(s,"Appendix",9.4,y,3.4,0.4,{fontSize:16,bold:true,color:C.g2,valign:"middle"});
 X(s,"KOSPI closes above 7,000 for the first time, Hana Bank dealing room, Seoul, 6 May 2026 (press photo)",0.3,7.1,7.6,0.24,{fontSize:11,color:C.white});}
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
N6.S5();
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
N6.S8();
N6.S9();
N6.S10();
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
N6.S12();
N6.S13();
N6.S14();
N6.S15();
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
 bl("Photos, all cropped",["Yeouido at night: Bryan Dorrough, CC BY 2.0","Two dice: Jonathan Petersson, CC0. Single die: Anemonemma, CC BY-SA 4.0","Roulette: Conor Ogle, CC BY 2.0. Bull and bear, Frankfurt: Eva K., CC BY-SA 2.5","KOSPI at 7,000: press photo, Hana Bank dealing room, 6 May 2026. Others from Wikimedia Commons","Icons: Tabler Icons, MIT. Split arrow and iceberg: adapted from the Bain concept diagrams in our template library"],L,4.1,2.3);
}
}
(async()=>{await pres.writeFile({fileName:"stage1.pptx"});await H.finalize("stage1.pptx");console.log("ok");})();
