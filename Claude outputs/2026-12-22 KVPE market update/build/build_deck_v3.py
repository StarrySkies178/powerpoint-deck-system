import json,statistics as st
from lib import *
prs=Presentation('/home/claude/v2/in.pptx')
L_,C_,R_=AL.LEFT,AL.CENTER,AL.RIGHT
Z='Source: Zero2IPO Research (清科研究中心)'
# ---------- 5
s=prep(prs,5,'China PEVC Market Overview','All three stages recovered in Q1-Q3 2026: fundraising +47%, investment +28%, IPO proceeds +163%',
 Z+'. US comparison uses PitchBook data and includes buyout, add-on, growth and platform deals. IPOs cover Chinese companies listed at home and abroad. The 2023 IPO count is read from the source chart.',
 'Rebuilt from the Zero2IPO slide "2026年，中国股权投资市场强势回暖". RMB 100m (亿) converted to RMB bn. China annual fundraising and investment figures use Zero2IPO published values. The 2023 IPO count (~399) is not labelled in the source and was measured from the chart. The US bars were removed to keep one message; the source ratios of China to US fundraising are 62, 52, 50, 42, 67 and 75%, and for investment 14, 11, 11, 8, 9 and 11%.\nForm source: column + line and grey bold panel heads, this deck slide 4; header table, this deck slide 21.')
Y=['2021','2022','2023','2024','2025','Q1-Q3\n2026']
P=[('Fundraising',[['New funds','6,255','+83.3%'],['Amount raised','RMB 1,674bn','+47.3%']],
    ('Amount raised',[2208.5,2158.3,1824.5,1444.9,1648.3,1673.9]),('Number of funds',[6979,7061,6980,3981,5039,6255]),
    'Nine months of 2026 already **match all of 2025** (RMB 1,648bn). China raised 75% as much as the US, up from 42% in 2024.'),
   ('Investment',[['Deals','9,195','+6.6%'],['Amount invested','RMB 936bn','+27.5%']],
    ('Amount invested',[1422.9,907.7,692.8,638.1,928.7,936.4]),('Number of deals',[12327,10650,9388,8408,10795,9195]),
    'Nine months of 2026 already **exceed all of 2025** (RMB 929bn). Value grew faster than deal count: deals are larger.'),
   ('IPO exits',[['Chinese IPOs','238','+47.8%'],['IPO proceeds','RMB 509bn','+162.8%']],
    ('IPO proceeds',[856.2,659.9,395.8,144.3,326.6,509.1]),('Number of IPOs',[645,508,399,195,247,238]),
    'Proceeds are **1.6x the 2025 total** (RMB 327bn) on a similar count (238 vs 247): the average IPO is larger.')]
for k,(nm,rows,val,cnt,rd) in enumerate(P):
    x=22+k*309;w=298
    head(s,x,124,w,nm)
    kt=table(s,x,146,[118,100,80],18,[['Q1-Q3 2026','Value','YoY']]+[[r_[0],r_[1],'**'+r_[2]+'**'] for r_ in rows],10.5,name='KPI table '+nm)
    text(s,x,206,w,12,f'RMB bn (columns); {cnt[0].lower().replace("ipos","IPOs")} (line)',10,False,SUB)
    g,ch=chart(s,T.COLUMN_CLUSTERED,x-4,216,w+8,212,Y,[val,cnt],[GREY,MID],sz=10)
    noax(ch.value_axis,max(val[1])*1.75,0);gapw(ch,40);lab(ch.plots[0].series[0],'#,##0','404040',DL.INSIDE_END,10)
    ptfill(ch.plots[0].series[0],5,NAVY)
    d=ch.plots[0].series[0].points[5].data_label;d.font.color.rgb=C('FFFFFF');d.font.size=Pt(10);d.font.bold=True;d.position=DL.INSIDE_END
    mc=max(cnt[1]);ln=combo(ch,1,[RED],-1.45*mc,1.28*mc);lab(ln[0],'#,##0',RED,DL.ABOVE,10,True)
    read(s,x,434,w,46,[rd],10.5)
# ---------- 6
s=prep(prs,6,'Investment Themes Across the Industry Cycle','Capital moved from internet to hard tech, and 2026 is on track for the second-highest value on record',
 Z+'; 2011-19 values via Qianzhan. Deals counted by market. Values for 2006-10, deal counts for 2006-17 and the 2026 full-year estimate are read from the source chart. 2001-05 left out: too small to read. N/A: not covered by the source.',
 'Rebuilt from the Zero2IPO slide "投资主线随产业周期迭代". Investment 2011-25 and deals 2018-25 are Zero2IPO published values. 2026E: Q1-Q3 actual RMB 936bn (9,195 deals) plus the hatched estimate on the source chart, about RMB 1,260bn in total. The source gives no industry or region note for 2009-10.\nForm source: light-blue row label blocks and column chart, this deck slide 4; header table, this deck slide 21.')
table(s,22,124,[104,186,210,206,210],33,[['','Before 2007','2009-2010','2018','2026'],
 ['Capital','US dollar funds dominate; little state capital','RMB deals and value overtake foreign currency; private capital speeds up','State-backed share rises steadily','State-backed investors provide **over 40%** of value; their share of institutions slips'],
 ['Industry','Broad IT, centred on the internet','N/A','IT deals pass internet for the first time; **hard tech** becomes the main theme','IT and semiconductors combined: **over 50%** of both deals and value'],
 ['Region','Beijing leads the country','N/A','Capital moves south; **Yangtze River Delta** passes Beijing-Tianjin-Hebei','**Beijing** returns to first place by value']],10.5,labels=True,hh=19,name='Cycle table')
ct=[h for h in s.shapes if h.name=='Cycle table'][0].table
for i in(1,2,3): c_=ct.cell(i,4);c_.fill.solid();c_.fill.fore_color.rgb=C(PALE)
yrs=[str(y) for y in range(2006,2026)]+['2026E']
v=[112,115,85,85,107,256.2,170.5,188.7,437.7,525.5,744.9,1211.1,1078.8,763.1,887.1,1422.9,907.7,692.8,638.1,928.7,936.4]
d=[470,610,800,610,1220,2200,1780,1830,3660,8390,9190,10170,10021,8234,7559,12327,10650,9388,8408,10795,None]
e=[None]*20+[324]
head(s,22,250,640,'China PEVC investment, 2006-2026E: RMB bn (columns), deals (line); numbers match the table above')
def dot(x_,y_,n_):
    o_=s.shapes.add_shape(MSO_SHAPE.OVAL,Pt(x_),Pt(y_),Pt(14),Pt(14));o_.fill.solid();o_.fill.fore_color.rgb=C(RED);o_.line.fill.background();noshadow(o_);o_.name=f'Period {n_}'
    tf_=o_.text_frame;tf_.margin_left=tf_.margin_right=tf_.margin_top=tf_.margin_bottom=0;tf_.vertical_anchor=AN.MIDDLE;tf_.word_wrap=False
    p_=tf_.paragraphs[0];p_.alignment=C_;rich(p_,str(n_),9,'FFFFFF',True)
CX,CW=18+648*.02,648*.96/21
for n_,(a_,z_) in enumerate(((0,1),(3,5),(12,13),(20,21)),1):
    q_=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Pt(CX+a_*CW),Pt(288),Pt((z_-a_)*CW),Pt(155));q_.fill.solid();q_.fill.fore_color.rgb=C(LBL);q_.line.fill.background();noshadow(q_);q_.name=f'Period band {n_}'
    dot(CX+(a_+z_)/2*CW-7,281,n_)
for n_,x_ in enumerate((126,312,522,728),1): dot(x_+8,126.5,n_)
g,ch=chart(s,T.COLUMN_STACKED,18,280,648,204,yrs,[('Investment',v),('2026 full-year estimate',e),('Number of deals',d)],[GREY,'C9D6EC',MID],sz=9)
noax(ch.value_axis,1900,0);gapw(ch,40,100)
for i in(15,20): ptfill(ch.plots[0].series[0],i,NAVY)
lab(ch.plots[0].series[0],only={11:'1,211',15:'1,423',18:'638',20:'936'},col='404040',pos=DL.INSIDE_END,sz=9,b=True)
for i in(15,20): ch.plots[0].series[0].points[i].data_label.text_frame.paragraphs[0].runs[0].font.color.rgb=C('FFFFFF')
lab(ch.plots[0].series[1],only={20:'~1,260'},pos=DL.INSIDE_END,sz=9,b=True)
pa_=ch._chartSpace.find('.//'+qn('c:plotArea'));lo_=pa_.find(qn('c:layout'))
if lo_ is None: lo_=parse_xml('<c:layout xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart"/>');pa_.insert(0,lo_)
ml_=parse_xml('<c:manualLayout xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart"><c:layoutTarget val="inner"/><c:xMode val="edge"/><c:yMode val="edge"/><c:x val="0.02"/><c:y val="0.09"/><c:w val="0.96"/><c:h val="0.71"/></c:manualLayout>')
for e_ in list(lo_): lo_.remove(e_)
lo_.append(ml_)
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
V=[('Embodied AI\n& robots','AI² Robotics (智平方)','~RMB 2.8bn','RMB 20bn','4 months',599.3),('','GigaAI (极佳)','RMB 3.1bn','RMB 20bn','6 months',545.2),('','Robotera (星动纪元)','~RMB 4.5bn','~RMB 21bn','5 months',375.2),('','X Square Robot (自变量)','~RMB 7bn','RMB 20bn','5 months',192.3),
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
 'Source: Eastmoney, HKEX New Listing Report, Sina, Tencent, AAStocks. IPOs from 1 Jan to 18 Dec 2026; excludes four Hong Kong listings without an offer. Prices adjusted for splits and dividends. P/E: A-share as disclosed after issue; Hong Kong calculated as IPO market cap / 2025 net profit. HKD at month-end rates.',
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

W='Source: Zerone (执中), China PE Secondary Market White Paper 2026'
def lp(ser,vals,mn,col,sz=9,fmt='{:.1f}',pos=DL.CENTER,b=False):
    lab(ser,col=col,pos=pos,sz=sz,b=b,only={i:fmt.format(v) for i,v in enumerate(vals) if v>=mn})
# ---------- 13
s=prep(prs,13,'Observation: Supply of Existing Funds','S deals are becoming a key exit route: over 62,000 funds are still running, and 2025 deals hit a record',
 W+', based on AMAC-registered funds (tables and figures 2, 13, 14, 17). Deal value is the registered commitment of the fund interest traded, not the price paid. IPO comparison: 262 IPOs in 2025 against 712 in 2021.',
 'White paper pages 14, 16 and 21. 80,828 funds registered from 2011 to H1 2026; 62,364 still operating; 18,464 in liquidation, deregistered or terminated; more than 40,000 underlying investments not yet exited. Deal value in RMB 100m (亿) converted to RMB bn. Vintage chart covers 1,822 target funds in deals from 2025 to H1 2026; 1,659 (91%) were set up in 2015-2023.')
head(s,22,124,916,'Registered private funds by status, 2011 to H1 2026')
table(s,22,147,[130,112,112,112,122,112,104,112],18,[['Fund status','Operating','Normal liquidation','Early liquidation','Extended liquidation','Deregistered','Terminated','Total'],
 ['Number of funds','**62,364**','2,831','13,455','1,598','503','77','80,828'],['Share','**77.2%**','3.5%','16.6%','2.0%','0.6%','0.1%','100%']],10.5,name='Fund status table')
Y=['2015','2016','2017','2018','2019','2020','2021','2022','2023','2024','2025','H1\n2026']
v=[4.9,11.0,10.6,14.5,19.6,30.8,66.8,102.1,74.0,107.8,117.9,31.6];n=[124,121,172,184,160,271,353,405,306,395,1114,416]
head(s,22,212,470,'S deals in China','RMB bn (columns); number of deals (line)')
g,ch=chart(s,T.COLUMN_CLUSTERED,18,244,478,184,Y,[('Deal value',v),('Number of deals',n)],[GREY,MID],sz=9.5)
noax(ch.value_axis,215,0);gapw(ch,40);lab(ch.plots[0].series[0],'#,##0','404040',DL.INSIDE_END,9)
for i in range(5): d=ch.plots[0].series[0].points[i].data_label;d.font.size=Pt(9);d.font.color.rgb=C('404040');d.position=DL.OUTSIDE_END
ptfill(ch.plots[0].series[0],10,NAVY);d=ch.plots[0].series[0].points[10].data_label;d.font.color.rgb=C('FFFFFF');d.font.size=Pt(9);d.font.bold=True;d.position=DL.INSIDE_END
ln=combo(ch,1,[RED],-900,1250);lab(ln[0],'#,##0',RED,DL.ABOVE,9,True)
table(s,22,434,[140,55,55,55,55,55,55],19,[['Average deal, RMB mn','2021','2022','2023','2024','2025','H1 2026'],['Value per deal','189','252','242','273','**106**','**76**']],10,name='Average deal table')
head(s,514,212,424,'Funds traded in S deals, by year set up','Number of target funds, 2025 to H1 2026')
vy=[str(y) for y in range(2007,2027)];vv=[4,5,1,14,19,18,23,49,120,173,231,173,112,190,253,225,182,14,14,2]
g,ch=chart(s,T.COLUMN_CLUSTERED,510,244,432,150,["'"+y[2:] for y in vy],[('Funds',vv)],[GREY],sz=9.5,legend=False)
noax(ch.value_axis,290,0);gapw(ch,35);lab(ch.plots[0].series[0],'0','404040',DL.OUTSIDE_END,9)
for i in range(8,17): ptfill(ch.plots[0].series[0],i,NAVY)
read(s,514,400,424,76,['Over **40,000 underlying investments** have not been exited, while IPOs in 2025 were under 40% of the 2021 level.','Growth came from **smaller deals**: the average fell from RMB 273mn in 2024 to RMB 76mn in H1 2026.','Funds set up in **2015-2023** are 91% of those traded.'],10.5)
# ---------- 14
s=prep(prs,14,'Observation: S Deal Types','LP-led deals dominate, at 94% of 2025 value; GP-led deals grew 63% in 2025 but now face tighter rules',
 W+' (figure 16). LP-led: an investor sells its fund interest. GP-led: the manager moves assets into a continuation vehicle it also manages. YoY compares H1 2026 with H1 2025. Document No. 54: State Council General Office guidance on private funds, June 2026. Figures are rounded.',
 'White paper pages 19-20. 2025: LP-led RMB 110.5bn (1,062 deals), GP-led RMB 7.3bn (52 deals: multi-asset RMB 5.9bn, single-asset RMB 1.5bn). H1 2026: LP-led RMB 29.5bn (404), GP-led RMB 2.1bn (12). 2024 and H1 2025 totals are summed from the quarterly chart. GP-led value: 2024 RMB 4.50bn, 2025 RMB 7.32bn (+63%).')
Q=["Q1\n'24","Q2\n'24","Q3\n'24","Q4\n'24","Q1\n'25","Q2\n'25","Q3\n'25","Q4\n'25","Q1\n'26","Q2\n'26"]
lpv=[69.49,206.33,51.61,705.63,258.93,493.66,121.86,230.94,181.47,113.54];gm=[20.39,2.96,18.24,3.43,2.12,19.10,7.38,29.91,1.00,18.88];gs=[0,0,0,0,0,9.90,4.52,.26,.72,0]
B=lambda a:[round(x/10,4) for x in a]
head(s,22,124,600,'S deal value by quarter','RMB bn')
g,ch=chart(s,T.COLUMN_STACKED,18,156,608,186,Q,[('LP-led',B(lpv)),('GP-led',B([a+c_ for a,c_ in zip(gm,gs)]))],[GREY,NAVY],sz=10)
noax(ch.value_axis,80,0);gapw(ch,45,100);lab(ch.plots[0].series[0],'0.0','404040',DL.CENTER,9.5);lab(ch.plots[0].series[1],'0.0',NAVY,DL.INSIDE_BASE,9.5,True)
ch.plots[0].series[1]._element.find(qn('c:dLbls')).getparent().remove(ch.plots[0].series[1]._element.find(qn('c:dLbls')))
head(s,644,124,294,'GP-led deal value','RMB bn')
a_=[4.502,5.851,1.988];b_=[0,1.468,.072]
g,ch=chart(s,T.COLUMN_STACKED,640,156,302,186,['2024','2025','H1 2026'],[('Multi-asset',a_),('Single-asset',b_)],[NAVY,MID],sz=10)
noax(ch.value_axis,8.6,0);gapw(ch,70,100);lp(ch.plots[0].series[0],a_,1,'FFFFFF',10,pos=DL.CENTER,b=True);lp(ch.plots[0].series[1],b_,1,TXT,10,b=True)
table(s,22,352,[170,86,86,86,86,86],20,[['Measure','2024','2025','H1 2025','H1 2026','YoY'],
 ['LP-led value, RMB bn','103.3','110.5','75.3','29.5','-61%'],['GP-led value, RMB bn','4.5','7.3','3.1','2.1','-34%'],['GP-led share of value','4.2%','6.2%','4.0%','**6.5%**','+2.6 pts'],['LP-led deals','374','1,062','519','404','-22%'],['GP-led deals','21','52','23','12','-48%']],10.5,name='Deal type table')
read(s,644,352,294,120,['**LP-led** is now a routine way to rebalance a portfolio, not only to raise cash.','**GP-led** fell in H1 2026 as better exit prospects eased the pressure on managers to return cash.','**Document No. 54** adds look-through checks. Some RMB GP-led deals are paused or being restructured; US dollar deals are less affected.'],10.5)
# ---------- 15
s=prep(prs,15,'Observation: Fund Stage in S Deals','Late-S still leads with 61% of value, while Early-S grew from 1% in 2024 to 15% in H1 2026',
 W+' (figures 17 and 18). Fund age is measured from AMAC registration to the data date. Shares are by deal value.',
 'White paper pages 3, 21 and 22. Late-S: RMB 75.5bn (70.0%) in 2024, RMB 67.9bn (57.6%) in 2025, RMB 19.4bn (61.3%) in H1 2026. Mid-S: 26.8% in 2025, 23.6% in H1 2026; the 2024 share (28.8%) is summed from the quarterly chart. Early-S: RMB 1.2bn (1.1%) in 2024, RMB 18.4bn (15.6%) in 2025, RMB 4.8bn (15.1%) in H1 2026.')
la=[70.18,128.41,30.84,525.96,164.46,359.83,56.33,98.66,131.61,61.98];mi=[19.23,80.40,38.81,172.53,77.76,136.65,41.72,59.25,37.50,36.84];ea=[.48,.48,.41,10.77,18.85,26.20,35.71,103.20,14.09,33.60]
head(s,22,124,560,'S deal value by fund stage, by quarter','RMB bn')
g,ch=chart(s,T.COLUMN_STACKED,18,156,568,176,Q,[('Late-S',B(la)),('Mid-S',B(mi)),('Early-S',B(ea))],[GREY,MID,NAVY],sz=10)
noax(ch.value_axis,72,0);gapw(ch,45,100)
for sr,vs,c_ in zip(ch.plots[0].series,(la,mi,ea),(TXT,TXT,'FFFFFF')): lp(sr,B(vs),5.5,c_,9)
head(s,604,124,334,'Share of deal value by stage','%')
sh=[('Late-S',[70.0,57.6,61.3]),('Mid-S',[28.8,26.8,23.6]),('Early-S',[1.1,15.6,15.1])]
g,ch=chart(s,T.COLUMN_STACKED_100,600,156,342,176,['2024','2025','H1 2026'],sh,[GREY,MID,NAVY],sz=10)
noax(ch.value_axis,1,0);gapw(ch,55,100)
for sr,(k_,vs),c_ in zip(ch.plots[0].series,sh,(TXT,TXT,'FFFFFF')): lp(sr,vs,5,c_,10,'{:.1f}%',b=True)
table(s,22,342,[92,120,232,236,236],32,[['Stage','Fund age','Why investors trade','Appeal to buyers','Main risk'],
 ['Late-S','Over 6 years','Fund near or past its term; investors need cash back','Assets are visible, and cash can return sooner','Exit route and quality of what is left'],
 ['Mid-S','3 to 6 years','Rebalancing before the exit period','Balance of visibility and remaining growth','Longer hold than Late-S'],
 ['Early-S','Under 3 years','Reduce unfunded commitments or change managers','Newer assets with less blind-pool risk than a new fund','Depends on future investments; valued on cost more than NAV']],10.5,labels=True,hh=19,al=[L_]*5,name='Stage table')
read(s,22,460,916,19,['The S market is moving **beyond end-of-life exits**: investors now also use it early in a fund\'s life to manage their portfolio.'],10.5)
# ---------- 16
s=prep(prs,16,'Observation: Fund and Deal Size in S Deals','Most S deals involve small funds: 73% of the funds traded in H1 2026 have RMB 500mn or less',
 W+' (figures 19, 20, 24 and 25). Fund size is registered capital. The return view is Zerone\'s; the paper gives no return data by fund size.',
 'White paper pages 23 and 27. Funds of RMB 500mn or less: 74.0% in 2025 and 72.8% in H1 2026. The paper\'s text says most 2025 deals were in funds of RMB 100-500mn, but its chart shows RMB 100mn or less as the largest group (40.0% against 34.0%); the chart is used here. Deals under RMB 50mn: 41.7% in 2025 and 69.4% in H1 2026.')
head(s,22,124,448,'Size of the funds traded','% of target funds, by registered capital')
f1=[40.0,34.0,8.9,10.3,6.8];f2=[41.6,31.2,13.1,9.7,4.4]
g,ch=chart(s,T.COLUMN_CLUSTERED,18,160,456,228,['RMB 100mn\nor less','100-500mn','500mn-1bn','1-3bn','Over 3bn'],[('2025',f1),('H1 2026',f2)],[GREY,NAVY],sz=10)
noax(ch.value_axis,50,0);gapw(ch,45,-5);lab(ch.plots[0].series[0],'0.0"%"','404040',DL.OUTSIDE_END,10);lab(ch.plots[0].series[1],'0.0"%"',NAVY,DL.OUTSIDE_END,10,True)
head(s,490,124,448,'Size of the deals','% of deals, by deal value')
d1=[15.3,26.4,38.3,13.5,3.6,3.0];d2=[41.4,28.0,10.8,13.8,3.4,2.6]
g,ch=chart(s,T.COLUMN_CLUSTERED,486,160,456,228,['Under\nRMB 10mn','10-50mn','50-100mn','100-500mn','500mn-1bn','1bn\nor more'],[('2025',d1),('H1 2026',d2)],[GREY,NAVY],sz=10)
noax(ch.value_axis,50,0);gapw(ch,45,-5);lab(ch.plots[0].series[0],'0.0"%"','404040',DL.OUTSIDE_END,10);lab(ch.plots[0].series[1],'0.0"%"',NAVY,DL.OUTSIDE_END,10,True)
read(s,22,398,916,78,['**Deals are getting smaller:** 69% were under RMB 50mn in H1 2026, up from 42% in 2025. The average deal fell from RMB 106mn to RMB 76mn.','**Why buyers like small funds:** they usually enter companies in early rounds at a lower cost, which leaves more room for a high return multiple.','**Large funds** find it harder to reach the same multiple while fundraising and exits are both slow.'],11)
# ---------- 17
s=prep(prs,17,'Observation: Underlying Assets of S Deals','S deals follow the primary market with a lag: healthcare and hard tech lead, while AI is still under 4%',
 W+' (figures 22 and 23). Shares are by number of underlying companies (S deals) and number of investments (primary market). Each chart shows the top ten sectors in the source. Gap uses H1 2026 and only sectors in both lists.',
 'White paper pages 25-26. Sector names: 生物医药 Biopharma, 电子硬件 Electronics hardware, 新材料 New materials, 半导体 Semiconductors, 软件与信息服务 Software and IT services, 高端装备 High-end equipment, 新消费 New consumer, 企业服务 Enterprise services, 人工智能 AI, 新能源 New energy, 机器人 Robotics, 机械设备 Machinery. Robotics is 6.8% of primary deals in H1 2026 and is not in the S deal top ten.')
c1=['Biopharma','Electronics','New\nmaterials','Semi-\nconductors','Software\n& IT','High-end\nequipment','New\nconsumer','Enterprise\nservices','AI','New\nenergy']
x1=[17.9,12.5,8.8,8.5,7.1,6.4,5.5,5.1,4.3,4.2];x2=[17.0,6.6,11.7,14.7,8.5,9.4,5.9,2.9,3.7,5.7]
c2=['Biopharma','Software\n& IT','Semi-\nconductors','New\nmaterials','High-end\nequipment','Electronics','New\nenergy','AI','Robotics','Machinery']
y1=[14.8,12.6,8.2,7.1,6.3,5.0,4.7,4.3,4.1,3.1];y2=[18.3,20.0,11.8,8.4,9.2,7.5,5.8,7.8,6.8,4.3]
for yy,tt,cc,p1,p2 in ((124,'S deals: underlying assets by sector',c1,x1,x2),(302,'Primary market: new investments by sector',c2,y1,y2)):
    head(s,22,yy,622,tt,'% of companies' if yy==124 else '% of investments')
    g,ch=chart(s,T.COLUMN_CLUSTERED,18,yy+24,630,154,cc,[('2025',p1),('H1 2026',p2)],[GREY,NAVY],sz=9.5)
    ch.legend.position=LP.TOP
    noax(ch.value_axis,24,0);gapw(ch,40,-5);lab(ch.plots[0].series[0],'0.0','404040',DL.OUTSIDE_END,9);lab(ch.plots[0].series[1],'0.0',NAVY,DL.OUTSIDE_END,9,True)
head(s,664,124,274,'S deals against primary market','H1 2026, %')
gp=[('New materials',11.7,8.4),('Semiconductors',14.7,11.8),('High-end equipment',9.4,9.2),('New energy',5.7,5.8),('Electronics',6.6,7.5),('Biopharma',17.0,18.3),('AI',3.7,7.8),('Software & IT',8.5,20.0)]
table(s,664,160,[118,48,56,52],19,[['Sector','S deals','Primary','Gap, pts']]+[[k_,f'{a:.1f}',f'{c_:.1f}',f'**{a-c_:+.1f}**'] for k_,a,c_ in gp],10.5,name='Sector gap table')
read(s,664,342,274,136,['**Semiconductors** rose from 8.5% to 14.7% of S assets, and new materials from 8.8% to 11.7%.','**AI and software** are a larger part of new investments than of S deals: it takes several years before a fund\'s assets reach the S market.','Buyers prefer sectors they can **price and exit** with more certainty.'],10.5)
# ---------- 18
s=prep(prs,18,'Observation: Dry Powder in S Funds','New S funds reached RMB 7.9bn in H1 2026, more than all of 2025, as insurers joined state investors',
 W+' (figures 29, 45 and LP list); company announcements, Bloomberg, 21st Century Business Herald, FOFWeekly, PEdaily, ChinaVenture, 36Kr. Public information to 22 Dec 2026. Others: other financial institutions, companies, funds of funds and investment firms. QFLP: foreign investors\' onshore fund scheme.',
 'White paper pages 31, 32, 49 and 51. New S funds registered: RMB 6.4bn in 2024, RMB 5.1bn in 2025, RMB 7.9bn in H1 2026; 26 funds and about RMB 13bn from 2025 to H1 2026. Government and state investors: 55%, 61% and 45%. Insurers: 3%, 3% and 41%. S funds and funds of funds bought RMB 2.5bn in 2025; the paper notes that some 2025 deals were not yet registered. China Life committed RMB 2.8bn, about 87% of insurers\' 41% share (about RMB 3.2bn).\nThe last three managers rely on public information only. Changjiang Jianxin fund: 长江建新光电子接力创业投资基金, signed October 2026.')
head(s,22,124,572,'Large S funds, new in 2026 and managers tracked')
rows=[['Group','Fund','Manager','Size','Status'],
['New in\n2026','Fujian Xinrui Relay Fund\n(鑫睿科创接力)','China Life and\nFujian partners','**RMB 4.0bn**','Announced Mar; set up\nby Jun 2026'],
['','Fortera S Fund II\n(孚腾S基金二期)','Fortera Capital\n(孚腾资本)','**RMB 2.0bn**\ntarget','First close RMB 0.71bn;\nregistered Oct 2026'],
['','First RMB fund','Hamilton Lane\n(汉领资本)','**RMB 1.0-1.5bn**\ntarget','Raising; aims to finish\nby end-2026'],
['','Shanghai Jiaorong Relay\nFund (上海交融接续)','BOCOM Trust, Pudong\nVC (交银国信, 浦东创投)','**RMB 1.0bn**\nfirst phase','Registered Mar 2026'],
['','Xingyu Zhiyuan S Fund\n(星渝致远)','Fosun\n(复星)','**RMB 0.5bn**','Launched Mar 2026'],
['No 2026\nS fund\nfound','S continuation fund','Prosperity Investment\n(盛世投资)','RMB 0.7bn','Closed Dec 2025'],
['','S fund','NRL Capital\n(纽尔利)','RMB 1.8bn\n(Apr 2024)','Final close Nov 2022'],
['','S Fund III','Boquan Capital\n(博瑔)','Not disclosed','Final close Jun 2025'],
['','QFLP funds','Schroders Capital\n(施罗德)','Not disclosed','7 QFLP funds as of\nJun 2025']]
t=table(s,22,147,[56,144,156,88,128],33,rows,10,labels=True,al=[L_]*5,hh=19,merge=[((1,0),(5,0)),((6,0),(9,0))],name='S fund table')
indent(t,range(1,10),2,33)
for i,k_ in enumerate(('chinalife','futeng','hamilton','bocomtrust','fosun','shengshi','nrl','boquan','schroders')): logo(s,k_,22+200+4,147+19+i*33+5,25,23,k_)
x_=text(s,22,467,572,13,'**Also signed in Oct 2026:** Changjiang Jianxin Relay Fund (长江建新光电子接力), Changjiang Industry Group, about RMB 1.0bn',9.5,name='Other new fund')
head(s,612,124,326,'Who funds new S funds','% of commitments; total in RMB bn')
lpq=[('Government and state',[55,61,45]),('Insurers',[3,3,41]),('Others',[42,36,14])]
g,ch=chart(s,T.COLUMN_STACKED_100,608,158,334,196,['2024\n(6.4)','2025\n(5.1)','H1 2026\n(7.9)'],lpq,[GREY,NAVY,LBL],sz=10)
noax(ch.value_axis,1,0);gapw(ch,55,100)
for sr,(k_,vs),c_ in zip(ch.plots[0].series,lpq,(TXT,'FFFFFF',TXT)): lp(sr,vs,5,c_,10,'{:.0f}%',b=True)
read(s,612,362,326,116,['**Insurers** went from 3% to 41% of new money, but China Life\'s RMB 2.8bn is most of it.','**State investors** gave RMB 3.5bn in six months, more than in all of 2025 (RMB 3.1bn).','S funds are still **small buyers**: S funds and funds of funds bought RMB 2.5bn in 2025, against RMB 62.5bn by state investors.'],10.5)
# ---------- 19
s=prep(prs,19,'Observation: Discounts in S Deals','S pricing now depends on asset quality: the median deal is at 77% of NAV, in a range of 34% to 100%',
 W+' (section 5 and figure 10); global prices from Jefferies. China: median of deals with comparable NAV disclosure, 2025 to H1 2026; sample size not given. Global: 2025 LP-led average price. The two are not measured the same way, so compare with care.',
 'White paper pages 10 and 29. Comparable China sample: price to NAV of about 34% to 100%, median about 77% (discount of about 23%). 2025: some stressed deals at about 34% to 60%. 2026: some hard tech fund interests bought by local state investors, insurers and specialist firms at 90% to 100%. Early-S deals are often priced on face value, unfunded commitments or original cost.')
head(s,22,124,520,'Price range in China, 2025 to H1 2026','Price as % of NAV')
g,ch=chart(s,T.BAR_STACKED,18,158,528,170,['Quality hard tech,\nexamples in 2026','Stressed assets,\nexamples in 2025','All comparable\ndeals'],[('Base',[90,34,34]),('Lower half',[10,26,43]),('Upper half',[0,0,23])],[GREY,MID,NAVY],sz=10.5,legend=False)
ch.plots[0].series[0].format.fill.background();gapw(ch,60,100);va=ch.value_axis;va.minimum_scale=0;va.maximum_scale=100;va.major_unit=20;va.has_major_gridlines=True;va.major_gridlines.format.line.color.rgb=C('E0E0E0');va.format.line.fill.background();va.tick_labels.number_format='0"%"';va.tick_labels.number_format_is_linked=False;va.tick_labels.font.size=Pt(10)
ptfill(ch.plots[0].series[1],0,NAVY)
lab(ch.plots[0].series[1],col='FFFFFF',pos=DL.CENTER,sz=10,b=True,only={0:'90-100%'})
lab(ch.plots[0].series[1],col=TXT,pos=DL.CENTER,sz=10,b=True,only={1:'34-60%',2:'34-77%: lower half'})
lab(ch.plots[0].series[2],col='FFFFFF',pos=DL.CENTER,sz=10,b=True,only={2:'77-100%: upper half'})
head(s,560,124,378,'China against global prices','Price as % of NAV')
g,ch=chart(s,T.COLUMN_CLUSTERED,556,158,386,170,['China\nmedian','Global\nall','Global\nbuyout','Global\ncredit','Global early\n/ growth','Global real\nestate'],[('Price',[77,87,92,91,78,70])],[GREY],sz=10,legend=False)
noax(ch.value_axis,108,0);gapw(ch,45);ptfill(ch.plots[0].series[0],0,NAVY);lab(ch.plots[0].series[0],'0"%"','404040',DL.OUTSIDE_END,11,True)
table(s,22,338,[150,150,312,304],30,[['Type of asset','Typical price','How it is priced','What buyers look at'],
 ['Quality hard tech','90-100% of NAV','Discounts are narrowing; price is close to NAV','Later funding rounds and a clear IPO or M&A exit'],
 ['Stressed or mixed quality','34-60% of NAV','Deep discount as a safety margin','Weak projects, long exits and uncertain valuations'],
 ['Early-S and unfunded interests','Face value or cost','NAV is not the main basis, so a small discount does not mean low risk','Future commitments, growth and the manager\'s ability']],10.5,hh=19,al=[L_]*4,labels=True,name='Pricing table')
read(s,22,454,916,24,['China\'s median is close to the global price for **early and growth funds (78%)**, the main type of fund in Chinese S deals (venture and growth funds were 73% of 2025 value).'],10.5)
# ---------- 20
s=prep(prs,20,'KVPE S-Strategy Portfolio: Cost and NAV by Sector','KVPE entered high-quality sectors through S-strategy, capturing sector beta while hedging entry valuation risk',
 'Source: KVPE portfolio company data (KVPE Cost and KVPE share of NAV), latest GP reports, Q3-Q4 2026. Covers the five funded projects. Excludes distributions and projects approved but not yet funded (Mountain, Halo, Flight). Fees and cash are shown separately.',
 'Built from KVPE_Underlying.xlsx: cost is column Q, NAV is column AF, sector is column G, rows with data type GP Report. Cost and NAV of each project were re-added from the company rows and match the Total rows in the file. Lambda and Rich are carried at cost.')
sc=[('Healthtech\n& Biotech',18.047,39.292),('Energy\nTransition',21.083,29.995),('AI &\nDigitalization',24.093,28.965),('Others',1.088,1.088),('Cash\nand fees',1.939,2.828)]
import openpyxl
_x=openpyxl.load_workbook('/home/claude/v2/u.xlsx',data_only=True).active;A={};PJ={}
num=lambda v:v if isinstance(v,(int,float)) else 0
for r in range(21,184):
    if _x.cell(r,9).value!='GP Report': continue
    nm=str(_x.cell(r,3).value).strip();pj=_x.cell(r,2).value;q,n_=num(_x.cell(r,17).value),num(_x.cell(r,32).value)
    if nm=='Total': continue
    k_='CF' if nm.lower().startswith(('cash','fee')) else _x.cell(r,7).value
    for D,kk in((A,k_),(PJ,pj)): D.setdefault(kk,[0,0,0]);D[kk][0]+=q;D[kk][1]+=n_;D[kk][2]+=(k_!='CF')
keys=['Healthtech & Biotech','Energy Transition','AI & Digitalization','Others','CF'];print(A,PJ)
co=[round(A[k][0],1) for k in keys];na=[round(A[k][1],1) for k in keys]
head(s,22,124,520,'Cost and NAV by sector','RMB mn; total cost of 66.3 is now 102.2 of NAV, or 1.54x cost')
g,ch=chart(s,T.COLUMN_CLUSTERED,18,158,528,232,[f'{l}\n{A[k][1]/A[k][0]:.2f}x' for l,k in zip(['Healthtech & Biotech','Energy Transition','AI & Digitalization','Others','Cash and fees'],keys)],[('KVPE cost',co),('KVPE share of NAV',na)],[GREY,NAVY],sz=10)
noax(ch.value_axis,45,0);gapw(ch,60,-5);lab(ch.plots[0].series[0],'0.0','404040',DL.OUTSIDE_END,11);lab(ch.plots[0].series[1],'0.0',NAVY,DL.OUTSIDE_END,11,True)
head(s,560,124,378,'By project','RMB mn')
info={'Jolmo':'GP-led','Lake':'GP-led','Lambda':'GP-led','Rich':'LP-led','Box':'LP-led'};note={'Lambda':'At cost','Rich':'At cost'}
f1_=lambda v:f'{int(v*10+.501)/10:.1f}'
rs=[['Project','Type','Companies','Cost','NAV','Multiple']]
for k in ('Jolmo','Lake','Lambda','Rich','Box'): a=PJ[k];rs.append([k,info[k],str(a[2]),f1_(a[0]),f1_(a[1]),f'**{a[1]/a[0]:.2f}x**' if k not in note else '1.00x (at cost)'])
T0=[sum(v[i] for v in PJ.values()) for i in range(3)];rs.append(['Total','',str(T0[2]),f1_(T0[0]),f1_(T0[1]),f'{T0[1]/T0[0]:.2f}x'])
table(s,560,160,[66,56,66,52,52,86],28,rs,10.5,bl=(6,),hh=22,name='Project table')
hc=A['Healthtech & Biotech'];gn=T0[1]-T0[0];print('gain',gn,hc[1]-hc[0],(hc[1]-hc[0])/gn)
read(s,22,400,916,76,[f'**Sector exposure:** 95% of cost sits in three sectors. Healthtech & Biotech has gained the most, at {hc[1]/hc[0]:.2f}x cost, and is {100*(hc[1]-hc[0])/gn:.0f}% of the total gain.',
 f'**Entry valuation:** NAV is above cost in the three projects with a new valuation: Jolmo, Lake and Box. Buying below NAV leaves a buffer if valuations fall.',
 '**Still unrealised:** the gain is on paper, and Lambda and Rich have not been revalued yet.'],11)
print((sum(A[k][0] for k in keys[:3]))/T0[0])
# ---------- markers
_o=Presentation('/home/claude/v2/in.pptx')
for n in list(range(5,12))+list(range(13,20)):
    for h in _o.slides[n-1].shapes:
        w_,h_=round(h.width/12700),round(h.height/12700)
        if h.shape_type==1 and ((w_==72 and h_==72) or (h_==45 and w_ in(80,296))):
            e=copy.deepcopy(h._element);t_=prs.slides[n-1].shapes._spTree
            e.nvSpPr.cNvPr.set('id',str(max(int(x.get('id')) for x in t_.iter(qn('p:cNvPr')))+1));e.nvSpPr.cNvPr.set('name',('Blue' if n<12 else 'Orange')+' box marker');t_.append(e)
prs.save('t2.pptx')
import zipfile
zi=zipfile.ZipFile('t2.pptx');zo=zipfile.ZipFile('/home/claude/v2/KVPE_Market_Update_Dec_v3.pptx','w',zipfile.ZIP_DEFLATED)
for i in zi.infolist():
    d=zi.read(i)
    if i.filename=='[Content_Types].xml':
        d=d.replace(b'<Override PartName="/ppt/media/image2.jpg" ContentType="image/jpg"/>',b'').replace(b'<Default Extension="jpeg"',b'<Default Extension="jpg" ContentType="image/jpeg"/><Default Extension="jpeg"') if b'Extension="jpg"' not in d else d
    zo.writestr(i,d)
zo.close()
