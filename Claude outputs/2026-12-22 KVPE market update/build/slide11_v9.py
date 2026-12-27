exec(open('/home/claude/work/part4.py').read().split("# ---------- 13")[0].split("# ===== helpers")[1].split("\n",1)[1]) if 'chip' not in globals() else None
R=[r for r in json.load(open('/home/claude/work/ifind.json')) if r.get('g') is not None]
A_=[r for r in R if r['mkt']=='A'];H_=[r for r in R if r['mkt']=='HK'];md=lambda S,k:100*st.median(r[k] for r in S)
assert len(A_)==142 and len(H_)==133 and round(md(A_,'g'))==48 and round(md(H_,'g'))==-27
s=prep(prs,11,'Exit: IPO Performance in 2026','A-share exits hold up better: the median IPO is 48% above offer, against 27% below in Hong Kong',
 'Source: iFinD (listings, offer price, P/E, proceeds, shares); Sina and Tencent (daily prices); HKEX. IPOs from 1 Jan to 18 Dec 2026; excludes three Hong Kong listings without an offer. Returns are against the offer price and adjusted for splits and dividends. Peak: highest intraday price. A-share proceeds include over-allotment. HKD converted at the listing-date rate.',
 'Built from the two iFinD files (全部A股11.xlsx, 全部港股1.xlsx), filtered to listing dates in 2026: 142 A-share and 136 Hong Kong companies; three Hong Kong listings have no offer price, so 133 are used.\nThe iFinD column 区间收盘最大涨幅 is not used: it equals the latest close against the lowest price of the year, not the peak against the offer price. Peak return is taken from daily prices.\nHong Kong includes 131 Main Board and 2 GEM companies. Latest prices in the iFinD files are 22 Dec (A-share) and 21 Dec (Hong Kong); on those prices the medians are +45% and -27%.\nThe full list of 278 companies is in KVPE_2026_IPO_Analysis.xlsx.')
W1=300
chip(s,22,122,W1,1,'Early gains do not last',24)
text(s,22,150,W1,13,'Median return against offer price',10,False,SUB,name='Unit')
for x_,c_,t_ in((196,NAVY,'A-share'),(258,MID,'Hong Kong')): shp(s,MSO_SHAPE.RECTANGLE,x_,152,9,9,c_,name='Key');text(s,x_+13,150,60,13,t_,10,False,SUB,name='Key label')
ks=('g0','mx','g');va=[round(md(A_,k)) for k in ks];vh=[round(md(H_,k)) for k in ks]
box=(18,164,W1+8,142);g,ch=chart(s,T.COLUMN_CLUSTERED,*box,['First day','Peak','18 Dec'],[('A-share',va),('Hong Kong',vh)],[NAVY,MID],sz=11,legend=False)
place(ch,box,(26,170,W1-8,114));noax(ch.value_axis,330,-60);gapw(ch,60,-5)
from pptx.enum.chart import XL_TICK_LABEL_POSITION as TL
ch.category_axis.tick_label_position=TL.LOW
for q_,c_ in zip(ch.plots[0].series,(NAVY,'44608F')): lab(q_,'+0"%";-0"%"',c_,DL.OUTSIDE_END,11.5,True)
ptfill(ch.plots[0].series[1],2,RED)
chip(s,22,314,W1,2,'STAR and ChiNext lead, Hong Kong trails',24)
text(s,22,342,W1,13,'Median return to 18 Dec 2026, by board (number of IPOs)',10,False,SUB,name='Unit')
BB=[('STAR','STAR Market'),('ChiNext','ChiNext'),('BSE','Beijing SE'),('SZSE Main','Shenzhen Main'),('SSE Main','Shanghai Main')]
rows=[(n_,[r for r in A_ if r['board']==b_]) for b_,n_ in BB]+[('Hong Kong',H_)]
box=(18,354,W1+8,96);g,ch=chart(s,T.BAR_CLUSTERED,*box,[f'{n_} ({len(l)})' for n_,l in rows],[('Median return, %',[round(md(l,'g')) for _,l in rows])],[MID],sz=10.5,legend=False)
place(ch,box,(128,356,W1-108,92));noax(ch.value_axis,270,-75);gapw(ch,38);ch.category_axis.reverse_order=True;ch.category_axis.tick_label_position=TL.LOW
lab(ch.plots[0].series[0],'+0"%";-0"%"',TXT,DL.OUTSIDE_END,11,True);ptfill(ch.plots[0].series[0],0,NAVY);ptfill(ch.plots[0].series[0],1,NAVY);ptfill(ch.plots[0].series[0],5,RED)
for e in ch._chartSpace.iter(qn('c:dLbls')):
    for bp in e.iter(qn('a:bodyPr')): bp.set('wrap','none')
line(s,331,126,331,450,G1,.75,True)
X=340;WR=598;chip(s,X,122,WR,3,'Nine of the twelve largest IPOs listed in Hong Kong, and eight of those are below offer',24)
top=sorted(R,key=lambda r:-r['raise_'])[:12]
EN={'688825.SH':('CXMT','Memory chips','cxmt'),'03308.HK':('Zhongji Innolight','Optical modules','innolight'),'02475.HK':('Luxshare Precision','Electronics assembly','luxshare'),'001248.SZ':('CR New Energy','Renewable power','crnew'),'02476.HK':('Victory Giant','Printed circuit boards','victory'),'00625.HK':('SHEIN','Online retail','shein'),'02714.HK':('Muyuan Foods','Pig farming','muyuan'),'09980.HK':('Eastroc Beverage','Beverages','eastroc'),'02384.HK':('Dongshan Precision','Printed circuit boards','dongshan'),'001399.SZ':('HKC','Display panels','hkc'),'01688.HK':('Lingyi iTech','Precision components','lingyi'),'06809.HK':('Montage Technology','Interface chips','montage')}
hk12=[r for r in top if r['mkt']=='HK'];assert len(hk12)==9 and sum(r['g']<0 for r in hk12)==8
rw=[['Company','Industry','Market','IPO P/E','Proceeds\n(RMB bn)','IPO cap\n(RMB bn)','Return to\n18 Dec','Peak\nreturn']]
sg=lambda v:f'{100*v:+.0f}%' if abs(v)>=.005 else '0%'
for r in top:
    n_,i_,_=EN[r['code']];rw.append([n_,i_,'HKEX' if r['mkt']=='HK' else {'STAR':'STAR','SZSE Main':'SZSE'}[r['board']],f"{r['pe']:.1f}x",f"{r['raise_']:.1f}",f"{r['mcap']:,.0f}",sg(r['g']),sg(r['mx'])])
t=table(s,X,151,[152,114,46,50,60,60,60,56],22.4,rw,10.5,al=[AL.LEFT]*2+[AL.CENTER]*6,hh=30,name='Largest IPOs table')
indent(t,range(1,13),0,42)
for i,r in enumerate(top):
    logo(s,EN[r['code']][2],X+4,151+30+i*22.4+3,34,16.4,EN[r['code']][0])
    for u in t.cell(i+1,6).text_frame.paragraphs[0].runs: u.font.color.rgb=C(RED if r['g']<0 else NAVY);u.font.bold=True
q_=lambda S:sum(r['raise_'] for r in S)
o=shp(s,MSO_SHAPE.RECTANGLE,22,457,916,21,NAVY,name='So-what')
intext(o,f"A-share: {len(A_)} IPOs raised RMB {q_(A_):.0f}bn, {100*sum(r['g']<0 for r in A_)/len(A_):.0f}% trade below offer.   Hong Kong: {len(H_)} IPOs raised RMB {q_(H_):.0f}bn, {100*sum(r['g']<0 for r in H_)/len(H_):.0f}% trade below offer.",12,'FFFFFF',True)
