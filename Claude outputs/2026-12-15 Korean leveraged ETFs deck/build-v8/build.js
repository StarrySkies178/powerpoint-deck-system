// Version 3: version 1's slides in the red template, with five slides from version 2
const V=require("./lib.js"),{pres,G,H}=V;
const BAR=pres.ChartType.bar,LN=pres.ChartType.line,fs=require("fs"),PH="/mnt/user-data/uploads/Powerpoint/Objects/Visual/photos/";
const SRC="Source: Naver Finance (2026); Samsung Asset Management (2026)",F="Arial",W=13.333,L=0.45,R=12.88;
const slide=V.slide,blank=V.blank;
const N6=(()=>{const {C,HH,X,rect,circ,line,poly,runs,icon,photo,bul,shape,chart}=V,DO=pres.ChartType.doughnut; const mid={valign:"middle"},cen={align:"center",valign:"middle"},wh={color:C.white};
// ---- version 8 analysis slides: flat red and grey, one reference page each
const K="1A1A1A",DG="5F5F5F",MG="A6A6A6",LG="D9D9D9",RD=C.red,PK="FBE4E6";
const dash={dashType:"dash"};
const sq=(s,n,x,y)=>{rect(s,x,y,0.32,0.32,RD); X(s,String(n),x,y,0.32,0.32,{fontSize:14,bold:true,...wh,...cen});};
const let_=(s,n,x,y)=>{circ(s,x+0.16,y+0.16,0.32,RD); X(s,n,x,y,0.32,0.32,{fontSize:14,bold:true,...wh,...cen});};
const hd1=(s,n,t,x,y,w,o={})=>{sq(s,n,x,y); X(s,t,x+0.42,y-0.02,w-0.42,0.36,{fontSize:15,bold:true,...mid,...o}); line(s,x,y+0.4,x+w,y+0.4,RD,1.25);};
const uh=(s,t,x,y,w,o={})=>{X(s,t,x,y,w,0.34,{fontSize:15,bold:true,...cen,...o}); line(s,x,y+0.4,x+w,y+0.4,DG,1);};
const cap=(s,t,x,y,w,o={})=>X(s,t,x,y,w,0.26,{fontSize:12.5,italic:true,bold:true,color:DG,...mid,...o});
const tri=(s,cx,y)=>poly(s,[[cx-0.24,y],[cx+0.24,y],[cx,y+0.17]],RD);
const take=(s,t,x,y,w,h)=>{tri(s,x+w/2,y-0.22); rect(s,x,y,w,h,C.white,{line:{color:K,width:1}}); X(s,runs(t),x+0.1,y,w-0.2,h,{fontSize:13.5,...cen});};
const key=(s,items,x,y)=>{let q=x; items.forEach(([c,t,w])=>{rect(s,q,y+0.06,0.2,0.15,c); X(s,t,q+0.27,y,w,0.27,{fontSize:12,...mid}); q+=w+0.4;});};
const bub=(s,t,cx,cy,w=0.8)=>{s.addShape("ellipse",{x:cx-w/2,y:cy-0.17,w,h:0.34,fill:{color:C.white},line:{color:K,width:1}}); X(s,t,cx-w/2,cy-0.17,w,0.34,{fontSize:12.5,bold:true,...cen});};
const vd=(s,x,y1,y2)=>line(s,x,y1,x,y2,"BFBFBF",1,dash), hdv=(s,x1,x2,y)=>line(s,x1,y,x2,y,"BFBFBF",1,dash);
const corners=(s,x,y,w,h)=>{poly(s,[[x,y],[x+0.24,y],[x+0.24,y+0.07],[x+0.07,y+0.07],[x+0.07,y+0.24],[x,y+0.24]],RD); const a=x+w,b=y+h; poly(s,[[a,b],[a-0.24,b],[a-0.24,b-0.07],[a-0.07,b-0.07],[a-0.07,b-0.24],[a,b-0.24]],RD);};
const ch=(s,t,d,x,y,w,h,o={})=>chart(s,t,d,x,y,w,h,{dataLabelFontSize:12.5,catAxisLabelFontSize:12,barGapWidthPct:70,catAxisLineColor:K,...o});
const N0={type:"none"},ol=(c,p,t)=>({type:t||"solid",color:c,pt:p}),tc=(t,k={})=>({text:t,options:{fontFace:F,fontSize:13,color:K,valign:"middle",...k}});
const th=(t,k={})=>tc(t,{bold:true,color:C.white,fill:{color:RD},border:[N0,N0,N0,N0],...k}),td=(t,k={})=>tc(t,{border:[N0,N0,ol("BFBFBF",0.75),N0],...k});

// 5: DoubleClick s4 (grey and red header chevrons, A and B drivers, quote corners, three takeaway boxes)
const S5=()=>{const s=slide("1a","The bet in 2026","in six headline sessions, retail investors traded against the market every time","Note: selected headline days from press reports, not the study's sample. Sources: fnnews, Seoul Economic Daily and Herald Business, citing Koscom (see appendix); Financial Services Commission (2026a)",
 "This slide is context from the press, not our sample tests. On the three falls, retail investors bought the bullish fund and sold the inverse fund. On the three rises they did the opposite. In the middle, people who completed the mandatory course for these products more than tripled in under five months. On the right is why it matters: after a 30 percent gain and a 30 percent loss, 100 becomes 91 in an ordinary fund and 64 in a 2x fund.");
 const t1=1.42,bh=0.37,wi={bold:true,italic:true,fontSize:15}; s.addShape("homePlate",{x:L,y:t1,w:6.35,h:bh,fill:{color:"EDEDED"},line:{type:"none"}}); X(s,"Retail flows",L,t1,6.1,bh,{...wi,...cen}); s.addShape("chevron",{x:6.66,y:t1,w:R-6.66,h:bh,fill:{color:RD},line:{type:"none"}}); X(s,"Why it matters",6.66,t1,R-6.66,bh,{...wi,...wh,...cen});
 const lw=6.1; X(s,"Retail net purchases, KRW billion",L,1.9,3.2,0.27,{fontSize:12.5,...mid}); key(s,[[RD,"Bullish 2×",0.85],[DG,"Inverse 2×",0.85]],4.0,1.9);
 const lb=["3 to 4 Mar","16 Jul","28 Jul","5 Mar","15 Jul","31 Jul"]; ch(s,BAR,[{name:"Bullish 2×",labels:lb,values:[886.6,197.4,294.1,-201.5,-302.7,-494.2]},{name:"Inverse 2×",labels:lb,values:[-415.5,-136.3,-144.6,90,115.3,371.5]}],L+0.65,2.42,lw-0.65,2.75,{barDir:"col",barGrouping:"clustered",chartColors:[RD,DG],catAxisLabelPos:"low",dataLabelFormatCode:"+#,##0;−#,##0",barGapWidthPct:45,valAxisMinVal:-620,valAxisMaxVal:1000});
 const kx=L+0.75,cw=(lw-0.85)/6; cap(s,"Market falls",kx,2.2,cw*3,{align:"center",color:K}); cap(s,"Market rises",kx+cw*3,2.2,cw*3,{align:"center",color:K}); vd(s,kx+cw*3,2.3,5.5);
 X(s,"KOSPI",L,5.2,0.7,0.28,{fontSize:12.5,bold:true,italic:true,...mid}); ["−18.4%","−6.4%","−10.8%","+9.6%","+6.2%","+17%"].forEach((t,i)=>X(s,t,kx+i*cw,5.2,cw,0.28,{fontSize:12.5,bold:true,...cen}));
 const ax=6.95,aw=2.75,bx=10.08,bw=R-bx; vd(s,6.74,1.95,5.55); vd(s,9.88,1.95,5.55);
 [[ax,aw,"A","More people join","Course completions, thousand"],[bx,bw,"B","A 2× fund cuts deeper","100 after +30%, then −30%"]].forEach(([x,w,n,t,u])=>{let_(s,n,x,1.9); X(s,t,x+0.4,1.88,w-0.4,0.36,{fontSize:15,bold:true,color:RD,...mid}); X(s,u,x,2.3,w,0.26,{fontSize:12.5,...mid});});
 ch(s,BAR,[{name:"Completions",labels:["2024","2025","2026 to May"],values:[119.5,205.4,682.7]}],ax-0.05,2.75,aw+0.1,1.75,{barDir:"col",chartColors:[LG,LG,RD],dataLabelFormatCode:"#,##0",valAxisMinVal:0,valAxisMaxVal:800});
 line(s,ax+1.0,3.5,ax+1.75,2.98,K,1.25,{endArrowType:"triangle"}); bub(s,"×3.3",ax+1.3,3.28,0.66);
 ch(s,LN,[{name:"1× fund",labels:["Start","+30%","−30%"],values:[100,130,91]},{name:"2× fund",labels:["Start","+30%","−30%"],values:[100,160,64]}],bx-0.05,2.5,bw-0.45,2.0,{chartColors:[MG,RD],lineSize:2.25,lineDataSymbol:"circle",lineDataSymbolSize:6,valAxisMinVal:35,valAxisMaxVal:190,showValue:false});
 corners(s,ax,4.62,aw,0.88); X(s,[{text:"“Buy when it falls,\nsell when it rises”",options:{italic:true,fontSize:13.5,bold:true,breakLine:true}},{text:"Seoul Economic Daily",options:{italic:true,fontSize:12,color:DG}}],ax+0.12,4.64,aw-0.24,0.84,cen);
 bul(s,["Daily reset deepens losses","One session can cost **up to 60%**"],bx,4.6,bw,0.88,{fontSize:13,paraSpaceAfter:3,...mid});
 take(s,"They **bought the bullish fund on every fall** and sold it on every rise, and did the reverse in the inverse fund",L,5.95,lw,0.95); take(s,"**New traders** are entering leveraged products",ax,5.95,aw,0.95); take(s,"A wrong bet on a rebound **costs more** at 2×",bx,5.95,bw,0.95);
};
// 8: DoubleClick s6 and Starlight s5 (tables with red headers, grey tiles), Baincraft s12 (dashed formula box)
const S8=()=>{const s=slide("2a","Data and method","daily trading in three funds lets us separate the length of a run from its size","Note: standard errors follow Newey and West (1987) with five lags, and Driscoll and Kraay (1998) when funds or stocks are pooled. All samples end on 14 December 2026. "+SRC,
 "First the data: three funds from the same provider. Two are 2x funds that point in opposite directions, the third is the ordinary fund. Next the measure: shares bought minus shares sold by individuals, divided by the fund's total volume. Then the method: we add competing explanations one step at a time. If the length of the run still matters after size is controlled, that is the signature of the gambler's fallacy.");
 const w1=7.6; hd1(s,1,"Two 2× funds show both sides of a reversal trade",L,1.42,w1); const c={align:"center"};
 s.addTable([[th("Fund"),th("Role",c),th("Daily target",c),th("Start",c),th("Days",c)],
  [td("KODEX Leverage",{bold:true}),td("Bullish",{...c,bold:true,color:RD}),td("+2× KOSPI 200",c),td("5 Jan 2016",c),td("2,684",c)],
  [td("KODEX 200 Futures Inverse 2X",{bold:true}),td("Inverse",{...c,bold:true}),td("−2× KOSPI 200 futures",c),td("23 Sep 2016",c),td("2,508",c)],
  [td("KODEX 200",{bold:true}),td("Ordinary",{...c,bold:true,color:DG}),td("1× KOSPI 200",c),td("5 Jan 2016",c),td("2,684",c)]],{x:L,y:1.95,w:w1,colW:[2.92,0.95,2.0,1.13,0.6],rowH:[0.38,0.44,0.44,0.44],margin:[0.03,0.03,0.03,0.05]});
 const x2=8.4,w2=R-x2; hd1(s,2,"One measure of net buying",x2,1.42,w2); rect(s,x2,1.98,w2,1.02,C.white,{line:{color:RD,width:1.25,dashType:"dash"}});
 X(s,"Retail imbalance  =",x2+0.12,1.98,1.75,1.02,{fontSize:13.5,bold:true,...mid}); X(s,"Shares bought − shares sold",x2+1.85,2.07,w2-1.95,0.4,{fontSize:13.5,...cen}); line(s,x2+1.9,2.49,R-0.15,2.49,K,1.25); X(s,"Total share volume of the fund",x2+1.85,2.52,w2-1.95,0.4,{fontSize:13.5,...cen});
 bul(s,["Counts individuals only, in **% of fund volume**","Positive means **net buying**"],x2,3.08,w2,0.6,{fontSize:13,paraSpaceAfter:2,...mid});
 hd1(s,3,"Each step adds a competing explanation for the same trades",L,3.98,R-L); const g=0.1,cw=[2.6,5.3,R-L-2.6-5.3-2*g],cx=[L,L+cw[0]+g,L+cw[0]+cw[1]+2*g];
 ["Step","What enters the test","Question it answers"].forEach((t,i)=>{rect(s,cx[i],4.5,cw[i],0.36,RD); X(s,t,cx[i],4.5,cw[i],0.36,{fontSize:14,bold:true,italic:true,...wh,...cen});});
 [["1. Run length","Days in a row the market fell (bullish fund) or rose (inverse fund), up to the day before","Does buying rise with run **length**?"],["2. Size of the move","The market's move over the run and on the trading day, with moves beyond 2% estimated separately","Or is length only a stand-in for **size**?"],["3. All controls","Five-day return, ten-day volatility, previous day's imbalance","Or is it only **persistence** in trading?"]].forEach((r,i)=>{const y=4.95+i*0.68; rect(s,cx[0],y,cw[0],0.58,"E4E4E4"); X(s,r[0],cx[0]+0.15,y,cw[0]-0.2,0.58,{fontSize:14,bold:true,...mid}); X(s,r[1],cx[1]+0.1,y,cw[1]-0.2,0.58,{fontSize:13.5,...mid}); X(s,runs(r[2]),cx[2]+0.1,y,cw[2]-0.15,0.58,{fontSize:13.5,...mid}); if(i<2) hdv(s,cx[1],R,y+0.63);});
};
// 9: Vaccine s3 (two headed periods over one chart, numbered reading on the right)
const S9=()=>{const s=slide("2b","Length of the run","retail investors buy the bullish fund after falls and the inverse fund after rises","Note: error bars are 95% confidence intervals; groups of 113 to 664 days; days after an unchanged close are omitted; unlabelled points are read from the report's Figure 1. "+SRC,
 "Here is the headline fact. Red is the bullish fund, grey is the inverse fund. After four or more falls, net buying of the bullish fund is plus 3.92 percent of volume. After four or more rises it is minus 3.16. The inverse fund is the mirror image. Each extra day adds about one point in the bullish fund and half a point in the inverse fund. But longer runs are also larger moves, so we must test size next.");
 const w=8.5,x=L; X(s,"Retail net buying by days in a row the market fell or rose, 2016 to 2026",x,1.4,w,0.28,{fontSize:13.5,bold:true,...mid}); X(s,"% of fund volume",x,1.67,2.5,0.25,{fontSize:12,italic:true,color:DG,...mid});
 [["After falls",x+0.55],["After rises",x+w/2+0.15]].forEach(([t,q])=>{const hw=w/2-0.7; X(s,t,q,1.98,hw,0.32,{fontSize:15,bold:true,color:RD,...cen}); line(s,q,2.34,q+hw,2.34,DG,1);});
 s.addShape("rect",{x,y:2.4,w,h:4.55,fill:{color:C.white},line:{type:"none"},objectName:"CHART:fig1"});
 const x2=9.4,w2=R-x2; vd(s,9.15,1.45,6.9); X(s,"How to read it",x2,1.4,w2,0.36,{fontSize:16,bold:true,color:RD,...mid}); line(s,x2,1.82,R,1.82,"BFBFBF",1);
 [["The bullish fund flips",["**+3.92%** after four or more falls","**−3.16%** after four or more rises"]],["The inverse fund mirrors it",["**−2.73%** after four or more falls","**+3.42%** after four or more rises"]],["Every extra day adds demand",["**+0.95** points in the bullish fund","**+0.54** points in the inverse fund"]],["Size must be tested next",["Longer runs are also larger moves"]]].reduce((y,[t,b],i)=>{circ(s,x2+0.15,y+0.17,0.3,RD); X(s,String(i+1),x2,y+0.02,0.3,0.3,{fontSize:13,bold:true,...wh,...cen}); X(s,t,x2+0.4,y,w2-0.4,0.34,{fontSize:14,bold:true,...mid}); const n=i===3?1:2,h=n*0.27+0.06; bul(s,b,x2+0.4,y+0.36,w2-0.4,h,{fontSize:13.5,paraSpaceAfter:2}); return y+0.36+h+0.28;},2.02);
};
// 10: Starlight s4 (three headed columns, dashed dividers, donut, triangles to the reading)
const S10=()=>{const s=slide("2c","Size of the move","the same-day move explains most of this trading","Note: responses are Table 1 estimates with all controls, in percentage points of fund volume; t-statistics are in the appendix. "+SRC,
 "What drives it? On the left, run length alone explains 2 percent of the variation in the bullish fund. Add the market's move on the day and that jumps to 57 percent. In the middle, each 1 percent fall of up to 2 percent adds about ten and a half points of net buying in the bullish fund, and the inverse fund mirrors it. On the right, for moves beyond 2 percent, the extra response is small and reversed. That is only because total volume surges on those days. Against usual volume, buying keeps rising.");
 const w=3.85,g=0.44,xs=[0,1,2].map(i=>L+i*(w+g)); ["Size explains most trading","Each 1% moves net buying","Beyond 2% it levels off"].forEach((t,i)=>{hd1(s,i+1,t,xs[i],1.42,w); if(i) vd(s,xs[i]-g/2,1.45,6.9); tri(s,xs[i]+w/2,5.42);});
 cap(s,"R² of retail imbalance, bullish fund",xs[0],1.9,w,{align:"center"}); s.addChart(DO,[{name:"R2",labels:["Explained by the same-day move","Not explained"],values:[57,43]}],{x:xs[0]+0.72,y:2.15,w:2.4,h:2.4,holeSize:55,chartColors:[RD,LG],showLegend:false,showValue:false,showPercent:false,showLabel:false,showTitle:false,dataBorder:{pt:1.5,color:C.white},dataNoEffects:true}); X(s,"0.57",xs[0]+0.72,2.95,2.4,0.8,{fontSize:24,bold:true,...cen});
 [["Before","0.01",DG],["+ Run length","0.02",DG],["+ Same-day move","0.57",RD]].forEach(([t,v,c],i)=>{const cx=xs[0]+0.6+i*1.28; s.addShape("ellipse",{x:cx-0.36,y:4.62,w:0.72,h:0.32,fill:{color:c},line:{type:"none"}}); X(s,v,cx-0.36,4.62,0.72,0.32,{fontSize:12.5,bold:true,...wh,...cen}); X(s,t,cx-0.68,4.96,1.36,0.26,{fontSize:12,...cen});});
 [[1,"Points per 1% move, up to 2%",[10.55,-8.77],[-8.84,7.33]],[2,"Points per further 1%, beyond 2%",[-2.15,1.06],[2.06,-0.59]]].forEach(([k,t,a,b])=>{cap(s,t,xs[k],1.9,w,{align:"center"}); ch(s,BAR,[{name:"Bullish 2×",labels:["Market falls","Market rises"],values:a},{name:"Inverse 2×",labels:["Market falls","Market rises"],values:b}],xs[k],2.22,w,2.7,{barDir:"col",barGrouping:"clustered",chartColors:[RD,DG],catAxisLabelPos:"low",dataLabelFormatCode:"+0.00;−0.00",barGapWidthPct:80,valAxisMinVal:-11.5,valAxisMaxVal:13}); key(s,[[RD,"Bullish 2×",0.85],[DG,"Inverse 2×",0.85]],xs[k]+0.75,4.96);});
 [["The market's move on the day lifts R² **from 0.01 to 0.57**","Run length alone reaches only 0.02"],["A 1% fall adds **10.55 points** to the bullish fund and cuts 8.84 from the inverse fund","Rises do the **reverse**"],["The share levels off only because **total volume surges**","Against usual volume, net buying **keeps rising**"]].forEach((t,i)=>bul(s,t,xs[i],5.7,w,1.2,{fontSize:13.5,paraSpaceAfter:5}));
};
// 12: Starlight s15 (one large waterfall, two small exhibits, dashed dividers, bold-lead bullets)
const S12=()=>{const s=slide("2e","Sequence of returns","the order still matters at the same size of move, but fades once all controls are added","Note: grey drops are differences between the report's estimates. The report gives no t-statistic for run length alone; about 2 or more is significant at 5%. "+SRC,
 "This is the key test. On the left, one more day in the run adds 0.95 points in the bullish fund. Hold the size of the move fixed and only a small part disappears. 0.79 points survive, clearly significant, and that is what the gambler's fallacy predicts. But when we add the previous day's imbalance, most of the rest goes, so part of the effect may simply be that trading persists. On the right, the inverse fund shows the same pattern, and a second test of sequence agrees.");
 const w=6.55,x2=7.35,w2=R-x2; vd(s,7.18,1.45,6.9);
 const wf=(n,v,x,y,cw,h)=>{const d1=+(v[0]-v[1]).toFixed(2),d2=+(v[1]-v[2]).toFixed(2),lb=["Run length alone","Explained by size","Same size of move","Explained by other controls","All controls"]; ch(s,BAR,[{name:n+" base",labels:lb,values:[0,v[1],0,v[2],0]},{name:"Effect",labels:lb,values:[v[0],0,v[1],0,v[2]]},{name:"Drop",labels:lb,values:[0,d1,0,d2,0]}],x,y,cw,h,{barDir:"col",barGrouping:"stacked",chartColors:[C.white,n==="W1"?RD:DG,"CFCFCF"],showValue:false,dataLabelPosition:"ctr",barGapWidthPct:75,valAxisMinVal:0,valAxisMaxVal:1.1});};
 uh(s,"Bullish fund: most of the run effect survives size, not all controls",L,1.4,w,{fontSize:14.5}); cap(s,"Points of net buying per extra day in the run",L,1.86,w); wf("W1",[0.95,0.79,0.14],L,2.12,w,2.85);
 hdv(s,L,L+w,5.08); bul(s,["**Supports the fallacy:** at the same size of move, one more day still adds **0.79 points** (t = 3.40). This also holds in typical daily moves (t = 2.78, 2.60)","**Weakens it:** adding the previous day's imbalance cuts the effect to **0.14** (t = 0.57), so part may be **persistence**","**Also possible:** some inverse buying may be **hedging** other holdings"],L,5.16,w,1.78,{fontSize:13.5,paraSpaceAfter:5,...mid});
 uh(s,"Inverse fund: the same pattern, smaller",x2,1.4,w2,{fontSize:14.5}); wf("W2",[0.54,0.48,0.33],x2,1.9,w2,2.5); hdv(s,x2,R,4.5);
 uh(s,"A second test of sequence agrees",x2,4.58,w2,{fontSize:14.5}); ch(s,BAR,[{name:"Second test",labels:["Bullish fund, extra down day","Inverse fund, extra up day"],values:[0.67,0.75]}],x2,5.02,3.2,1.95,{barDir:"col",chartColors:[RD,DG],dataLabelFormatCode:"+0.00",barGapWidthPct:110,valAxisMinVal:0,valAxisMaxVal:0.95});
 X(s,runs("One more day in the last five, with the **five-day return fixed**, still adds to net buying"),x2+3.3,5.1,w2-3.3,1.15,{fontSize:13,bold:false,...mid}); X(s,"t = 3.21 and 3.35",x2+3.3,6.25,w2-3.3,0.3,{fontSize:13,bold:true,color:RD,...mid});
};
// 13: Fusion s6 (bar matrix with grey column heads and tracks, chevrons down to grey reading boxes)
const S13=()=>{const s=slide("2f","Leverage","the 2× fund's larger response mostly reflects heavier trading there","Note: bars are scaled within each column. The scaled response is the response per 1% fall divided by the fund's own standard deviation of imbalance. "+SRC,
 "Retail investors also buy the ordinary fund on falls, but the 2x fund draws 3.8 times as much. Is that leverage? Look at the middle column: retail imbalance in the 2x fund is also about 3.4 times as variable every day. Divide one by the other, on the right, and the two funds look nearly the same. The gap that remains is small but significant. So the difference is mostly who trades the fund, not how strongly they react.");
 const y0=1.42; rect(s,L,y0,R-L,3.72,C.white,{line:{color:"BFBFBF",width:1}}); rect(s,L,y0,R-L,0.42,"EDEDED"); X(s,"The gap nearly closes once each fund's normal variation is taken into account",L+0.1,y0,R-L-0.2,0.42,{fontSize:15,bold:true,italic:true,...cen});
 const x0=L+1.65,g=0.5,w=(R-0.2-x0-2*g)/3,cx=[0,1,2].map(i=>x0+i*(w+g)),rows=[[2.98,"2× fund",RD],[3.82,"Ordinary fund",DG]];
 [["Net buying per 1% fall","points of fund volume, falls up to 2%",[10.55,2.77],"×3.8","t = 20.50"],["Normal daily variation","standard deviation of imbalance, points",[12.65,3.74],"×3.4",""],["Scaled response","standard deviations per 1% fall",[0.83,0.74],"×1.1","t = 2.61"]].forEach(([t,u,v,r,tt],i)=>{const x=cx[i]; rect(s,x,2.0,w,0.4,i===2?RD:"9A9A9A"); X(s,t,x,2.0,w,0.4,{fontSize:14,bold:true,italic:true,...wh,...cen}); X(s,u,x,2.43,w,0.26,{fontSize:12,italic:true,color:DG,...cen});
  rows.forEach(([y,l,c],k)=>{rect(s,x,y,w,0.5,"EDEDED"); const bw=w*0.9*v[k]/Math.max(...v); rect(s,x,y,bw,0.5,c); X(s,v[k].toFixed(2),x+0.1,y,bw-0.2,0.5,{fontSize:15,bold:true,...wh,align:"right",...mid});});
  bub(s,r,x+w/2-(tt?0.45:0),4.72,0.75); if(tt) X(s,tt,x+w/2+0.02,4.58,1.1,0.28,{fontSize:12.5,...mid});
  if(i<2) X(s,i?"=":"÷",x+w,2.95,g,1.4,{fontSize:30,bold:true,...cen});});
 rows.forEach(([y,l,c])=>X(s,l,L+0.15,y,1.45,0.5,{fontSize:14.5,bold:true,...mid})); X(s,"2× against ordinary",L+0.15,4.5,1.45,0.45,{fontSize:12.5,italic:true,color:DG,...mid});
 const hw=(R-L-0.4)/2; [["What it means",["Retail investors buy **both funds** on falls, but the 2× fund draws **3.8 times** as much","Retail trading there is also **3.4 times** as variable every day","Scaled, the gap is small but still **significant**"]],["Who picks the 2× fund?",["**The overconfident**, who trade more (Barber and Odean, 2000)","**Lottery seekers**, who like long shots (Kumar, 2009)","Our data cannot show whether **leverage itself** changes behaviour"]]].forEach(([t,b],i)=>{const x=L+i*(hw+0.4); poly(s,[[x+hw/2-0.4,5.2],[x+hw/2,5.32],[x+hw/2+0.4,5.2],[x+hw/2+0.4,5.31],[x+hw/2,5.43],[x+hw/2-0.4,5.31]],RD); rect(s,x,5.5,hw,1.45,"EFEFEF"); X(s,t,x+0.15,5.53,hw-0.3,0.32,{fontSize:14.5,bold:true,color:RD,...mid}); bul(s,b,x+0.15,5.86,hw-0.3,1.06,{fontSize:13.5,paraSpaceAfter:2,...mid});});
};
// 14: Fusion s5 (black finding, red chevron, red implication; horizontal bars; rating icons; key takeaways)
const S14=()=>{const s=slide("2g","Market timing","betting on reversals earns no reliable timing advantage","Note: returns start at the close of the trading day after the run and measure fund performance, not realised investor returns. Tests 2 to 4 compare the fifth of days with the heaviest net buying. "+SRC,
 "Does it pay? After four or more falls the bullish fund returned 0.58 percent over the next five days, exactly its usual return. After three falls it lost money, and the inverse fund did worse than usual after rallies. On the right, every formal test says the same: no reliable reward. Other studies find reversals over years, and US individuals seem to be rewarded for stepping in. We find nothing like that within five days. These are fund returns, not what individual investors actually earned.");
 const w=5.85; X(s,"After a run, the funds return no more than usual over the next five days",L,1.38,w-0.35,0.56,{fontSize:15,bold:true,...mid}); line(s,L,1.99,L+w-0.35,1.99,DG,1); s.addShape("chevron",{x:L+w-0.2,y:1.42,w:0.28,h:0.5,fill:{color:RD},line:{type:"none"}}); const x2=6.75,w2=R-x2; X(s,"Formal tests find no reward for trading against the market",x2,1.38,w2,0.56,{fontSize:15,color:RD,...mid}); vd(s,6.5,2.1,6.9);
 X(s,"Average five-day fund return, %",L,2.08,3.2,0.27,{fontSize:12.5,...mid}); key(s,[[RD,"After the run",1.0],[MG,"All days",0.7]],L+3.3,2.08);
 const lb=["Inverse fund, 5+ rises","Inverse fund, 4 rises","Bullish fund, 4+ falls","Bullish fund, 3 falls"]; ch(s,BAR,[{name:"All days",labels:lb,values:[-0.64,-0.64,0.58,0.58]},{name:"After the run",labels:lb,values:[-1.13,-1.50,0.58,-0.41]}],L,2.35,w-0.1,3.5,{barDir:"bar",barGrouping:"clustered",chartColors:[MG,RD],catAxisLabelPos:"low",catAxisLabelFontSize:13,dataLabelFormatCode:"+0.00;−0.00",barGapWidthPct:55,valAxisMinVal:-1.9,valAxisMaxVal:0.95});
 rect(s,L,6.02,w-0.1,0.88,"EFEFEF"); X(s,runs("After four or more falls the bullish fund returned **0.58%**, exactly its usual five-day return"),L+0.15,6.02,w-0.4,0.88,{fontSize:14,...mid});
 const c=[x2,x2+0.85,x2+3.75,x2+5.35]; ["Verdict","Test","Result","t"].forEach((t,i)=>X(s,t,c[i],2.08,[0.75,2.8,1.55,w2-5.35][i],0.3,{fontSize:13,bold:true,align:i===1?"left":"center",...mid}));
 [["Returns as the run of rises lengthens, inverse fund","Trend inconclusive","−1.33","arrow-right"],["Market over five days after the heaviest buying of the bullish fund","0.34 points lower","−1.48","trending-down"],["Single-stock funds the next day","No higher","−0.20","arrow-right"],["Single-stock funds over five days","No higher","−0.02","arrow-right"]].forEach((r,i)=>{const y=2.45+i*0.68; line(s,x2,y-0.03,R,y-0.03,"BFBFBF",1,i?dash:{}); circ(s,x2+0.37,y+0.31,0.46,C.white,{line:{color:r[3]==="trending-down"?RD:DG,width:1.75}}); icon(s,r[3],x2+0.24,y+0.18,0.26,r[3]==="trending-down"?RD:DG,2.5); X(s,r[0],c[1],y,2.8,0.62,{fontSize:13,...mid}); X(s,r[1],c[2],y,1.55,0.62,{fontSize:13,bold:true,...cen}); X(s,r[2],c[3],y,w2-5.35,0.62,{fontSize:13,...cen});});
 const ky=5.4; line(s,x2,ky+0.14,x2+2.1,ky+0.14,DG,1); line(s,R-2.1,ky+0.14,R,ky+0.14,DG,1); X(s,"Key takeaways",x2+2.1,ky,w2-4.2,0.28,{fontSize:14,bold:true,italic:true,...cen});
 bul(s,["This looks like a **belief in reversals**, not skill at predicting them","Reversals may pay **over years** (De Bondt and Thaler, 1985), and US stocks tended to rise after heavy individual buying (Kaniel et al., 2008). **We find no such reward** in five days"],x2,5.74,w2,1.2,{fontSize:13.5,paraSpaceAfter:4,...mid});
};
// 15: DoubleClick s11 (timeline on top), Starlight s4 (stacked bars with connectors) and s5 (red table with a dashed highlight)
const S15=()=>{const s=slide("2h","Single-stock ETFs","the same response appears in the new funds of 2026","Sources: Naver Finance (2026); Samsung Asset Management (2026); Financial Services Commission (2026a, 2026b)",
 "In May 2026 Korea listed 2x ETFs on two individual stocks, Samsung Electronics and SK hynix. They give us a fresh test on far more volatile assets. The two stocks had as many up days as down days, yet 93.5 percent of retail net buying came on down days. The table compares them with the index fund. The size effect holds with all controls, though it is smaller per 1 percent. The streak effect is about as large, but this sample is too short to pin it down. And once again there is no reward afterwards.");
 hd1(s,1,"New 2× ETFs on two stocks give a fresh test",L,1.42,R-L); const tw=(R-L)/4,ty=2.07; line(s,L+0.1,ty,R-0.05,ty,DG,1.5,{endArrowType:"triangle"});
 [["27 May","ETFs on Samsung Electronics and SK hynix list: 14 bullish, 2 inverse"],["28 May to 30 July","Window compared below: 88 stock‑days, half up and half down"],["31 July","The minimum deposit triples to KRW 30 million, in cash"],["14 December","The full sample ends, with 272 stock‑days"]].forEach(([d,t],i)=>{const x=L+i*tw; circ(s,x+0.1,ty,0.17,RD); X(s,[{text:d,options:{bold:true,color:RD,fontSize:14,breakLine:true}},{text:t,options:{fontSize:13}}],x,2.2,tw-0.25,0.92);});
 const w=4.9,y=3.35; hd1(s,2,"Net buying came on down days",L,y,w); X(s,"% of total, 28 May to 30 July 2026",L,y+0.46,w,0.26,{fontSize:12.5,...mid});
 ch(s,BAR,[{name:"Down days",labels:["Stock-days","Retail net buying"],values:[50,93.5]},{name:"Up days",labels:["Stock-days","Retail net buying"],values:[50,6.5]}],L,y+0.72,w-1.25,2.9,{barDir:"col",barGrouping:"stacked",chartColors:[RD,LG],showValue:false,dataLabelPosition:"ctr",barGapWidthPct:60,valAxisMaxVal:100,valAxisMinVal:0}); key(s,[[LG,"Up days",0.9]],L+w-1.2,4.25); key(s,[[RD,"Down days",0.9]],L+w-1.2,4.6);
 const x2=5.75,w2=R-x2; vd(s,5.55,3.4,6.9); hd1(s,3,"The index pattern repeats, with less precision",x2,y,w2); const c={align:"center"};
 s.addTable([[th("Net buying"),th("Index 2× fund",c),th("Single-stock funds",c),th("Same pattern?",c)],
  [td("Per 1% fall",{bold:true}),td("+10.55, up to 2%",c),td("+1.13 (t = −9.38)",c),td("Yes, but smaller",{...c,bold:true,color:RD})],
  [td("Extra down day",{bold:true}),td("+0.95",c),td("+0.78 (t = 0.97)",c),td("Similar, imprecise",{...c,bold:true,color:DG})],
  [td("Reward later",{bold:true}),td("None (t = −1.48)",c),td("None (t = −0.20, −0.02)",c),td("Yes, no reward",{...c,bold:true,color:RD})]],{x:x2,y:y+0.55,w:w2,colW:[1.72,1.58,2.12,1.71],rowH:[0.4,0.48,0.48,0.48],margin:[0.03,0.06,0.03,0.06]});
 rect(s,x2+0.02,y+0.98,w2-0.04,0.44,null,{line:{color:RD,width:1.5,dashType:"dash"}});
 bul(s,["**93.5%** of net buying came on down days, which were only **half** of all days","The size effect holds **with all controls**, including the new deposit rule","The run effect is close to the index fund, but the sample is **too short** to confirm it"],x2,5.82,w2,1.1,{fontSize:13.5,paraSpaceAfter:3,...mid});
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
function sub(s,n,t,x,y,w,o={}){ s.addShape("rect",{x,y:y+0.03,w:0.31,h:0.31,fill:{color:C.band},line:{type:"none"}});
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
 let y=1.45; const hd=(n,t,yy)=>{s.addShape("rect",{x:L,y:yy+0.02,w:0.33,h:0.33,fill:{color:C.band},line:{type:"none"}});X(s,String(n),L,yy+0.02,0.33,0.33,{fontSize:14,bold:true,color:C.white,align:"center",valign:"middle"});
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
function sub(s,n,t,x,y,w,o={}){ s.addShape("rect",{x,y:y+0.03,w:0.31,h:0.31,fill:{color:C.band},line:{type:"none"}});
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
function sub(s,n,t,x,y,w,o={}){ s.addShape("rect",{x,y:y+0.03,w:0.31,h:0.31,fill:{color:C.band},line:{type:"none"}});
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
function sub(s,n,t,x,y,w,o={}){ s.addShape("rect",{x,y:y+0.03,w:0.31,h:0.31,fill:{color:C.band},line:{type:"none"}});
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
 gx.forEach(x=>{el(x-0.1,2.62,0.42,3.5,"BDBDBD"); el(x-0.2,2.62,0.4,3.5,"E4E4E4");});
 const P=[["trending-down","The extrapolator","Expects more falls","9A9A9A",null,0.5,[0],C.grey],["scale","The bargain hunter","Sees only the lower price","5F5F5F",null,0.5,[1,1,0],C.grey],["rotate-clockwise","The gambler","Feels a rebound is due",C.navy,null,0.58,[1,-1,1],C.navy]];
 bx(L,LN3[2]-0.52,x0-L+0.02,1.04,C.tint);
 P.forEach((p,i)=>{const cy=LN3[i],h=p[5],hi=i===2,n=p[6].length;
  el(L+0.08,cy-0.36,0.72,0.72,hi?C.navy:C.white,null,{line:hi?undefined:{color:p[7],width:1.75},sh:false}); G.icon(s,p[0],L+0.25,cy-0.19,0.38,{color:hi?C.white:p[7],width:2.25});
  X(s,[{text:p[1],options:{bold:true,fontSize:15,color:hi?C.navy:C.text,breakLine:true}},{text:p[2],options:{fontSize:12,italic:true,color:C.grey}}],L+0.92,cy-0.42,1.98,0.84,mid);
  // the run: stops at the gate it fails, or ends in an arrow
  const stop=hi?null:gx[n-1]; bx(x0,cy-h/2,(hi?gx[2]+0.25:stop)-x0,h,p[3],p[4]);
  if(hi) s.addShape("rightArrow",{x:gx[2]+0.2,y:cy-0.58,w:vx-gx[2]-0.26,h:1.16,fill:{color:C.navy},line:{type:"none"},adjust:undefined});
  // what is left of the lane after a stop
  if(!hi&&i===0) line(s,gx[1]+0.3,cy,vx-gx[1]-0.4,0,C.off,1.25,{dashType:"dash"});
  p[6].forEach((v,k)=>{const x=gx[k]; el(x-0.29,cy-0.29,0.58,0.58,v===0?C.grey:C.white,null,{line:{color:v===0?C.white:v<0?C.g2:p[7],width:2.25},sh:false}); if(v<0) X(s,"–",x-0.29,cy-0.32,0.58,0.58,{fontSize:20,bold:true,color:C.g2,...cen}); else G.icon(s,v?"check":"x",x-0.19,cy-0.19,0.38,{color:v?p[7]:C.white,width:3.5});});
 });
 X(s,"Would sell after\na fall, not buy",5.28,LN3[0]-0.26,1.66,0.52,{fontSize:13,italic:true,color:C.grey,...cen});
 // verdicts
 [["Ruled out","on direction",C.panel,C.grey],["Fits most trading","but not the sequence",C.panel,C.ink],["Best fit","for the sequence, though part may be persistence",C.navy,C.white]].forEach(([t,d,f,c],i)=>{const h=i===2?1.16:0.84,cy=LN3[i]; bx(vx,cy-h/2,vw,h,f,null); X(s,[{text:t,options:{bold:true,fontSize:i===2?17:15,color:c,breakLine:true}},{text:d,options:{fontSize:12.5,color:i===2?C.white:C.grey}}],vx+0.14,cy-h/2,vw-0.2,h,mid);});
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
function sub(s,n,t,x,y,w,o={}){ s.addShape("rect",{x,y:y+0.03,w:0.31,h:0.31,fill:{color:C.band},line:{type:"none"}});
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
 bl("Photos, all cropped",["Yeouido at night: Bryan Dorrough, CC BY 2.0","Two dice: Jonathan Petersson, CC0. Single die: Anemonemma, CC BY-SA 4.0","Roulette: Conor Ogle, CC BY 2.0","KOSPI at 7,000: press photo, Hana Bank dealing room, 6 May 2026. Others from Wikimedia Commons","Icons: Tabler Icons, MIT. Split arrow and iceberg: adapted from the Bain concept diagrams in our template library"],L,4.1,2.3);
}
}
(async()=>{await pres.writeFile({fileName:"stage1.pptx"});await H.finalize("stage1.pptx");console.log("ok");})();
