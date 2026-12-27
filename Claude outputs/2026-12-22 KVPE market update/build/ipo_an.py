import sys;sys.path.insert(0,'/home/claude/work')
from ld import *
import statistics as st
PX=json.load(open('/home/claude/ipo/hkpx.json'))
def ak(code,ld):
    p=json.load(open(f'/home/claude/ipo/c2/p_{code}.json'));f=sorted([(a['d'],float(a['f'])) for a in (p['f'] or [])]) or [('1900',1.)]
    fac=lambda d:[b for a,b in f if a<=d][-1]
    k=[(r[0],float(r[2]),float(r[3]),fac(r[0])) for r in p['k'] if r[0]>=ld];return k   # date, raw close, raw high, factor
def hk(code,ld):
    raw={r[0]:r for r in PX[code]['raw'] if r[0]>=ld};q=[r for r in PX[code]['qfq'] if r[0]>=ld]
    return [(r[0],float(raw[r[0]][2]),float(raw[r[0]][3]),float(r[2])/float(raw[r[0]][2])) for r in q if r[0] in raw]
def build():
    import json
    out=[]
    fxd=sorted((str(r[5]),r[6]/M[nz(r[0])]['ip']) for r in H if nz(r[0]) in M and r[6] and M[nz(r[0])]['ip'])
    for r in A:
        d=r[12];ld=f'{d[:4]}-{d[4:6]}-{d[6:]}';k=ak(r[0],ld);F=k[-1][3];ip=r[10]
        out.append(dict(mkt='A',code=r[0],name=r[1],board={'北证':'BSE','创业板':'ChiNext','科创板':'STAR'}.get(r[2],'SSE Main' if r[0].endswith('SH') else 'SZSE Main'),ind=r[7],list=ld,ip=ip,pe=r[11] or None,raise_=r[4]/1000,mcap=ip*r[9]/1000,last=r[5],c18=k[-1][1],adj=F,g=k[-1][1]*F/ip-1,gn=r[5]*F/ip-1,mx=max(h*f for _,_,h,f in k)/ip-1,g0=k[0][1]*k[0][3]/ip-1,reb=r[3]/100))
    for r in H:
        d=str(r[5]);ld=f'{d[:4]}-{d[4:6]}-{d[6:]}';c=nz(r[0]);o=dict(mkt='HK',code=c,name=r[1],board='HK GEM' if r[2]=='创业板' else 'HK Main',ind=r[7] or r[10],list=ld,ip=r[6],pe=r[11],last=r[4],reb=r[3]/100)
        if not r[6]: out.append(o);continue
        if c in PX:
            iph=M[c]['ip'];k=hk(c,ld)
        else:
            q=json.load(open(f'/home/claude/ipo/hk{c[:5]}.json'))['data']['hk'+c[:5]];q=q.get('qfqday') or q['day'];k=[(x[0],float(x[2]),float(x[3]),1.) for x in q if x[0]<='2026-12-18']
            f=[v for a,v in fxd if a<=d][-1];iph=round(r[6]/f,2)
        fx=r[6]/iph;f0=k[0][3];b=iph*f0
        rh=(r[14] or M[c]['raisehk']*100)/1000;o.update(iphk=iph,fx=fx,raisehk=rh,raise_=rh*fx,mcap=r[13]*r[6]/1e9,c18=k[-1][1],adj=1/f0,g=k[-1][1]*k[-1][3]/b-1,gn=r[4]/b-1,mx=max(h*f for _,_,h,f in k)/b-1,g0=k[0][1]*k[0][3]/b-1,d18=k[-1][0]);out.append(o)
    return out
