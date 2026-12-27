import json,statistics as st
from lib import *
prs=Presentation('/home/claude/src/in.pptx')
L_,C_,R_=AL.LEFT,AL.CENTER,AL.RIGHT
Z='Source: Zero2IPO Research (清科研究中心)'
# ---------- 5
s=prep(prs,5,'China PEVC Market Overview','All three stages recovered in Q1-Q3 2026: fundraising +47%, investment +28%, IPO proceeds +163%',
 Z+', Q1-Q3 2026; US data from PitchBook. US figures include buyout, add-on, growth and platform deals. IPOs cover Chinese companies listed at home and abroad. ~ US bars for 2021-25 and the 2023 IPO count are read from the source chart.',
 'Rebuilt from the Zero2IPO slide "2026年，中国股权投资市场强势回暖". RMB 100m (亿) converted to RMB bn. China annual fundraising and investment figures use Zero2IPO published values. US 2021-25 bars and the 2023 IPO count (~399) are not labelled in the source and were measured from the chart; check: China / US gives the printed ratios (62, 52, 50, 42, 67, 75% and 14, 11, 11, 8, 9, 11%).\nForm source: column + line and grey bold panel heads, this deck slide 4; header table, this deck slide 21.')
Y=['2021','2022','2023','2024','2025','Q1-Q3\n2026']
P=[('Fundraising',[['New funds','6,255','+83.3%'],['Amount raised','RMB 1,674bn','+47.3%']],
    [('US VC/PE',[3.590,4.147,3.626,3.447,2.459,2.2261]),('China',[2.2085,2.1583,1.8245,1.4449,1.6483,1.6739])],[62,52,50,42,67,75],
    'China raised **75%** as much as the US, up from 42% in 2024: China recovered while US fundraising shrank.'),
   ('Investment',[['Deals','9,195','+6.6%'],['Amount invested','RMB 936bn','+27.5%']],
    [('US VC/PE',[10.560,8.005,6.344,7.558,10.730,8.3891]),('China',[1.4229,.9077,.6928,.6381,.9287,.9364])],[14,11,11,8,9,11],
    'Nine months of 2026 already **exceed all of 2025** (RMB 929bn), but China is still only 11% of the US level.'),
   ('IPO exits',[['Chinese IPOs','238','+47.8%'],['IPO proceeds','RMB 509bn','+162.8%']],None,None,
    'Proceeds are **1.6x the 2025 total** (RMB 327bn) on a similar count (238 vs 247): the average IPO is larger.')]
for k,(nm,rows,ser,ratio,rd) in enumerate(P):
    x=22+k*309;w=298
    head(s,x,124,w,nm)
    kt=table(s,x,146,[118,100,80],18,[['Q1-Q3 2026','Value','YoY']]+[[r_[0],r_[1],'**'+r_[2]+'**'] for r_ in rows],10.5,name='KPI table '+nm)
    if ser:
        text(s,x,204,w,12,'RMB tn; line: China as % of US',10,False,SUB)
        mxv=max(ser[0][1])
        g,ch=chart(s,T.COLUMN_CLUSTERED,x-4,214,w+8,214,Y,ser+[('China as % of US',ratio)],[GREY,NAVY,MID],sz=9)
        noax(ch.value_axis,mxv*1.55,0);gapw(ch,28,0)
        ln=combo(ch,1,[RED],-max(ratio)*1.75,max(ratio)*1.32)
        lab(ln[0],'0"%"',RED,DL.ABOVE,10,True)
        lab(ch.plots[0].series[1],'0.0',NAVY,DL.OUTSIDE_END,10,True);lab(ch.plots[0].series[0],'0.0','595959',DL.OUTSIDE_END,10)
    else:
        text(s,x,204,w,12,'Proceeds in RMB bn; line: number of IPOs',10,False,SUB)
        g,ch=chart(s,T.COLUMN_CLUSTERED,x-4,214,w+8,214,Y,[('IPO proceeds',[856.2,659.9,395.8,144.3,326.6,509.1]),('Number of IPOs',[645,508,399,195,247,238])],[GREY,MID],sz=9)
        noax(ch.value_axis,856*1.75,0);gapw(ch,45);lab(ch.plots[0].series[0],'#,##0','404040',DL.INSIDE_END,10)
        ptfill(ch.plots[0].series[0],5,NAVY)
        d=ch.plots[0].series[0].points[5].data_label;d.font.color.rgb=C('FFFFFF');d.font.size=Pt(10);d.font.bold=True;d.position=DL.INSIDE_END
        dl=d._dLbl
        ln=combo(ch,1,[RED],-900,840);lab(ln[0],'#,##0',RED,DL.ABOVE,10,True)
    read(s,x,434,w,46,[rd],10.5)
# ---------- 6
s=prep(prs,6,'Investment Themes Across the Industry Cycle','Capital moved from internet to hard tech, and 2026 is on track for the second-highest value on record',
 Z+'; 2011-19 values via Qianzhan. Deals counted by market. Values for 2006-10, deal counts for 2006-17 and the 2026 full-year estimate are read from the source chart. 2001-05 left out: too small to read.',
 'Rebuilt from the Zero2IPO slide "投资主线随产业周期迭代". Investment 2011-25 and deals 2018-25 are Zero2IPO published values. 2026E: Q1-Q3 actual RMB 936bn (9,195 deals) plus the hatched estimate on the source chart, about RMB 1,260bn in total. The source gives no industry or region note for 2009-10.\nForm source: light-blue row label blocks and column chart, this deck slide 4; header table, this deck slide 21.')
table(s,22,124,[104,186,210,206,210],33,[['','Before 2007','2009-2010','2018','2026'],
 ['Capital','US dollar funds dominate; little state capital','RMB deals and value overtake foreign currency; private capital speeds up','State-backed share rises steadily','State-backed investors provide **over 40%** of value; their share of institutions slips'],
 ['Industry','Broad IT, centred on the internet','-','IT deals pass internet for the first time; **hard tech** becomes the main theme','IT and semiconductors combined: **over 50%** of both deals and value'],
 ['Region','Beijing leads the country','-','Capital moves south; **Yangtze River Delta** passes Beijing-Tianjin-Hebei','**Beijing** returns to first place by value']],10.5,labels=True,hh=19,name='Cycle table')
ct=[h for h in s.shapes if h.name=='Cycle table'][0].table
for i in(1,2,3): c_=ct.cell(i,4);c_.fill.solid();c_.fill.fore_color.rgb=C(PALE)
yrs=[str(y) for y in range(2006,2026)]+['2026E']
v=[112,115,85,85,107,256.2,170.5,188.7,437.7,525.5,744.9,1211.1,1078.8,763.1,887.1,1422.9,907.7,692.8,638.1,928.7,936.4]
d=[470,610,800,610,1220,2200,1780,1830,3660,8390,9190,10170,10021,8234,7559,12327,10650,9388,8408,10795,None]
e=[None]*20+[324]
head(s,22,250,640,'China PEVC investment, 2006-2026E','RMB bn (columns); number of deals (line)')
g,ch=chart(s,T.COLUMN_STACKED,18,280,648,204,yrs,[('Investment',v),('2026 full-year estimate',e),('Number of deals',d)],[GREY,'C9D6EC',MID],sz=9)
noax(ch.value_axis,1900,0);gapw(ch,40,100)
for i in(15,20): ptfill(ch.plots[0].series[0],i,NAVY)
lab(ch.plots[0].series[0],only={11:'1,211',15:'1,423',18:'638',20:'936'},col='404040',pos=DL.INSIDE_END,sz=9,b=True)
for i in(15,20): ch.plots[0].series[0].points[i].data_label.text_frame.paragraphs[0].runs[0].font.color.rgb=C('FFFFFF')
lab(ch.plots[0].series[1],only={20:'~1,260'},pos=DL.INSIDE_END,sz=9,b=True)
ln=combo(ch,1,[RED],-1500,14500);lab(ln[0],only={15:'12,327',18:'8,408',19:'10,795'},col=RED,pos=DL.ABOVE,sz=9,b=True)
head(s,680,250,258,'What changed')
read(s,680,274,258,206,['**2010-2017:** value grew more than tenfold to RMB 1,211bn as RMB funds replaced US dollar funds.','**2021 peak:** RMB 1,423bn and 12,327 deals, still the record.','**2022-2024:** three years of decline, to RMB 638bn, 55% below the peak.','**2025-2026:** value is up again, led by AI and semiconductors. The 2026 estimate would be the second-highest year on record.'],11)
# ---------- 7
s=prep(prs,7,'AI & Robotics and Capital Concentration','Money is concentrating: in Q1-Q3 2026, AI & robotics took 44% and just five companies took 14%',
 Z+'. AI and robotics companies are reclassified each quarter and may belong to both groups. Deals counted by company. Top-five amounts combine all rounds of the same company in the period. ~ 2024 and 2025 top-five shares read from the source chart.',
 'Rebuilt from two Zero2IPO slides, "科技成为创投主线" and "创投“头部虹吸”加剧". Checks: 1,038.02/6,380.71 = 16.3%; 1,854.16/9,287.16 = 20.0%; 4,112.76/9,364.13 = 43.9%; gain vs 2024 = 27.7 points. Top five: 14.4% x RMB 936bn = about RMB 135bn, consistent with "over RMB 130bn". The 212.1% growth is against Q1-Q3 2025, not full-year 2025.\nForm source: column charts, this deck slide 4; header table, this deck slide 21; 100% column, Case-2016 share columns.')
yy=['2024','2025','Q1-Q3 2026']
head(s,22,124,376,'Total vs AI & robotics investment','RMB bn')
g,ch=chart(s,T.COLUMN_CLUSTERED,18,158,384,192,yy,[('All sectors',[638.1,928.7,936.4]),('AI & robotics',[103.8,185.4,411.3])],[GREY,NAVY],sz=10)
noax(ch.value_axis,1060,0);gapw(ch,55,0)
lab(ch.plots[0].series[0],'#,##0','404040',DL.OUTSIDE_END,11);lab(ch.plots[0].series[1],'#,##0',NAVY,DL.OUTSIDE_END,11,True)
table(s,22,354,[128,80,80,88],18,[['Number of deals','2024','2025','Q1-Q3 2026'],['All sectors','6,545','8,182','6,642'],['AI & robotics','1,084','1,770','2,089'],['AI & robotics share','16.6%','21.6%','31.5%']],10.5,bl=(3,),name='Deal count table')
head(s,414,124,254,'AI & robotics share of value','% of total investment')
g,ch=chart(s,T.COLUMN_STACKED_100,410,158,262,268,yy,[('AI & robotics',[16.3,20.0,43.9]),('Other sectors',[83.7,80.0,56.1])],[NAVY,'D9D9D9'],sz=10)
noax(ch.value_axis);gapw(ch,45,100);lab(ch.plots[0].series[0],'0.0"%"','FFFFFF',DL.CENTER,12,True);lab(ch.plots[0].series[1],'0.0"%"','595959',DL.CENTER,10)
head(s,684,124,254,'Top five fundraisers\' share','% of total investment')
g,ch=chart(s,T.COLUMN_CLUSTERED,680,158,262,268,['2023','2024','2025','Q1-Q3\n2026'],[('Top-five share',[9.5,11.7,8.9,14.4])],[GREY],sz=10,legend=False)
noax(ch.value_axis,16,0);gapw(ch,45);ptfill(ch.plots[0].series[0],3,NAVY)
lab(ch.plots[0].series[0],only={0:'9.5%',1:'~11.7%',2:'~8.9%',3:'14.4%'},col='404040',pos=DL.OUTSIDE_END,sz=12,b=True)
for x,w,t in((22,376,'AI & robotics investment grew **212%** on Q1-Q3 2025. Value rose faster than deal count, so rounds are getting larger.'),(414,254,'The share is up **27.7 points** since 2024.'),(684,254,'Five companies raised **over RMB 130bn** in nine months.')): read(s,x,434,w,46,[t],10.5)
# ---------- 8
s=prep(prs,8,'AI Valuations and Financing Pace','AI prices are moving fast: nine leaders gained 75% to 599% in value within four to seven months',
 Z+'; sectors from Zero2IPO and company disclosures. Valuations are post-money at the first and the latest 2026 round, for reference only. Uplift as published, based on unrounded valuations. Kimi in US dollars.',
 'Rebuilt from the Zero2IPO slide "AI时代的FOMO时刻 (1/2)". 亿 converted to bn. The published uplifts differ slightly from the rounded valuations shown (e.g. DeepSeek 350 to 600 gives 71%, published 75.4%). Company names: 生数 Shengshu, 星动纪元 Robotera, 自变量 X Square Robot, 极佳 GigaAI, 曦望 Sunrise, 智平方 AI2 Robotics, 基流科技 Infrawaves.\nForm source: row blocks, E-Cluster 2019 slide 23; header table, this deck slide 21; bars inside cells, LittleBoat 2017 slide 8.')
head(s,22,124,656,'Valuation change between the first and latest 2026 round')
V=[('Embodied AI\n& robots','AI² Robotics (智平方)','~RMB 2.8bn','~RMB 20bn','4 months',599.3),('','GigaAI (极佳)','RMB 3.1bn','RMB 20bn','6 months',545.2),('','Robotera (星动纪元)','~RMB 4.5bn','~RMB 21bn','5 months',375.2),('','X Square Robot (自变量)','~RMB 7bn','RMB 20bn','5 months',192.3),
('AI chips &\ncomputing','Sunrise (曦望)','~RMB 2.9bn','RMB 20bn','5 months',581.9),('','Infrawaves (基流科技)','~RMB 2.6bn','~RMB 15bn','7 months',469.0),
('AI models','Kimi (Moonshot AI)','~USD 6.5bn','~USD 35bn','5 months',438.5),('','Shengshu (生数)','~RMB 8bn','>RMB 23bn','5 months',196.4),('','DeepSeek','~RMB 350bn','~RMB 600bn','4 months',75.4)]
cw=[84,174,78,82,60,178];y0=148;hh=24;rh=34
t=table(s,22,y0,cw,rh,[['Field','Company','First round','Latest round','Interval','Valuation uplift']]+[list(r[:5])+[''] for r in V],10.5,al=[L_,L_,C_,C_,C_,L_],hh=hh,labels=True,merge=[((1,0),(4,0)),((5,0),(6,0)),((7,0),(9,0))],name='Valuation table')
LG8=['ai2','gigaai','robotera','xsquare','sunrise','infrawaves','kimi','shengshu','deepseek']
indent(t,range(1,10),1,38)
for i,k_ in enumerate(LG8): logo(s,k_,22+84+4,y0+hh+i*rh+6,30,rh-12,V[i][1])
for i in range(1,10):
    for u in t.cell(i,1).text_frame.paragraphs[0].runs:u.font.bold=True
bx=22+sum(cw[:5])+6
for i,r in enumerate(V):
    w=118*r[5]/599.3;yy_=y0+hh+i*rh
    b=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Pt(bx),Pt(yy_+9),Pt(w),Pt(rh-18));b.fill.solid();b.fill.fore_color.rgb=C(NAVY if r[5]>450 else MID);b.line.fill.background();b.shadow.inherit=False;b.name='Uplift bar';noshadow(b)
    text(s,bx+w+4,yy_,48,rh,f'{r[5]:.1f}%',11,True,NAVY,an=AN.MIDDLE)
head(s,696,124,242,'Average rounds per company','Top 100 companies by amount raised')
g,ch=chart(s,T.COLUMN_CLUSTERED,692,160,250,186,['2016','Q1-Q3 2026'],[('Rounds',[1.20,1.74])],[GREY],sz=11,legend=False)
noax(ch.value_axis,2.3,0);gapw(ch,80);ptfill(ch.plots[0].series[0],1,NAVY);lab(ch.plots[0].series[0],'0.00','404040',DL.OUTSIDE_END,13,True)
text(s,762,162,94,18,'+45.0%',14,True,NAVY,C_)
a=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Pt(780),Pt(212),Pt(846),Pt(186));a.line.color.rgb=C(NAVY);a.line.width=Pt(1.5);noshadow(a)
etree.SubElement(a.line._get_or_add_ln(),qn('a:tailEnd')).set('type','triangle')
read(s,696,354,242,124,['Five of the nine are now worth **over five times** their first 2026 round, led by robots and AI chips.','Leaders raise more often, so investors have **less time** to decide.','Valuations are largely **untested by exits**.'],11)
# ---------- 9
s=prep(prs,9,'Institutional Crowding Before IPO','IPO candidates are crowded: each has 11.7 institutional holders on average, up from 2.6 in 2016',
 Z+'. First listings of Chinese companies on A-share, Hong Kong and US markets; excludes secondary and dual listings. Institutions: named pre-IPO shareholders in the prospectus, excluding cornerstone and strategic investors. Stake: share of total capital at listing.',
 'Rebuilt from the Zero2IPO slide "AI时代的FOMO时刻 (2/2)". The source also states that the highest count in Q1-Q3 2026 is 59 (Biren). Stakes are shown as rounded in the source.\nForm source: column chart, this deck slide 4; header table, this deck slide 21; bars inside cells, LittleBoat 2017 slide 8.')
head(s,22,124,540,'Average institutional holders at IPO','Number of institutions per VC/PE-backed IPO')
g,ch=chart(s,T.COLUMN_CLUSTERED,18,156,548,112,['2016','2018','2020','2022','2024','Q1-Q3 2026'],[('Institutions',[2.6,5.5,5.0,5.9,7.6,11.7])],[GREY],sz=10,legend=False)
noax(ch.value_axis,14.5,0);gapw(ch,60);ptfill(ch.plots[0].series[0],5,NAVY);lab(ch.plots[0].series[0],'0.0','404040',DL.OUTSIDE_END,12,True)
read(s,582,128,356,138,['The average is **4.5 times** its 2016 level, with over half of the gain since 2022.','**Eight of the ten** most widely held companies make chips or chip materials.','More holders at IPO means **more potential sellers** once lock-ups end.'],11.5)
W=[('MetaX\n(沐曦股份)','GPU',68,'~60%','17 Dec 2025'),('Biren\n(壁仞科技)','GPU',59,'~50%','2 Jan 2026'),('Horizon\n(地平线)','Smart-driving chips',54,'40%+','24 Oct 2024'),('Enflame\n(燧原科技)','AI chips',49,'40%+','11 Sep 2026'),('Moore Threads\n(摩尔线程)','GPU',46,'35%+','5 Dec 2025'),('Black Sesame\n(黑芝麻智能)','Smart-driving chips',43,'50%+','8 Aug 2024'),('ESWIN Material\n(西安奕材)','Silicon wafers',41,'65%+','28 Oct 2025'),('SenseTime\n(商汤)','Large models',39,'35%+','30 Dec 2021'),('UBTECH\n(优必选)','Humanoid robots',39,'25%+','29 Dec 2023'),('Smarter Micro\n(慧智微)','RF chips',39,'50%+','16 May 2023')]
head(s,22,274,916,'Ten most widely held companies before IPO, 2021 to Q3 2026')
text(s,22,300,64,40,'Number of institutions',10,False,SUB)
cw=[66]+[85]*10
for i,r in enumerate(W):
    hgt=46*r[2]/68;x=22+66+i*85
    b=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Pt(x+20),Pt(359-hgt),Pt(45),Pt(hgt));b.fill.solid();b.fill.fore_color.rgb=C(NAVY if i==0 else MID);b.line.fill.background();b.shadow.inherit=False;b.name='Count column';noshadow(b)
    text(s,x,359-hgt-15,85,14,str(r[2]),12,True,NAVY,C_)
t=table(s,22,360,cw,23,[['Company']+[r[0] for r in W],['']+['']*10,['Sector']+[r[1] for r in W],['Stake']+[r[3] for r in W],['Listed']+[r[4] for r in W]],10,name='Pre-IPO holders table',labels=True,hh=28)
for i_,h_ in enumerate((28,25,26,20,20)): t.rows[i_].height=Pt(h_)
for i,k_ in enumerate(['metax','biren','horizon','enflame','moore','blacksesame','eswin','sensetime','ubtech','smarter']): logo(s,k_,22+66+i*85+14,360+28+3,57,19,W[i][0].split('\n')[0])
# ---------- 10
s=prep(prs,10,'Unicorns Founded in the Past Five Years','New unicorns are almost all AI: 18 of the 20 shown, and 12 of them were founded in 2023',
 Z+', data to November 2026, for reference only. Unicorn: valued at USD 1bn or more, under ten years old, not listed or acquired. Valuations compiled by Zero2IPO from its database and public information.',
 'Rebuilt from the Zero2IPO slide "近5年成立的独角兽几乎全部来自AI与具身领域". 亿 converted to bn. Grouping: embodied AI & humanoid robots = 具身智能 + 人形机器人 (11); large models = 大模型 (4); one each in world models, AI agents, AI evaluation, semiconductor equipment, autonomous driving.\nShengshu is about RMB 24bn here and over RMB 23bn on the valuation slide: both as published.\nForm source: header table, this deck slide 21; bar chart, this deck slide 4 palette.')
E3=[('Embodied AI\n& robots','11',[('XPENG Robotics (小鹏)','2023','>USD 6.3bn'),('Galbot (银河通用)','2023','>RMB 22bn'),('AgiBot (智元)','2023','>RMB 22bn'),('Sharpa','2024','~RMB 22bn'),('Robotera (星动纪元)','2023','>RMB 21bn'),('GigaAI (极佳视界)','2023','~RMB 20bn'),('X Square Robot (自变量)','2023','~RMB 20bn'),('Galaxea AI (星海图)','2023','~RMB 20bn'),('AI² Robotics (智平方)','2023','~RMB 20bn'),('Spirit AI (千寻智能)','2024','~RMB 20bn'),('Sudu Tech (苏度科技)','2025','~RMB 20bn')]),
('Large models','4',[('DeepSeek','2023','**>RMB 600bn**'),('Moonshot AI (Kimi)','2023','**~USD 35bn**'),('StepFun (阶跃星辰)','2023','**>USD 10bn**'),('ModelBest (面壁智能)','2022','>RMB 20bn')]),
('Other AI','3',[('Pragmatik (语用科技)','2026','~USD 5bn'),('Shengshu (生数)','2023','~RMB 24bn'),('UniPat AI (模式星河)','2025','~USD 2.5bn')]),
('Other tech','2',[('SiCarrier (新凯来)','2021','**~RMB 100bn**'),('Hello Robotaxi (哈啰)','2025','~USD 3bn')])]
rows=[['Field']+['Company','Year','Valuation']*3];mg=[];LG=[]
for f,n_,cs in E3:
    st_=len(rows);k=-(-len(cs)//3)
    for q_ in range(k):
        r=[f+(' ' if chr(10) in f else chr(10))+f'({n_})' if q_==0 else '']
        if k==1 and q_==0: r=[f'{f} ({n_})']
        for z_,c_ in enumerate(cs[q_*3:q_*3+3]): LG.append((len(rows),z_,c_[0]));r+=list(c_)
        rows.append(r+['']*(10-len(r)))
    if k>1: mg+=[((st_,0),(st_+k-1,0))]
t=table(s,22,124,[88]+[162,38,76]*3,25.5,rows,10,labels=True,al=[L_]+[L_,C_,C_]*3,hh=22,merge=mg,name='Unicorn table')
for i in range(1,len(rows)):
    for j_ in (1,4,7):
        for u in t.cell(i,j_).text_frame.paragraphs[0].runs:u.font.bold=True
K10={'XPENG':'xpeng','Galbot':'galbot','AgiBot':'agibot','Sharpa':'sharpa','Robotera':'robotera','GigaAI':'gigaai','X Square':'xsquare','Galaxea':'galaxea','AI²':'ai2','Spirit':'spirit','Sudu':'sudu','DeepSeek':'deepseek','Moonshot':'moonshot','StepFun':'stepfun','ModelBest':'modelbest','Pragmatik':'pragmatik','Shengshu':'shengshu','UniPat':'unipat','SiCarrier':'sicarrier','Hello':'hello'}
assert len(LG)==20
for r_,z_,nm_ in LG:
    k_=[v_ for q_,v_ in K10.items() if nm_.startswith(q_)][0]
    t.cell(r_,1+3*z_).margin_left=Pt(35);logo(s,k_,22+88+276*z_+4,124+22+(r_-1)*25.5+4,27,17.5,nm_)
head(s,22,358,450,'Year founded','Number of companies')
g,ch=chart(s,T.COLUMN_CLUSTERED,18,388,458,94,['2021','2022','2023','2024','2025','2026'],[('Companies',[1,1,12,2,3,1])],[GREY],sz=10,legend=False)
noax(ch.value_axis,15.5,0);gapw(ch,60);ptfill(ch.plots[0].series[0],2,NAVY);lab(ch.plots[0].series[0],'0','404040',DL.OUTSIDE_END,12,True)
read(s,490,360,448,120,['**Large models hold the highest values.** DeepSeek is worth over RMB 600bn, close to 30 times a typical robot unicorn.','**Robots have the most names.** Ten of the eleven sit in a narrow range of about RMB 20-22bn; only XPENG Robotics is well above it.','**Only two are not AI companies:** SiCarrier (semiconductor equipment) and Hello Robotaxi (autonomous driving).'],11)
# ---------- 11
R=[r for r in json.load(open('final.json')) if r['ip']]
B=['STAR','ChiNext','BSE','SZSE Main','SSE Main','HKEX Main']
nmB={'STAR':'STAR Market','ChiNext':'ChiNext','BSE':'Beijing SE','SZSE Main':'Shenzhen Main','SSE Main':'Shanghai Main','HKEX Main':'Hong Kong Main'}
G={b:[r for r in R if r['board']==b] for b in B};md=lambda b,k:100*st.median(r[k] for r in G[b])
A_=[r for r in R if r['mkt']=='A'];H_=[r for r in R if r['mkt']=='HK']
assert round(100*st.median(r['g'] for r in A_),1)==47.5 and round(100*st.median(r['g'] for r in H_),1)==-27.3
s=prep(prs,11,'Exit: IPO Performance in 2026','A-share exits hold up better: the median IPO is 48% above offer, against 27% below in Hong Kong',
 'Source: Eastmoney, HKEX New Listing Report, Tencent Finance, AAStocks. IPOs from 1 Jan to 18 Dec 2026; excludes four Hong Kong listings without an offer. Prices adjusted for splits and dividends. P/E: A-share as disclosed after issue; Hong Kong calculated as IPO market cap / 2025 net profit. HKD at month-end rates.',
 'Your note asked for all 2027 listings; 2027 has not started and the return date is 18 December, so this uses 2026. The complete list of 277 listings (142 A-share, 135 Hong Kong) is in the Excel file sent with this deck.\nReturn = close on 18 Dec 2026 vs offer price. Peak = highest intraday price vs offer price. Hong Kong market caps cover all share classes (A+H).\nChecks: the 142 A-share first-day moves match Eastmoney; the 131 Hong Kong first-day moves match AAStocks; the A-share count to 30 Sep (123) matches Zero2IPO.\nForm source: header table, this deck slide 21; bar chart, this deck slide 4 palette.')
head(s,22,124,262,'Median return since IPO','18 Dec 2026 close vs offer price (number of IPOs)')
o=B[::-1]
g,ch=chart(s,T.BAR_CLUSTERED,18,158,270,190,['Hong Kong (131)']+[f'{nmB[b]} ({len(G[b])})' for b in o if b!='HKEX Main']+['All A-shares (142)'],[('Median return',[-27]+[round(md(b,'g')) for b in o if b!='HKEX Main']+[48])],[MID],sz=10,legend=False)
noax(ch.value_axis,260,-130);gapw(ch,45);lab(ch.plots[0].series[0],'+0"%";-0"%"','404040',DL.OUTSIDE_END,11,True);ptfill(ch.plots[0].series[0],0,RED);ptfill(ch.plots[0].series[0],6,NAVY)
from pptx.enum.chart import XL_TICK_LABEL_POSITION as TL
ch.category_axis.tick_label_position=TL.LOW
ba=sum(r['g']<0 for r in A_);bh=sum(r['g']<0 for r in H_)
q=lambda S:sum(r['raise_'] or 0 for r in S)/10
read(s,22,354,262,126,[f'**A-shares:** {len(A_)} IPOs raised RMB {q(A_):.0f}bn. Only {100*ba/len(A_):.0f}% trade below offer.',f'**Hong Kong:** {len(H_)} IPOs raised RMB {q(H_):.0f}bn. {100*bh/len(H_):.0f}% trade below offer.','**Timing matters:** the median A-share is 47% below its first-day close, so gains went to pre-IPO and offer-price holders.'],10.5)
head(s,300,124,638,'Twelve largest IPOs of 2026 by proceeds')
top=sorted(R,key=lambda r:-(r['raise_'] or 0))[:12]
EN={'688825.SH':('CXMT','Memory chips'),'03308.HK':('Zhongji Innolight','Optical modules'),'02475.HK':('Luxshare Precision','Electronics assembly'),'001248.SZ':('CR New Energy','Renewable power'),'02476.HK':('Victory Giant','Printed circuit boards'),'00625.HK':('SHEIN','Online retail'),'02714.HK':('Muyuan Foods','Pig farming'),'09980.HK':('Eastroc Beverage','Beverages'),'02384.HK':('Dongshan Precision','Printed circuit boards'),'001399.SZ':('HKC','Display panels'),'01688.HK':('Lingyi iTech','Precision components'),'06809.HK':('Montage Technology','Interface chips')}
rows=[['Company','Industry','Market','IPO P/E','Proceeds\n(RMB bn)','IPO mkt cap\n(RMB bn)','Return to\n18 Dec','Peak\nreturn']]
sg=lambda v:f'{100*v:+.0f}%' if abs(v)>=.005 else '0%'
for r in top:
    n,i=EN[r['code']];rows.append([n,i,{'HKEX Main':'HKEX','STAR':'STAR','SZSE Main':'SZSE'}[r['board']],f"{r['pe']:.1f}x" if not isinstance(r['pe'],str) else r['pe'],f"{r['raise_']/10:.1f}",f"{r['mcap']/10:,.0f}",sg(r['g']),sg(r['mx'])])
t=table(s,300,148,[162,120,50,50,62,72,61,61],25,rows,10.5,al=[L_,L_]+[C_]*6,hh=32,name='Largest IPOs table')
K11={'688825.SH':'cxmt','03308.HK':'innolight','02475.HK':'luxshare','001248.SZ':'crnew','02476.HK':'victory','00625.HK':'shein','02714.HK':'muyuan','09980.HK':'eastroc','02384.HK':'dongshan','001399.SZ':'hkc','01688.HK':'lingyi','06809.HK':'montage'}
indent(t,range(1,13),0,42)
for i,r in enumerate(top): logo(s,K11[r['code']],304,148+32+i*25+3.5,34,18,EN[r['code']][0])
for i,r in enumerate(top,1):
    for u in t.cell(i,6).text_frame.paragraphs[0].runs: u.font.color.rgb=C(RED if r['g']<0 else NAVY);u.font.bold=True
# ---------- 13
s=prep(prs,13,'Observation: Supply of Existing Funds','S deal supply is large: RMB 12.5tn of funds, 57% of the total, are past their investment period',
 Z+'; 2016-19 via Qianzhan; fund stages via China Lianhe Credit Rating, June 2026. Includes early-stage, VC and PE funds. 2016-17 fund counts read from the chart. Zero2IPO revises its history from time to time.',
 'Built from your note (十年每年发行的基金). Fundraising 2016-2026 Q1-Q3 sums to RMB 17.9tn. The 2024 fund count is 3,981; one press article gives 3,478, which is the 2020 figure. Stage data at end-2025: investment period RMB 9.25tn, exit period RMB 7.67tn, extension period RMB 4.83tn; about 31,400 funds are in the exit or extension period.\nForm source: column + line, this deck slide 4; 100% share column with side labels, Case-2016 share columns.')
head(s,22,124,588,'New PEVC funds raised per year, 2016 to Q3 2026','RMB bn (columns); number of funds (line)')
fr=[1371.2,1788.9,1331.7,1244.4,1197.2,2208.5,2158.3,1824.5,1444.9,1648.3,1673.9];fn=[2440,3570,3637,2710,3478,6979,7061,6980,3981,5039,6255]
g,ch=chart(s,T.COLUMN_CLUSTERED,18,158,596,322,[str(y) for y in range(2016,2026)]+['Q1-Q3\n2026'],[('Amount raised',fr),('Number of funds',fn)],[GREY,MID],sz=10)
noax(ch.value_axis,3700,0);gapw(ch,40);lab(ch.plots[0].series[0],'#,##0','404040',DL.INSIDE_END,10)
for i in range(4): ptfill(ch.plots[0].series[0],i,'8497B0')
ln=combo(ch,1,[RED],-9500,7900);lab(ln[0],'#,##0',RED,DL.ABOVE,10,True)
head(s,630,124,308,'Funds by stage, end-2025','RMB tn; share of total')
tot=9.25+7.67+4.83
g,ch=chart(s,T.COLUMN_STACKED_100,626,158,112,178,['Total 21.8'],[('Investment period',[9.25]),('Exit period',[7.67]),('Extension period',[4.83])],['D9D9D9',MID,NAVY],sz=10,legend=False)
noax(ch.value_axis);gapw(ch,25,100)
for sr,c in zip(ch.plots[0].series,('404040','1F3864','FFFFFF')): lab(sr,'0.00',c,DL.CENTER,11,True)
for y,t_,c in((170,'**Extension period, 22%**\nPast its original term',NAVY),(217,'**Exit period, 35%**\nSelling down holdings',NAVY),(272,'**Investment period, 43%**\nStill making new investments',NAVY)):
    text(s,744,y,120,42,t_.split('\n'),10.5)
br=s.shapes.add_shape(MSO_SHAPE.RIGHT_BRACE,Pt(866),Pt(163),Pt(10),Pt(88));br.fill.background();br.line.color.rgb=C(RED);br.line.width=Pt(1.5);noshadow(br);br.name='57% brace'
text(s,880,180,58,54,['**57%**','past investment period'],10,False,RED,name='57% label')
read(s,630,346,308,134,['Funds raised in **2016-2019** (RMB 5.7tn, blue-grey columns) are now seven to ten years old and are the likely core of today\'s S supply.','The **2021-2023** peak (RMB 6.2tn) will reach exit age next, so supply should keep growing.','About **31,400 funds** are in the exit or extension period.'],11)
# ---------- 14
s=prep(prs,14,'Observation: Dry Powder in S Funds','S buyers are scarce: eight S funds raised RMB 1.6bn in Q1-Q3 2026, only 0.1% of all fundraising',
 'Source: Zero2IPO Research (S fundraising); CLS-Zhizhong (S deal value); company announcements, 21st Century Business Herald, Bloomberg, FOFWeekly, PEdaily, ChinaVenture. Public information to 22 Dec 2026. Zero2IPO counts capital closed in the period, so a fund\'s announced size can exceed its total.',
 'Built from your list: Hamilton Lane, 盛世投资 (Prosperity Investment), 纽尔利 (NRL), 博瑔 (Boquan), 施罗德 (Schroders). Only Hamilton Lane has a 2026 S vehicle that could be confirmed in public sources; Prosperity Investment closed its vehicle on 25 Dec 2025. Two larger 2026 funds that were not on your list were added: Fujian Xinrui and Fortera (孚腾) S Fund II. Please confirm the last three rows with the managers.\nForm source: header table with row groups, this deck slide 21 and E-Cluster 2019 slide 23; column chart, this deck slide 4.')
head(s,22,124,620,'S funds newly set up or raising in China')
rows=[['','Fund','Manager','Size','Status','Notes'],
['New in 2026','Fujian Xinrui Relay Fund\n(鑫睿科创接力)','China Life and\nFujian partners','**RMB 4.0bn**','Set up; announced Mar 2026','China Life commits RMB 2.8bn; blind pool'],
['','Fortera S Fund II\n(孚腾S基金二期)','Fortera Capital\n(孚腾资本)','**RMB 2.0bn** target','First close RMB 0.71bn; registered Oct 2026','About 75% from Fund I investors'],
['','First RMB fund','Hamilton Lane\n(汉领资本)','**RMB 1.0-1.5bn** target','Raising; aims to finish by end-2026','Onshore investors, incl. insurers'],
['No new 2026 S fund found','S continuation fund','Prosperity Investment\n(盛世投资)','RMB 0.7bn','Closed Dec 2025','14 investors, 4 of them insurers'],
['','S fund','NRL Capital\n(纽尔利)','RMB 1.8bn','Final close Nov 2022','Size as stated in Apr 2024'],
['','S Fund III','Boquan Capital\n(博瑔)','Not disclosed','Final close Jun 2025','Funds I and II date from 2022, 2023'],
['','QFLP funds','Schroders Capital\n(施罗德)','Not disclosed','7 QFLP funds as of Jun 2025','Active in RMB S deals']]
t=table(s,22,148,[66,120,138,88,110,98],43.4,rows,10,labels=True,al=[L_]*6,hh=22,merge=[((1,0),(3,0)),((4,0),(7,0))],name='S fund table')
indent(t,range(1,8),2,34)
for i,k_ in((0,'chinalife'),(1,'futeng'),(2,'hamilton'),(3,'shengshi'),(4,'nrl'),(5,'boquan'),(6,'schroders')): logo(s,k_,22+186+5,148+22+i*43.4+9,24,25.4,k_)
head(s,660,124,278,'S deals vs new S capital','RMB bn')
g,ch=chart(s,T.COLUMN_CLUSTERED,656,158,286,190,['S deal value\n2024','S deal value\n2025','S funds raised\nQ1-Q3 2026'],[('RMB bn',[146.9,131.7,1.6])],[GREY],sz=10,legend=False)
noax(ch.value_axis,170,0);gapw(ch,60);ptfill(ch.plots[0].series[0],2,NAVY);lab(ch.plots[0].series[0],'0.0','404040',DL.OUTSIDE_END,13,True)
read(s,660,356,278,124,['Dedicated S funds cover only a **fraction** of deal value; insurers, state capital and other buyers fill the gap.','**Insurers** stand out as a new source: China Life provides 70% of the largest fund.','Few buyers against RMB 12.5tn of ageing funds should support **discounted entry prices**.'],11)
_o=Presentation('/home/claude/src/in.pptx')
for n in (5,6,7,8,9,10,11,13,14):
    for h in _o.slides[n-1].shapes:
        if h.shape_type==1 and round(h.width/12700)==72 and round(h.height/12700)==72:
            e=copy.deepcopy(h._element);t_=prs.slides[n-1].shapes._spTree
            e.nvSpPr.cNvPr.set('id',str(max(int(x.get('id')) for x in t_.iter(qn('p:cNvPr')))+1));e.nvSpPr.cNvPr.set('name','Blue box marker');t_.append(e)
prs.save('t.pptx')
import zipfile
zi=zipfile.ZipFile('t.pptx');zo=zipfile.ZipFile('KVPE_Market_Update_Dec.pptx','w',zipfile.ZIP_DEFLATED)
for i in zi.infolist():
    d=zi.read(i)
    if i.filename=='[Content_Types].xml':
        d=d.replace(b'<Override PartName="/ppt/media/image2.jpg" ContentType="image/jpg"/>',b'').replace(b'<Default Extension="jpeg"',b'<Default Extension="jpg" ContentType="image/jpeg"/><Default Extension="jpeg"')
    zo.writestr(i,d)
zo.close()
