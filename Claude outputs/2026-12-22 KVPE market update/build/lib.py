import copy
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE as T, XL_LEGEND_POSITION as LP, XL_LABEL_POSITION as DL
from pptx.enum.text import PP_ALIGN as AL, MSO_ANCHOR as AN
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn
from lxml import etree
from pptx.oxml import parse_xml
NAVY='1F3864';HEAD='153D63';MID='8FAADC';PALE='E3ECF8';GREY='BFBFBF';TXT='262626';SUB='595959';RED='800000';LBL='D9E2F0'
F='Arial'
C=RGBColor.from_string
def rr(r,sz,b=False,col=TXT):
    r.font.size=Pt(sz);r.font.bold=b;r.font.color.rgb=C(col);r.font.name=F
    rp=r._r.get_or_add_rPr()
    for t in('a:ea',):
        e=rp.find(qn(t))
        if e is None:
            e=etree.SubElement(rp,qn(t))
            lat=rp.find(qn('a:latin'));lat.addnext(e)
        e.set('typeface','Microsoft YaHei')
def rich(p,s,sz,col=TXT,b=False,hl=NAVY):
    for i,t in enumerate(s.split('**')):
        if t: r=p.add_run();r.text=t;rr(r,sz,b or i%2==1,hl if i%2 else col)
def text(s,x,y,w,h,t,sz=11,b=False,col=TXT,al=AL.LEFT,an=AN.TOP,name=None,m=0):
    tb=s.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(h));tf=tb.text_frame;tf.word_wrap=True;tf.vertical_anchor=an
    tf.margin_left=tf.margin_right=Pt(m);tf.margin_top=tf.margin_bottom=0
    for i,l in enumerate(t if isinstance(t,list) else [t]):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph();p.alignment=al;rich(p,l,sz,col,b)
    if name: tb.name=name
    return tb
def noshadow(sh):
    for e in sh._element.iter(qn('a:effectRef')): e.set('idx','0')
def head(s,x,y,w,t,unit=None):
    text(s,x,y,w,17,t,13,True,NAVY,name='Panel head')
    c=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Pt(x),Pt(y+18.5),Pt(x+w),Pt(y+18.5));c.line.color.rgb=C(GREY);c.line.width=Pt(.75);noshadow(c)
    if unit: text(s,x,y+21,w,13,unit,10,False,SUB,name='Unit')
def read(s,x,y,w,h,items,sz=11):
    b=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Pt(x),Pt(y),Pt(w),Pt(h));b.fill.solid();b.fill.fore_color.rgb=C(PALE);b.line.fill.background();b.shadow.inherit=False;b.name='Reading';noshadow(b)
    tf=b.text_frame;tf.word_wrap=True;tf.vertical_anchor=AN.MIDDLE
    tf.margin_left=tf.margin_right=Pt(8);tf.margin_top=tf.margin_bottom=Pt(3)
    for i,l in enumerate(items):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph();p.alignment=AL.LEFT
        if len(items)>1:
            pp=p._p.get_or_add_pPr();pp.set('marL','127000');pp.set('indent','-127000')
            bf=etree.SubElement(pp,qn('a:buFont'));bf.set('typeface','Arial');bc=etree.SubElement(pp,qn('a:buChar'));bc.set('char','•')
            if i: p.space_before=Pt(3)
        rich(p,l,sz)
def cellborder(c,sides,col='7F7F7F',w=.75):
    tp=c._tc.get_or_add_tcPr()
    for t in('a:lnL','a:lnR','a:lnT','a:lnB'):
        for e in tp.findall(qn(t)): tp.remove(e)
    pos=0
    for t in('L','R','T','B'):
        ln=etree.Element(qn('a:ln'+t))
        if t in sides:
            ln.set('w',str(int(w*12700)));f=etree.SubElement(ln,qn('a:solidFill'));etree.SubElement(f,qn('a:srgbClr')).set('val',col)
        else: ln.set('w','0');etree.SubElement(ln,qn('a:noFill'))
        tp.insert(pos,ln);pos+=1
def table(s,x,y,cw,rh,rows,sz=10.5,hdr=True,al=None,bold0=True,bl=(),labels=False,merge=(),name='Table',hh=None):
    n,m=len(rows),len(cw)
    g=s.shapes.add_table(n,m,Pt(x),Pt(y),Pt(sum(cw)),Pt((hh or rh)+rh*(n-1)));g.name=name;t=g.table
    pr=t._tbl.tblPr
    for k in('firstRow','bandRow'): pr.set(k,'0')
    sid=pr.find(qn('a:tableStyleId'))
    if sid is not None: sid.text='{2D5ABB26-0587-4C30-8999-92F81FD0307C}'
    for i,w in enumerate(cw): t.columns[i].width=Pt(w)
    for i,r in enumerate(rows):
        t.rows[i].height=Pt(hh if (i==0 and hh) else rh)
        for j in range(m):
            v=r[j] if j<len(r) else '';c=t.cell(i,j);c.vertical_anchor=AN.MIDDLE
            c.margin_left=c.margin_right=Pt(4);c.margin_top=c.margin_bottom=Pt(1)
            alg=(al[j] if al else (AL.LEFT if j==0 else AL.CENTER));parts=str(v).split('\n');p=c.text_frame.paragraphs[0];p.alignment=alg
            for extra in parts[1:]: c.text_frame.add_paragraph().alignment=alg
            if hdr and i==0:
                for q,tx in zip(c.text_frame.paragraphs,parts): rich(q,tx,sz,'FFFFFF',True)
                c.fill.solid();c.fill.fore_color.rgb=C(HEAD);cellborder(c,'LR','FFFFFF',.5)
            else:
                lab=labels and j==0
                [rich(q,tx,sz,NAVY if lab else TXT,(bold0 and j==0) or i in bl) for q,tx in zip(c.text_frame.paragraphs,parts)]
                if lab: c.fill.solid();c.fill.fore_color.rgb=C(PALE)
                else: c.fill.background()
                cellborder(c,'B','A6A6A6' if i<n-1 else '404040',.5 if i<n-1 else 1)
    for a in merge: t.cell(*a[0]).merge(t.cell(*a[1]))
    return t
def style(ch,sz=10,legend=True,gap=60,ov=None):
    ch.font.size=Pt(sz);ch.font.name=F;ch.font.color.rgb=C('404040');ch.has_title=False
    ch.has_legend=legend
    if legend: ch.legend.position=LP.BOTTOM;ch.legend.include_in_layout=False;ch.legend.font.size=Pt(sz)
def noax(ax,mx=None,mn=None):
    ax.has_major_gridlines=False;ax.visible=False
    if mx is not None: ax.maximum_scale=mx
    if mn is not None: ax.minimum_scale=mn
def lab(ser,fmt='#,##0',col='404040',pos=None,sz=10,b=False,only=None):
    if only is None:
        d=ser.data_labels;d.show_value=True;d.number_format=fmt;d.number_format_is_linked=False;d.font.size=Pt(sz);d.font.bold=b;d.font.name=F;d.font.color.rgb=C(col)
        if pos is not None:d.position=pos
    else:
        for i,tx in only.items():
            d=ser.points[i].data_label;tf=d.text_frame;tf.text=tx;r=tf.paragraphs[0].runs[0];r.font.size=Pt(sz);r.font.bold=b;r.font.name=F;r.font.color.rgb=C(col)
            if pos is not None:d.position=pos
def chart(s,typ,x,y,w,h,cats,series,colors,nf='General',**k):
    cd=CategoryChartData(number_format=nf);cd.categories=cats
    for n,v in series: cd.add_series(n,v)
    gf=s.shapes.add_chart(typ,Pt(x),Pt(y),Pt(w),Pt(h),cd);ch=gf.chart;style(ch,**k)
    for sr,c in zip(ch.plots[0].series,colors):
        if typ in(T.LINE,T.LINE_MARKERS): linefmt(sr,c)
        else: sr.format.fill.solid();sr.format.fill.fore_color.rgb=C(c)
        sr._element.find(qn('c:invertIfNegative')) is not None and sr._element.find(qn('c:invertIfNegative')).set('val','0')
    ch.category_axis.format.line.color.rgb=C(GREY);ch.category_axis.has_major_gridlines=False
    from pptx.enum.chart import XL_TICK_MARK as TM
    ch.category_axis.major_tick_mark=TM.NONE
    return gf,ch
def linefmt(sr,c,w=2):
    from pptx.enum.chart import XL_MARKER_STYLE as MS
    sr.format.line.color.rgb=C(c);sr.format.line.width=Pt(w);sr.smooth=False
    sr.marker.style=MS.CIRCLE;sr.marker.size=6;sr.marker.format.fill.solid();sr.marker.format.fill.fore_color.rgb=C(c);sr.marker.format.line.color.rgb=C(c)
def combo(ch,nline,colors,mn,mx):
    """move the last nline bar series to a line plot on a hidden secondary axis"""
    pa=ch._chartSpace.find('.//'+qn('c:plotArea'));bc=pa.find(qn('c:barChart'));sers=bc.findall(qn('c:ser'))[-nline:]
    ns='http://schemas.openxmlformats.org/drawingml/2006/chart'
    lc=parse_xml(f'<c:lineChart xmlns:c="{ns}"><c:grouping val="standard"/><c:varyColors val="0"/><c:marker val="1"/><c:axId val="50010"/><c:axId val="50020"/></c:lineChart>')
    mk=lc.find(qn('c:marker'))
    for e in sers:
        bc.remove(e)
        for t in('c:invertIfNegative','c:spPr'):
            q=e.find(qn(t))
            if q is not None:e.remove(q)
        mk.addprevious(e)
    bc.addnext(lc)
    last=pa.findall(qn('c:valAx'))[-1]
    ax=parse_xml(f'''<r xmlns:c="{ns}"><c:catAx><c:axId val="50010"/><c:scaling><c:orientation val="minMax"/></c:scaling><c:delete val="1"/><c:axPos val="b"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="nextTo"/><c:crossAx val="50020"/><c:crosses val="autoZero"/></c:catAx><c:valAx><c:axId val="50020"/><c:scaling><c:orientation val="minMax"/><c:max val="{mx}"/><c:min val="{mn}"/></c:scaling><c:delete val="0"/><c:axPos val="r"/><c:numFmt formatCode="General" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="none"/><c:spPr><a:ln xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:noFill/></a:ln></c:spPr><c:crossAx val="50010"/><c:crosses val="max"/></c:valAx></r>''')
    for e in reversed(list(ax)): last.addnext(e)
    out=list(ch.plots[1].series)
    for sr,c in zip(out,colors): linefmt(sr,c)
    return out
def ptfill(sr,i,c): 
    p=sr.points[i].format.fill;p.solid();p.fore_color.rgb=C(c)
def gapw(ch,g,o=None):
    ch.plots[0].gap_width=g
    if o is not None: ch.plots[0].overlap=o
def settext(sh,t):
    ps=sh.text_frame.paragraphs
    r=ps[0].runs;r[0].text=t
    for q in r[1:]: q._r.getparent().remove(q._r)
    for p in ps[1:]: p._p.getparent().remove(p._p)
def prep(prs,n,title,msg,src,notes):
    s=prs.slides[n-1]
    for h in list(s.shapes):
        if h.shape_id==16: settext(h,title)
        elif h.shape_id==3: settext(h,msg)
        elif h.shape_id==3087: pass
        else: h._element.getparent().remove(h._element)
    text(s,22,483,912,19,src,8,False,SUB,name='Source')
    s.notes_slide.notes_text_frame.text=notes
    return s

from PIL import Image as _I
def logo(s,k,x,y,w,h,name=None,al='c'):
    p=f'/home/claude/work/logo/{k}.png';iw,ih=_I.open(p).size;r=min(w/iw,h/ih);nw,nh=iw*r,ih*r
    pic=s.shapes.add_picture(p,Pt(x+(w-nw)/2),Pt(y+(h-nh)/2),Pt(nw),Pt(nh));pic.name='Logo '+(name or k)
    pic._element.nvPicPr.cNvPr.set('descr',(name or k)+' logo');return pic
def indent(t,rows,col,m):
    for i in rows: t.cell(i,col).margin_left=Pt(m)
