import json
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.formula import ArrayFormula
from openpyxl.utils import get_column_letter as gl
R=json.load(open('final.json'))
I={'机械设备':'Machinery','电子':'Electronics','汽车':'Autos','基础化工':'Chemicals','医药生物':'Pharma & biotech','电力设备':'Power equipment','有色金属':'Non-ferrous metals','轻工制造':'Light manufacturing','通信':'Telecom','国防军工':'Defence','建筑材料':'Building materials','食品饮料':'Food & beverage','家用电器':'Home appliances','美容护理':'Beauty & care','计算机':'Computers & software','建筑装饰':'Construction','钢铁':'Steel','商贸零售':'Retail','公用事业':'Utilities','纺织服饰':'Textiles & apparel','交通运输':'Transport','社会服务':'Social services','工业工程':'Industrial engineering','半导体':'Semiconductors','资讯科技器材':'IT hardware','软件服务':'Software','药品及生物科技':'Pharma & biotech','其他医疗保健':'Other healthcare','食物饮品':'Food & beverage','原材料':'Materials','家庭电器及用品':'Home appliances','专业零售':'Specialty retail','旅游及消闲设施':'Travel & leisure','一般金属及矿石':'Metals & ores','地产':'Property','农业产品':'Agriculture','工用支援':'Industrial support','媒体及娱乐':'Media & entertainment','黄金及贵金属':'Gold & precious metals','保险':'Insurance','电讯':'Telecom','纺织及服饰':'Textiles & apparel'}
B={'STAR':'STAR Market','ChiNext':'ChiNext','BSE':'Beijing SE','SZSE Main':'Shenzhen Main','SSE Main':'Shanghai Main','HKEX Main':'Hong Kong Main'}
miss={r['ind'] for r in R}-set(I);assert not miss,miss
wb=Workbook();s=wb.active;s.title='Summary';d=wb.create_sheet('All IPOs 2026');n=wb.create_sheet('Notes')
H=['No.','Market','Board','Code','Name','English name (HKEX)','Industry','行业','Listing date','Offer price','Currency','IPO P/E (x)','Proceeds (RMB 100m)','IPO market cap (RMB 100m)','First-day return','Return to 18 Dec 2026','Peak return','Return since first-day close','Remark']
hf=Font(name='Arial',size=10,bold=True,color='FFFFFF');hp=PatternFill('solid',fgColor='153D63');ft=Font(name='Arial',size=10);thin=Border(bottom=Side(style='thin',color='D9D9D9'))
def hdr(w,r,vals):
    for j,v in enumerate(vals,1):
        c=w.cell(r,j,v);c.font=hf;c.fill=hp;c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
    w.row_dimensions[r].height=32
hdr(d,1,H)
R.sort(key=lambda r:(r['mkt'],r['list'],r['code']))
import datetime
for i,r in enumerate(R,1):
    ok=bool(r['ip']);A=r['mkt']=='A'
    rem=r.get('note') and 'Listed by introduction or GEM transfer: no offer' or ''
    if ok and r['pe']=='N/M': rem='Loss-making: P/E not meaningful'
    row=[i,'A-share' if A else 'Hong Kong',B[r['board']],r['code'],r['name'],(r.get('en') or '').replace('\n',' '),I[r['ind']],r['ind'],datetime.date.fromisoformat(r['list']),r['ip'],r['cur'],r.get('pe') if ok else None,r['raise_'],r.get('mcap'),r.get('g0') if ok else None,r.get('g') if ok else None,r.get('mx') if ok else None,r.get('gl') if ok else None,rem]
    for j,v in enumerate(row,1):
        c=d.cell(i+1,j,v);c.font=ft;c.border=thin
        c.number_format={9:'yyyy-mm-dd',10:'#,##0.00',12:'#,##0.0',13:'#,##0.0',14:'#,##0.0'}.get(j,'0.0%;[Red]-0.0%' if 15<=j<=18 else 'General')
        c.alignment=Alignment(horizontal='left' if j in(2,3,5,6,7,8,19) else 'center' if j in(1,4,9,11) else 'right')
for j,w in enumerate([6,11,15,12,16,44,22,16,12,11,9,10,13,14,11,13,11,14,44],1): d.column_dimensions[gl(j)].width=w
d.freeze_panes='F2';d.auto_filter.ref=f'A1:S{len(R)+1}'
N=len(R)+1;q=lambda c:f"'All IPOs 2026'!${c}$2:${c}${N}"
s['A1']='2026 IPO performance, A-share and Hong Kong (1 Jan to 18 Dec 2026)';s['A1'].font=Font(name='Arial',size=14,bold=True,color='1F3864')
hdr(s,3,['Board','IPOs with an offer','Proceeds (RMB 100m)','Median IPO P/E (x)','Median first-day return','Median return to 18 Dec 2026','Median peak return','Below offer price','Share below offer'])
rows=[(b,'C') for b in ('Shanghai Main','Shenzhen Main','STAR Market','ChiNext','Beijing SE')]+[('A-share','B'),('Hong Kong','B')]
for k,(b,col) in enumerate(rows,4):
    s.cell(k,1,b if b not in('A-share','Hong Kong') else b+' total')
    key=f'"{b}"';m=f'({q(col)}={key})'
    s.cell(k,2,f'=COUNTIFS({q(col)},{key},{q("J")},">0")');s.cell(k,3,f'=SUMIFS({q("M")},{q(col)},{key})')
    for j,c in((4,'L'),(5,'O'),(6,'P'),(7,'Q')):
        a=f'{gl(j)}{k}';s[a]=ArrayFormula(a,f'=MEDIAN(IF({m}*ISNUMBER({q(c)}),{q(c)}))')
    s.cell(k,8,f'=COUNTIFS({q(col)},{key},{q("P")},"<0")');s.cell(k,9,f'=H{k}/B{k}')
    for j in range(1,10):
        c=s.cell(k,j);c.font=Font(name='Arial',size=10,bold=(col=='B' or j==1));c.border=thin
        c.number_format={2:'0',3:'#,##0.0',4:'0.0',8:'0'}.get(j,'0.0%;[Red]-0.0%' if j>4 else 'General')
for j,w in enumerate([20]+[15]*8,1): s.column_dimensions[gl(j)].width=w
T=['Scope: every company listed on the Shanghai, Shenzhen and Beijing exchanges and the HKEX Main Board from 1 Jan to 18 Dec 2026. HKEX GEM new listings are not covered.',
'The slide note said 2027. 2027 has not started and the return date was 18 December, so 2026 was used.',
'Sources: Eastmoney (A-share issue data, share capital, Hong Kong financials), HKEX New Listing Report 2026 (Hong Kong offers and proceeds), Sina Finance and Tencent Finance (prices), AAStocks (cross-check and five market caps).',
'IPO P/E: A-share = P/E after issue as disclosed. Hong Kong = IPO market cap / 2025 net profit attributable to shareholders, calculated here because the exchange does not publish it. N/M = loss-making.',
'IPO market cap = offer price x total shares at listing, all share classes. Hong Kong share counts are the latest available, so later placements can overstate it slightly; five that fell outside the AAStocks range use the top of that range (06082, 00100, 02768, 01879, 02723).',
'Hong Kong amounts are converted to RMB at the month-end HKD/CNH rate of the listing month (0.85 to 0.89).',
'Returns use the offer price as the base and are adjusted for splits, bonus shares and dividends. Peak return uses the highest intraday price up to 18 Dec 2026.',
'Checks: first-day returns match Eastmoney for all 142 A-share IPOs and AAStocks for all 131 Hong Kong offers. The A-share count to 30 Sep (123) matches Zero2IPO.',
'Four Hong Kong listings had no offer (07489, 06051, 03774, 01821), so they have no return data. One Hong Kong stock last traded on 30 Mar 2026.']
for i,t in enumerate(T,1): c=n.cell(i,1,t);c.font=ft;c.alignment=Alignment(wrap_text=True,vertical='top')
n.column_dimensions['A'].width=130
wb.save('KVPE_2026_IPO_List.xlsx')
