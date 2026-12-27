import json,re,urllib.request,urllib.parse,openpyxl,time
from concurrent.futures import ThreadPoolExecutor
def get(u,n=3):
    for i in range(n):
        try:
            return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Referer':'https://quote.eastmoney.com/'}),timeout=8).read())
        except Exception as e: time.sleep(1+i*2); err=e
    return {'err':str(err)}
def dc(rn,sec,extra=''):
    j=get(f'https://datacenter.eastmoney.com/securities/api/data/v1/get?reportName={rn}&columns=ALL&filter=(SECUCODE%3D%22{sec}%22)&pageSize=50&source=F10&client=PC{extra}')
    return ((j.get('result') or {}).get('data') or [])
def kl(secid,fq):
    m,c=secid.split('.')
    pre='hk' if m=='116' else 'sh' if m=='1' else 'bj' if c[:2]=='92' else 'sz'
    t={0:'',2:'hfq'}[fq]
    j=get(f'https://web.ifzq.gtimg.cn/appstock/app/{"hkfqkline" if pre=="hk" else "fqkline"}/get?param={pre}{c},day,2026-01-01,2026-12-18,400,{t}')
    d=(j.get('data') or {}); d=d.get(pre+c,{}) if isinstance(d,dict) else {}
    return [k[:5] for k in (d.get(t+'day') or d.get('day') or [])]
A=[x for x in json.load(open('a_raw.json')) if x['LISTING_DATE'] and '2026-01-01'<=x['LISTING_DATE'][:10]<='2026-12-18']
def doA(x):
    s=x['SECUCODE'];sid=('1.' if s.endswith('SH') else '0.')+x['SECURITY_CODE']
    iss=dc('RPT_PCF10_ORG_ISSUEINFO',s);org=dc('RPT_F10_ORG_BASICINFO',s);eq=dc('RPT_F10_EH_EQUITY',s)
    return dict(code=s,name=x['SECURITY_NAME'],board=x['MARKET_TYPE_NEW'],list=x['LISTING_DATE'][:10],raw=x,iss=iss[:1],org=org[:1],eq=eq,k0=kl(sid,0),k2=kl(sid,2))
def doH(r):
    s=r['code']+'.HK'
    return dict(r,sec=dc('RPT_HKF10_INFO_SECURITYINFO',s)[:1],org=dc('RPT_HKF10_INFO_ORGPROFILE',s)[:1],fn=dc('RPT_HKF10_FN_GMAININDICATOR',s,'&sortColumns=REPORT_DATE&sortTypes=-1'),mi=dc('RPT_HKF10_FN_MAININDICATOR',s,'&sortColumns=REPORT_DATE&sortTypes=-1'),q=get(f'https://push2.eastmoney.com/api/qt/stock/get?secid=116.{r["code"]}&fields=f57,f58,f84,f85').get('data'),k0=kl('116.'+r['code'],0),k2=kl('116.'+r['code'],2))
H=[];cur=None
for r in openpyxl.load_workbook('hk.xlsx',data_only=True)['NLR'].iter_rows(min_row=3,values_only=True):
    if isinstance(r[0],int): cur=dict(no=r[0],code=r[1],en=r[2].strip(),list=str(r[4])[:10],funds=[],px=r[9],note='');H.append(cur)
    if cur and len(r)>9 and r[8] is not None: cur['funds'].append([r[8],r[9],r[10]])
print(len(A),len(H))
import sys,os
C=os.environ.get('CACHE','cache');os.makedirs(C,exist_ok=True)
T0=time.time()
def wrap(f,key):
    def g(x):
        p=f'{C}/{key(x)}.json'
        if os.path.exists(p) or time.time()-T0>140: return
        d=f(x)
        if d['k0'] and d['k2'] : json.dump(d,open(p,'w'),ensure_ascii=False)
        else: print('nok',key(x),len(d['k0']),len(d['k2']))
    return g
with ThreadPoolExecutor(12) as p:
    list(p.map(wrap(doA,lambda x:x['SECUCODE']),A)); list(p.map(wrap(doH,lambda r:r['code']+'.HK'),H))
print(len(os.listdir(C)),time.time()-T0)
