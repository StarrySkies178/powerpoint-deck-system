const {pres,G,P,H,C,F,L,R,W,X,rect,line,runs,sub,unit,bul,grey,points,bar,ring,chart,legend,slide,SECT}=require("./lib.js");
const fs=require("fs");const PH="/mnt/user-data/uploads/Powerpoint/Objects/Visual/photos/";
const BAR=pres.ChartType.bar,LN=pres.ChartType.line;
// picture cropped by its frame at original pixels; fx,fy = focus 0..1
function photo(s,f,pw,ph,x,y,w,h,fx=0.5,fy=0.5,alt="",zoom=1){const ar=pw/ph,br=w/h;let iw=ar>br?h*ar:w,ih=ar>br?h:w/ar;iw*=zoom;ih*=zoom;
  s.addImage({path:PH+f,x,y,w:iw,h:ih,sizing:{type:"crop",x:(iw-w)*fx,y:(ih-h)*fy,w,h},altText:alt});}
const REPORT="Buying the Dip, Shorting the Rally (2026)";
const SRC="Source: Naver Finance (2026); Samsung Asset Management (2026)";

// 1 COVER (E-Cluster s1)
{const s=pres.addSlide({masterName:H.LAYOUT.blank}); photo(s,"yeouido-finance-district.jpg",5328,4000,0,0,W,5.55,0.5,0.1,"Skyline of Yeouido, the finance district of Seoul, across the Han River");
 rect(s,0,5.55,W,1.95,C.white);
 X(s,"Buying the Dip, Shorting the Rally",0.42,5.68,9.6,0.6,{fontSize:32,bold:true,color:C.grey,valign:"middle"});
 X(s,"Retail Trading and Market Timing in Korean Leveraged ETFs",0.42,6.3,9.6,0.42,{fontSize:20,bold:true,color:C.navy,valign:"middle"});
 X(s,"[Author names]",9.2,5.74,3.77,0.32,{fontSize:14,bold:true,color:C.navy,align:"right",valign:"middle"});
 X(s,"[Programme, University]",9.2,6.06,3.77,0.3,{fontSize:14,color:C.grey,align:"right",valign:"middle"});
 X(s,"Behavioral Finance, December 2026",9.2,6.36,3.77,0.3,{fontSize:14,color:C.grey,align:"right",valign:"middle"});
 X(s,"Photo: Yeouido, the finance district of Seoul, by S h y numis, CC BY 4.0 (cropped)",0.42,7.12,9,0.2,{fontSize:9,color:C.grey,italic:true});
 s.addNotes("Good morning. Our question is simple: when the Korean market falls several days in a row, do retail investors expect it to bounce, and are they right? We answer it with eleven years of daily trading in Korea's 2x leveraged ETFs.");}

// 2 EXECUTIVE SUMMARY (E-Cluster s2)
{const s=slide(null,null,"Executive Summary: Korean retail investors bet on market reversals, but the bet earns no reliable timing advantage",SRC,
 "The answer first. Retail investors buy the bullish 2x ETF after falls and the inverse 2x ETF after rallies. The size of the same-day move explains most of this. The order of recent returns adds something on top, as the gambler's fallacy predicts, although part of that may be persistence. The funds do no better than usual afterwards. The same response appears in the new single-stock ETFs.");
 let y=1.45; const hd=(n,t,yy)=>{s.addShape("ellipse",{x:L,y:yy+0.02,w:0.33,h:0.33,fill:{color:C.band},line:{type:"none"}});X(s,String(n),L,yy+0.02,0.33,0.33,{fontSize:14,bold:true,color:C.white,align:"center",valign:"middle"});
   X(s,t,L+0.42,yy,2.4,0.37,{fontSize:16,bold:true,color:C.navy,valign:"middle"}); line(s,L+0.42,yy+0.4,2.2,0,C.navy,1.5);};
 hd(1,"Question",y);
 bul(s,["Do Korean retail investors use leveraged ETFs to bet on market reversals, does this reflect the **gambler's fallacy**, and does it pay?","Daily data for **2016 to 2026** cover a 2× KOSPI 200 ETF, its inverse 2× twin and the unleveraged fund"],3.3,y-0.02,R-3.3,0.95,{valign:"top"});
 const y2=2.5; hd(2,"Findings",y2);
 const rows=[["trending-down","Direction",["After four or more declines they are net buyers of the bullish fund, at **+3.92%** of volume","After four or more gains they are net sellers, at **−3.16%**. The inverse fund shows the mirror image"]],
  ["scale","Size and sequence",["The same-day move explains most of the trading: R² rises from 0.01 to **0.57**","With size fixed, one more day in the run still adds **0.79** points in the bullish fund"]],
  ["arrows-exchange","Leverage",["Each 1% of a fall draws **3.8 times** as much net buying in the 2× fund as in the ordinary fund","Most of that gap reflects heavier retail trading in the leveraged fund"]],
  ["clock","Timing",["After four or more declines the bullish fund returned **0.58%** over five days, exactly its usual return","The inverse fund did worse than usual after rallies"]]];
 const y0=2.98,rh=0.79,g=0.06; rect(s,0.78,y0-0.06,R-0.78,4*(rh+g)+0.06,C.panel);
 rows.forEach((r,i)=>{const yy=y0+i*(rh+g); rect(s,0.86,yy,2.3,rh,C.tint); G.icon(s,r[0],0.98,yy+0.2,0.38,{color:C.navy}); X(s,r[1],1.46,yy,1.66,rh,{bold:true,color:C.navy,valign:"middle",fontSize:14}); bul(s,r[2],3.3,yy,R-3.45,rh,{gap:3});});
 const y3=6.5; hd(3,"Conclusion",y3);
 bul(s,["The trading looks like a **belief in reversals**, not skill at predicting them, and it reappears in the 2026 single-stock leveraged ETFs"],3.3,y3-0.02,R-3.3,0.5,{});
}
// 3 AGENDA (E-Cluster s3): photo left with slanted edge, agenda right
{const s=pres.addSlide({masterName:H.LAYOUT.blank}); photo(s,"yeouido-finance-district.jpg",5328,4000,0,0,8.6,7.5,0.45,0.0,"Skyline of Yeouido, Seoul");
 s.addShape("custGeom",{x:7.0,y:0,w:W-7.0,h:7.5,points:[{x:0,y:0,moveTo:true},{x:W-7.0,y:0},{x:W-7.0,y:7.5},{x:1.3,y:7.5},{close:true}],fill:{color:C.white},line:{type:"none"}});
 X(s,"Agenda",8.55,0.7,4,0.6,{fontSize:30,color:C.navy,valign:"middle"});
 const it=[["Question",["Retail flows in six sessions of 2026","What behavioural theory predicts"]],["Data and method",["Three funds, one measure, three steps"]],["Results",["Run length, size and volatility","Sequence of returns","Leverage, timing and single-stock ETFs"]],["Conclusion",["What the evidence supports, and what it cannot show"]],["Appendix",[]]];
 let y=1.6; it.forEach(([h,ss],i)=>{ if(i===0) rect(s,8.5,y-0.05,4.4,0.48,C.tint); X(s,[{text:h,options:{bullet:{indent:16},bold:true,color:C.navy}}],8.62,y,4.2,0.38,{fontSize:18,valign:"middle"}); y+=0.5; ss.forEach(t=>{const two=t.length>38; X(s,[{text:t,options:{bullet:{characterCode:"2713",indent:16},color:C.navy}}],9.0,y,3.95,two?0.52:0.3,{fontSize:14,valign:"top"}); y+=two?0.52:0.33;}); y+=0.14;});
 X(s,"Photo: S h y numis, CC BY 4.0 (cropped)",0.2,7.2,5,0.2,{fontSize:9,color:C.white,italic:true});
 s.addNotes("Four parts. First the question and why 2026 makes it urgent, then the data, then the results in the order of our three questions, and finally what we can and cannot conclude.");}

// 4 2026 FLOWS
{const s=slide(0,"The 2026 market","In six headline sessions of 2026, Korean retail investors traded against the market every time",
 "Note: context from press reports, not the study's sample tests. Sources: fnnews, Seoul Economic Daily and Herald Business, citing Koscom (listed in the references); Financial Services Commission (2026a)",
 "This slide is context from the press, not our sample tests. We picked six headline sessions. On each fall, retail investors bought the bullish fund and sold the inverse fund. On each rebound they did the reverse. At the same time far more people completed the mandatory course for leveraged products. The last strip shows why this matters: a 2x fund loses much more than the index in a swinging market.");
 const y=1.45,w1=7.75; let b=sub(s,1,"Retail flows turned against the market in all six sessions",L,y,w1);
 unit(s,"Retail net purchases on selected headline days","KRW billion",L+0.4,b,4.2); legend(s,[[C.navy,"KODEX Leverage (bullish 2×)",2.35]],5.1,b-0.03); legend(s,[[C.amber,"Inverse 2×",1.2]],5.1,b+0.21);
 const lab=["3 to 4 Mar","16 Jul","28 Jul","5 Mar","15 Jul","31 Jul"];
 chart(s,BAR,[{name:"KODEX Leverage",labels:lab,values:[886.6,197.4,294.1,-201.5,-302.7,-494.2]},{name:"KODEX 200 Futures Inverse 2X",labels:lab,values:[-415.5,-136.3,-144.6,90,115.3,371.5]}],L+0.75,b+0.45,w1-0.75,2.55,{barDir:"col",barGrouping:"clustered",chartColors:[C.navy,C.amber],catAxisLabelPos:"low",dataLabelFormatCode:"+#,##0;−#,##0",barGapWidthPct:45,valAxisMinVal:-620,valAxisMaxVal:1020});
 const ty=b+3.05,cw=(w1-0.75-0.16)/6; X(s,"KOSPI",L,ty,0.75,0.3,{fontSize:12,bold:true,valign:"middle"}); rect(s,L+0.83,ty,w1-0.83,0.3,C.panel);
 ["−18.4%","−6.4%","−10.8%","+9.6%","+6.2%","+17%"].forEach((t,i)=>X(s,t,L+0.83+i*cw,ty,cw,0.3,{fontSize:13,bold:true,align:"center",valign:"middle",color:i<3?C.red:C.navy}));
 line(s,L+0.83+3*cw,b+0.5,0,2.85,C.g2,1,{dashType:"dash"}); 
 const x2=8.55,w2=R-x2; let b2=sub(s,2,"Course completions more than tripled",x2,y,w2);
 unit(s,"Completions of the leveraged-product course","Thousand investors",x2+0.4,b2,w2-0.4);
 const l2=["2024","2025","1 Jan to 21 May 2026"]; chart(s,BAR,[{name:"Completions, thousand",labels:l2,values:[119.5,205.4,682.7]}],x2+0.1,b2+0.45,w2-0.1,2.9,{barDir:"col",chartColors:[C.light,C.light,C.navy],dataLabelFormatCode:"#,##0",barGapWidthPct:60,valAxisMinVal:0,valAxisMaxVal:760});
 const y3=5.33; let b3=sub(s,3,"A 2× fund magnifies the swings these investors trade",L,y3,R-L);
 points(s,[{icon:"rotate-clockwise",label:"Daily reset",text:"If a stock gains 30% and then loses 30%, a 1× fund ends at 91, a **2× fund at 64**"},{icon:"alert-triangle",label:"One-day loss",text:"Korea's 30% daily price limit still allows a 2× fund to lose **up to 60%** in one session"},{icon:"cpu",label:"Single-stock funds",text:"Sixteen ETFs on Samsung Electronics and SK hynix began trading on **27 May 2026**"}],L+0.4,b3,R-L-0.4,7.03-b3);
}
// 5 THEORY
{const s=slide(0,"Behavioural theory","Behavioural theories make opposite predictions after a run of declines",
 "Sources: Tversky and Kahneman (1971); Rabin and Vayanos (2010); Greenwood and Shleifer (2014). Price paths are illustrative. Photo: Conor Ogle, CC BY 2.0 (cropped)",
 "Take two markets that both fall 4 percent, one in a single day and one over four days. Someone who extrapolates sells both. Someone who looks only at size buys the same amount in both. Someone prone to the gambler's fallacy buys more after the four-day fall, because a rebound feels overdue. So the test is whether the sequence still matters once size is held fixed.");
 const y=1.45,w1=4.0; photo(s,"roulette-wheel-detail.jpg",3000,2093,L,y,w1,2.25,0.75,0.55,"Spinning roulette wheel");
 rect(s,L,y+2.25,w1,7.03-y-2.25,C.panel); X(s,"The gambler's fallacy",L+0.15,y+2.35,w1-0.3,0.38,{fontSize:16,bold:true,color:C.navy,valign:"middle"});
 bul(s,["Believers in the **law of small numbers** expect a short sequence to look like the long-run average","After several reds in a row, black feels due. After four declines, so does a **rebound**","Investors who **extrapolate** hold the opposite belief and expect the decline to continue","A third group may respond only to how far the price has fallen"],L+0.15,y+2.78,w1-0.3,7.03-y-2.88,{fontSize:13.5,valign:"top"});
 const x=4.75,w=R-x; let b=sub(s,1,"Two markets fall 4%, one in a day and one over four days",x,y,w);
 const hw=(w-0.4-0.3)/2, d=["0","1","2","3","4"];
 [["One-day fall",[100,96,96,96,96]],["Four-day fall",[100,99,98,97,96]]].forEach(([t,v],i)=>{const cx=x+0.4+i*(hw+0.3); X(s,[{text:t,options:{bold:true}},{text:", index level by trading day",options:{italic:true,color:C.grey}}],cx,b,hw,0.25,{fontSize:12});
  chart(s,LN,[{name:t,labels:d,values:v}],cx,b+0.25,hw,1.5,{chartColors:[i?C.navy:C.mid],lineSize:2.5,lineDataSymbol:"circle",lineDataSymbolSize:7,valAxisMinVal:94.5,valAxisMaxVal:101.5,dataLabelPosition:"t",dataLabelFormatCode:"0"});});
 line(s,x+0.4+hw+0.15,b+0.1,0,1.6,C.off,0.75);
 const y2=3.95; let b2=sub(s,2,"The two markets separate three types of investor",x,y2,w);
 const cw=[2.35,2.2,1.55,1.75].map(v=>v*(w-0.4)/7.85); const hdr=["Investor","Belief","One-day fall","Four-day fall"]; let cx=x+0.4; const xs=cw.map(v=>{const q=cx;cx+=v;return q;});
 hdr.forEach((t,i)=>{X(s,t,xs[i]+(i?0.06:0),b2,cw[i]-0.1,0.3,{fontSize:13,italic:true,color:C.navy,valign:"middle",align:i>1?"center":"left"}); line(s,xs[i],b2+0.33,cw[i]-0.12,0,C.navy,1.25);});
 const rws=[["trending-down","Extrapolation","The fall continues","Sells","Sells"],["rotate-clockwise","Gambler's fallacy","A rebound is overdue","Buys","Buys more"],["scale","Size only","The price is 4% lower","Buys","Buys the same"]];
 const ry=b2+0.42,rh=(7.03-ry)/3; rws.forEach((r,i)=>{const yy=ry+i*rh; if(i) line(s,x+0.4,yy-0.02,w-0.4,0,C.off,0.75,{dashType:"dash"});
  G.icon(s,r[0],xs[0]+0.02,yy+rh/2-0.2,0.36,{color:C.navy}); X(s,r[1],xs[0]+0.48,yy,cw[0]-0.5,rh-0.04,{bold:true,valign:"middle"}); X(s,r[2],xs[1]+0.06,yy,cw[1]-0.15,rh-0.04,{valign:"middle"});
  [3,4].forEach(k=>{const hi=i===1&&k===4; rect(s,xs[k-1]+0.04,yy+0.06,cw[k-1]-0.2,rh-0.16,hi?C.navy:r[k]==="Sells"?C.panel:C.tint); X(s,r[k],xs[k-1]+0.04,yy+0.06,cw[k-1]-0.2,rh-0.16,{bold:true,color:hi?C.white:C.text,align:"center",valign:"middle"});});});
}
// 6 DATA AND METHOD
{const s=slide(1,null,"Daily trading in three funds lets us separate the length of a run from its size",
 "Note: standard errors follow Newey and West (1987) with five lags, and Driscoll and Kraay (1998) when funds or stocks are pooled. "+SRC,
 "We use three funds from the same provider. Two are 2x funds that point in opposite directions, and the third is the ordinary fund. Our measure is shares bought minus shares sold by individuals, divided by the fund's total volume. We then add competing explanations one step at a time. If the length of the run still matters after size is controlled, that is the gambler's fallacy signature.");
 const y=1.45,w1=7.3; let b=sub(s,1,"Two 2× funds show both sides of a reversal trade",L,y,w1);
 const o=(t,k={})=>({text:t,options:{fontFace:F,fontSize:13,color:C.text,valign:"middle",...k}}),N={type:"none"},rl=(c,p)=>({type:"solid",color:c,pt:p});
 const hd=(t,a)=>o(t,{bold:true,color:C.navy,align:a||"left",border:[N,N,rl(C.navy,1.5),N]}); const ce=(t,k={})=>o(t,{border:[N,N,rl(C.off,0.75),N],...k});
 X(s,"All samples end on 14 December 2026",L+0.4,b,w1-0.4,0.24,{fontSize:12,italic:true,color:C.grey});
 s.addTable([[hd("Fund"),hd("Daily target"),hd("Sample start"),hd("Days","center")],
  [ce("KODEX Leverage (bullish 2×)",{bold:true}),ce("+2× KOSPI 200"),ce("5 Jan 2016"),ce("2,684",{align:"center"})],
  [ce("KODEX 200 Futures Inverse 2X",{bold:true}),ce("−2× KOSPI 200 futures"),ce("23 Sep 2016"),ce("2,508",{align:"center"})],
  [ce("KODEX 200 (ordinary fund)",{bold:true}),ce("1× KOSPI 200"),ce("5 Jan 2016"),ce("2,684",{align:"center"})]],{x:L+0.4,y:b+0.26,w:w1-0.4,colW:[2.9,2.0,1.2,0.8],rowH:[0.36,0.41,0.41,0.41],margin:[0.03,0.06,0.03,0.04]});
 const x2=8.05,w2=R-x2; let b2=sub(s,2,"Retail imbalance measures net buying",x2,y,w2);
 const fx=x2+0.4,fw=w2-0.4; rect(s,fx,b2+0.02,fw,0.62,C.tint); X(s,"Shares individuals buy − shares they sell",fx+0.05,b2+0.02,fw-0.1,0.62,{bold:true,color:C.navy,align:"center",valign:"middle"});
 line(s,fx,b2+0.74,fw,0,C.navy,2); rect(s,fx,b2+0.84,fw,0.45,C.tint); X(s,"Total daily share volume of the fund",fx+0.05,b2+0.84,fw-0.1,0.45,{bold:true,color:C.navy,align:"center",valign:"middle"});
 bul(s,["Positive values mean **net buying**, in % of volume","The market return is KODEX 200's price return"],fx,b2+1.36,fw,0.72,{fontSize:13,gap:3});
 const y3=3.98; let b3=sub(s,3,"Each step adds a competing explanation for the same trades",L,y3,R-L);
 const st=[["Run length","chart-bar","Imbalance on the number of days in a row the market fell (bullish fund) or rose (inverse fund), up to the day before. The average level may differ by year","Does demand rise with run **length**?"],
  ["Size of the move","scale","Adds how far the market moved over the run and its return on the trading day, with moves of up to 2% and beyond 2% estimated separately","Is length only a stand-in for **size**?"],
  ["All controls","adjustments","Adds the return over the previous five days, volatility over the previous ten, and the previous day's imbalance","Is the effect only **persistence** in trading?"]];
 const gx=L+0.4,gap=0.5,cw=(R-gx-2*gap)/3; rect(s,gx,b3,R-gx,7.03-b3,C.panel);
 st.forEach((r,i)=>{const cx=gx+i*(cw+gap); G.icon(s,r[1],cx+0.15,b3+0.12,0.38,{color:C.navy}); X(s,"Step "+(i+1)+": "+r[0],cx+0.65,b3+0.1,cw-0.7,0.42,{fontSize:15,bold:true,color:C.navy,valign:"middle"});
  X(s,r[2],cx+0.15,b3+0.6,cw-0.2,1.18,{fontSize:13}); rect(s,cx+0.15,b3+1.83,cw-0.25,0.62,C.tint); X(s,runs(r[3]),cx+0.25,b3+1.83,cw-0.45,0.62,{fontSize:13,valign:"middle",align:"center"});
  if(i<2){const ax=cx+cw+gap/2; line(s,ax,b3+0.15,0,7.03-b3-0.3,C.off,0.75); s.addShape("ellipse",{x:ax-0.16,y:b3+1.0,w:0.32,h:0.32,fill:{color:C.navy},line:{type:"none"}}); s.addShape("chevron",{x:ax-0.06,y:b3+1.08,w:0.13,h:0.16,fill:{color:C.white},line:{type:"none"}});}});
}
// 7 FIGURE 1
{const s=slide(2,"Length of the run","Retail investors buy the bullish fund after the market falls and the inverse fund after it rises",
 "Note: error bars are 95% confidence intervals; each group holds 113 to 664 days, and days after an unchanged close are omitted. Unlabelled points are read from the report's Figure 1. "+SRC,
 "This is the headline fact. On the left are days after the market has fallen, on the right days after it has risen. After four or more declines retail net buying of the bullish fund is plus 3.92 percent of volume. After four or more gains it is minus 3.16. The inverse fund is the mirror image. On average each extra day in the run adds about one point in the bullish fund and half a point in the inverse fund.");
 const y=1.45,w1=8.35; let b=sub(s,1,"Net buying flips sign as a run gets longer",L,y,w1);
 unit(s,"Mean retail net buying by days in a row the market fell (−) or rose (+), 2016 to 2026","% of fund volume",L+0.4,b,w1-0.4);
 s.addShape("rect",{x:L+0.1,y:b+0.45,w:w1-0.1,h:7.03-b-0.45,fill:{color:C.panel},line:{type:"none"},objectName:"CHART:fig1"});
 const x2=9.05,w2=R-x2; let b2=sub(s,2,"Every extra day adds demand",x2,y,w2);
 unit(s,"Change per extra day in the run","Percentage points of imbalance",x2+0.4,b2,w2-0.4);
 chart(s,BAR,[{name:"Points per extra day",labels:["Bullish 2×","Inverse 2×"],values:[0.95,0.54]}],x2+0.25,b2+0.45,w2-0.4,1.85,{barDir:"col",chartColors:[C.navy,C.amber],dataLabelFormatCode:"+0.00",barGapWidthPct:80,valAxisMinVal:0,valAxisMaxVal:1.1});
 const y3=b2+2.45; grey(s,["Net buying of the bullish fund goes from **+3.92%** after four or more declines to **−3.16%** after four or more gains","The inverse fund runs the other way, from **−2.73%** to **+3.42%**","This resembles the gambler's fallacy, but longer runs are also **larger moves**, so size must be tested next"],x2,y3,w2,7.03-y3,{gap:8});
}
// 8 SIZE
{const s=slide(2,"Size of the move","The size of the same-day market move explains most of this trading",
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
// 9 VOLATILITY
{const s=slide(2,"Recent volatility","Investors judge the size of a move against recent volatility",
 "Note: calm and volatile periods have 60-day volatility below and above its median (1.07%). Error bars are 95% confidence intervals; where none shows, the interval is no wider than the marker. Points are read from the report's Figure 2. "+SRC,
 "On the left, in percent, calm and volatile periods look different: 12.9 points of net buying per 1 percent fall in calm markets, 8.3 in volatile ones. On the right we divide the move by a typical daily move, and the two lines fall on top of each other: 12.9 against 12.3. So what counts as a dip depends on what investors have recently seen. A careful trader would scale by volatility too, so this alone does not prove a bias.");
 const y=1.45,hw=(R-L-0.4)/2; const cols=[[L,1,"In per cent, calm markets react more","Retail net buying by the market return on the day, in per cent","CHART:fig2a","per 1% fall","12.9","8.3"],[L+hw+0.4,2,"In typical daily moves, the two lines meet","Retail net buying by the market return in typical daily moves","CHART:fig2b","per typical move","12.9","12.3"]];
 cols.forEach(([x,n,t,u,id,pl,a,c],i)=>{const b=sub(s,n,t,x,y,hw); unit(s,u,"% of fund volume, bullish 2× fund",x+0.4,b,hw-0.4);
  s.addShape("rect",{x:x+0.05,y:b+0.42,w:hw-1.5,h:2.88,fill:{color:C.panel},line:{type:"none"},objectName:id});
  const tx=x+hw-1.4,ty=b+0.55; X(s,[{text:"Net buying",options:{breakLine:true}},{text:pl,options:{}}],tx,ty,1.4,0.45,{fontSize:12,align:"center",bold:true}); line(s,tx+0.1,ty+0.5,1.2,0,C.text,1);
  [["Calm",a,C.navy],["Volatile",c,C.mid]].forEach(([k,v,col],j)=>{const yy=ty+0.68+j*0.95; rect(s,tx+0.33,yy+0.06,0.18,0.14,col); X(s,k,tx+0.57,yy,0.8,0.26,{fontSize:12,valign:"middle"}); X(s,v,tx,yy+0.3,1.4,0.36,{fontSize:18,bold:true,align:"center",valign:"middle",color:C.navy}); if(i===0&&j===1) ring(s,tx+0.7,yy+0.48,0.85,0.46); if(i===1&&j===1) ring(s,tx+0.7,yy+0.48,0.95,0.46);});});
 const y3=5.3; let b3=sub(s,3,"What counts as a dip depends on recent experience",L,y3,R-L);
 points(s,[{icon:"target",label:"Reference dependence",text:"Outcomes are judged against a **reference point**, and here recent moves set that point"},{icon:"eye",label:"Limited attention",text:"A 2% fall **stands out** only in a calm market. This explains strength, not direction"},{icon:"scale",label:"Not proof of bias",text:"A **careful trader** would also scale moves by volatility, so this alone settles nothing"}],L+0.4,b3,R-L-0.4,7.03-b3);
}
// 10 SEQUENCE
{const s=slide(2,"Sequence of returns","The sequence of returns still matters once the size of the move is fixed",
 "Note: the report gives no t-statistic for the first specification. A value of about 2 or more is significant at 5%. "+SRC,
 "This is the key test. Holding size constant, one more day in the run still adds 0.79 points in the bullish fund and 0.48 in the inverse, and both are significant. A second test, holding the five-day return fixed, agrees. The honest caveat is the last pair of bars: once we add the previous day's imbalance the run effect fades, so part of it may simply be that trading persists from one day to the next.");
 const y=1.45,w1=7.6; let b=sub(s,1,"One more day in the run adds demand at the same size of move",L,y,w1);
 unit(s,"Change in imbalance per extra day in the run","Percentage points",L+0.4,b,4.2); legend(s,[[C.navy,"Bullish 2×",0.95],[C.amber,"Inverse 2×",0.95]],5.15,b+0.05);
 const lb=["Run length alone","Same size of move","All controls"]; chart(s,BAR,[{name:"Bullish 2×",labels:lb,values:[0.95,0.79,0.14]},{name:"Inverse 2×",labels:lb,values:[0.54,0.48,0.33]}],L+1.1,b+0.42,w1-1.1,2.3,{barDir:"col",barGrouping:"clustered",chartColors:[C.navy,C.amber],dataLabelFormatCode:"+0.00",barGapWidthPct:70,valAxisMinVal:0,valAxisMaxVal:1.1});
 const ty=b+2.78,cw=(w1-1.1-0.16)/3; [["Bullish t",["N/A","3.40","0.57"]],["Inverse t",["N/A","2.38","1.66"]]].forEach(([k,v],i)=>{const yy=ty+i*0.3; X(s,k,L+0.1,yy,1.05,0.28,{fontSize:12,bold:true,valign:"middle"}); rect(s,L+1.18,yy,w1-1.18,0.28,C.panel); v.forEach((t,j)=>X(s,t,L+1.18+j*cw,yy,cw,0.28,{fontSize:13,bold:j===1,align:"center",valign:"middle"}));});
 ring(s,L+1.18+1.5*cw,ty+0.29,0.85,0.66);
 const x2=8.4,w2=R-x2; let b2=sub(s,2,"A second test of sequence agrees",x2,y,w2);
 unit(s,"One more day in the last five, same five-day return","Percentage points of net buying",x2+0.4,b2,w2-0.4);
 const l2=["Bullish 2×, one more down day","Inverse 2×, one more up day"]; chart(s,BAR,[{name:"Points",labels:l2,values:[0.67,0.75]}],x2+0.25,b2+0.42,w2-0.25,2.42,{barDir:"col",chartColors:[C.navy,C.amber],dataLabelFormatCode:"+0.00",barGapWidthPct:80,valAxisMinVal:0,valAxisMaxVal:1.0});
 rect(s,x2+0.4,b2+2.88,w2-0.4,0.48,C.panel); X(s,"t = 3.21",x2+0.4,b2+2.88,(w2-0.4)/2,0.48,{fontSize:13,bold:true,align:"center",valign:"middle"}); X(s,"t = 3.35",x2+0.4+(w2-0.4)/2,b2+2.88,(w2-0.4)/2,0.48,{fontSize:13,bold:true,align:"center",valign:"middle"});
 const y3=5.4,bh=7.03-y3-0.36; const hw=(R-L-0.3)/2; [["What supports the gambler's fallacy",C.navy,C.white,["Both effects appear with the **size of the move held constant**","They also hold when the same-day return is in typical daily moves (bullish fund: t = **2.78** and **2.60**)"]],["What weakens the reading",C.light,C.navy,["The run-length effect fades once the previous day's imbalance is added, so part may be **persistence**","Some inverse buying may be **hedging**, not a bet on a reversal"]]].forEach(([t,f,tc,it],i)=>{const x=L+i*(hw+0.3); rect(s,x,y3,hw,0.36,f); X(s,t,x,y3,hw,0.36,{fontSize:14,bold:true,color:tc,align:"center",valign:"middle"}); rect(s,x,y3+0.36,hw,bh,C.panel); bul(s,it,x+0.15,y3+0.4,hw-0.3,bh-0.08,{gap:4});});
}
// 11 LEVERAGE
{const s=slide(2,"Leverage","Most of the larger response in the leveraged fund reflects heavier trading there",
 "Note: standardised response is the imbalance response per 1% fall divided by the fund's own standard deviation of imbalance. "+SRC,
 "Retail investors buy the ordinary fund on falls too. Per 1 percent fall the 2x fund draws 3.8 times as much net buying. But imbalance in the 2x fund is also about three times as variable every day. Divide by that and the gap shrinks to 0.83 against 0.74, small but still significant. So most of the difference is who trades the fund, not how strongly they react.");
 const y=1.45,gap=0.45,cw=(R-L-2*gap)/3; const D=[["The 2× fund reacts far more","Net buying per 1% of a fall of up to 2%","Percentage points of fund volume",[10.55,2.77],"0.00","Raw gap","A ratio of **3.8**, or 7.79 points (t = 20.50). After four or more declines, net buying is 3.92% against 0.71%"],
  ["But it also varies far more","Standard deviation of daily retail imbalance","Percentage points of fund volume",[12.65,3.74],"0.00","Normal variation","Retail imbalance is about **3.4 times** as variable in the 2× fund, so every response looks larger there"],
  ["Scaled, the gap is modest","Response divided by own standard deviation","Standard deviations per 1% fall",[0.83,0.74],"0.00","Scaled gap","The remaining difference is small but still **significant** (t = 2.61)"]];
 const sy=4.62; rect(s,L,sy,R-L,1.12,C.panel);
 D.forEach((d,i)=>{const x=L+i*(cw+gap); const b=sub(s,i+1,d[0],x,y,cw,{pt:14}); unit(s,d[1],d[2],x+0.05,b,cw);
  chart(s,BAR,[{name:d[1],labels:["2× fund","Ordinary fund"],values:d[3]}],x+0.3,b+0.45,cw-0.6,2.15,{barDir:"col",chartColors:[C.navy,C.light],dataLabelFormatCode:d[4],dataLabelFontSize:14,barGapWidthPct:60,valAxisMinVal:0,valAxisMaxVal:[12.5,15,0.98][i]});
  X(s,d[5],x,sy+0.06,cw,0.32,{fontSize:15,bold:true,italic:true,color:C.navy,align:"center",valign:"middle"}); X(s,runs(d[6]),x+0.12,sy+0.4,cw-0.24,0.68,{fontSize:13,align:"center"});
  if(i<2){const ax=x+cw+gap/2; line(s,ax,y+0.1,0,sy+1.02-y-0.1,C.off,0.75); s.addShape("ellipse",{x:ax-0.17,y:sy+0.04,w:0.34,h:0.34,fill:{color:C.navy},line:{type:"none"}}); s.addShape("chevron",{x:ax-0.06,y:sy+0.13,w:0.13,h:0.16,fill:{color:C.white},line:{type:"none"}});}});
 const y4=5.9,bl=1.75; rect(s,L,y4,bl,7.03-y4,C.band); X(s,"A plausible channel: selection",L+0.12,y4,bl-0.24,7.03-y4,{bold:true,color:C.white,valign:"middle"});
 const tw=(R-L-bl-0.2)/3; [["run","Overconfidence","Overconfident investors **trade more** (Barber and Odean, 2000)"],["star","Lottery appeal","Some investors prefer **lottery-like payoffs** (Kumar, 2009)"],["help-circle","What stays open","Our data cannot show if **leverage itself** changes behaviour"]].forEach((t,i)=>{const x=L+bl+0.1+i*(tw+0.05); rect(s,x,y4,tw,7.03-y4,C.panel); G.icon(s,t[0],x+0.12,y4+0.12,0.36,{color:C.navy}); X(s,t[1],x+0.58,y4+0.1,tw-0.65,0.36,{bold:true,valign:"middle"}); X(s,runs(t[2]),x+0.58,y4+0.47,tw-0.65,0.62,{fontSize:13});});
}
// 12 TIMING
{const s=slide(2,"Market timing","Betting on reversals earns no reliable timing advantage",
 "Note: returns start at the close of the trading day after the run and measure fund performance, not realised investor returns. "+SRC,
 "Contrarian trading is only a mistake if it does not pay. After four or more declines the bullish fund returned 0.58 percent over five days, exactly its usual return. After three declines it lost money. The inverse fund did worse than usual after rallies. A second test looks at the days of heaviest bullish demand, and the market did no better afterwards. These are fund returns, not what individual investors actually earned.");
 const y=1.45,w1=6.6; let b=sub(s,1,"The funds do not beat their usual return after a run",L,y,w1);
 unit(s,"Average fund return over the next five trading days, 2016 to 2026","%",L+0.4,b,w1-0.4); 
 const lb=["After 3 declines","After 4+ declines","After 4 gains","After 5+ gains"]; chart(s,BAR,[{name:"After the run",labels:lb,values:[-0.41,0.58,-1.50,-1.13]},{name:"All days",labels:lb,values:[0.58,0.58,-0.64,-0.64]}],L+0.2,b+0.72,w1-0.2,2.5,{barDir:"col",barGrouping:"clustered",chartColors:[C.navy,C.light],catAxisLabelPos:"low",dataLabelFormatCode:"+0.00;−0.00",barGapWidthPct:55});
 legend(s,[[C.navy,"After the run",1.15],[C.light,"All days",0.9]],L+0.4,b+0.45);
 ["Bullish 2× fund","Inverse 2× fund"].forEach((t,i)=>{const gx=L+0.45+i*3.1; rect(s,gx,b+3.24,2.95,0.28,C.panel); X(s,t,gx,b+3.24,2.95,0.28,{fontSize:13,bold:true,color:C.navy,align:"center",valign:"middle"});});
 const x2=7.4,w2=R-x2; let b2=sub(s,2,"Formal tests find no advantage either",x2,y,w2);
 const o=(t,k={})=>({text:t,options:{fontFace:F,fontSize:13,color:C.text,valign:"middle",...k}}),N={type:"none"},rl=(c,p)=>({type:"solid",color:c,pt:p});
 const hd=(t,a)=>o(t,{bold:true,color:C.navy,align:a||"left",valign:"bottom",border:[N,N,rl(C.navy,1.5),N]}),ce=(t,k={})=>o(t,{border:[N,N,rl(C.off,0.75),N],...k});
 s.addTable([[hd("Test"),hd("Result"),hd("t","center")],
  [ce("Inverse-fund return as the run of gains lengthens",{bold:true}),ce("Trend is inconclusive"),ce("−1.33",{align:"center"})],
  [ce("Five-day market return after the heaviest fifth of bullish retail demand",{bold:true}),ce("0.34 points below the middle three fifths"),ce("−1.48",{align:"center"})],
  [ce("Single-stock funds the day after the heaviest fifth of buying",{bold:true}),ce("No higher"),ce("−0.20",{align:"center"})],
  [ce("Single-stock funds over five days after the heaviest fifth of buying",{bold:true}),ce("No higher"),ce("−0.02",{align:"center"})]],{x:x2+0.4,y:b2,w:w2-0.4,colW:[2.95,1.5,0.72],rowH:[0.36,0.6,0.85,0.75,0.75],margin:[0.03,0.06,0.03,0.04]});
 const y3=5.52; points(s,[{icon:"rotate-clockwise",label:"Long horizons differ",text:"Past losers beat past winners **over years** (De Bondt and Thaler, 1985), a far longer horizon than five days"},{icon:"world",label:"US evidence differs",text:"US stocks tended to rise after heavy individual buying (Kaniel et al., 2008). **We find no such reward**"}],L,y3,R-L,0.98);
 bar(s,"Therefore this trading looks like a belief in reversals, not skill at predicting them",L,6.58,R-L,0.45);
}
// 13 SINGLE STOCK
{const s=slide(2,"Single-stock ETFs","The same response appears in the 2026 single-stock leveraged ETFs",
 "Sources: Naver Finance (2026); Financial Services Commission (2026a, 2026b); authors' calculations. Photo: SK hynix memory module, by 4300streetcar, CC BY 4.0 (cropped)",
 "In May 2026 Korea listed 2x ETFs on two individual stocks, Samsung Electronics and SK hynix. They give us a fresh test on far more volatile assets. The two stocks had as many up days as down days, yet 93.5 percent of retail net buying fell on down days. The size effect is strong. The streak effect has the same size as in the index funds, but this sample is too short to pin it down.");
 const y=1.45,w1=5.2; let b=sub(s,1,"Nearly all net buying fell on down days",L,y,w1);
 unit(s,"Samsung Electronics and SK hynix, 28 May to 30 July 2026","% of total",L+0.4,b,w1-0.4);
 const lb=["Stock-days","Retail net buying"]; chart(s,BAR,[{name:"Down days",labels:lb,values:[50,93.5]},{name:"Up days",labels:lb,values:[50,6.5]}],L+0.1,b+0.42,w1-1.1,3.3,{barDir:"col",barGrouping:"stacked",chartColors:[C.navy,C.light],showValue:false,dataLabelPosition:"ctr",barGapWidthPct:75,valAxisMaxVal:100,valAxisMinVal:0});
 fs.writeFileSync("slide13.json",JSON.stringify({b,L,w1}));
 X(s,[{text:"6.5%",options:{bold:true,breakLine:true}},{text:"on up days"}],L+w1-1.1,b+0.4,1.1,0.45,{fontSize:13}); X(s,"on down days",L+w1-1.1,b+1.75,1.1,0.45,{fontSize:13});
 grey(s,["Down days were only **half** of the 88 stock-days in this window","**93.5%** of retail net buying of the 14 bullish 2× funds came on down days"],L,b+3.85,w1,7.03-b-3.85);
 const x2=5.95,w2=R-x2; let b2=sub(s,2,"The new funds put the pattern to a harder test",x2,y,w2);
 photo(s,"sk-hynix-memory-module.jpg",5196,3897,x2+0.4,b2+0.02,2.6,1.57,0.26,0.16,"SK hynix DDR5 memory module",1.79);
 // dated steps
 const ev=[["27 May","Sixteen ETFs list, **14 bullish 2×** and 2 inverse 2×, on two stocks"],["31 July","Minimum deposit triples to **KRW 30 million in cash**"],["14 Dec","Sample ends with **272 stock-days**"]];
 const ex=x2+3.15; line(s,ex+0.09,b2+0.15,0,1.2,C.navy,1.5); ev.forEach((e,i)=>{const yy=b2+0.02+i*0.6; s.addShape("ellipse",{x:ex,y:yy+0.06,w:0.18,h:0.18,fill:{color:C.navy},line:{type:"none"}}); X(s,e[0],ex+0.28,yy,0.75,0.3,{fontSize:13,bold:true,color:C.navy,valign:"middle"}); X(s,runs(e[1]),ex+1.05,yy+0.03,R-ex-1.05,0.55,{fontSize:13});});
 const y3=3.98; let b3=sub(s,3,"The size effect is clear, the streak effect is imprecise",x2,y3,w2);
 const o=(t,k={})=>({text:t,options:{fontFace:F,fontSize:13,color:C.text,valign:"middle",...k}}),N={type:"none"},rl=(c,p)=>({type:"solid",color:c,pt:p});
 const hd=(t,a)=>o(t,{bold:true,color:C.navy,align:a||"left",border:[N,N,rl(C.navy,1.5),N]}),ce=(t,k={})=>o(t,{border:[N,N,rl(C.off,0.75),N],...k}),c={align:"center"};
 s.addTable([[hd("Retail imbalance response"),hd("Single-stock funds","center"),hd("t","center"),hd("Index 2× fund","center")],
  [ce("1% fall in the underlying",{bold:true}),ce("+1.13 points",c),ce("−9.38",c),ce("+10.55, up to 2%",c)],
  [ce("One more down day in the run, no other controls",{bold:true}),ce("+0.78 points",c),ce("0.97",c),ce("+0.95 points",c)]],{x:x2+0.4,y:b3,w:w2-0.4,colW:[2.85,1.55,0.72,1.5],rowH:[0.36,0.5,0.5],margin:[0.03,0.06,0.03,0.04]});
 const y4=b3+1.6; grey(s,["The size effect holds **with all controls**, including the new deposit rule","Returns over the next one and five days were **no higher** after heavy buying"],x2,y4,w2,7.03-y4);
}
// 14 CONCLUSION
{const s=slide(3,null,"Therefore the evidence points to a belief in reversals, though questions remain",
 SRC,"To conclude. Simple extrapolation fails on every row. Size alone explains most of the trading but cannot explain why the sequence matters. The gambler's fallacy fits the sequence, with the caveat that part may be persistence. And none of it buys a timing advantage. Remember that we observe trades, not beliefs, so the behavioural story remains an interpretation.");
 const y=1.45,w1=8.15; let b=sub(s,1,"Only the gambler's fallacy fits the role of sequence",L,y,w1);
 const gx=L+0.4,cw=[3.5,1.35,1.35,1.55],xs=[]; let q=gx; cw.forEach(v=>{xs.push(q);q+=v;});
 ["What we find","Simple extrapolation","Size of the move only","Gambler's fallacy"].forEach((t,i)=>{ if(i){rect(s,xs[i]+0.04,b,cw[i]-0.08,0.58,i===3?C.navy:C.light); X(s,t,xs[i]+0.06,b,cw[i]-0.12,0.58,{fontSize:13,bold:true,color:i===3?C.white:C.navy,align:"center",valign:"middle"});} else X(s,t,xs[0],b,cw[0],0.58,{fontSize:13,bold:true,color:C.navy,valign:"middle"}); });
 const rs=[["Buying after falls, selling after rises","+3.92% of volume against −3.16%",0,1,1],["Buying grows with the size of the fall","R² of 0.57 with the same-day return",0,1,-1],["Sequence matters at the same size","+0.79 points per day, t = 3.40",0,0,1]];
 const rh=0.74; rs.forEach((r,i)=>{const yy=b+0.65+i*(rh+0.05); X(s,[{text:r[0],options:{bold:true,breakLine:true}},{text:r[1],options:{color:C.grey,fontSize:12}}],xs[0],yy,cw[0]-0.1,rh,{fontSize:13,valign:"middle"});
  [2,3,4].forEach(k=>{const j=k-1; rect(s,xs[j]+0.04,yy,cw[j]-0.08,rh,j===3?C.tint:C.panel); const v=r[k],cx=xs[j]+cw[j]/2,cy=yy+rh/2; if(v===-1) X(s,"Not specific",xs[j]+0.04,yy,cw[j]-0.08,rh,{fontSize:12,align:"center",valign:"middle",color:C.grey}); else G.icon(s,v?"circle-check":"circle-x",cx-0.22,cy-0.22,0.44,{color:v?C.navy:C.g2,width:v?2.25:1.5});});});
 const vy=b+0.65+3*(rh+0.05); X(s,"Verdict",xs[0],vy,cw[0],0.66,{fontSize:14,bold:true,color:C.navy,valign:"middle"}); ["Inconsistent","Most trading, not sequence","Fits, but part may be persistence"].forEach((t,i)=>{const j=i+1; rect(s,xs[j]+0.04,vy,cw[j]-0.08,0.66,j===3?C.navy:C.light); X(s,t,xs[j]+0.07,vy,cw[j]-0.14,0.66,{fontSize:12,bold:true,color:j===3?C.white:C.navy,align:"center",valign:"middle"});});
 const ty=vy+0.8,te=6.42; rect(s,gx,ty,q-gx-0.04,te-ty,C.panel); G.icon(s,"clock",gx+0.15,ty+(te-ty)/2-0.2,0.4,{color:C.navy}); X(s,[{text:"The trades earn no reliable timing advantage. ",options:{bold:true}},{text:"After four or more declines the bullish fund returned its usual 0.58%, which points to belief rather than skill"}],gx+0.7,ty,q-gx-0.9,te-ty,{fontSize:13,valign:"middle"});
 const x2=8.9,w2=R-x2; let b2=sub(s,2,"The data leave four points open",x2,y,w2);
 const op=[["eye","Beliefs","We observe **trades, not beliefs**, so these remain interpretations"],["refresh","Persistence","Part of the run effect may be trading that **carries over** from the day before"],["shield","Hedging","Some inverse buying may **protect** other holdings"],["scale","Rational scaling","A careful trader would also judge a move **against volatility**"]];
 const oy=b2,oh=(6.42-oy-0.24)/4; op.forEach((p,i)=>{const yy=oy+i*(oh+0.08); rect(s,x2,yy,0.75,oh,C.tint); G.icon(s,p[0],x2+0.18,yy+oh/2-0.2,0.4,{color:C.navy}); rect(s,x2+0.75,yy,w2-0.75,oh,C.panel); X(s,[{text:p[1],options:{bold:true,color:C.navy,breakLine:true}},...runs(p[2])],x2+0.88,yy,w2-0.98,oh,{fontSize:13,valign:"middle"});});
 bar(s,"Korean retail investors buy the dip and short the rally, and it does not reliably pay",L,6.58,R-L,0.45);
}
// 15 APPENDIX table 1
const tb=()=>{const o=(t,k={})=>({text:t,options:{fontFace:F,fontSize:13,color:C.text,valign:"middle",...k}}),N={type:"none"},rl=(c,p)=>({type:"solid",color:c,pt:p});
 return {N,hd:(t,a)=>o(t,{bold:true,color:C.navy,align:a||"left",valign:"bottom",border:[N,N,rl(C.navy,1.5),N]}),ce:(t,k={})=>o(t,{border:[N,N,rl(C.off,0.75),N],...k}),sec:(t,n)=>[o(t,{bold:true,italic:true,color:C.navy,colspan:n,fill:{color:C.panel},border:[N,N,N,N]})]};};
{const s=slide(null,null,"Appendix: Response of retail imbalance to market moves",
 "Note: “same size of move” controls for the cumulative run return and same-day return; “all controls” adds the five-day return, volatility and the previous day's imbalance. Panel A uses all controls. "+SRC,"Backup for the three results slides: the full regression table from the report.");
 const {hd,ce,sec}=tb(),c={align:"center"},cb={align:"center",bold:true};
 const r=(a,...v)=>[ce(a,{bold:true}),ce(v[0],c),ce("("+v[1]+")",c),ce(v[2],c),ce("("+v[3]+")",c)];
 X(s,[{text:"Change in retail imbalance, 2016 to 2026. ",options:{}},{text:"Percentage points of fund volume; positive means more net buying of the fund; t-statistics in brackets, about 2 or more in absolute size is significant at 5%",options:{italic:true,color:C.grey}}],L,1.42,R-L,0.48,{fontSize:13});
 s.addTable([[hd(""),hd("Bullish 2×","center"),hd("t-statistic","center"),hd("Inverse 2×","center"),hd("t-statistic","center")],
  sec("A. Size of the same-day market move: change in imbalance per 1% move",5),
  r("Market falls: each 1% up to 2%","10.55","24.07","−8.84","−18.26"),r("Market falls: each further 1% beyond 2%","−2.15","−5.35","2.06","5.50"),r("Market rises: each 1% up to 2%","−8.77","−18.74","7.33","16.28"),r("Market rises: each further 1% beyond 2%","1.06","2.29","−0.59","−1.33"),
  sec("B. Length and sequence of recent moves: change in imbalance per extra day",5),
  r("One more day in the run, same size of move","0.79","3.40","0.48","2.38"),r("One more day in the run, all controls","0.14","0.57","0.33","1.66"),r("One more up day in the last five, same five-day return","−0.67","−3.21","0.75","3.35")],
  {x:L,y:1.95,w:R-L,colW:[5.61,1.75,1.75,1.75,1.75],rowH:[0.45,0.42,0.51,0.51,0.51,0.51,0.42,0.51,0.51,0.51],margin:[0.03,0.1,0.03,0.1]});
}
// 16 APPENDIX definitions
{const s=slide(null,null,"Appendix: Variables, samples and tests used in the analysis",SRC,"Backup: how each variable is defined and which standard errors we use.");
 const {hd,ce}=tb(); const r=(a,b1,c1)=>[ce(a,{bold:true,fill:{color:C.tint},color:C.navy}),ce(b1),ce(c1)];
 s.addTable([[hd("Item"),hd("Definition"),hd("Detail")],
  r("Retail imbalance","Shares individuals buy minus shares they sell, divided by total daily share volume","Positive values indicate net buying"),
  r("Run length","Consecutive market declines (bullish fund) or gains (inverse fund) up to the day before","Days after an unchanged close are omitted in the run-length figure"),
  r("Market return","Price return of KODEX 200","Moves of up to 2% and larger moves are estimated separately"),
  r("Typical daily move","Standard deviation of daily returns over the previous 60 days","Calm and volatile periods split at the median of 1.07%"),
  r("All controls","Run return, same-day return, five-day return, ten-day volatility, previous day's imbalance","Average level may differ by year"),
  r("Standard errors","Newey and West (1987) with five lags","Driscoll and Kraay (1998) when two funds or two stocks are pooled"),
  r("Index samples","2,684 days for KODEX Leverage and KODEX 200; 2,508 days for the inverse fund","To 14 December 2026"),
  r("Single-stock sample","272 stock-days for Samsung Electronics and SK hynix","Also controls for the stock and the deposit required from 31 July 2026")],
  {x:L,y:1.5,w:R-L,colW:[2.2,5.6,4.81],rowH:[0.4,0.62,0.62,0.62,0.62,0.62,0.62,0.62,0.62],margin:[0.03,0.1,0.03,0.1]});
}
// 17 REFERENCES
{const s=slide(null,null,"Appendix: References",null,"Reference list from the report, plus the press and image sources used only in this presentation.");
 const A=["Barber, B. M., & Odean, T. (2000). Trading is hazardous to your wealth. *Journal of Finance, 55*(2), 773–806.","Barber, B. M., & Odean, T. (2008). All that glitters. *Review of Financial Studies, 21*(2), 785–818.","De Bondt, W. F. M., & Thaler, R. (1985). Does the stock market overreact? *Journal of Finance, 40*(3), 793–805.","Driscoll, J. C., & Kraay, A. C. (1998). Consistent covariance matrix estimation with spatially dependent panel data. *Review of Economics and Statistics, 80*(4), 549–560.","Financial Services Commission. (2026a, May 26). *Notice on investment precautions for single-stock leveraged products.*","Financial Services Commission. (2026b, July 24). *FSC announces early implementation of strengthened deposit requirement.*","Greenwood, R., & Shleifer, A. (2014). Expectations of returns and expected returns. *Review of Financial Studies, 27*(3), 714–746.","Jang, G. (2026, July 14). *Market trends and implications around the launch of single-stock leveraged and inverse ETFs.* Korea Capital Market Institute.","Kahneman, D., & Tversky, A. (1979). Prospect theory. *Econometrica, 47*(2), 263–291."];
 const B=["Kaniel, R., Saar, G., & Titman, S. (2008). Individual investor trading and stock returns. *Journal of Finance, 63*(1), 273–310.","Kumar, A. (2009). Who gambles in the stock market? *Journal of Finance, 64*(4), 1889–1933.","Newey, W. K., & West, K. D. (1987). A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. *Econometrica, 55*(3), 703–708.","Rabin, M., & Vayanos, D. (2010). The gambler's and hot-hand fallacies. *Review of Economic Studies, 77*(2), 730–778.","Tversky, A., & Kahneman, D. (1971). Belief in the law of small numbers. *Psychological Bulletin, 76*(2), 105–110.","Naver Finance. (2026). *Historical ETF prices, trading volumes and net purchases by investor category* [Data set].","Samsung Asset Management. (2026). *KODEX ETF product information and benchmark indices* [Data set]."];
 const N=["fnnews, 9 March 2026, article 202603091815501425","Seoul Economic Daily, 17 July 2026, “Retail Investors Bet Against Market With Contrarian ETF Trades”","Herald Business, 28 July, 29 July and 3 August 2026, articles 10823183, 10825302 and 10829353"];
 const it=(arr)=>arr.flatMap((t,i)=>{const p=t.split(/(\*[^*]+\*)/).filter(Boolean); return p.map((q,j)=>({text:q.replace(/^\*|\*$/g,""),options:{italic:q.startsWith("*"),...(j===p.length-1&&i<arr.length-1?{breakLine:true}:{})}}));});
 const hw=(R-L-0.4)/2; const all=A.concat(B.slice(0,5)); X(s,it(all.slice(0,7)),L,1.5,hw,5.5,{fontSize:13,paraSpaceAfter:9}); X(s,it(all.slice(7)),L+hw+0.4,1.5,hw,5.5,{fontSize:13,paraSpaceAfter:9});
 const s2=slide(null,null,"Appendix: Data, press and picture sources",null,"Sources for the data, the 2026 press context and the photos.");
 const bl=(t,arr,x,y,h)=>{X(s2,t,x,y,hw,0.34,{fontSize:15,bold:true,color:C.navy,valign:"middle"}); line(s2,x,y+0.38,hw,0,C.navy,1.5); X(s2,it(arr),x,y+0.5,hw,h,{fontSize:13,paraSpaceAfter:9});};
 bl("Data sources from the report",B.slice(5).map((t,i)=>t+[" Retrieved December 15, 2026, from finance.naver.com"," Retrieved December 15, 2026, from samsungfund.com/etf"][i]),L,1.5,1.6);
 bl("Press reports, used only for the 2026 context slide",["fnnews. (2026, March 9). Retail flows in KODEX Leverage and Inverse 2X, 3 to 5 March. en.fnnews.com/news/202603091815501425","Seoul Economic Daily. (2026, July 17). *Retail investors bet against market with contrarian ETF trades.* en.sedaily.com","Herald Business. (2026, July 28, July 29 and August 3). Retail ETF flows on 28 and 31 July. mbiz.heraldcorp.com, articles 10823183, 10825302 and 10829353","Course completions, the 91 and 64 example and the 60% one-day loss are from the Financial Services Commission (2026a)"],L+hw+0.4,1.5,4.6);
 bl("Photos, from Wikimedia Commons",["Skyline of Yeouido, Seoul, by S h y numis, CC BY 4.0, cropped","Roulette wheel, by Conor Ogle, CC BY 2.0, cropped","SK hynix DDR5 memory module, by 4300streetcar, CC BY 4.0, cropped","Icons: Tabler Icons, MIT licence"],L,4.1,2.3);
}
(async()=>{await pres.writeFile({fileName:"stage1.pptx"}); await H.finalize("stage1.pptx"); console.log("ok");})();
