import copy, hashlib, os, sys, zipfile
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.chart.data import XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_MARKER_STYLE, XL_TICK_LABEL_POSITION, XL_TICK_MARK
from pptx.enum.dml import MSO_THEME_COLOR as T, MSO_LINE
from pptx.dml.color import RGBColor
from pptx.oxml import parse_xml
from pptx.oxml.ns import qn
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
src,out=sys.argv[1:3]; prs=Presentation(src); S=lambda n:prs.slides[n-1]
A='http://schemas.openxmlformats.org/drawingml/2006/main'; P='http://schemas.openxmlformats.org/presentationml/2006/main'
NS=f'xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" xmlns:a="{A}"'
RED,BLUE=T.ACCENT_1,T.ACCENT_2; rgb=RGBColor.from_string
def find(s,name): return [x for x in s.shapes if x.name==name]
# ---- gradients by name (the references use them on bars, banners and arrows)
G={'grad:greyV':(90,[('C4C4C4',0),('8A8A8A',50),('5E5E5E',100)]),'grad:navyV':(90,[('5A6F96',0),('12284C',50),('0A1730',100)]),'grad:red':(0,[('8E1B25',0),('CD2E3A',45),('E0737B',100)]),'grad:redR':(0,[('CD2E3A',0),('8E1B25',100)]),'grad:redL':(0,[('8E1B25',0),('CD2E3A',100)]),'grad:redV':(90,[('E0737B',0),('CD2E3A',40),('8E1B25',100)]),
 'grad:blueR':(0,[('2F6DB5',0),('0047A0',100)]),'grad:blueL':(0,[('0047A0',0),('2F6DB5',100)]),'grad:blueV':(90,[('5C92D0',0),('0047A0',45),('12284C',100)]),'grad:redC':(60,[('E0737B',0),('CD2E3A',45),('8E1B25',100)]),'grad:blueC':(60,[('5C92D0',0),('0047A0',50),('12284C',100)]),
 'grad:greyC':(60,[('B5B5B5',0),('8A8A8A',50),('5E5E5E',100)]),'grad:greyH':(0,[('6A6A6A',0),('A8A8A8',100)]),'grad:redD':(50,[('CD2E3A',0),('8E1B25',100)]),'grad:navy':(90,[('12284C',0),('0A1730',100)]),'grad:pinkred':(0,[('F3A8AE',0),('CD2E3A',60),('8E1B25',100)]),
 'grad:sky':(90,[('8FB0DA',0),('EEF4FB',100)]),'grad:sea':(90,[('1F6FB8',0),('0B3A73',35),('061B3A',100)])}
def gfill(name):
    ang,st=G[name]; return parse_xml(f'<a:gradFill xmlns:a="{A}" rotWithShape="1"><a:gsLst>'+''.join(f'<a:gs pos="{p*1000}"><a:srgbClr val="{c}"/></a:gs>' for c,p in st)+f'</a:gsLst><a:lin ang="{ang*60000}" scaled="0"/></a:gradFill>')
for s in prs.slides:
    for sh in s.shapes:
        if sh.name in G:
            sp=sh._element.spPr; f=sp.find(qn('a:solidFill')); al=f.find('.//'+qn('a:alpha')) if f is not None else None
            g=gfill(sh.name)
            if al is not None:
                for c in g.iter(qn('a:srgbClr')): c.append(copy.deepcopy(al))
            f.addprevious(g); sp.remove(f); sh.name='Gradient '+sh.name.split(':')[1]
for s in prs.slides:
    for sh in find(s,'FADE'):
        sp=sh._element.spPr; f=sp.find(qn('a:solidFill'))
        f.addprevious(parse_xml(f'<a:gradFill xmlns:a="{A}" rotWithShape="1"><a:gsLst>'+''.join(f'<a:gs pos="{q}"><a:srgbClr val="0A1730"><a:alpha val="{al}"/></a:srgbClr></a:gs>' for q,al in ((0,0),(55000,55000),(100000,90000)))+'</a:gsLst><a:lin ang="5400000" scaled="0"/></a:gradFill>')); sp.remove(f); sh.name='Photo fade'
# ---- red title rule with the slanted end (Baincraft, Bain) on the content layout; title anchored middle
lay=[l for l in prs.slide_layouts if l.name.startswith('04')][0]; tr=lay.shapes._spTree
E=914400; w,h=int(12.75*E),int(.085*E)
tr.insert(2,parse_xml(f'<p:sp xmlns:p="{P}" xmlns:a="{A}"><p:nvSpPr><p:cNvPr id="91" name="Title rule"/><p:cNvSpPr/><p:nvPr userDrawn="1"/></p:nvSpPr><p:spPr><a:xfrm><a:off x="0" y="{int(1.15*E)}"/><a:ext cx="{w}" cy="{h}"/></a:xfrm><a:custGeom><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/><a:pathLst><a:path w="{w}" h="{h}"><a:moveTo><a:pt x="0" y="0"/></a:moveTo><a:lnTo><a:pt x="{w}" y="0"/></a:lnTo><a:lnTo><a:pt x="{w-int(.09*E)}" y="{h}"/></a:lnTo><a:lnTo><a:pt x="0" y="{h}"/></a:lnTo><a:close/></a:path></a:pathLst></a:custGeom><a:solidFill><a:schemeClr val="accent1"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr></p:sp>'))
for holder in [lay]+[s for s in prs.slides if s.slide_layout==lay]:
    for ph in holder.placeholders:
        if 'TITLE' in str(ph.placeholder_format.type): ph.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
        elif ph.top and ph.top>Inches(7): ph.width=Inches(11.7)
# ---- template objects
bain=Presentation('/mnt/user-data/uploads/Powerpoint/Templates/Bain-concept-diagrams.pptx')
def swap(s,name,el,fill=None):
    ph=find(s,name)[0]; el=copy.deepcopy(el); ph._element.addprevious(el); box=(ph.left,ph.top,ph.width,ph.height); ph._element.getparent().remove(ph._element); return el,box
def unscheme(el,theme):   # the template's own theme colours become fixed colours
    for c in list(el.iter(qn('a:schemeClr'))):
        v=c.get('val'); n=parse_xml(f'<a:srgbClr xmlns:a="{A}" val="{theme.get(v,"C9C9C9")}"/>')
        for ch in list(c): n.append(ch)
        c.addprevious(n); c.getparent().remove(c)
BT={'bg1':'FFFFFF','tx1':'000000','bg2':'C9C9C9','tx2':'777777','accent1':'C9D9EA','accent2':'9DB6D2','accent3':'E6EEF7','accent4':'7F9CBD','accent5':'B4C8DE','accent6':'5F7FA5'}
s=[q for q in prs.slides if find(q,'BAIN:iceberg')][0]; g=[x for x in bain.slides[78].shapes if x.name=='Group 7'][0]; el,(x,y,w,h)=swap(s,'BAIN:iceberg',g._element)
xf=el.find(qn('p:grpSpPr')).find(qn('a:xfrm')); r=min(w/int(xf.find(qn('a:ext')).get('cx')),h/int(xf.find(qn('a:ext')).get('cy'))); W2=int(int(xf.find(qn('a:ext')).get('cx'))*r); H2=int(int(xf.find(qn('a:ext')).get('cy'))*r)
xf.find(qn('a:off')).set('x',str(int(x+(w-W2)/2))); xf.find(qn('a:off')).set('y',str(int(y+h-H2))); xf.find(qn('a:ext')).set('cx',str(W2)); xf.find(qn('a:ext')).set('cy',str(H2)); unscheme(el,BT); el.find('.//'+qn('p:cNvPr')).set('name','Iceberg (Bain 79)')
# ---- native scatter charts with error bars
def setc(o,c):
    if isinstance(c,str): o.rgb=rgb(c)
    else: o.theme_color=c
def errbars(ser,err,clr):
    n=len(err); pts=''.join(f'<c:pt idx="{i}"><c:v>{e}</c:v></c:pt>' for i,e in enumerate(err) if e)
    lit=f'<c:numLit><c:formatCode>General</c:formatCode><c:ptCount val="{n}"/>{pts}</c:numLit>'
    ser._element.find(qn('c:xVal')).addprevious(parse_xml(f'<c:errBars {NS}><c:errDir val="y"/><c:errBarType val="both"/><c:errValType val="cust"/><c:noEndCap val="0"/><c:plus>{lit}</c:plus><c:minus>{lit}</c:minus><c:spPr><a:ln w="15875"><a:solidFill>{'<a:srgbClr val="'+clr+'"/>' if len(clr)==6 else '<a:schemeClr val="'+clr+'"/>'}</a:solidFill></a:ln></c:spPr></c:errBars>'))
CIR,SQ=XL_MARKER_STYLE.CIRCLE,XL_MARKER_STYLE.SQUARE
def xy(slide,name,series,xr,yr,major,xmaj,ins,xfmt='+0;"−"0;0',yfmt='0;"−"0;0',xl=True,size=9,lw=2.5,smooth=False,grid='D9D9D9',err=True,marker=True,fs=12):
    ph=find(slide,name)[0]; box=(ph.left,ph.top,ph.width,ph.height); cd=XyChartData()
    for nm,pts,_,_ in series:
        q=cd.add_series(nm)
        for p in pts: q.add_data_point(p[0],p[1])
    gf=slide.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,*box,cd); gf.name=name.replace('CHART:','Chart '); ph._element.addprevious(gf._element); ph._element.getparent().remove(ph._element)
    ch=gf.chart; ch.has_legend=False; ch.has_title=False; ch.font.size=Pt(fs); ch.font.name='Arial'
    for (nm,pts,clr,mk),ser in zip(series,ch.plots[0].series):
        ser.smooth=smooth; setc(ser.format.line.color,clr); ser.format.line.width=Pt(lw)
        if marker: ser.marker.style=mk; ser.marker.size=size; ser.marker.format.fill.solid(); setc(ser.marker.format.fill.fore_color,clr); ser.marker.format.line.color.rgb=rgb('FFFFFF'); ser.marker.format.line.width=Pt(1)
        else: ser.marker.style=XL_MARKER_STYLE.NONE
        if err: errbars(ser,[p[2] if len(p)>2 else 0 for p in pts],{RED:'accent1',BLUE:'accent2'}[clr]) if not isinstance(clr,str) else errbars(ser,[p[2] if len(p)>2 else 0 for p in pts],clr)
    va,ca=ch.value_axis,ch.category_axis
    va.minimum_scale,va.maximum_scale=yr; va.major_unit=major; va.has_major_gridlines=True; va.major_gridlines.format.line.color.rgb=rgb(grid); va.major_gridlines.format.line.width=Pt(.75); va.format.line.fill.background()
    va.tick_labels.number_format=yfmt; va.tick_labels.number_format_is_linked=False; va.tick_labels.font.size=Pt(fs); va.major_tick_mark=XL_TICK_MARK.NONE; va.tick_label_position=XL_TICK_LABEL_POSITION.LOW
    ca.minimum_scale,ca.maximum_scale=xr; ca.major_unit=xmaj; ca.has_major_gridlines=False; ca.major_tick_mark=XL_TICK_MARK.NONE; ca.format.line.color.rgb=rgb('1A1A1A'); ca.format.line.width=Pt(1.25)
    ca.tick_label_position=XL_TICK_LABEL_POSITION.LOW if xl else XL_TICK_LABEL_POSITION.NONE; ca.tick_labels.number_format=xfmt; ca.tick_labels.number_format_is_linked=False; ca.tick_labels.font.size=Pt(fs)
    pa=ch._chartSpace.chart.plotArea; lo=pa.find(qn('c:layout'))
    if lo is not None: pa.remove(lo)
    X,Y,WW,HH=ins; pa.insert(0,parse_xml(f'<c:layout {NS}><c:manualLayout><c:layoutTarget val="inner"/><c:xMode val="edge"/><c:yMode val="edge"/><c:x val="{X}"/><c:y val="{Y}"/><c:w val="{WW}"/><c:h val="{HH}"/></c:manualLayout></c:layout>'))
    # transparent chart ground so the tinted zones show through
    cs=ch._chartSpace; sp=cs.find(qn('c:spPr'))
    if sp is None: cs.chart.addnext(parse_xml(f'<c:spPr {NS}><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>'))
    x0,y0,w0,h0=gf.left+gf.width*X,gf.top+gf.height*Y,gf.width*WW,gf.height*HH
    return (lambda v:x0+w0*(v-xr[0])/(xr[1]-xr[0])),(lambda v:y0+h0*(yr[1]-v)/(yr[1]-yr[0])),(x0,y0,w0,h0)
def tx(s,t,x,y,w,h,size=12,bold=False,color=None,align=PP_ALIGN.CENTER,fill=None,hexc=None):
    b=s.shapes.add_textbox(int(x),int(y),int(w),int(h)); f=b.text_frame; f.word_wrap=True; f.margin_left=f.margin_right=f.margin_top=f.margin_bottom=0; f.vertical_anchor=MSO_ANCHOR.MIDDLE
    for i,l in enumerate(t.split('\n')):
        p=f.paragraphs[0] if i==0 else f.add_paragraph(); p.alignment=align; r=p.add_run(); r.text=l; r.font.size=Pt(size); r.font.bold=bold; r.font.name='Arial'
        if color is not None: r.font.color.theme_color=color
        if hexc: r.font.color.rgb=rgb(hexc)
    if fill: b.fill.solid(); b.fill.fore_color.rgb=rgb(fill)
    return b
I=Inches
s=[q for q in prs.slides if find(q,'CHART:fig1')][0]; o=.06
bull=[(1,3.92,2.64),(2,2.62,2.58),(3,-0.14,1.55),(4,-1.27,.99),(5,-1.04,1.0),(6,-.88,1.26),(7,-1.84,1.51),(8,-3.16,1.63)]
inv=[(1,-2.73,2.26),(2,-2.19,2.27),(3,.19,1.39),(4,.65,.98),(5,1.37,.95),(6,1.21,1.34),(7,1.81,1.78),(8,3.42,1.57)]
GY='5F5F5F'
sh=lambda a:a if a<5 else a+.7
B2=[(sh(a)-o,b,c) for a,b,c in bull]; I2=[(sh(a)+o,b,c) for a,b,c in inv]
px,py,(X0,Y0,WW,HH)=xy(s,'CHART:fig1',[('Bullish 2× ETF after declines',B2[:4],RED,CIR),('Bullish 2× ETF after gains',B2[4:],RED,CIR),('Inverse 2× ETF after declines',I2[:4],GY,SQ),('Inverse 2× ETF after gains',I2[4:],GY,SQ)],(0.5,9.2),(-6,8),2,1,(.045,.03,.945,.81),xl=False,size=11,lw=3,grid='E6E6E6',fs=16)
for i,l in enumerate(['4+','3','2','1','1','2','3','4+']): tx(s,l,px(sh(i+1))-I(.6),Y0+HH+I(.04),I(1.2),I(.3),16,True)
for a,b,t in ((1,4,'Consecutive down days'),(5.7,8.7,'Consecutive up days')): tx(s,t,px(a),Y0+HH+I(.33),px(b)-px(a),I(.3),16,hexc='5F5F5F')
ln0=s.shapes.add_connector(1,int(px(4.85)),int(Y0),int(px(4.85)),int(Y0+HH+I(.6))); ln0.line.color.rgb=rgb('A6A6A6'); ln0.line.width=Pt(1.25); ln0.line.dash_style=MSO_LINE.DASH
for v,xx,yy,dx,up,c in (('+3.92%',1-o,3.92,.62,1,None),('−2.73%',1+o,-2.73,.64,0,1),('−3.16%',8.7-o,-3.16,-.62,0,None),('+3.42%',8.7+o,3.42,-.64,1,1)): tx(s,v,px(xx)+I(dx)-I(.55),py(yy)-I(.36 if up else -.04),I(1.1),I(.34),20,True,RED if c is None else None,hexc=GY if c else None)
tx(s,'Bullish 2× ETF',px(1.12),py(7.4),I(2.2),I(.36),18,True,RED,PP_ALIGN.LEFT); tx(s,'Inverse 2× ETF',px(6.2),py(5.2),I(2.2),I(.36),18,True,None,PP_ALIGN.LEFT,hexc=GY)
s=[q for q in prs.slides if find(q,'CHART:fig2a')][0]
ca=[(-2.35,24.26,3.9),(-1.74,20.26,2.92),(-1.23,15.08,1.64),(-.71,11.12,1.37),(-.24,3.35,.9),(.23,-4.6,.9),(.71,-10.6,1.22),(1.23,-17.55,2.2),(1.7,-17.74,3.25)]
va=[(-5.42,11.54,1.93),(-2.41,12.72,2.54),(-1.74,12.72,2.64),(-1.23,10.98,1.7),(-.75,6.74,1.23),(-.25,2.69,0),(.23,-3.71,0),(.73,-7.57,1.23),(1.23,-11.53,1.65),(1.72,-12.14,2.26),(2.36,-9.83,2.12),(5.25,-9.13,1.79)]
cb=[(-3.88,25.86,4.66),(-2.45,21.71,3.06),(-1.7,16.2,2.6),(-1.23,15.55,1.64),(-.75,9.24,1.27),(-.23,2.5,.85),(.25,-3.6,1.1),(.74,-9.3,1.2),(1.22,-14.77,1.65),(1.72,-17.69,2.6),(2.34,-19.77,3.77)]
vb=[(-2.33,16.49,2.83),(-1.72,12.96,2.6),(-1.24,13.14,1.8),(-.73,8.53,1.1),(-.24,3.16,0),(.23,-3.99,0),(.73,-9.36,0),(1.22,-12.47,1.5),(1.73,-15.08,3.1),(2.26,-10.07,3.57)]
for nm,a,b,xr,xm in (('CHART:fig2a',ca,va,(-6,6),2),('CHART:fig2b',cb,vb,(-4.5,4.5),1.5)):
    px,py,_=xy(s,nm,sorted([('Volatile',b,'12284C',SQ),('Calm',a,'E8730C',CIR)],key=lambda q:-len(q[1])),xr,(-30,31),10,xm,(.085,.02,.895,.89),xfmt='+0;"−"0;0' if xm==2 else '+0.0;"−"0.0;0',yfmt='+0;"−"0;0',size=9,lw=3,fs=16)
    x1=px(xr[1]*.07); w1=px(xr[1])-x1
    pl,v1,v2=('Change per 1% fall','+12.9 pp','+8.3 pp') if xm==2 else ('Change per fall of one\nstandard deviation','+12.9 pp','+12.3 pp')
    tx(s,pl,x1,py(30.5),w1,I(.5),15,True,None,PP_ALIGN.LEFT,fill='FFFFFF',hexc='1A1A1A')
    for k,(nm2,v,c) in enumerate((('Calm',v1,'C65A00'),('Volatile',v2,'12284C'))):
        yy=py(30.5)+I(.52+k*.44); tx(s,nm2,x1,yy,I(1.1),I(.42),18,True,None,PP_ALIGN.LEFT,fill='FFFFFF',hexc=c); tx(s,v,x1+I(1.1),yy,w1-I(1.1),I(.42),22,True,None,PP_ALIGN.LEFT,fill='FFFFFF',hexc=c)
from pptx.enum.chart import XL_LABEL_POSITION
def lab(pt,t,size,col,pos):
    d=pt.data_label; tf=d.text_frame; tf.text=t
    for k,pp in enumerate(tf.paragraphs):
        for r in pp.runs: r.font.size=Pt(size if k==0 else 12); r.font.bold=k==0; r.font.name='Arial'; r.font.color.rgb=rgb(col)
    d.position=pos
def plot(sh,X,Y,WW,HH):
    pa=sh.chart._chartSpace.chart.plotArea; lo=pa.find(qn('c:layout'))
    if lo is not None: pa.remove(lo)
    pa.insert(0,parse_xml(f'<c:layout {NS}><c:manualLayout><c:layoutTarget val="inner"/><c:xMode val="edge"/><c:yMode val="edge"/><c:x val="{X}"/><c:y val="{Y}"/><c:w val="{WW}"/><c:h val="{HH}"/></c:manualLayout></c:layout>'))
    return sh.left+sh.width*X,sh.top+sh.height*Y,sh.width*WW,sh.height*HH
def ln(s,x1,y1,x2,y2,c='7F7F7F',w=1,dash=MSO_LINE.ROUND_DOT):
    k=s.shapes.add_connector(1,int(x1),int(y1),int(x2),int(y2)); k.line.color.rgb=rgb(c); k.line.width=Pt(w); k.line.dash_style=dash
for s in prs.slides:
    for sh in list(s.shapes):
        if not sh.has_chart: continue
        se=list(sh.chart.plots[0].series); nm=se[0].name
        if nm in('W1 base','W2 base'):
            se[0].format.fill.background(); v,t=(([.95,.79,.14],['','t = 3.40','t = 0.57']) if nm=='W1 base' else ([.54,.48,.33],['','t = 2.38','t = 1.66'])); mx=1.1 if nm=='W1 base' else .62
            sh.chart.value_axis.maximum_scale=mx
            x0,y0,w,h=plot(sh,.01,.04,.98,.70); cx=lambda i:x0+w*(i+.5)/5; yy=lambda q:y0+h*(1-q/mx); bw=w/5/1.75
            for i,q in zip((0,2,4),v):
                tx(s,f'+{q:.2f}',cx(i)-I(.6),yy(q)-I(.29),I(1.2),I(.27),14,True,RED if nm=='W1 base' else None,hexc=None if nm=='W1 base' else '5F5F5F')
                tt=t[i//2]
                if tt and q>.3: tx(s,tt,cx(i)-I(.5),yy(q)+I(.05),I(1),I(.25),12,hexc='FFFFFF')
                elif tt: tx(s,tt,cx(i)-I(.5),yy(q)-I(.52),I(1),I(.25),12)
            for i,(a,b) in zip((1,3),((v[0],v[1]),(v[1],v[2]))):
                tx(s,f'−{a-b:.2f}',cx(i)-I(.5),yy(a)-I(.29),I(1),I(.27),13,True,hexc='5F5F5F')
                ln(s,cx(i-1)+bw/2,yy(a),cx(i)-bw/2,yy(a)); ln(s,cx(i)+bw/2,yy(b),cx(i+1)-bw/2,yy(b))
        if nm=='Unleveraged (1×)' and len(se)==2:
            for k,(t,c) in enumerate((('91','5F5F5F'),('64','CD2E3A'))): lab(se[k].points[2],t,13,c,XL_LABEL_POSITION.RIGHT)
            lab(se[0].points[1],'130',12,'5F5F5F',XL_LABEL_POSITION.BELOW); lab(se[1].points[1],'160',12,'CD2E3A',XL_LABEL_POSITION.ABOVE); lab(se[0].points[0],'100',12,'1A1A1A',XL_LABEL_POSITION.ABOVE)
        if nm=='Down days':
            x0,y0,w,h=plot(sh,.02,.02,.96,.87); cx=lambda i:x0+w*(i+.5)/2; yy=lambda q:y0+h*(1-q/100); bw=w/2/1.45
            for i,(a,d,u) in enumerate(((50,'Down days\n50%','Up days\n50%'),(93.5,'Down days\n93.5%','Up days 6.5%'))):
                for txt,mid,c,hh in ((d,a/2,'FFFFFF',1.0),(u,(100+a)/2,'1A1A1A',.9 if i==0 else .3)):
                    b=tx(s,txt,cx(i)-bw/2,yy(mid)-I(hh/2),bw,I(hh),20 if '\n' in txt else 16,True,hexc=c)
                    if '\n' in txt: b.text_frame.paragraphs[1].runs[0].font.size=Pt(32)
        if nm=='Five-day count': plot(sh,.34,.03,.65,.94)
        if nm=='All trading days':
            for k,c in enumerate(('5F5F5F','5F5F5F','CD2E3A','CD2E3A')): pf=se[1].points[k].format.fill; pf.solid(); pf.fore_color.rgb=rgb(c)
# ---- live slides: 28 pt titles with room for two lines, larger page numbers
for k,s in enumerate(prs.slides,1):
    if 2<=k<=13:
        t=[x for x in s.placeholders if 'TITLE' in str(x.placeholder_format.type)][0]; t.left,t.top,t.width,t.height=I(.45),I(.08),I(12.43),I(1.04)
        for pp in t.text_frame.paragraphs:
            for r_ in pp.runs: r_.font.size=Pt(28)
    if k in (23,24): s._element.set('show','0')
# hanging indents in the reference list
for sh in prs.slides[20].shapes:
    if sh.has_text_frame and len(sh.text_frame.paragraphs)>4:
        for pp in sh.text_frame.paragraphs: q=pp._p.get_or_add_pPr(); q.set('marL','274320'); q.set('indent','-274320')
# ---- one click reveals: everything right of x (or a named set) becomes one group that appears on a click
def reveal(n,test):
    s=prs.slides[n-1]; els=[x for x in s.shapes if not x.is_placeholder and test(x)]; assert els,n
    l=min(x.left for x in els); t=min(x.top for x in els); w=max(x.left+x.width for x in els)-l; h=max(x.top+x.height for x in els)-t
    gid=max(int(e.get('id')) for e in s._element.iter(qn('p:cNvPr')))+1
    g=parse_xml(f'<p:grpSp xmlns:p="{P}" xmlns:a="{A}"><p:nvGrpSpPr><p:cNvPr id="{gid}" name="Appears on click"/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="{l}" y="{t}"/><a:ext cx="{w}" cy="{h}"/><a:chOff x="{l}" y="{t}"/><a:chExt cx="{w}" cy="{h}"/></a:xfrm></p:grpSpPr></p:grpSp>')
    els[-1]._element.addnext(g)
    for x in els: g.append(x._element)
    c0='<p:stCondLst><p:cond delay="0"/></p:stCondLst>'
    tm=parse_xml(f'<p:timing xmlns:p="{P}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst><p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="4" fill="hold">{c0}<p:childTnLst><p:par><p:cTn id="5" presetID="1" presetClass="entr" presetSubtype="0" fill="hold" nodeType="clickEffect">{c0}<p:childTnLst><p:set><p:cBhvr><p:cTn id="6" dur="1" fill="hold">{c0}</p:cTn><p:tgtEl><p:spTgt spid="{gid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>')
    e=s._element; ref=e.find(qn('p:transition')); ref=ref if ref is not None else e.find(qn('p:clrMapOvr')); (ref if ref is not None else e.cSld).addnext(tm)
foot=lambda x:x.top>=I(6.95)
reveal(7,lambda x:x.left>=I(6.2) and not foot(x)); reveal(8,lambda x:x.left>=I(7.4) and not foot(x)); reveal(11,lambda x:(x.left>=I(6.6) and x.top<I(5.1)) or x.name.startswith('REV') or (I(5.1)<x.top<I(6.9)))
# ---- housekeeping: one copy per picture, curly apostrophes, quoted minus in formats, no empty placeholders
seen={}
for s in prs.slides:
    for r in s.part.rels.values():
        if 'image' in r.reltype and not r.is_external:
            k=hashlib.sha1(r._target.blob).hexdigest(); r._target=seen.setdefault(k,r._target)
for s in prs.slides:
    roots=[s._element]+([s.notes_slide._element] if s.has_notes_slide else [])
    for rt in roots:
        for t in rt.iter(qn('a:t')):
            if t.text: t.text=t.text.replace("'",'’')
    for sh in list(s.placeholders):
        if sh.has_text_frame and not sh.text_frame.text.strip(): sh._element.getparent().remove(sh._element)
for sl in prs.slides:
    for sh in list(sl.shapes):
        if sh.has_text_frame and not sh.text_frame.text.strip() and sh.name.startswith('Text'): sh._element.getparent().remove(sh._element)
prs.core_properties.title='Buying the Dip, Shorting the Rally'; prs.core_properties.author=''
for l in prs.slide_layouts:
    for sh in l.placeholders:
        if sh.placeholder_format.type==13: sh.left,sh.top,sh.width,sh.height=I(12.08),I(7.14),I(.8),I(.28)
for k,s in enumerate(prs.slides,1):
    for sh in list(s.placeholders):
        if sh.placeholder_format.type==13:
            if k in (1,15,23,24): sh._element.getparent().remove(sh._element)
            else: sh.left,sh.top,sh.width,sh.height=I(12.08),I(7.14),I(.8),I(.28)
for s in prs.slides:   # unique shape ids
    el=list(s._element.iter(qn('p:cNvPr'))); top=max(int(e.get('id')) for e in el); seen_id=set()
    for e in el:
        if e.get('id') in seen_id: top+=1; e.set('id',str(top))
        seen_id.add(e.get('id'))
prs.save(out); tmp=out+'.tmp'
with zipfile.ZipFile(out) as zi, zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as zo:
    used=b' '.join(zi.read(n) for n in zi.namelist() if n.endswith('.rels'))
    for it in zi.infolist():
        if '/media/' in it.filename and os.path.basename(it.filename).encode() not in used: continue
        d=zi.read(it.filename)
        if it.filename.startswith('ppt/slides/slide'): d=d.replace(b'typeface="Verdana" pitchFamily="34" charset="0"',b'typeface="Arial"')
        if it.filename=='[Content_Types].xml' and b'Extension="jpg"' not in d: i=d.index(b'<Default'); d=d[:i]+b'<Default Extension="jpg" ContentType="image/jpeg"/>'+d[i:]
        zo.writestr(it.filename,d)
os.replace(tmp,out)
