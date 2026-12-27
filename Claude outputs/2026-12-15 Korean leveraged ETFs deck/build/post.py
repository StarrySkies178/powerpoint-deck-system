import copy, json, sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.chart.data import XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_MARKER_STYLE, XL_TICK_LABEL_POSITION, XL_TICK_MARK, XL_LABEL_POSITION
from pptx.enum.dml import MSO_THEME_COLOR as T, MSO_LINE
from pptx.dml.color import RGBColor
from pptx.oxml import parse_xml
from pptx.oxml.ns import qn
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
src,out=sys.argv[1:3]; prs=Presentation(src)
NS='xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
NAVY,AMB,MID=T.ACCENT_2,T.ACCENT_3,T.ACCENT_4
# 1 footer rule on the content layout (E-Cluster has it on every slide)
lay=[l for l in prs.slide_layouts if l.name.startswith('04')][0]
tree=lay.shapes._spTree
tree.append(parse_xml(f'<p:cxnSp xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><p:nvCxnSpPr><p:cNvPr id="90" name="Footer rule"/><p:cNvCxnSpPr/><p:nvPr userDrawn="1"/></p:nvCxnSpPr><p:spPr><a:xfrm><a:off x="0" y="{Inches(7.14)}"/><a:ext cx="{prs.slide_width}" cy="0"/></a:xfrm><a:prstGeom prst="line"><a:avLst/></a:prstGeom><a:ln w="12700"><a:solidFill><a:schemeClr val="accent2"/></a:solidFill></a:ln></p:spPr></p:cxnSp>'))
# 2 one copy of the cover photo
s1,s3=prs.slides[0],prs.slides[2]
pic=lambda s:[sh for sh in s.shapes if sh.shape_type==13][0]
r1=s1.part.rels[pic(s1)._element.blip_rId]; r3=s3.part.rels[pic(s3)._element.blip_rId]; r3._target=r1._target
def errbars(ser,err,clr):
    n=len(err); pts=''.join(f'<c:pt idx="{i}"><c:v>{e}</c:v></c:pt>' for i,e in enumerate(err) if e)
    lit=f'<c:numLit><c:formatCode>General</c:formatCode><c:ptCount val="{n}"/>{pts}</c:numLit>'
    x=parse_xml(f'<c:errBars {NS}><c:errDir val="y"/><c:errBarType val="both"/><c:errValType val="cust"/><c:noEndCap val="0"/><c:plus>{lit}</c:plus><c:minus>{lit}</c:minus><c:spPr><a:ln w="15875"><a:solidFill><a:schemeClr val="{clr}"/></a:solidFill></a:ln></c:spPr></c:errBars>')
    ser._element.find(qn('c:xVal')).addprevious(x)
def xy(slide,name,series,xr,yr,major,xmaj,xfmt=None,xlabels=False,yfmt='0;−0;0',inset=None):
    ph=[s for s in slide.shapes if s.name==name][0]; box=(ph.left,ph.top,ph.width,ph.height)
    cd=XyChartData()
    for nm,pts,_,_ in series:
        q=cd.add_series(nm)
        for p in pts: q.add_data_point(p[0],p[1])
    gf=slide.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,*box,cd); gf.name=name.replace('CHART:','')
    ph._element.addprevious(gf._element); ph._element.getparent().remove(ph._element)
    ch=gf.chart; ch.has_legend=False; ch.has_title=False; ch.font.size=Pt(12); ch.font.name='Arial'
    for (nm,pts,clr,mk),ser in zip(series,ch.plots[0].series):
        ser.smooth=False; ser.format.line.color.theme_color=clr; ser.format.line.width=Pt(2.5)
        ser.marker.style=mk; ser.marker.size=9; ser.marker.format.fill.solid(); ser.marker.format.line.color.theme_color=clr; ser.marker.format.line.width=Pt(1.75)
        ser.marker.format.fill.fore_color.theme_color=clr
        if mk==XL_MARKER_STYLE.SQUARE: ser.format.line.dash_style=MSO_LINE.DASH
        errbars(ser,[p[2] if len(p)>2 else 0 for p in pts],{NAVY:'accent2',AMB:'accent3',MID:'accent4'}[clr])
    va,ca=ch.value_axis,ch.category_axis
    va.minimum_scale,va.maximum_scale=yr; va.major_unit=major; va.has_major_gridlines=True; va.major_gridlines.format.line.color.rgb=RGBColor(0xD9,0xD9,0xD9); va.major_gridlines.format.line.width=Pt(0.75)
    va.format.line.fill.background(); va.tick_labels.number_format=yfmt; va.tick_labels.number_format_is_linked=False; va.tick_labels.font.size=Pt(12); va.major_tick_mark=XL_TICK_MARK.NONE
    ca.minimum_scale,ca.maximum_scale=xr; ca.major_unit=xmaj; ca.has_major_gridlines=False; ca.major_tick_mark=XL_TICK_MARK.NONE
    ca.format.line.color.rgb=RGBColor(0,0,0); ca.format.line.width=Pt(1.25)
    ca.tick_label_position=XL_TICK_LABEL_POSITION.LOW if not xlabels else XL_TICK_LABEL_POSITION.NONE
    va.tick_label_position=XL_TICK_LABEL_POSITION.LOW
    if xfmt: ca.tick_labels.number_format=xfmt; ca.tick_labels.number_format_is_linked=False
    ca.tick_labels.font.size=Pt(12)
    # fixed plot area so drawn labels line up with the points
    if inset:
        pa=ch._chartSpace.chart.plotArea; lo=pa.find(qn('c:layout'))
        if lo is not None: pa.remove(lo)
        x,y,w,h=inset
        pa.insert(0,parse_xml(f'<c:layout {NS}><c:manualLayout><c:layoutTarget val="inner"/><c:xMode val="edge"/><c:yMode val="edge"/><c:x val="{x}"/><c:y val="{y}"/><c:w val="{w}"/><c:h val="{h}"/></c:manualLayout></c:layout>'))
    return gf,ch
def tx(slide,t,x,y,w,h,size=12,bold=False,color=None,align=PP_ALIGN.CENTER,name=None):
    b=slide.shapes.add_textbox(Emu(int(x)),Emu(int(y)),Emu(int(w)),Emu(int(h))); f=b.text_frame; f.word_wrap=True
    f.margin_left=f.margin_right=f.margin_top=f.margin_bottom=0; f.vertical_anchor=MSO_ANCHOR.MIDDLE
    for i,l in enumerate(t.split('\n')):
        p=f.paragraphs[0] if i==0 else f.add_paragraph(); p.alignment=align; r=p.add_run(); r.text=l; r.font.size=Pt(size); r.font.bold=bold; r.font.name='Arial'
        if color is not None: r.font.color.theme_color=color
    if name: b.name=name
    return b
CIR,SQ=XL_MARKER_STYLE.CIRCLE,XL_MARKER_STYLE.SQUARE
# 3 Figure 1
s=prs.slides[6]; o=0.06
bull=[(1,3.92,2.64),(2,2.62,2.58),(3,-0.14,1.55),(4,-1.27,.99),(5,-1.04,1.0),(6,-.88,1.26),(7,-1.84,1.51),(8,-3.16,1.63)]
inv=[(1,-2.73,2.26),(2,-2.19,2.27),(3,.19,1.39),(4,.65,.98),(5,1.37,.95),(6,1.21,1.34),(7,1.81,1.78),(8,3.42,1.57)]
ins=(0.06,0.10,0.92,0.74)
gf,_=xy(s,'CHART:fig1',[('Bullish 2× ETF',[(x-o,y,e) for x,y,e in bull],NAVY,CIR),('Inverse 2× ETF',[(x+o,y,e) for x,y,e in inv],AMB,SQ)],(0.5,8.5),(-6,8),2,1,xlabels=True,inset=ins)
X0,Y0,WW,HH=gf.left+gf.width*ins[0],gf.top+gf.height*ins[1],gf.width*ins[2],gf.height*ins[3]
px=lambda v:X0+WW*(v-.5)/8; py=lambda v:Y0+HH*(8-v)/14
for i,l in enumerate(['−4\nor more','−3','−2','−1','+1','+2','+3','+4\nor more']): tx(s,l,px(i+1)-Inches(.5),Y0+HH+Inches(.05),Inches(1),Inches(.42 if '\n' in l else .22),12)
tx(s,'Days in a row the market fell (−) or rose (+) before the trading day',X0,Y0+HH+Inches(.48),WW,Inches(.24),12)
c=s.shapes.add_connector(1,int(px(4.5)),int(Y0),int(px(4.5)),int(Y0+HH)); c.line.color.rgb=RGBColor(0x7E,0x7E,0x7E); c.line.width=Pt(1); c.line.dash_style=MSO_LINE.DASH
for t,a,b in (('After falls',.6,4.4),('After rises',4.6,8.4)): tx(s,t,px(a),Y0-Inches(.36),px(b)-px(a),Inches(.28),13,True,T.ACCENT_1)
for t,x,y,dx in (('+3.92',1-o,3.92,.42),('−2.73',1+o,-2.73,.44),('−3.16',8-o,-3.16,-.4),('+3.42',8+o,3.42,-.44)): tx(s,t,px(x)+Inches(dx)-Inches(.3),py(y)-Inches(.28 if t not in('−2.73','−3.16') else -.05),Inches(.6),Inches(.24),13,True,T.ACCENT_2)
tx(s,'Bullish 2× ETF',px(1.12),py(7.45),Inches(1.4),Inches(.26),13,True,T.ACCENT_2,PP_ALIGN.LEFT); 
tx(s,'Inverse 2× ETF',px(5.35),py(3.75),Inches(1.4),Inches(.26),13,True,T.TEXT_1,PP_ALIGN.LEFT)
# 4 Figure 2
s=prs.slides[8]
ca=[(-2.35,24.26,3.9),(-1.74,20.26,2.92),(-1.23,15.08,1.64),(-.71,11.12,1.37),(-.24,3.35,.9),(.23,-4.6,.9),(.71,-10.6,1.22),(1.23,-17.55,2.2),(1.7,-17.74,3.25)]
va=[(-5.42,11.54,1.93),(-2.41,12.72,2.54),(-1.74,12.72,2.64),(-1.23,10.98,1.7),(-.75,6.74,1.23),(-.25,2.69,0),(.23,-3.71,0),(.73,-7.57,1.23),(1.23,-11.53,1.65),(1.72,-12.14,2.26),(2.36,-9.83,2.12),(5.25,-9.13,1.79)]
cb=[(-3.88,25.86,4.66),(-2.45,21.71,3.06),(-1.7,16.2,2.6),(-1.23,15.55,1.64),(-.75,9.24,1.27),(-.23,2.5,.85),(.25,-3.6,1.1),(.74,-9.3,1.2),(1.22,-14.77,1.65),(1.72,-17.69,2.6),(2.34,-19.77,3.77)]
vb=[(-2.33,16.49,2.83),(-1.72,12.96,2.6),(-1.24,13.14,1.8),(-.73,8.53,1.1),(-.24,3.16,0),(.23,-3.99,0),(.73,-9.36,0),(1.22,-12.47,1.5),(1.73,-15.08,3.1),(2.26,-10.07,3.57)]
for nm,a,b,xr in (('CHART:fig2a',ca,va,(-6,6)),('CHART:fig2b',cb,vb,(-4.5,4.5))):
    xy(s,nm,sorted([('Volatile periods',b,MID,SQ),('Calm periods',a,NAVY,CIR)],key=lambda q:-len(q[1])),xr,(-30,31),10,2 if xr[0]==-6 else 1.5,xfmt='+0.#;−0.#;0' if 0 else ('+0;−0;0' if xr[0]==-6 else '+0.0;−0.0;0'),inset=(.085,.03,.9,.86))
# 5 slide 13 labels on the two 100% columns
s=prs.slides[12]
for sh in s.shapes:
    if sh.has_chart:
        for ser,vals,col in zip(sh.chart.plots[0].series,(('44 down days','93.5%'),('44 up days',None)),(T.BACKGROUND_1,T.TEXT_1)):
            for i,v in enumerate(vals):
                if v is None: continue
                d=ser.points[i].data_label; tf=d.text_frame; tf.text=v; f=tf.paragraphs[0].runs[0].font; f.size=Pt(16 if i else 12); f.bold=True; f.name='Arial'; f.color.theme_color=col; d.position=XL_LABEL_POSITION.CENTER
# 6 title centred in its band, wider source line, darker breadcrumb arrows
for holder in [lay]+list(prs.slides):
    for sh in holder.placeholders:
        t=sh.placeholder_format.type
        if 'TITLE' in str(t) and sh.has_text_frame and (holder is lay or holder.slide_layout==lay): sh.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
        if holder is lay and 'TITLE' not in str(t) and sh.top>Inches(7): sh.width=Inches(11.9)
for s in prs.slides:
    for sh in s.placeholders:
        if sh.top and sh.top>Inches(7) and sh.width>Inches(5): sh.width=Inches(11.9)
    for sh in s.shapes:
        if sh.has_text_frame and not sh.is_placeholder and sh.top<Inches(.2):
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    if r.text.strip()=='\u2192': r.font.color.rgb=RGBColor(0x7E,0x7E,0x7E)
for s in prs.slides:
    for t in s._element.iter(qn('a:t')):
        if t.text: t.text=t.text.replace("'",'\u2019')
    if s.has_notes_slide:
        for t in s.notes_slide._element.iter(qn('a:t')):
            if t.text: t.text=t.text.replace("'",'\u2019')
for part in {r._target for s in prs.slides for r in s.part.rels.values() if 'chart' in r.reltype}:
    for el in part._element.iter():
        if el.tag==qn('c:numFmt') and '\u2212' in el.get('formatCode'): el.set('formatCode',el.get('formatCode').replace('"\u2212"','\u2212').replace('\u2212','"\u2212"'))
for s in prs.slides:
    for sh in list(s.placeholders):
        if sh.has_text_frame and not sh.text_frame.text.strip(): sh._element.getparent().remove(sh._element)
prs.core_properties.title='Buying the Dip, Shorting the Rally'; prs.core_properties.author=''; prs.core_properties.subject='Retail Trading and Market Timing in Korean Leveraged ETFs'
prs.save(out)

import zipfile, shutil, os
tmp=out+'.tmp'
with zipfile.ZipFile(out) as zi, zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as zo:
    for it in zi.infolist():
        d=zi.read(it.filename)
        if it.filename=='[Content_Types].xml' and b'Extension="jpg"' not in d:
            i=d.index(b'<Default'); d=d[:i]+b'<Default Extension="jpg" ContentType="image/jpeg"/>'+d[i:]
        zo.writestr(it.filename,d)
os.replace(tmp,out)
