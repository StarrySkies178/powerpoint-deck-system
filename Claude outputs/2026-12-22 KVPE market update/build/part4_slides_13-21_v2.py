# ===== helpers copied in construction from the reference pages
B=lambda a:[round(x/10,4) for x in a]
NS='http://schemas.openxmlformats.org/drawingml/2006/chart'
def inner(ch,x,y,w,h):
    pa=ch._chartSpace.find('.//'+qn('c:plotArea'));lo=pa.find(qn('c:layout'))
    if lo is None: lo=parse_xml(f'<c:layout xmlns:c="{NS}"/>');pa.insert(0,lo)
    for e in list(lo): lo.remove(e)
    lo.append(parse_xml(f'<c:manualLayout xmlns:c="{NS}"><c:layoutTarget val="inner"/><c:xMode val="edge"/><c:yMode val="edge"/><c:x val="{x:.4f}"/><c:y val="{y:.4f}"/><c:w val="{w:.4f}"/><c:h val="{h:.4f}"/></c:manualLayout>'))
def place(ch,box,plot):  # both in slide points
    inner(ch,(plot[0]-box[0])/box[2],(plot[1]-box[1])/box[3],plot[2]/box[2],plot[3]/box[3])
def serlines(ch,col='7F7F7F'):
    bc=ch._chartSpace.find('.//'+qn('c:barChart'));e=parse_xml(f'<c:serLines xmlns:c="{NS}" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><c:spPr><a:ln w="6350"><a:solidFill><a:srgbClr val="{col}"/></a:solidFill><a:prstDash val="dash"/></a:ln></c:spPr></c:serLines>')
    bc.find(qn('c:axId')).addprevious(e)
def shp(s,k,x,y,w,h,fill=None,line=None,lw=.75,dash=False,name=None):
    o=s.shapes.add_shape(k,Pt(x),Pt(y),Pt(w),Pt(h));noshadow(o)
    if fill: o.fill.solid();o.fill.fore_color.rgb=C(fill)
    else: o.fill.background()
    if line:
        o.line.color.rgb=C(line);o.line.width=Pt(lw)
        if dash:
            from pptx.enum.dml import MSO_LINE as ML
            o.line.dash_style=ML.DASH
    else: o.line.fill.background()
    if name:o.name=name
    return o
def intext(o,t,sz=11,col=TXT,b=False,al=AL.CENTER,m=4):
    tf=o.text_frame;tf.word_wrap=True;tf.vertical_anchor=AN.MIDDLE;tf.margin_left=tf.margin_right=Pt(m);tf.margin_top=tf.margin_bottom=Pt(1)
    for i,l in enumerate(t.split('\n')):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph();p.alignment=al;rich(p,l,sz,col,b)
def line(s,x1,y1,x2,y2,col='7F7F7F',w=.75,dash=False,arrow=False,name=None):
    c=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Pt(x1),Pt(y1),Pt(x2),Pt(y2));c.line.color.rgb=C(col);c.line.width=Pt(w);noshadow(c)
    ln=c.line._get_or_add_ln()
    if dash: ln.append(parse_xml('<a:prstDash xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" val="dash"/>'))
    if arrow: ln.append(parse_xml('<a:tailEnd xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" type="triangle"/>'))
    if name:c.name=name
    return c
def chip(s,x,y,w,n,t,h=32,sz=13):
    """numbered square + bold sentence + rule: Neptune s8, Sparkle s3"""
    o=shp(s,MSO_SHAPE.RECTANGLE,x,y+(h-22)/2,22,22,NAVY,name='Number');intext(o,str(n),13,'FFFFFF',True,m=0)
    text(s,x+29,y,w-29,h,t,sz,True,TXT,an=AN.MIDDLE,name='Panel head')
    line(s,x,y+h+2,x+w,y+h+2,NAVY,1.25)
def oval(s,cx,cy,t,w=62,h=22,col=TXT,sz=11): 
    o=shp(s,MSO_SHAPE.OVAL,cx-w/2,cy-h/2,w,h,'FFFFFF',col,1,name='Growth oval');intext(o,t,sz,col,True,m=0);o.text_frame.word_wrap=False;return o
def tri(s,cx,y,w=26,h=10,col=RED):
    o=shp(s,MSO_SHAPE.ISOSCELES_TRIANGLE,cx-w/2,y,w,h,col,name='Pointer');o.rotation=180
def bul(s,x,y,w,h,items,sz=11.5,gap=4,col=TXT,hl=NAVY,name='Bullets'):
    tb=s.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(h));tb.name=name;tf=tb.text_frame;tf.word_wrap=True
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
    for i,l in enumerate(items):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        pp=p._p.get_or_add_pPr();pp.set('marL','139700');pp.set('indent','-139700')
        bf=etree.SubElement(pp,qn('a:buFont'));bf.set('typeface','Arial');bc=etree.SubElement(pp,qn('a:buChar'));bc.set('char','•')
        if i:p.space_before=Pt(gap)
        rich(p,l,sz,col,False,hl)
G1='BFBFBF';G2='D9D9D9';G3='F2F2F2';DG='7F7F7F';R_=RED
# ---------- 13  (Vaccine 2020 s3: trend split into phases + numbered proof on the right)
s=prep(prs,13,'Observation: Supply of Existing Funds','S deals are becoming a key exit route: over 62,000 funds are still running, and 2025 deals hit a record',
 W+' (table 2, figures 13, 14 and 17), based on AMAC-registered funds. Deal value is the registered commitment traded, not the price paid. Average is value divided by number of deals. Other closed: normal liquidation 2,831, extended liquidation 1,598, deregistered 503, terminated 77.',
 'White paper pages 14, 16 and 21. 80,828 funds registered from 2011 to H1 2026; 62,364 still operating. More than 40,000 underlying investments not yet exited. Deal value in RMB 100m (亿) converted to RMB bn. Growth per year: 2015 to 2020 (4.9 to 30.8) and 2021 to 2025 (66.8 to 117.9). Vintage chart covers 1,822 target funds in deals from 2025 to H1 2026; 1,659 (91%) were set up in 2015-2023. IPOs: 712 in 2021, 262 in 2025 (Zerone count).')
chip(s,22,122,552,1,'S deal value reached RMB 118bn in 2025, from RMB 5bn ten years earlier',24)
Y=['2015','2016','2017','2018','2019','2020','2021','2022','2023','2024','2025',"H1 '26"]
v=[4.9,11.0,10.6,14.5,19.6,30.8,66.8,102.1,74.0,107.8,117.9,31.6];n=[124,121,172,184,160,271,353,405,306,395,1114,416]
X0,PW=84,490;cw=PW/12
for a,b_,tt,tx in ((0,6,'Early years: fast growth from a small base','RMB 31bn a year or less'),(6,11,'A much larger market','IPO exits slowed, so more funds sold through S deals'),(11,12,'','')):
    shp(s,MSO_SHAPE.RECTANGLE,X0+a*cw+1.5,154,(b_-a)*cw-3,282,'FAFBFD' if a!=6 else 'EEF3FA',NAVY if a==6 else G1,1 if a==6 else .75,name='Phase box')
    if tt: text(s,X0+a*cw+9,159,(b_-a)*cw-18,40,['**'+tt+'**',tx],11,name='Phase note',hl=None) if False else text(s,X0+a*cw+9,159,(b_-a)*cw-18,40,['**'+tt+'**',tx],11,name='Phase note')
box=(X0-8,196,PW+16,206);g,ch=chart(s,T.COLUMN_CLUSTERED,*box,Y,[('Deal value, RMB bn',v)],[G1],sz=10,legend=False)
place(ch,box,(X0,232,PW,148));noax(ch.value_axis,125,0);gapw(ch,45);lab(ch.plots[0].series[0],'#,##0',TXT,DL.OUTSIDE_END,10.5,True)
for i in range(6,11): ptfill(ch.plots[0].series[0],i,MID)
ptfill(ch.plots[0].series[0],10,NAVY)
H=lambda q:380-148*q/125
cx=lambda i:X0+cw*(i+.5)
line(s,cx(0),H(4.9)-30,cx(5),H(30.8)-24,TXT,1.25,arrow=True);oval(s,cx(2.4),H(18)-28,'+44% a year',84)
line(s,cx(6),H(66.8)-18,cx(6),213,TXT,1);line(s,cx(6),213,cx(10),213,TXT,1);line(s,cx(10),213,cx(10),224,TXT,1,arrow=True);oval(s,cx(8),213,'+15% a year',84)
for yy,lb,vals,bd in ((403,'Deals',[f'{q:,}' for q in n],10),(419,'Avg, RMB mn',[f'{a/b_*1000:.0f}' for a,b_ in zip(v,n)],9)):
    text(s,22,yy,62,14,lb,9.5,True,SUB,name='Row label')
    for i,q in enumerate(vals): text(s,X0+cw*i,yy,cw,14,q,10,i==10,NAVY if i==10 else TXT,AL.CENTER,name='Row value')
text(s,22,378,60,14,'RMB bn',9.5,True,SUB,name='Unit')
bul(s,22,444,552,34,['Over **40,000 investments** have not been exited, while IPOs in 2025 were under 40% of the 2021 level.','2025 growth came from **more, smaller deals**; H1 2026 slowed as sellers held out for better prices.'],11,2)
chip(s,596,122,342,2,'77% of all funds are still running',24)
bx=596
for lb,q,c_,tc,nm in (('Operating',77.2,NAVY,'FFFFFF','62,364'),('Early liquidation',16.6,MID,TXT,'13,455'),('Other closed',6.2,G1,TXT,'5,009')):
    w_=342*q/100;o=shp(s,MSO_SHAPE.RECTANGLE,bx,174,w_,30,c_,'FFFFFF',.75,name='Status bar '+lb);intext(o,f'{q:.1f}%' if q>10 else '6%',11,tc,True,m=0);bx+=w_
text(s,596,158,342,14,'80,828 funds registered from 2011 to H1 2026',10,False,SUB,name='Unit')
text(s,596,207,150,26,['**62,364** operating'],10.5,name='Label');text(s,770,207,100,26,['**13,455** early\nliquidation'.replace('\n',' ')],10.5,name='Label');text(s,874,207,66,26,['**5,009** other closed'],10.5,name='Label')
chip(s,596,244,342,3,'91% of funds traded were set up in 2015-2023',24)
text(s,596,274,342,13,'Number of target funds by year set up, 2025 to H1 2026',10,False,SUB,name='Unit')
vv=[4,5,1,14,19,18,23,49,120,173,231,173,112,190,253,225,182,14,14,2]
box=(588,284,358,194);g,ch=chart(s,T.COLUMN_CLUSTERED,*box,["'"+str(y)[2:] for y in range(2007,2027)],[('Funds',vv)],[G1],sz=9,legend=False)
place(ch,box,(596,300,342,160));noax(ch.value_axis,280,0);gapw(ch,30);lab(ch.plots[0].series[0],'0',TXT,DL.OUTSIDE_END,9)
for i in range(8,17): ptfill(ch.plots[0].series[0],i,NAVY)
shp(s,MSO_SHAPE.RECTANGLE,596+342*8/20-1,294,342*9/20+2,184,None,R_,1.25,True,name='Highlight 2015-2023')
# ---------- 14 (WhyConsulting 2021 s5: total on the left, "within which" zoom panel on the right)
s=prep(prs,14,'Observation: S Deal Types','LP-led deals dominate, at 94% of 2025 value; GP-led deals grew 63% in 2025 but now face tighter rules',
 W+' (figure 16). LP-led: an investor sells its fund interest. GP-led: the manager moves assets into a continuation vehicle it also manages. Document No. 54: State Council General Office guidance on private funds, June 2026. Half-year figures are summed from quarters.',
 'White paper pages 19-20. 2025: LP-led RMB 110.5bn (1,062 deals), GP-led RMB 7.3bn (52 deals: multi-asset RMB 5.9bn, single-asset RMB 1.5bn). H1 2026: LP-led RMB 29.5bn (404), GP-led RMB 2.1bn (12). H1 2025: LP-led RMB 75.3bn, GP-led RMB 3.1bn. GP-led value: 2024 RMB 4.50bn, 2025 RMB 7.32bn (+63%); H1 2026 against H1 2025 -34%. LP-led H1 2026 against H1 2025 -61%.')
text(s,22,124,316,32,'LP-led deals make up over 90% of the market...',13,True,TXT,an=AN.MIDDLE,name='Panel head');line(s,22,158,338,158,DG,1)
text(s,22,162,316,13,'Share of deal value; total in RMB bn above',10,False,SUB,name='Unit')
box=(14,176,330,190);g,ch=chart(s,T.COLUMN_STACKED_100,*box,['2024','2025','H1 2026'],[('LP-led',[95.8,93.8,93.5]),('GP-led',[4.2,6.2,6.5])],[G1,NAVY],sz=11,legend=False)
place(ch,box,(66,196,272,146));noax(ch.value_axis,1,0);gapw(ch,70,100);serlines(ch);lab(ch.plots[0].series[0],'0.0"%"',TXT,DL.CENTER,11.5,True)
for i,(t_,g_) in enumerate(((107.8,'4.2%'),(117.9,'6.2%'),(31.6,'6.5%'))):
    c_=66+272*(i+.5)/3;text(s,c_-45,179,90,14,f'{t_}',11.5,True,TXT,AL.CENTER,name='Total');text(s,c_+28,195,40,13,g_,10.5,True,NAVY,name='GP share')
text(s,18,196,48,13,'GP-led',10.5,True,NAVY,name='Series label');text(s,18,265,48,13,'LP-led',10.5,True,TXT,name='Series label')
line(s,22,366,338,366,G1,.75)
for yy,lb,vals,c_ in ((371,'LP deals',['374','1,062','404'],TXT),(387,'GP deals',['21','52','12'],NAVY)):
    text(s,18,yy,52,14,lb,10.5,True,c_,name='Row label')
    for i,q in enumerate(vals): text(s,66+272*i/3,yy,272/3,14,q,11,False,TXT,AL.CENTER,name='Row value')
line(s,22,405,338,405,G1,.75)
bul(s,22,412,316,66,['Investors now sell fund interests as **routine rebalancing**, not only when they need cash.','LP-led value fell 61% in H1 2026 against H1 2025 as sellers waited for better prices.'],11.5)
o=shp(s,MSO_SHAPE.CHEVRON,344,280,14,40,RED,name='Pointer')
shp(s,MSO_SHAPE.RECTANGLE,364,122,574,358,None,RED,1.25,name='Zoom panel')
text(s,376,126,550,30,'...within which GP-led deals peaked in 2025 and now face tighter rules',13,True,TXT,an=AN.MIDDLE,name='Panel head');line(s,376,158,926,158,RED,1)
shp(s,MSO_SHAPE.RECTANGLE,376,164,300,234,G3,name='Chart ground')
text(s,384,168,284,13,'GP-led deal value by half-year, RMB bn',10,False,SUB,name='Unit')
mu=[2.335,2.167,2.122,3.729,1.988];sg=[0,0,.990,.478,.072]
box=(376,182,300,214);g,ch=chart(s,T.COLUMN_STACKED,*box,["H1 '24","H2 '24","H1 '25","H2 '25","H1 '26"],[('Multi-asset',mu),('Single-asset',sg)],[NAVY,MID],sz=10.5)
place(ch,box,(386,250,280,102));noax(ch.value_axis,4.4,0);gapw(ch,55,100);lab(ch.plots[0].series[0],'0.0','FFFFFF',DL.CENTER,11,True);lp(ch.plots[0].series[1],sg,.3,TXT,10,b=True)
yt=lambda q:352-102*q/4.4
for i,t_ in enumerate((2.3,2.2,3.1,4.2,2.1)): text(s,386+56*i,yt(mu[i]+sg[i])-15,56,14,f'{t_:.1f}',11,True,TXT,AL.CENTER,name='Total')
line(s,442,232,442,208,TXT,1);line(s,442,208,554,208,TXT,1);line(s,554,208,554,226,TXT,1,arrow=True);oval(s,498,208,'+63%',56,22)
text(s,404,190,76,14,'2024: 4.5',10.5,False,SUB,AL.CENTER,name='Year total');text(s,516,190,76,14,'2025: 7.3',10.5,False,SUB,AL.CENTER,name='Year total')
oval(s,638,yt(2.06)-34,'-34%',50,20,RED)
text(s,606,yt(2.06)-60,66,13,"vs H1 '25",9.5,False,SUB,AL.CENTER,name='Note')
text(s,690,164,236,18,'What Document No. 54 changes',12,True,TXT,name='Side head');line(s,690,183,926,183,G1)
rw=[('RMB deals','More look-through checks on assets, pricing and approvals; **some deals are paused** or being restructured'),('US dollar deals','Less directly affected; deals **continue**'),('State sellers','Must track underlying assets and follow stricter exit steps'),('Outlook','Demand stays, but favours managers with **clear pricing and governance**')]
yy=188
for (a,b_),hh in zip(rw,(66,40,44,58)):
    text(s,690,yy,66,hh,a,11,True,NAVY,an=AN.MIDDLE,name='Row head');text(s,760,yy,166,hh,b_,11,an=AN.MIDDLE,name='Row text');yy+=hh
    if a!='Outlook': line(s,690,yy,926,yy,G1,.75,True)
tri(s,651,403)
o=shp(s,MSO_SHAPE.RECTANGLE,376,417,550,54,PALE,name='Conclusion');intext(o,'H1 2026 fell as **better exit prospects** eased the pressure on managers to return cash. From here, RMB volumes depend on **how regulators apply the new rules**.',12,al=AL.LEFT,m=10)
# ---------- 15 (BASIL 2024 s5: header tree, one chart per column, grey reading under each)
s=prep(prs,15,'Observation: Fund Stage in S Deals','Late-S still leads with 61% of value, while Early-S grew from 1% in 2024 to 15% in H1 2026',
 W+' (figure 18 and definitions). Fund age is measured from AMAC registration to the data date. All three charts use the same scale.',
 'White paper pages 3, 21 and 22. Late-S: RMB 75.5bn (70.0%) in 2024, RMB 67.9bn (57.6%) in 2025, RMB 19.4bn (61.3%) in H1 2026. Mid-S: 26.8% in 2025, 23.6% in H1 2026; the 2024 share (28.8%) is summed from the quarterly chart. Early-S: RMB 1.2bn (1.1%) in 2024, RMB 18.4bn (15.6%) in 2025, RMB 4.8bn (15.1%) in H1 2026.')
la=[70.18,128.41,30.84,525.96,164.46,359.83,56.33,98.66,131.61,61.98];mi=[19.23,80.40,38.81,172.53,77.76,136.65,41.72,59.25,37.50,36.84];ea=[.48,.48,.41,10.77,18.85,26.20,35.71,103.20,14.09,33.60]
o=shp(s,MSO_SHAPE.RECTANGLE,22,122,916,22,NAVY,name='Tree head');intext(o,'Age of the fund when its interest is traded',12.5,'FFFFFF',True)
cols=[('Early-S','Under 3 years',ea,('1.1%','15.6%','15.1%'),RED,['**Why sell:** cut unfunded commitments or change managers','**Appeal:** newer assets, with less blind-pool risk than a new fund','**Risk:** returns depend on what the manager still has to invest']),
('Mid-S','3 to 6 years',mi,('28.8%','26.8%','23.6%'),MID,['**Why sell:** rebalance before the exit period','**Appeal:** clearer assets, with growth still to come','**Risk:** a longer hold than Late-S']),
('Late-S','Over 6 years',la,('70.0%','57.6%','61.3%'),NAVY,['**Why sell:** the fund is near or past its term and investors want cash','**Appeal:** visible assets and faster cash returns','**Risk:** the exit route and quality of what is left'])]
q_=["Q1\n'24",'Q2','Q3','Q4',"Q1\n'25",'Q2','Q3','Q4',"Q1\n'26",'Q2']
for k,(nm,ag,vals,shr,c_,bl_) in enumerate(cols):
    x=22+k*311;w=294
    line(s,x+w/2,144,x+w/2,152,DG,1)
    o=shp(s,MSO_SHAPE.RECTANGLE,x,152,w,24,G2,name='Tree node');intext(o,f'**{nm}**  |  {ag}',12.5)
    text(s,x,181,w,13,'Share of deal value',10,False,SUB,AL.CENTER,name='Unit')
    for i,(yr,q) in enumerate(zip(('2024','2025','H1 2026'),shr)):
        text(s,x+w*i/3,194,w/3,18,q,14,True,c_ if i==2 and c_!=MID else TXT,AL.CENTER,name='Share');text(s,x+w*i/3,211,w/3,12,yr,10,False,SUB,AL.CENTER,name='Share year')
        if i: line(s,x+w*i/3-9,204,x+w*i/3+9,204,DG,1,arrow=True)
    line(s,x,228,x+w,228,G1,.75,True)
    text(s,x,232,w,13,'Deal value by quarter, RMB bn',10,False,SUB,AL.CENTER,name='Unit')
    box=(x-4,242,w+8,138);g,ch=chart(s,T.COLUMN_CLUSTERED,*box,q_,[(nm,B(vals))],[c_],sz=9.5,legend=False)
    place(ch,box,(x,258,w,92));noax(ch.value_axis,56,0);gapw(ch,35);lab(ch.plots[0].series[0],'0.0',TXT,DL.OUTSIDE_END,10,True)
    o=shp(s,MSO_SHAPE.RECTANGLE,x,384,w,94,G3,name='Reading ground');bul(s,x+9,390,w-16,84,bl_,11,3)
    if k<2: line(s,x+w+8.5,152,x+w+8.5,478,G1,.75,True)
# ---------- 16 (Neptune 2017 s8 butterfly + LittleBoat 2017 s8 insight column)
s=prep(prs,16,'Observation: Fund and Deal Size in S Deals','Most S deals involve small funds: 73% of the funds traded in H1 2026 have RMB 500mn or less',
 W+' (figures 19, 20, 24 and 25). Fund size is registered capital. The return view is Zerone\'s; the paper gives no return data by fund size.',
 'White paper pages 23 and 27. Funds of RMB 500mn or less: 74.0% in 2025 and 72.8% in H1 2026. The paper\'s text says most 2025 deals were in funds of RMB 100-500mn, but its chart shows RMB 100mn or less as the largest group (40.0% against 34.0%); the chart is used here. Deals under RMB 50mn: 41.7% in 2025 and 69.4% in H1 2026. Average deal: RMB 106mn in 2025, RMB 76mn in H1 2026.')
f1=[40.0,34.0,8.9,10.3,6.8];f2=[41.6,31.2,13.1,9.7,4.4];d1=[15.3,26.4,38.3,13.5,3.6,3.0];d2=[41.4,28.0,10.8,13.8,3.4,2.6]
def fly(s,x,w,cats,a,b_,num,hd,unit,hi,sums):
    chip(s,x,122,w,num,hd,32);text(s,x,160,w,13,unit,10,False,SUB,name='Unit')
    lw=78;bw=(w-lw)/2;n_=len(cats);y0,hh=196,262;rh=hh/n_
    o=shp(s,MSO_SHAPE.RECTANGLE,x,y0+2,w,rh*2-4,'EEF3FA',NAVY,1,True,name='Highlight')
    text(s,x,178,bw,15,'2025',12,True,SUB,AL.CENTER,name='Side head');text(s,x+bw+lw,178,bw,15,'H1 2026',12,True,NAVY,AL.CENTER,name='Side head')
    for k,(vals,c_,rev) in enumerate(((a,G1,True),(b_,NAVY,False))):
        bx=x if rev else x+bw+lw;box=(bx-2,y0-4,bw+4,hh+8)
        g,ch=chart(s,T.BAR_CLUSTERED,*box,cats,[('2025' if rev else 'H1 2026',vals)],[c_],sz=10,legend=False)
        place(ch,box,(bx,y0,bw,hh));noax(ch.value_axis,66,0);gapw(ch,75);ch.category_axis.reverse_order=True;ch.category_axis.visible=False
        ch.value_axis.reverse_order=rev;lab(ch.plots[0].series[0],'0.0"%"',TXT if rev else NAVY,DL.OUTSIDE_END,11,True)
    for i,q in enumerate(cats): text(s,x+bw,y0+rh*i,lw,rh,q.split('\n'),10.5,i<2,TXT,AL.CENTER,AN.MIDDLE,name='Size band')
    oval(s,x+26,y0+rh*2-2,sums[0],50,20,DG,10.5);oval(s,x+w-26,y0+rh*2-2,sums[1],50,20,RED,10.5)
fly(s,22,318,['RMB 100mn\nor less','100-500mn','500mn-1bn','1-3bn','Over 3bn'],f1,f2,1,'Nearly three in four funds have RMB 500mn or less','% of funds traded, by registered capital',2,('74%','73%'))
fly(s,360,318,['Under\nRMB 10mn','10-50mn','50-100mn','100-500mn','500mn-1bn','1bn or more'],d1,d2,2,'Deals under RMB 50mn rose from 42% to 69% of the total','% of deals, by deal value',2,('42%','69%'))
line(s,700,126,700,284,RED,1.5);line(s,700,316,700,478,RED,1.5);o=shp(s,MSO_SHAPE.ISOSCELES_TRIANGLE,690,293,32,14,RED,name='Pointer');o.rotation=90
text(s,722,122,216,30,'Insights',14,True,TXT,AL.CENTER,AN.MIDDLE,name='Panel head');line(s,722,156,938,156,RED,1.25)
bul(s,722,166,216,312,['**Smaller deals:** the average fell from RMB 106mn in 2025 to **RMB 76mn** in H1 2026.','**Why buyers like small funds:** they usually enter companies in early rounds at a lower cost, which leaves more room for a high return multiple.','**Large funds** find it harder to reach the same multiple while fundraising and exits are both slow.','**Large deals hold steady:** those of RMB 100mn or more are still about 20% of the total.'],12.5,13)
# ---------- 17 (DoubleClick 2020 s8 / Sparkle 2016 s6 map with zones + ranked bars with value columns, WhyConsulting s7)
s=prep(prs,17,'Observation: Underlying Assets of S Deals','S deals follow the primary market with a lag: healthcare and hard tech lead, while AI is still under 4%',
 W+' (figures 22 and 23). Shares are by number of underlying companies (S deals) and number of investments (primary market). The map shows the eight sectors in both top-ten lists; robotics (6.8% of primary investments) is not in the S deal top ten.',
 'White paper pages 25-26. Sector names: 生物医药 Biopharma, 电子硬件 Electronics hardware, 新材料 New materials, 半导体 Semiconductors, 软件与信息服务 Software and IT services, 高端装备 High-end equipment, 新消费 New consumer, 企业服务 Enterprise services, 人工智能 AI, 新能源 New energy. Primary market 2025 to H1 2026: Biopharma 14.8 to 18.3, Software and IT 12.6 to 20.0, Semiconductors 8.2 to 11.8, New materials 7.1 to 8.4, High-end equipment 6.3 to 9.2, Electronics 5.0 to 7.5, New energy 4.7 to 5.8, AI 4.3 to 7.8, Robotics 4.1 to 6.8, Machinery 3.1 to 4.3.')
chip(s,22,122,480,1,'Software and AI attract new money but are rarer in S deals',24)
text(s,22,152,300,13,'Share of primary market investments, H1 2026, %',10,False,SUB,name='Axis title')
from pptx.chart.data import XyChartData
PX,PY,PWx,PH=52,170,440,256;M=22
o=s.shapes.build_freeform(Pt(PX),Pt(PY),1.0);o.add_line_segments([(Pt(PX+PWx),Pt(PY)),(Pt(PX),Pt(PY+PH))],close=True);z=o.convert_to_shape();z.fill.solid();z.fill.fore_color.rgb=C('F3E9E9');z.line.fill.background();noshadow(z);z.name='Zone primary'
o=s.shapes.build_freeform(Pt(PX+PWx),Pt(PY),1.0);o.add_line_segments([(Pt(PX+PWx),Pt(PY+PH)),(Pt(PX),Pt(PY+PH))],close=True);z=o.convert_to_shape();z.fill.solid();z.fill.fore_color.rgb=C('E3ECF8');z.line.fill.background();noshadow(z);z.name='Zone S'
pts=[('Software & IT',8.5,20.0,RED),('AI',3.7,7.8,RED),('Biopharma',17.0,18.3,DG),('Electronics',6.6,7.5,DG),('New energy',5.7,5.8,DG),('High-end equipment',9.4,9.2,DG),('Semiconductors',14.7,11.8,NAVY),('New materials',11.7,8.4,NAVY)]
cd=XyChartData();grp=[('Similar',DG),('New investments',RED),('S deals',NAVY)]
for g_,c_ in grp:
    sr=cd.add_series(g_)
    for _,a,b_,q in pts:
        if q==c_: sr.add_data_point(a,b_)
sl=cd.add_series('Equal share');sl.add_data_point(0,0);sl.add_data_point(M,M)
box=(22,164,484,296);gf=s.shapes.add_chart(T.XY_SCATTER,*[Pt(q) for q in box],cd);ch=gf.chart;style(ch,10,False)
place(ch,box,(PX,PY,PWx,PH))
for ax in(ch.value_axis,ch.category_axis):
    ax.minimum_scale=0;ax.maximum_scale=M;ax.major_unit=5;ax.has_major_gridlines=False;ax.format.line.color.rgb=C(DG);ax.tick_labels.font.size=Pt(10)
from pptx.enum.chart import XL_MARKER_STYLE as MS
from pptx.enum.dml import MSO_LINE as ML
LPOS={'AI':DL.ABOVE,'Electronics':DL.ABOVE,'High-end equipment':DL.ABOVE,'Biopharma':DL.LEFT}
for a_,(g_,c_) in zip(ch.plots[0].series,grp):
    a_.format.line.fill.background();a_.marker.style=MS.CIRCLE;a_.marker.size=13;f_=a_.marker.format;f_.fill.solid();f_.fill.fore_color.rgb=C(c_);f_.line.color.rgb=C('FFFFFF')
    for i,nm in enumerate([q[0] for q in pts if q[3]==c_]): lab(a_,col=c_ if c_!=DG else TXT,pos=LPOS.get(nm,DL.RIGHT),sz=11,b=c_!=DG,only={i:nm})
b2=ch.plots[0].series[3];b2.marker.style=MS.NONE;b2.format.line.color.rgb=C(DG);b2.format.line.width=Pt(1);b2.format.line.dash_style=ML.DASH;b2.smooth=False
text(s,60,174,190,28,'More common in new investments',11,True,RED,name='Zone label');text(s,330,392,156,28,'More common in S deals',11,True,NAVY,AL.RIGHT,name='Zone label')
text(s,200,443,292,13,'Share of S deal assets, H1 2026, %',10,False,SUB,AL.RIGHT,name='Axis title')
chip(s,524,122,414,2,'Semiconductors gained most in S deals in H1 2026',24)
sx=[('Biopharma',17.0,17.9),('Semiconductors',14.7,8.5),('New materials',11.7,8.8),('High-end equipment',9.4,6.4),('Software & IT',8.5,7.1),('Electronics',6.6,12.5),('New consumer',5.9,5.5),('New energy',5.7,4.2),('AI',3.7,4.3),('Enterprise services',2.9,5.1)]
text(s,640,152,150,13,'H1 2026, %',10.5,True,SUB,name='Column head');text(s,812,152,54,13,'2025, %',10.5,True,SUB,AL.CENTER,name='Column head');text(s,870,152,68,13,'Change, pts',10.5,True,SUB,AL.CENTER,name='Column head')
ry,rh=170,25.6
box=(632,ry-4,176,rh*10+8);g,ch=chart(s,T.BAR_CLUSTERED,*box,[q[0] for q in sx],[('H1 2026',[q[1] for q in sx])],[G1],sz=10,legend=False)
place(ch,box,(640,ry,164,rh*10));noax(ch.value_axis,21,0);gapw(ch,60);ch.category_axis.reverse_order=True;ch.category_axis.visible=False;lab(ch.plots[0].series[0],'0.0',TXT,DL.OUTSIDE_END,11,True)
for i in(1,2): ptfill(ch.plots[0].series[0],i,NAVY)
ptfill(ch.plots[0].series[0],8,RED);line(s,640,ry,640,ry+rh*10,DG,1)
for i,(nm,a,b_) in enumerate(sx):
    y=ry+rh*i;d=a-b_;hi=nm in('Semiconductors','New materials')
    text(s,524,y,112,rh,nm,11,hi or nm=='AI',NAVY if hi else RED if nm=='AI' else TXT,an=AN.MIDDLE,name='Sector')
    text(s,812,y,54,rh,f'{b_:.1f}',11,False,TXT,AL.CENTER,AN.MIDDLE,name='2025')
    text(s,870,y,68,rh,f'{d:+.1f}',11,True,NAVY if d>0 else RED,AL.CENTER,AN.MIDDLE,name='Change')
    if i<9: line(s,524,y+rh,938,y+rh,G2,.5)
oval_=shp(s,MSO_SHAPE.OVAL,882,ry+rh+2,44,rh-4,None,RED,1.25,name='Circle')
o=shp(s,MSO_SHAPE.RECTANGLE,22,462,916,18,NAVY,name='So-what');intext(o,'It takes several years for a fund\'s assets to reach the S market, so today\'s AI investments should appear in S deals later.',11.5,'FFFFFF',True)
# ---------- 18 (WhyConsulting 2021 s5/s7: stacked columns with joined segments; outlined panel with logo rows and size bars)
s=prep(prs,18,'Observation: Dry Powder in S Funds','New S funds reached RMB 7.9bn in H1 2026, more than all of 2025, as insurers joined state investors',
 W+' (figures 29, 45 and LP list); company announcements, Bloomberg, 21st Century Business Herald, FOFWeekly, PEdaily, ChinaVenture, 36Kr. Public information to 22 Dec 2026. Others: other financial institutions, companies, funds of funds, investment firms. QFLP: foreign investors\' onshore fund scheme.',
 'White paper pages 31, 32, 49 and 51. New S funds registered: RMB 6.4bn in 2024, RMB 5.1bn in 2025, RMB 7.9bn in H1 2026. Government and state investors: 55%, 61% and 45%. Insurers: 3%, 3% and 41%. Amounts are share times total. S funds and funds of funds bought RMB 2.5bn in 2025; the paper notes that some 2025 deals were not yet registered. China Life committed RMB 2.8bn, about 87% of insurers\' share.\nThe managers with no 2026 fund rely on public information only. Changjiang Jianxin fund: 长江建新光电子接力创业投资基金, signed October 2026.')
text(s,22,122,330,32,'Insurers went from 3% to 41% of new S fund money...',13,True,TXT,an=AN.MIDDLE,name='Panel head');line(s,22,156,352,156,DG,1)
text(s,22,160,330,13,'New S fund commitments, RMB bn; % is the insurers\' share',10,False,SUB,name='Unit')
tot=[6.446,5.139,7.866];gv=[.55,.61,.45];iv=[.03,.03,.41]
A1=[round(t_*q,3) for t_,q in zip(tot,gv)];A2=[round(t_*q,3) for t_,q in zip(tot,iv)];A3=[round(t_-a-b_,3) for t_,a,b_ in zip(tot,A1,A2)]
box=(14,172,346,216);g,ch=chart(s,T.COLUMN_STACKED,*box,['2024','2025','H1 2026'],[('Government and state',A1),('Insurers',A2),('Others',A3)],[G1,NAVY,LBL],sz=11,legend=False)
place(ch,box,(84,192,268,172));noax(ch.value_axis,8.2,0);gapw(ch,60,100);serlines(ch)
lab(ch.plots[0].series[0],'0.0',TXT,DL.CENTER,11.5,True);lab(ch.plots[0].series[1],col='FFFFFF',pos=DL.CENTER,sz=11.5,b=True,only={2:'3.2'});lab(ch.plots[0].series[2],'0.0',TXT,DL.CENTER,11.5,True)
yy=lambda q:364-172*q/8.2
for i,t_ in enumerate(tot): text(s,84+268*i/3,yy(t_)-16,268/3,15,f'{t_:.1f}',12.5,True,TXT,AL.CENTER,name='Total')
text(s,14,yy(1.8)-14,68,28,'Government\nand state'.replace('\n',' '),10.5,True,SUB,AL.RIGHT,AN.MIDDLE,name='Series label');text(s,14,yy(3.64)-7,68,14,'Insurers',10.5,True,NAVY,AL.RIGHT,AN.MIDDLE,name='Series label');text(s,14,yy(5.1)-7,68,14,'Others',10.5,True,SUB,AL.RIGHT,AN.MIDDLE,name='Series label')
cxh=84+268*5/6;shp(s,MSO_SHAPE.OVAL,cxh-19,yy(A1[2]+A2[2]/2)-12,38,24,None,'FFFFFF',1.5,name='Circle')
for i,(t_,a,bb) in enumerate(zip(tot,A1,A2)):
    text(s,84+268*(i+.5)/3+(29 if i<2 else 29),yy(a+bb/2)-7,34,14,('3%','3%','41%')[i],11,True,NAVY,name='Insurer share')
tri(s,187,394)
o=shp(s,MSO_SHAPE.RECTANGLE,22,408,330,70,G3,name='Reading ground');bul(s,31,413,314,62,['**China Life\'s RMB 2.8bn** is most of the insurers\' money.','S funds are still **small buyers**: with funds of funds, they bought RMB 2.5bn in 2025, against RMB 62.5bn by state investors.'],11.5,3)
shp(s,MSO_SHAPE.RECTANGLE,372,122,566,358,None,RED,1.25,name='Zoom panel');o=shp(s,MSO_SHAPE.ISOSCELES_TRIANGLE,364,288,22,11,RED,name='Pointer');o.rotation=90
text(s,384,125,542,28,'...and several large S funds were launched or raised in 2026',13,True,TXT,an=AN.MIDDLE,name='Panel head');line(s,384,156,926,156,RED,1)
for x,w,t_ in((420,176,'Fund and manager'),(600,150,'Size, RMB bn'),(766,160,'Status')): text(s,x,160,w,13,t_,10.5,True,SUB,name='Column head')
fr=[('chinalife','Fujian Xinrui Relay (鑫睿科创接力)','China Life, Fujian partners',4.0,4.0,'4.0','Announced Mar; set up by Jun'),
('futeng','Fortera S Fund II (孚腾S基金二期)','Fortera Capital',.71,2.0,'2.0 target','First close 0.71; registered Oct'),
('hamilton','First RMB fund','Hamilton Lane (汉领资本)',0,1.5,'1.0-1.5 target','Raising; to finish by year-end'),
('bocomtrust','Shanghai Jiaorong (上海交融接续)','BOCOM Trust, Pudong VC',1.0,1.0,'1.0 first phase','Registered Mar'),
(None,'Changjiang Jianxin (长江建新接力)','Changjiang Industry Group',0,1.0,'About 1.0','Signed Oct'),
('fosun','Xingyu Zhiyuan (星渝致远)','Fosun',.5,.5,'0.5','Launched Mar')]
ry,rh=176,33;U=20
for i,(k_,a,b_,done,full,lb,stt) in enumerate(fr):
    y=ry+rh*i
    if k_: logo(s,k_,384,y+4,30,25,k_)
    tb=text(s,420,y,184,rh,['**'+a+'**',b_],10,an=AN.MIDDLE,name='Fund')
    shp(s,MSO_SHAPE.RECTANGLE,606,y+9,full*U,15,'FFFFFF',NAVY,1,True,name='Target size')
    if done: shp(s,MSO_SHAPE.RECTANGLE,606,y+9,done*U,15,NAVY,NAVY,1,name='Set up or closed')
    text(s,606+full*U+5,y,90,rh,lb,10.5,True,TXT,an=AN.MIDDLE,name='Size')
    text(s,766,y,164,rh,stt,10.5,an=AN.MIDDLE,name='Status')
    line(s,384,y+rh,926,y+rh,G2,.5)
shp(s,MSO_SHAPE.RECTANGLE,722,161,9,9,NAVY,NAVY,.75,name='Key') if False else None
text(s,384,379,542,13,'Solid: set up, launched or closed. Dashed: target, signed or raising.',9.5,False,SUB,name='Key')
shp(s,MSO_SHAPE.RECTANGLE,380,396,550,78,G3,DG,.75,True,name='No 2026 fund')
text(s,388,399,534,13,'No 2026 S fund found in public sources; latest vehicle shown',10.5,True,TXT,name='Side head')
for i,(k_,a,b_) in enumerate((('shengshi','Prosperity (盛世投资)','S continuation fund, RMB 0.7bn, Dec 2025'),('nrl','NRL (纽尔利)','S fund, final close Nov 2022'),('boquan','Boquan (博瑔)','S Fund III, final close Jun 2025'),('schroders','Schroders (施罗德)','7 QFLP funds, Jun 2025'))):
    x=388+i*135;logo(s,k_,x,418,22,22,k_);text(s,x+26,416,107,56,['**'+a+'**',b_],10,name='Manager')
# ---------- 19 (LittleBoat 2017 s4 panel 3: ranges on one axis, with the reading on the same row)
s=prep(prs,19,'Observation: Discounts in S Deals','S pricing now depends on asset quality: the median deal is at 77% of NAV, in a range of 34% to 100%',
 W+' (section 5 and figure 10); global prices from Jefferies. China: deals with comparable NAV disclosure, 2025 to H1 2026; sample size not given. Global: 2025 average for LP-led deals. The two are not measured the same way, so compare with care.',
 'White paper pages 10 and 29. Comparable China sample: price to NAV of about 34% to 100%, median about 77% (discount of about 23%). 2025: some stressed deals at about 34% to 60%. 2026: some hard tech fund interests bought by local state investors, insurers and specialist firms at 90% to 100%. Early-S deals are often priced on face value, unfunded commitments or original cost. Venture and growth funds were 73% of 2025 S deal value (page 23).')
AX,AW=196,400;px=lambda q:AX+AW*(q-30)/70
text(s,22,124,170,28,'Type of asset',13,True,TXT,an=AN.MIDDLE,name='Column head');text(s,AX,124,AW,14,'Price as % of NAV',13,True,TXT,AL.CENTER,name='Column head');text(s,624,124,314,28,'How it is priced',13,True,TXT,an=AN.MIDDLE,name='Column head')
line(s,AX,158,px(100)+14,158,TXT,1.5,arrow=True)
for q in range(30,101,10): text(s,px(q)-18,142,36,13,f'{q}%',10.5,False,SUB,AL.CENTER,name='Axis label');line(s,px(q),158,px(q),478,G2,.5,True)
R1=[('China','All comparable deals',34,100,MID,'The middle deal sells at a **23% discount**. Discounts still set the price, but how deep depends on the asset.'),
(None,'Quality hard tech (2026)',90,100,NAVY,'Semiconductors, AI and advanced manufacturing sell **close to NAV** when the IPO or M&A exit is clear.'),
(None,'Stressed assets (2025)',34,60,RED,'Mixed portfolios and long exits need a **deep discount** as a safety margin.'),
(None,'Early-S, unfunded interests',None,None,DG,'Priced on **face value or cost**, not NAV. A small discount does not mean low risk.')]
y=164
for i,(gr,nm,a,b_,c_,tx) in enumerate(R1):
    hh=44
    text(s,54,y,138,hh,nm,12,True,c_ if c_ not in(MID,DG) else TXT,an=AN.MIDDLE,name='Row')
    if a:
        o=shp(s,MSO_SHAPE.RECTANGLE,px(a),y+12,px(b_)-px(a),20,c_,name='Range '+nm)
        if i: intext(o,f'{a}-{b_}%',11.5,'FFFFFF',True,m=0)
        else: text(s,px(a)+6,y+12,60,20,'34%',11.5,True,TXT,an=AN.MIDDLE,name='Low');text(s,px(b_)-50,y+12,44,20,'100%',11.5,True,TXT,AL.RIGHT,AN.MIDDLE,name='High')
    else: o=shp(s,MSO_SHAPE.RECTANGLE,px(48),y+13,px(74.5)-px(48),18,'F8F8F8',name='Not on NAV');intext(o,'Not priced on NAV: no range to show',10.5,SUB,m=0);o.text_frame.word_wrap=False
    text(s,624,y,314,hh,tx,11.5,an=AN.MIDDLE,name='Reading');y+=hh
    if i<3: line(s,54,y,938,y,G2,.5)
line(s,22,y+3,938,y+3,DG,1);y+=6
for nm_,ya,yb in(('China',164,340),('Global, 2025',y+2,476)):
    o=shp(s,MSO_SHAPE.RECTANGLE,22,ya+2,24,yb-ya-4,NAVY if nm_=='China' else DG,name='Group '+nm_);intext(o,nm_,11.5,'FFFFFF',True,m=0);o.text_frame._txBody.find(qn('a:bodyPr')).set('vert','vert270');o.text_frame.word_wrap=False
GL=[('Buyout funds',92),('Private credit funds',91),('All LP-led deals',87),('Early and growth funds',78),('Real estate funds',70)];hh=(476-y)/5
for i,(nm,q) in enumerate(GL):
    hi=q==78;text(s,54,y,138,hh,nm,11.5,hi,NAVY if hi else TXT,an=AN.MIDDLE,name='Row')
    line(s,px(30),y+hh/2,px(100),y+hh/2,G2,.75);shp(s,MSO_SHAPE.OVAL,px(q)-7,y+hh/2-7,14,14,NAVY if hi else DG,'FFFFFF',.75,name='Point '+nm);text(s,px(q)+10,y,40,hh,f'{q}%',11.5,True,NAVY if hi else TXT,an=AN.MIDDLE,name='Value');y+=hh
line(s,px(77),158,px(77),476,RED,1.5,True,name='China median');oval(s,px(77),186,'Median 77%',84,22,RED,11)
o=shp(s,MSO_SHAPE.RECTANGLE,624,y-hh*5+6,314,hh*5-10,None,RED,1.25,True,name='Takeaway');bul(s,636,y-hh*5+14,292,110,['China\'s median is close to the global price for **early and growth funds (78%)**.','The mix is similar: venture and growth funds were **73%** of China\'s 2025 S deal value.','Global buyout and credit funds sell higher, because their cash flows are easier to see.'],11.5,5)
# ---------- 20 (Starlight 2021 s3: three numbered columns, growth ovals, pointer to the reading)
s=prep(prs,20,'KVPE S-Strategy: Buying Below NAV','KVPE hedges entry valuation risk: LP-led deals cost 44% to 57% of NAV, against a 77% China median',
 'Source: KVPE portfolio file (22 Dec 2026) and Box deal model. Entry NAV: company value at pricing x fund stake at pricing x KVPE share; Box is priced at 31 Dec 2025. Excludes cash and fees. Many Box values are last funding round prices, some from 2021 to 2023. China median: Zerone (slide 19), indicative comparison. NAV excludes distributions.',
 'Built from KVPE_Underlying.xlsx, sheet zoey1222. Entry NAV of a company = column L (for LP-led deals, market value at entry, per the note in cell L20) x fund stake at pricing x column AE (KVPE share of the fund). Box stakes at pricing come from the Box deal model linked in the workbook (Fund Model 20260908, column K), because column AC shows stakes after later sales. Box: RMB 16.1mn paid for 39 companies with entry NAV of RMB 36.8mn (43.7%, the same rate for every company, because the price was split by NAV at 31 Dec 2025; note in cell Q143). Rich: RMB 12.8mn paid for 14 companies with entry NAV of RMB 22.7mn (56.6%); IETLY uses the 2.62% stake held before the 30 June 2026 sale (note in cell AC104). Box cash and other items are RMB -0.1mn of cost, so total cost is RMB 16.0mn. Box now: NAV RMB 35.6mn plus RMB 1.1mn received = RMB 36.7mn, against RMB 36.6mn at entry including cash and other items. Lambda: the GP reports RMB 283mn for the two companies, or RMB 16.2mn for KVPE\'s share, against KVPE company cost of RMB 11.3mn; KVPE books them at cost. Whole portfolio: cost RMB 66.3mn, NAV RMB 102.2mn.')
import openpyxl
_x=openpyxl.load_workbook('/home/claude/v2/u.xlsx',data_only=True).active
num=lambda v:v if isinstance(v,(int,float)) else 0
RW=[];PJ={}
for r in range(21,184):
    if _x.cell(r,9).value!='GP Report': continue
    nm=str(_x.cell(r,3).value).replace('\xa0',' ').strip();q,n_=num(_x.cell(r,17).value),num(_x.cell(r,32).value)
    if nm=='Total': continue
    pj=_x.cell(r,2).value;D=PJ.setdefault(pj,[0,0,0,0,0,0]);D[0]+=q;D[1]+=n_
    if nm.lower().startswith(('cash','fee')): RW.append((nm,'CF',None,q,n_));continue
    e=num(_x.cell(r,12).value)*num(_x.cell(r,29).value)*num(_x.cell(r,31).value);RW.append((nm,_x.cell(r,7).value,_x.cell(r,8).value,q,n_))
    if e and q: D[2]+=q;D[3]+=e;D[4]+=1;D[5]+=q<e
print({k:[round(x,3) for x in v] for k,v in PJ.items()})
T0=[sum(q[i] for q in PJ.values()) for i in(0,1)];from entry import entry;EN=entry();BX,RC=EN['Box'],EN['Rich'];print('entry',BX[:3],RC[:3])
def pairs(x,w,cats,a,b_,ov,mx,cols,cl,y0=200,h=164):
    box=(x-6,y0-8,w+12,h+44);g,ch=chart(s,T.COLUMN_CLUSTERED,*box,cats,[('A',[round(q,3) for q in a]),('B',[round(q,3) for q in b_])],cols,sz=11.5,legend=False)
    place(ch,box,(x,y0,w,h));noax(ch.value_axis,mx,0);gapw(ch,70,0);lab(ch.plots[0].series[0],'0.0',TXT,DL.OUTSIDE_END,12,True);lab(ch.plots[0].series[1],'0.0',NAVY,DL.OUTSIDE_END,12,True)
    yv=lambda q:y0+h-h*q/mx;k_=len(cats);bw_=w/k_/2.7
    for i in range(k_):
        c_=x+w*(i+.5)/k_;xa,xb=c_-bw_/2,c_+bw_/2;top=yv(max(a[i],b_[i]))-32
        line(s,xa,yv(a[i])-17,xa,top,TXT,1);line(s,xa,top,xb,top,TXT,1);line(s,xb,top,xb,yv(b_[i])-17,TXT,1,arrow=True);oval(s,c_,top,ov[i],52,20,cl[i],11.5)
def key(x,y,items):
    for c_,t_ in items: shp(s,MSO_SHAPE.RECTANGLE,x,y+2,9,9,c_,name='Key');text(s,x+13,y,190,13,t_,10,False,SUB,name='Key label');x+=22+len(t_)*5.1
chip(s,22,122,330,1,'LP-led: bought at about half of NAV',24)
key(22,152,[(G1,'NAV at entry'),(NAVY,'Price KVPE paid, RMB mn')])
pairs(22,330,['Box','Rich'],[BX[1],RC[1]],[BX[0],RC[0]],[f'-{100*(1-BX[0]/BX[1]):.0f}%',f'-{100*(1-RC[0]/RC[1]):.0f}%'],46,[G1,NAVY],[RED,RED])
chip(s,372,122,330,2,'GP-led: NAV is above cost in two of three',24)
key(372,152,[(G1,'Cost'),(NAVY,'Latest NAV, RMB mn')])
gl=('Jolmo','Lake','Lambda');pairs(372,330,list(gl),[PJ[k][0] for k in gl],[PJ[k][1] for k in gl],[f'{PJ[k][1]/PJ[k][0]:.2f}x' for k in gl],27,[G1,NAVY],[TXT,TXT,DG])
chip(s,722,122,216,3,'35% buffer before a loss',24)
text(s,722,152,216,13,'Whole funded portfolio, RMB mn',10,False,SUB,name='Unit')
box=(716,176,150,212);g,ch=chart(s,T.COLUMN_STACKED,*box,['Cost and NAV'],[('Cost',[round(T0[0],3)]),('Buffer',[round(T0[1]-T0[0],3)])],[G1,NAVY],sz=11.5,legend=False)
place(ch,box,(736,200,110,164));noax(ch.value_axis,110,0);gapw(ch,45,100);lab(ch.plots[0].series[0],col=TXT,pos=DL.CENTER,sz=12.5,b=True,only={0:'Cost 66.3'});lab(ch.plots[0].series[1],col='FFFFFF',pos=DL.CENTER,sz=12.5,b=True,only={0:'Gain 35.9'})
yz=lambda q:364-164*q/110
text(s,736,yz(T0[1])-17,110,15,f'NAV {T0[1]:.1f}',12.5,True,NAVY,AL.CENTER,name='Total')
line(s,836,yz(T0[1]),858,yz(T0[1]),RED,1.25);line(s,836,yz(T0[0]),858,yz(T0[0]),RED,1.25);line(s,858,yz(T0[1]),858,yz(T0[0]),RED,1.25)
text(s,864,(yz(T0[1])+yz(T0[0]))/2-17,74,34,['**Buffer**','**35%** of NAV'],12,hl=RED,name='Buffer') if False else text(s,864,(yz(T0[1])+yz(T0[0]))/2-17,74,34,['Buffer','35% of NAV'],12,True,RED,an=AN.MIDDLE,name='Buffer')
for x in(362,712): line(s,x,126,x,478,G1,.75,True)
for x,w,it in ((22,330,[f'KVPE paid **{100*BX[0]/BX[1]:.0f}%** of NAV for Box and **{100*RC[0]/RC[1]:.0f}%** for Rich. The China median is 77%.','Box is worth about the same today as at entry, so its gain comes from **the discount**.']),
 (372,330,['No separate NAV at entry is recorded for these deals, so cost is compared with **latest NAV**.','**Lambda** is still booked at cost. The GP reports RMB 16.2mn, against RMB 11.3mn paid for the companies.']),
 (722,216,['NAV is **1.54x cost**.','The gain is **unrealised**. Lambda and Rich are still at cost.'])):
    line(s,x,392,x+w,392,NAVY,1.75);tri(s,x+w/2,393);bul(s,x+4,410,w-8,70,it,12,5)
# ---------- 21 (E-Cluster 2019 s7: grouped rows with logos, underlined heads, mini bars)
s=prep(prs,21,'KVPE S-Strategy: Diversified Across Sectors','KVPE captures sector beta with 66 companies across 3 main sectors and 14 sub-sectors',
 'Source: KVPE portfolio file (22 Dec 2026); sub-sectors as classified by KVPE (new materials appears in two sectors). Covers the five funded projects; excludes two companies with no cost and RMB 1.9mn of fees and cash. MediTrust Health is placed in medical services, as in the Box deal model. Up to three companies shown per row, by cost.',
 '')
SUBN={'Semi-conductor (include GPU, NPU)':'Semiconductors','AI Application (Hardware)':'AI hardware','LLM':'AI models','Machinery & Equipment Manufacturing':'Machinery and equipment','New material':'New materials','Energy Storage & Battery':'Energy storage and battery','Electric Vehicle':'Electric vehicle','Renewable energy (Solar, Wind, Hydrogen)':'Renewable energy','Medical Device':'Medical devices','Medical Service':'Medical services','Clinical Diagnosis':'Clinical diagnostics','New material/Biotech':'Biotech materials','Innovative Drug':'Innovative drugs','CRO/CDMO':'CRO and CDMO'}
LG={'Polymaker':'pc_polymaker','AlphaESS':'pc_alphaess','Favored Nanotechnology':'pc_favored','Rhino Intelligence':'pc_rhino','Leapers':'pc_leapers','Chengyang Tech':'pc_chengyang','AccuMedical':'pc_accu','Wecare Bio':'pc_wecare','Unistrongtech':'pc_unistrong','Calibra Diagnostics':'pc_calibra','Biosan':'pc_biosan','PTM Biolabs':'pc_ptm','IntellectiveBio':'pc_intell','Changfeng PharmTech':'pc_cf','NewMed':'pc_newmed','Qijie carbon':'pc_qijie','Shengshu':'shengshu'}
SH={'Favored Nanotechnology':'Favored Nano','Giga Force Electronics':'Giga Force','Dongheng New Energy':'Dongheng','Hengtron Nanotechnology':'Hengtron','Yanming Biopharmaceutical':'Yanming','Changfeng PharmTech':'CF PharmTech','Calibra Diagnostics':'Calibra','Wotu Biotechnology':'Wotu Bio','Sunrise Material':'Sunrise','LianGu New Materials':'LianGu','XiHua Pharmtech':'XiHua','Unistrongtech':'UnionStrong','Exegenesis Bio':'Exegenesis','Jiaxuan Intelligent':'Jiaxuan','Hanwei Polymers':'Hanwei','MediTrust Health':'MediTrust','Rhino Intelligence':'Rhino (辉羲)','IntellectiveBio':'Intellective','Qijie carbon':'Qijie','Chengyang Tech':'Chengyang'}
import collections
SE=collections.OrderedDict((k,{}) for k in('AI & Digitalization','Energy Transition','Healthtech & Biotech','Others'))
for nm,sc,sb,q,n_ in RW:
    if sc=='CF' or not q: continue
    sb=SUBN.get(sb,sb);sb='Medical services' if nm=='MediTrust Health' else sb;sb='Military; water treatment' if sc=='Others' else sb
    SE[sc].setdefault(sb,[]).append((q,nm,n_))
nr=sum(len(v) for v in SE.values());TC=sum(q for v in SE.values() for l in v.values() for q,_,_ in l);print('rows',nr,'cos',sum(len(l) for v in SE.values() for l in v.values()),'sub',nr-1)
top=sorted([(q,nm) for v in SE.values() for l in v.values() for q,nm,_ in l],reverse=True)[:5];print(top,top[0][0]/T0[0],sum(q for q,_ in top)/T0[0])
for x,w,t_,al in((22,118,'Sector',AL.LEFT),(150,134,'Sub-sector',AL.LEFT),(290,66,'Companies',AL.CENTER),(360,142,'Cost, RMB mn',AL.LEFT),(512,426,'Main companies by cost',AL.LEFT)):
    text(s,x,122,w,14,t_,11.5,True,NAVY,al,name='Column head');line(s,x,138,x+w,138,NAVY,1.25)
y=142;rh=19.4;note=[]
for (sc,v),c_ in zip(SE.items(),(NAVY,'44608F',MID,G1)):
    H_=rh*len(v);cst=sum(q for l in v.values() for q,_,_ in l);nv=sum(n_ for l in v.values() for _,_,n_ in l);k_=sum(len(l) for l in v.values())
    dk=c_ in(NAVY,'44608F');o=shp(s,MSO_SHAPE.RECTANGLE,22,y+1,118,H_-2,c_,name='Sector '+sc)
    intext(o,f'Others: {k_} companies' if sc=='Others' else f'{sc}\n{k_} companies\nCost {cst:.1f}, NAV {nv:.1f}\n{nv/cst:.2f}x cost',9.5 if sc=='Others' else 11,'FFFFFF' if dk else TXT,True,m=3)
    for sb,l in sorted(v.items(),key=lambda z:-sum(q for q,_,_ in z[1])):
        l=sorted(l,reverse=True);cs=sum(q for q,_,_ in l)
        text(s,150,y,146,rh,sb,11,False,TXT,an=AN.MIDDLE,name='Sub-sector');text(s,290,y,66,rh,str(len(l)),11,False,TXT,AL.CENTER,AN.MIDDLE,name='Count')
        shp(s,MSO_SHAPE.RECTANGLE,360,y+4,cs*5.6,rh-8,c_,name='Cost bar');text(s,360+cs*5.6+4,y,40,rh,f'{cs:.1f}',11,True,TXT,an=AN.MIDDLE,name='Cost')
        for i,(q,nm,_) in enumerate(l[:3]):
            x=512+i*134
            if nm in LG: logo(s,LG[nm],x,y+2.5,42,rh-5,nm)
            text(s,x+47 if nm in LG else x,y,86 if nm in LG else 130,rh,SH.get(nm,nm),10,False,TXT,an=AN.MIDDLE,name='Company')
        if len(l)>3: text(s,908,y,30,rh,f'+{len(l)-3}',10.5,True,SUB,AL.RIGHT,AN.MIDDLE,name='More')
        note.append(f'{sc} / {sb}: '+', '.join(nm for _,nm,_ in l))
        y+=rh;line(s,150,y,938,y,G2 if sb!=list(v)[-1] else G1,.5,True)
s.notes_slide.notes_text_frame.text='Built from KVPE_Underlying.xlsx, rows with data type GP Report and a cost above zero. All companies by sub-sector, largest cost first:\n'+'\n'.join(note)
o=shp(s,MSO_SHAPE.RECTANGLE,22,457,916,21,NAVY,name='So-what');intext(o,f'No single company is more than {100*top[0][0]/T0[0]:.0f}% of cost, but the five largest together are {100*sum(q for q,_ in top)/T0[0]:.0f}%.',12,'FFFFFF',True)
