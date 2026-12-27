import json,statistics as st
from collections import Counter
exec(open('pull.py').read().split("print(len(A),len(H))")[0])
R=json.load(open('rows.json'));P=json.load(open('hkpx.json'));aa=json.load(open('aa.json'))
import re
fx={'01':.8907,'02':.8770,'03':.8786,'04':.8722,'05':.8632,'06':.8659,'07':.8611,'08':.8570,'09':.8550,'10':.8481,'11':.8495,'12':.8495}
for r in R:
    if r['mkt']=='HK':
        if r['note']: r['mcap']=None;continue
        raw=[k for k in P[r['code']]['raw'] if k[0]>=r['list']];q=[k for k in P[r['code']]['qfq'] if k[0]>=r['list']]
        f0=float(raw[0][2])/float(q[0][2]);b=r['ip']/f0
        r.update(c0=float(raw[0][2]),c=float(raw[-1][2]),dl=raw[-1][0],g0=float(raw[0][2])/r['ip']-1,g=float(q[-1][2])/b-1,gl=float(q[-1][2])/float(q[0][2])-1,mx=max(float(k[3]) for k in q)/b-1)
        F=fx[r['list'][5:7]]
        my=r['sh']*r['ip']/1e9 if r['sh'] else None
        lo=[float(x) for x in re.findall(r'[\d.]+',aa[r['code'][:5]][2])]
        if lo and (my is None or not lo[0]*.97<=my<=lo[-1]*1.03): 
            r['mc_src']='AAStocks'; my=lo[-1]
        else: r['mc_src']='offer price x issued shares'
        r['mcap']=my*10*F
        if r['np25'] is not None:
            cv={'人民币':1,'美元':7.0,'港元':F,'港币':F}.get(r['npcur']); r['cvx']=r['npcur']
            r['pe']=r['mcap']*1e8/(r['np25']*cv) if cv and r['np25']>0 else 'N/M'
        else: r['pe']=None
    else:
        m=json.load(open(f"c2/m_{r['code']}.json"));iss=r['raise_']*1e8/r['ip']
        E=sorted(m['eq'],key=lambda e:e['END_DATE'])
        c=[e for e in E if '上市' in str(e['CHANGE_REASON']) or '发行' in str(e['CHANGE_REASON']) or '首发' in str(e['CHANGE_REASON'])]
        near=[e for e in E if abs((__import__('datetime').date.fromisoformat(e['END_DATE'][:10])-__import__('datetime').date.fromisoformat(r['list'])).days)<=20]
        e=(near or c or E)[-1] if not near else max(near,key=lambda e:e['TOTAL_SHARES'])
        r['sh']=float(e['TOTAL_SHARES']);r['shr']=(e['END_DATE'][:10],e['CHANGE_REASON']);r['mcap']=r['sh']*r['ip']/1e8;r['iss_pct']=iss/r['sh']
        if r['pe'] is None: r['pe']='N/M'
json.dump(R,open('final.json','w'),ensure_ascii=False)
if __name__=='__main__':
    a=[r for r in R if r['mkt']=='A']
    print('iss pct odd',[(r['code'],r['name'],round(r['iss_pct'],3),r['shr']) for r in a if not .095<=r['iss_pct']<=.42])
    print('mc AA',[(r['code'],r['name'],round(r['mcap'])) for r in R if r.get('mc_src')=='AAStocks'])
    print('npcur',Counter(r.get('npcur') for r in R if r['mkt']=='HK'))
    S=[r for r in R if r['ip']]
    for nm,s in [('A',[r for r in S if r['mkt']=='A']),('HK',[r for r in S if r['mkt']=='HK'])]+[(b,[r for r in S if r['board']==b]) for b in ['SSE Main','SZSE Main','STAR','ChiNext','BSE']]:
        md=lambda k:round(100*st.median(r[k] for r in s),1)
        pes=[r['pe'] for r in s if isinstance(r['pe'],(int,float))]
        print(nm,len(s),'raise bn',round(sum(r['raise_'] or 0 for r in s)/10,1),'g0',md('g0'),'g',md('g'),'gl',md('gl'),'mx',md('mx'),'below',sum(r['g']<0 for r in s),round(sum(r['g']<0 for r in s)/len(s),2),'medPE',round(st.median(pes),1),len(pes),'medmc bn',round(st.median(r['mcap'] for r in s)/10,1))
    for r in sorted(S,key=lambda r:-(r['raise_'] or 0))[:16]: print(r['code'],r['name'],r['ind'],r.get('en'),r['list'],r['ip'],'pe',r['pe'],'raise',round(r['raise_']/10,2),'mc',round(r['mcap']/10,1),'g',round(100*r['g'],1),'mx',round(100*r['mx'],1),'gl',round(100*r['gl'],1))
    for r in sorted(S,key=lambda r:-r['g'])[:10]+sorted(S,key=lambda r:r['g'])[:6]: print(r['code'],r['name'],r['ind'],r['list'],round(100*r['g']),round(100*r['mx']),round(r['raise_']/10,2))
    q=[r for r in R if r['list']<='2026-09-30'];print('Q1-3',Counter(r['mkt'] for r in q),sum(r['raise_'] or 0 for r in q))
