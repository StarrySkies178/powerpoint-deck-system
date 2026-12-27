import json,datetime
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.formula import ArrayFormula
from openpyxl.utils import get_column_letter as gl
R=json.load(open('ifind.json'));R.sort(key=lambda r:(r['mkt'],r['list'],r['code']))
G={'科技':'电子 计算机 通信 科技 传媒 通讯','工业与制造':'机械设备 电力设备 国防军工 工业 汽车 建筑装饰 环保 交通运输 轻工制造','医疗健康':'医药生物 医疗保健','消费':'食品饮料 家用电器 可选消费 日常消费 必需消费 商贸零售 纺织服饰 社会服务 农林牧渔 美容护理 综合','材料与能源':'基础化工 有色金属 钢铁 建筑材料 石油石化 煤炭 材料 原材料 能源 公用事业 公用事业Ⅰ','金融地产':'银行 非银金融 房地产 金融'}
MP={v:k for k,s in G.items() for v in s.split()}
miss={r['ind'].split('--')[0] for r in R}-set(MP);assert not miss,miss
BN={'SSE Main':'上海主板','SZSE Main':'深圳主板','STAR':'科创板','ChiNext':'创业板','BSE':'北交所','HK Main':'港股主板','HK GEM':'港股GEM'}
wb=Workbook();s=wb.active;s.title='汇总分析';d=wb.create_sheet('2026年IPO明细');n=wb.create_sheet('口径与核对')
F=lambda **k:Font(name='Arial',size=k.pop('size',10),**k);HP=PatternFill('solid',fgColor='1F3864');thin=Border(bottom=Side(style='thin',color='D9D9D9'))
def hdr(w,r,v,h=44):
    for j,x in enumerate(v,1):
        c=w.cell(r,j,x);c.font=F(bold=True,color='FFFFFF');c.fill=HP;c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
    w.row_dimensions[r].height=h
H=['序号','市场','上市板','证券代码','名称','行业大类','申万行业 / 同花顺行业','上市日期','发行价\n(原币)','币种','首发市盈率\n(倍)','首发融资额\n(原币，亿)','汇率\n(兑人民币)','首发融资额\n(人民币，亿)','首发后总股本\n(百万股)','首发市值\n(人民币，亿)','12月18日\n收盘价(原币)','最新收盘价\n(原币)','复权因子','上市以来最高价\n(复权，原币)','首日涨幅','上市日至12月18日\n累计涨幅','上市日至最新\n累计涨幅','最高涨幅','备注']
hdr(d,1,H,48)
blue='0000FF'
for i,r in enumerate(R,2):
    ok=r.get('g') is not None;hk=r['mkt']=='HK';ip=(r.get('iphk') if hk else r['ip']) if ok else None
    rem=[] if ok else ['无发行价（介绍上市或转板），不计入统计']
    if ok and not(r['pe'] and r['pe']>0): rem.append('发行时亏损，市盈率不适用')
    if ok and abs(r['adj']-1)>.05: rem.append('上市后有送转、拆合股或分红，已复权')
    if r['name']=='自由黄金-DRS': rem.append('原表募资额为0，改用港交所披露的24.66亿港元')
    if r['name']=='优乐赛共享': rem.append('最后交易日为2026年3月30日')
    row=[i-1,'A股' if not hk else '港股',BN[r['board']],r['code'],r['name'],MP[r['ind'].split('--')[0]],r['ind'].replace('--',' / '),datetime.date.fromisoformat(r['list']),ip,'港元' if hk else '人民币',r['pe'] if ok and r['pe'] and r['pe']>0 else None,(r['raisehk']*10 if hk else r['raise_']*10) if ok else None,(r['fx'] if hk else 1) if ok else None,f'=L{i}*M{i}' if ok else None,(r['mcap']*1000/(r['ip'])) if ok else None,f'=I{i}*M{i}*O{i}/100' if ok else None,r.get('c18'),r['last'],r.get('adj'),(1+r['mx'])*ip if ok else None,r.get('g0'),f'=Q{i}*S{i}/I{i}-1' if ok else None,f'=R{i}*S{i}/I{i}-1' if ok else None,f'=T{i}/I{i}-1' if ok else None,'；'.join(rem)]
    for j,v in enumerate(row,1):
        c=d.cell(i,j,v);c.border=thin;c.font=F(color=blue if j in(9,11,12,13,15,17,18,19,20,21) else '000000')
        c.number_format={8:'yyyy-mm-dd',9:'#,##0.00',11:'#,##0.0',12:'#,##0.0',13:'0.0000',14:'#,##0.0',15:'#,##0.0',16:'#,##0.0',17:'#,##0.00',18:'#,##0.00',19:'0.0000',20:'#,##0.00'}.get(j,'0.0%;[Red]-0.0%' if 21<=j<=24 else 'General')
        c.alignment=Alignment(horizontal='left' if j in(5,6,7,25) else 'center' if j in(1,2,3,4,8,10) else 'right')
for j,w in enumerate([6,7,10,12,15,12,34,12,10,8,11,12,10,12,13,13,12,12,9,14,10,15,13,10,44],1): d.column_dimensions[gl(j)].width=w
d.freeze_panes='F2';N=len(R)+1;d.auto_filter.ref=f'A1:Y{N}'
q=lambda c:f"'2026年IPO明细'!${c}$2:${c}${N}"
s['A1']='2026年A股与港股IPO表现分析';s['A1'].font=F(size=14,bold=True,color='1F3864')
s['A2']='2026年1月1日至12月18日上市的公司；涨幅以发行价为基准，已复权；金额为人民币';s['A2'].font=F(color='595959')
HS=['','有发行价的\nIPO家数','首发融资额\n(亿元)','首发市盈率\n中位数(倍)','首发市值\n中位数(亿元)','首日涨幅\n中位数','上市日至12月18日\n涨幅中位数','上市日至最新\n涨幅中位数','最高涨幅\n中位数','12月18日\n破发家数','破发率']
def block(r0,title,rows):
    c=s.cell(r0,1,title.split('：')[0]);c.font=F(bold=True,size=11,color='1F3864');hdr(s,r0+1,[title.split('：')[-1].split('（')[0]]+HS[1:])
    for k,(lab,conds) in enumerate(rows,r0+2):
        cf=','.join(f'{q(c)},"{v}"' for c,v in conds);m='*'.join(f'({q(c)}="{v}")' for c,v in conds)
        s.cell(k,1,lab);s.cell(k,2,f'=COUNTIFS({cf},{q("I")},">0")');s.cell(k,3,f'=SUMIFS({q("N")},{cf})')
        for j,c in((4,'K'),(5,'P'),(6,'U'),(7,'V'),(8,'W'),(9,'X')):
            a=f'{gl(j)}{k}';s[a]=ArrayFormula(a,f'=IFERROR(MEDIAN(IF({m}*ISNUMBER({q(c)}),{q(c)})),"不适用")')
        s.cell(k,10,f'=COUNTIFS({cf},{q("V")},"<0")');s.cell(k,11,f'=J{k}/B{k}')
        for j in range(1,12):
            c=s.cell(k,j);c.font=F(bold=j==1);c.border=thin;c.number_format={2:'0',3:'#,##0',4:'0.0',5:'#,##0.0',10:'0',11:'0%'}.get(j,'0%;[Red]-0%' if j>5 else 'General')
    return r0+len(rows)+3
r=4;r=block(r,'一、按市场：市场',[('A股',[('B','A股')]),('港股',[('B','港股')])])
r=block(r,'二、按上市板：上市板',[(v,[('C',v)]) for v in('科创板','创业板','北交所','深圳主板','上海主板','港股主板','港股GEM')])
sec=lambda mk:[(k,[('B',mk),('F',k)]) for k in G if sum(x['mkt']==('A' if mk=='A股' else 'HK') and x.get('g') is not None and MP[x['ind'].split('--')[0]]==k for x in R)>0]
r=block(r,'三、A股按行业大类：行业大类',sec('A股'));r=block(r,'四、港股按行业大类：行业大类',sec('港股'))
s.column_dimensions['A'].width=16
for j in range(2,12): s.column_dimensions[gl(j)].width=16
s.freeze_panes='B4'
T=['范围：从“全部A股11.xlsx”和“全部港股1.xlsx”筛选首发上市日期在2026年的公司，A股142家，港股136家，共278家。3家港股（龙资源、中旅港澳、岚图汽车）没有发行价，不计入涨幅统计，实际分析275家。',
'数据来源：名称、行业、发行价、市盈率、融资额、总股本、最新收盘价来自同花顺iFinD（两份原始文件）。12月18日收盘价、最高价、首日涨幅、复权因子来自新浪和腾讯逐日行情。港元发行价来自港交所。',
'原表的“区间收盘最大涨幅”没有使用。逐家核对后确认，它等于最新收盘价相对2026年内最低价的反弹幅度，不是相对发行价的最高涨幅。可核对的273家中，263家完全吻合，8家的最低价出现在12月18日之后，只有2家不符。本表的最高涨幅 = 上市以来盘中最高价（复权）/ 发行价 - 1。',
'最新收盘价的日期不同：A股为2026年12月22日，港股为2026年12月21日。为了口径一致，主要结论使用12月18日。',
'复权：部分公司上市后送转、拆合股或分红，直接用收盘价除以发行价会算错，例如联讯仪器、陕西旅游、深演智能、天数智芯。累计涨幅 = 收盘价 x 复权因子 / 发行价 - 1。',
'港股融资额：原表“募集资金总额”没有写币种，与港交所2026年新上市报告的港元金额130家全部一致，所以按港元处理（自由黄金-DRS原表为0，用港交所数字补上），再用上市时的汇率折成人民币。汇率 = 原表人民币发行价 / 港元发行价。',
'A股融资额：同花顺口径包含超额配售。例如长鑫科技为666亿元，不含超额配售为579亿元。',
'首发市值 = 发行价 x 首发后总股本，包含全部股份类别（A+H公司含A股）。',
'市盈率：发行时亏损的公司不适用，留空，不计入中位数。',
'行业：A股用申万一级行业归为六个大类。46家港股没有申万行业，改用同花顺全球行业归类。港股按行业的家数较少，只供参考。',
'核对：A股142家名单、发行价与东方财富一致，市盈率134家中132家一致。港股有发行价的133家中，131家主板公司与港交所新上市报告一致，另外2家是GEM公司（宝盖新材、BBSB INTL），港交所主板报告不包含。',
'蓝色数字为原始数据，黑色数字为公式。']
hdr(n,1,['口径说明与数据核对'],24)
for i,t in enumerate(T,2):
    c=n.cell(i,1,f'{i-1}. {t}');c.font=F();c.alignment=Alignment(wrap_text=True,vertical='top');n.row_dimensions[i].height=15*(1+len(t)//68)+3
n.column_dimensions['A'].width=130
wb.save('/home/claude/ipo/KVPE_2026_IPO_Analysis.xlsx')
