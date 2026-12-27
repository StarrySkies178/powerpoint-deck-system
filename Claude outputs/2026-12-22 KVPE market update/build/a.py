import json,urllib.request,urllib.parse
def get(u):
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'});return json.loads(urllib.request.urlopen(r,timeout=30).read())
rows=[];p=1
while True:
    q=urllib.parse.urlencode(dict(reportName='RPTA_APP_IPOAPPLY',columns='ALL',pageSize=500,pageNumber=p,sortColumns='APPLY_DATE',sortTypes=-1,source='WEB',client='WEB',filter="(APPLY_DATE>='2025-11-01')"))
    j=get('https://datacenter-web.eastmoney.com/api/data/v1/get?'+q)
    rows+=j['result']['data']
    if p>=j['result']['pages']:break
    p+=1
json.dump(rows,open('a_raw.json','w'),ensure_ascii=False)
L=[r for r in rows if r['LISTING_DATE'] and '2026-01-01'<=r['LISTING_DATE'][:10]<='2026-12-18']
print(len(rows),len(L))
from collections import Counter
print(Counter(r['MARKET'] for r in L),Counter(r['SECURITY_TYPE_CODE'] for r in L))
for k,v in L[0].items(): print(k,'=',str(v)[:120])
for k in('ISSUE_PRICE','AFTER_ISSUE_PE','TOTAL_RAISE_FUNDS','INDUSTRY_NAME','ISSUE_NUM','TOTAL_CHANGE'): print(k,sum(r[k] is None for r in L))
