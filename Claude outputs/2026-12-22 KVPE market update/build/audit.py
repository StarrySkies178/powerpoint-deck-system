import json,urllib.request,time,re
from concurrent.futures import ThreadPoolExecutor
R=[r for r in json.load(open('final.json')) if r['ip']];P=json.load(open('hkpx.json'))
def g(u):
    for i in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=10).read()
        except Exception as e: time.sleep(1);err=e
    raise err
def second(r):
    c=r['code']
    try:
        if r['mkt']=='A': # Tencent as second source for A (built on Sina)
            pre={'SH':'sh','SZ':'sz','BJ':'bj'}[c[-2:]]+c[:6]
            d=json.loads(g(f'https://web.ifzq.gtimg.cn/appstock/app/fqkline/get?param={pre},day,2026-12-01,2026-12-18,30,'))['data'][pre];k=d.get('day') or d.get('qfqday') or []
            v=[float(x[2]) for x in k if x[0]=='2026-12-18']
            raw=[x for x in json.load(open(f'c2/p_{c}.json'))['k'] if x[0]=='2026-12-18'][0][2]
        else: # Eastmoney as second source for HK (built on Tencent)
            k=(json.loads(g(f'https://push2his.eastmoney.com/api/qt/stock/kline/get?secid=116.{c[:5]}&klt=101&fqt=0&lmt=3&end=20261218&fields1=f1&fields2=f51,f53')).get('data') or {}).get('klines') or []
            v=[float(x.split(',')[1]) for x in k if x.startswith('2026-12-18')];raw=r['c']
        return c,r['name'],(v[0] if v else None),float(raw)
    except Exception as e: return c,r['name'],None,None
for m,w in(('A',8),('HK',3)):
    t=time.time();S=[r for r in R if r['mkt']==m]
    with ThreadPoolExecutor(w) as p: o=list(p.map(second,S))
    ok=[x for x in o if x[2] is not None];bad=[x for x in ok if abs(x[2]/x[3]-1)>.002]
    print(m,len(S),'second source found',len(ok),'mismatch',bad[:10],round(time.time()-t))
# HK proceeds vs shares x price ; USD reporters
for r in R:
    if r['mkt']=='HK':
        s=json.load(open(f"c2/m_{r['code']}.json"))['sec']
        if s and s[0].get('ISSUE_NUM'):
            e=s[0]['ISSUE_NUM']*r['ip']/1e8
            if abs(e/r['raisehk']-1)>.16: print('proceeds diff',r['code'],r['name'],round(e,2),round(r['raisehk'],2))
    if r.get('npcur') not in(None,'人民币'): print('non-RMB reporter',r['code'],r['name'],r['npcur'],r['np25'],r['pe'],r['mcap'])
