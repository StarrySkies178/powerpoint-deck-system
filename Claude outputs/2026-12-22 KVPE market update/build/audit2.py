import json,time,re
exec(open('audit.py').read().split('def second')[0])
from concurrent.futures import ThreadPoolExecutor
aa=json.load(open('aa.json'))
def bj(r):
    try:
        k=json.loads(g(f"https://push2his.eastmoney.com/api/qt/stock/kline/get?secid=0.{r['code'][:6]}&klt=101&fqt=0&lmt=3&end=20261218&fields1=f1&fields2=f51,f53"))['data']['klines']
        v=[float(x.split(',')[1]) for x in k if x.startswith('2026-12-18')][0];raw=float([x for x in json.load(open(f"c2/p_{r['code']}.json"))['k'] if x[0]=='2026-12-18'][0][2]);return r['code'],v,raw
    except Exception as e:return r['code'],None,None
with ThreadPoolExecutor(3) as p:o=list(p.map(bj,[r for r in R if r['board']=='BSE']))
print('BSE',len([x for x in o if x[1]]),'mismatch',[x for x in o if x[1] and abs(x[1]/x[2]-1)>.002])
print('HK caps with no AAStocks range:')
for r in R:
    if r['mkt']=='HK':
        rg=aa[r['code'][:5]][2]
        if not re.search(r'\d',rg): print(r['code'],r['name'],r['ip'],'sh',r['sh'],'mcap RMB100m',round(r['mcap']),'raise',round(r['raise_'],1),'pe',r['pe'] if isinstance(r['pe'],str) else round(r['pe'],1))
r=[x for x in R if x['code']=='06228.HK'][0];print(r['en'],r['list'],r['g'],aa['06228'],json.load(open('c2/m_06228.HK.json'))['org'][0].get('ORG_PROFILE','')[:500])
