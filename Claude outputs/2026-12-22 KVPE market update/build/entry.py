import openpyxl
from lxml import etree
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
def entry():
    w=openpyxl.load_workbook('/home/claude/v2/u.xlsx',data_only=True).active
    t=etree.parse('/tmp/ux/xl/externalLinks/externalLink3.xml');nm=[x.get('val') for x in t.findall('.//m:sheetName',ns)]
    C={}
    for sd in t.findall('.//m:sheetData',ns):
        if nm[int(sd.get('sheetId'))]=='Fund Model 20260908':
            for c in sd.iter('{%s}cell'%ns['m']): C[c.get('r')]=c.findtext('m:v',namespaces=ns)
    cl=lambda s:str(s).replace('\xa0',' ').strip()
    M={cl(C[f'E{r}']):(float(C[f'K{r}']),float(C[f'L{r}']),float(C[f'J{r}'])) for r in range(7,46)}
    R={'Box':[0,0,0,[]],'Rich':[0,0,0,[]]}
    for r in range(98,182):
        p=w.cell(r,2).value;n=cl(w.cell(r,3).value)
        if p not in R or n in('Cash','Total'): continue
        L,Q,AC,P=w.cell(r,12).value,w.cell(r,17).value,w.cell(r,29).value,w.cell(r,31).value
        if p=='Box': st,LL,J=M[n];assert abs(LL-L)<1,(n,L,LL)
        else: st=AC*(2 if n=='IETLY' else 1)
        e=L*st*P;R[p][0]+=Q;R[p][1]+=e;R[p][2]+=1;R[p][3].append(round(Q/e,4))
    return R
if __name__=='__main__':
    R=entry()
    for k,v in R.items(): print(k,'paid',round(v[0],3),'entry NAV',round(v[1],3),'n',v[2],'price %',round(100*v[0]/v[1],2),sorted(v[3]))
    t=16/ (R['Box'][0]/R['Box'][1]);print('Box whole-deal entry NAV',round(t,2),'now',35.59,'+ received 1.128')
