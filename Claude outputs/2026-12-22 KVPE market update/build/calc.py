import json,re,openpyxl,statistics as st
from collections import Counter
exec(open('pull.py').read().split("print(len(A),len(H))")[0].replace("from concurrent.futures import ThreadPoolExecutor",""))
L=lambda k:json.load(open(f'c2/{k}.json'))
fx={'01':.8907,'02':.8770,'03':.8786,'04':.8722,'05':.8632,'06':.8659,'07':.8611,'08':.8570,'09':.8550,'10':.8481,'11':.8495,'12':.8495}
fl=lambda v:None if v in(None,'','-') else float(v)
rows=[]
for x in A:
    s=x['SECUCODE'];m=L('m_'+s);p=L('p_'+s);iss=m['iss'][0];org=m['org'][0]
    f=sorted([(a['d'],float(a['f'])) for a in (p['f'] or [])]) or [('1900',1.)]
    fac=lambda d:[b for a,b in f if a<=d][-1]
    k=[(d,)+tuple(float(v)*fac(d) for v in r) for d,*r in p['k']]; k=[r for r in k if r[0]>=x['LISTING_DATE'][:10]]
    ip=float(iss['ISSUE_PRICE']); ld=x['LISTING_DATE'][:10]
    eq=sorted(m['eq'],key=lambda e:e['END_DATE']); e0=[e for e in eq if e['END_DATE'][:10]>=ld]
    sh=float(e0[0]['TOTAL_SHARES']) if e0 else None
    rows.append(dict(mkt='A',board={'上交所其他':'SSE Main','深交所其他':'SZSE Main','科创板':'STAR','创业板注册制':'ChiNext','北交所':'BSE'}[x['MARKET_TYPE_NEW']],code=s,name=x['SECURITY_NAME'],list=ld,ind=org.get('BOARD_NAME_1LEVEL'),ind2=org.get('BOARD_NAME_2LEVEL'),csrc=org.get('CSRC_INDUSTRY_NAME'),ip=ip,cur='RMB',pe=iss['AFTER_ISSUE_PE'],raise_=float(iss['TOTAL_FUNDS'] or 0)/1e8 or None,sh=sh,d0=k[0][0] if k else None,c0=k[0][2],o0=k[0][1],c=k[-1][2],dl=k[-1][0],hi=max(r[3] for r in k),hc=max(r[2] for r in k),n=len(k),biz=x['MAIN_BUSINESS'],h=org.get('STR_CODEH'),split=len(f),ld_chk=x['LD_CLOSE_CHANGE'],shdate=e0[0]['END_DATE'][:10] if e0 else None))
for x in H:
    s=x['code']+'.HK';m=L('m_'+s);p=L('p_'+s);org=m['org'][0]
    k=[(r[0],)+tuple(map(float,r[1:5])) for r in p['k'] if r[0]>=x['list']]
    note='Introduction / transfer' if 'N/A' in str(x['px']) else ''
    ip=None if note else float(x['px']) if not isinstance(x['px'],str) else fl(re.sub('[^0-9.]','',x['px']))
    tot=sum(f[0] for f in x['funds'] if isinstance(f[0],(int,float)))
    fy=[r for r in m['fn'] if r['REPORT_DATE'][:10]=='2025-12-31']
    mi=sorted([r for r in m['mi'] if r.get('ISSUED_COMMON_SHARES')],key=lambda r:r['REPORT_DATE'])
    rows.append(dict(mkt='HK',board='HKEX Main',code=s,name=org['SECURITY_NAME_ABBR'],en=x['en'],list=x['list'],ind=org['BELONG_INDUSTRY'],ip=ip,cur='HKD',raise_=tot*fx[x['list'][5:7]]/1e8 or None,raisehk=tot/1e8,np25=fy[0]['HOLDER_PROFIT'] if fy else None,npcur=fy[0].get('CURRENCY') if fy else None,sh=mi[-1]['ISSUED_COMMON_SHARES'] if mi else None,shs=[(r['REPORT_DATE'][:10],r['ISSUED_COMMON_SHARES']) for r in mi],d0=k[0][0],c0=k[0][2],c=k[-1][2],dl=k[-1][0],hi=max(r[3] for r in k),hc=max(r[2] for r in k),n=len(k),note=note,reg=org.get('REG_PLACE'),biz=(org.get('ORG_PROFILE') or '')[:200],fundsraw=[f for f in x['funds']]))
for r in rows:
    if r['ip']: r['g']=r['c']/r['ip']-1;r['gl']=r['c']/r['c0']-1;r['mx']=r['hi']/r['ip']-1;r['g0']=r['c0']/r['ip']-1
json.dump(rows,open('rows.json','w'),ensure_ascii=False)
