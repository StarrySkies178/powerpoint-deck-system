exec(open('pull.py').read().split("import sys,os")[0])
import os
os.makedirs('c2',exist_ok=True);T0=time.time()
def sina(sym):
    r=urllib.request.urlopen(urllib.request.Request(f'https://quotes.sina.cn/cn/api/json_v2.php/CN_MarketDataService.getKLineData?symbol={sym}&scale=240&ma=no&datalen=400',headers={'User-Agent':'Mozilla/5.0'}),timeout=8).read()
    k=[[d['day'],d['open'],d['close'],d['high'],d['low']] for d in json.loads(r) if d['day']<='2026-12-18']
    t=urllib.request.urlopen(urllib.request.Request(f'https://finance.sina.com.cn/realstock/company/{sym}/hfq.js',headers={'User-Agent':'Mozilla/5.0'}),timeout=8).read().decode()
    f=json.loads(t[t.index('{'):t.rindex('}')+1]) if '{' in t else {}
    return k,f.get('data',[])
def go(key,fn):
    p=f'c2/{key}.json'
    if os.path.exists(p) or time.time()-T0>140:return
    try:
        d=fn()
        if d: json.dump(d,open(p,'w'),ensure_ascii=False)
        else: print('empty',key)
    except Exception as e: print('err',key,repr(e)[:80])
def meta(x):
    if 'SECUCODE' in x:
        s=x['SECUCODE'];d=dict(iss=dc('RPT_PCF10_ORG_ISSUEINFO',s)[:1],org=dc('RPT_F10_ORG_BASICINFO',s)[:1],eq=dc('RPT_F10_EH_EQUITY',s))
        return d if d['iss'] and d['org'] and d['eq'] else None
    s=x['code']+'.HK';d=dict(org=dc('RPT_HKF10_INFO_ORGPROFILE',s)[:1],sec=dc('RPT_HKF10_INFO_SECURITYINFO',s)[:1],fn=dc('RPT_HKF10_FN_GMAININDICATOR',s,'&sortColumns=REPORT_DATE&sortTypes=-1'),mi=dc('RPT_HKF10_FN_MAININDICATOR',s,'&sortColumns=REPORT_DATE&sortTypes=-1'))
    return d if d['org'] else None
def px(x):
    if 'SECUCODE' in x:
        c=x['SECURITY_CODE'];sy={'SH':'sh','SZ':'sz','BJ':'bj'}[x['SECUCODE'][-2:]]+c
        k,f=sina(sy); return dict(k=k,f=f) if k else None
    k=kl('116.'+x['code'],2); return dict(k=k,f=None) if k else None
J=[(('m_'+(x.get('SECUCODE') or x['code']+'.HK')),(lambda x=x:meta(x))) for x in A+H]+[(('p_'+(x.get('SECUCODE') or x['code']+'.HK')),(lambda x=x:px(x))) for x in A+H]
with ThreadPoolExecutor(8) as p: list(p.map(lambda j:go(*j),J))
print(len(os.listdir('c2')),'of',len(J),time.time()-T0)
