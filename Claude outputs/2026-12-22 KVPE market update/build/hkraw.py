import json,urllib.request,os
from concurrent.futures import ThreadPoolExecutor
R=[r for r in json.load(open('rows.json')) if r['mkt']=='HK' and not r['note']];aa=json.load(open('aa.json'))
def g(c,ep):
    u=f'https://web.ifzq.gtimg.cn/appstock/app/kline/kline?param=hk{c},day,2026-01-01,2026-12-18,400' if ep else f'https://web.ifzq.gtimg.cn/appstock/app/hkfqkline/get?param=hk{c},day,2026-01-01,2026-12-18,400,qfq'
    d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=10).read())['data']['hk'+c]
    return [k[:5]+[k[6] if len(k)>6 else None] for k in (d.get('qfqday') or d.get('day'))]
with ThreadPoolExecutor(8) as p: out=dict(p.map(lambda r:(r['code'],dict(raw=g(r['code'][:5],1),qfq=g(r['code'][:5],0))),R))
json.dump(out,open('hkpx.json','w'),ensure_ascii=False)
f=lambda s:float(s.replace('%','').replace('+','').replace(',',''))
for r in R:
    o=out[r['code']];raw=[k for k in o['raw'] if k[0]>=r['list']];q=[k for k in o['qfq'] if k[0]>=r['list']]
    db=f(aa[r['code'][:5]][9]);my=100*(float(raw[0][2])/r['ip']-1)
    fac=[(raw[i][0],round(float(raw[i][2])/float(q[i][2]),4)) for i in range(min(len(raw),len(q)))]
    ch=[(a,b) for i,(a,b) in enumerate(fac) if i==0 or abs(b/fac[i-1][1]-1)>.03]
    ev=[(k[0],k[5]) for k in o['raw'] if k[5]]
    if abs(db-my)>1.2 or len(ch)>1 or abs(fac[-1][1]-1)>.01 or len(raw)!=len(q) or raw[0][0]!=r['list']: print(r['code'],r['name'],r['list'],raw[0][0],'debut',db,round(my,1),ch[:5],ev[:3])
