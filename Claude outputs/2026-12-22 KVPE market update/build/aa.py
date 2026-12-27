import re,html,urllib.request,json
def txt(u):
    t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read().decode('utf8','ignore')
    t=re.sub(r'<(script|style).*?</\1>','',t,flags=re.S);t=re.sub(r'</t[dh]>','|',t);t=re.sub(r'</tr>','\n',t);return html.unescape(re.sub('<[^>]+>','',t))
D={}
for p in range(1,10):
    t=txt(f'http://www.aastocks.com/en/stocks/market/ipo/listedipo.aspx?s=3&o=0&page={p}');n=0
    for ln in re.sub(r'[ \t\r]+',' ',t).split('\n'): pass
    for m in re.finditer(r'(\d{5})\.HK[^|]*\|\s*(\d{4}/\d\d/\d\d)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|',t):
        g=[x.strip() for x in m.groups()]; D[g[0]]=g[1:];n+=1
    print(p,n,min(v[0] for v in D.values()))
    if min(v[0] for v in D.values())<'2025/12/30':break
json.dump(D,open('aa.json','w'));print(D.get('06800'),D.get('01191'))
R=json.load(open('rows.json'))
f=lambda s:float(s.replace('%','').replace(',','').replace('+','')) if re.match(r'^[+-]?[\d.,]+%?$',s) else None
for r in R:
    if r['mkt']!='HK' or r['note']:continue
    a=D.get(r['code'][:5])
    if not a: print('noAA',r['code'],r['name'],r['list']);continue
    db,acc,mc,op=f(a[9]),f(a[10]),a[2],f(a[4])
    lo=[float(x.replace(',','')) for x in re.findall(r'[\d.,]+',mc)]; my=r['sh']*r['ip']/1e9 if r['sh'] else None
    bad=[]
    if db is None or abs(db-100*r['g0'])>1: bad.append(('debut',db,round(100*r['g0'],1)))
    if acc is None or abs((1+acc/100)/(1+r['g'])-1)>.35: bad.append(('acc',acc,round(100*r['g'],1)))
    if my and lo and not(lo[0]*.93<=my<=lo[-1]*1.07): bad.append(('mcap',mc,round(my,2)))
    if op and abs(op-r['ip'])>.01: bad.append(('op',op,r['ip']))
    if bad: print(r['code'],r['name'],r['list'],bad)
