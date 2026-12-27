"""fix_basil7.py in.pptx out.pptx : BASIL reference slide 7 rebuilt from the original page (held3 H04).
The PDF rebuild left 59 traced glyph freeforms, a chevron band and a vertical label as pictures, the bar chart and
three pies as pictures (values in pixels), a cut source line and an overlapping 'rate in community'. Everything but
the title is redrawn natively on the original's positions (1471-px page units): native bar chart (86/77/70%),
three native pies (red share measured from the original's arcs: 71%, 18%, 10%; first slice at 12 o'clock, clockwise),
chevron band as shapes with its three texts, timeline, boxes, badges, '+' and '=' marks, breadcrumb, source line."""
import sys
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from lxml import etree
C_ = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
RED, CRIM, DARK, GREY, TXT = "C21E14", "8E1F2E", "6F070E", "BDBDBD", "1B1A1C"
prs = Presentation(sys.argv[1]); s = prs.slides[6]; px = prs.slide_width / 1471
E = lambda v: Emu(int(round(v * px)))
keep = [sh for sh in s.shapes if sh.name == "ocr b1"]
for sh in list(s.shapes):
    if sh not in keep: sh._element.getparent().remove(sh._element)
def fillshape(kind, x, y, w, h, col, line=None, lw=0):
    sh = s.shapes.add_shape(kind, E(x), E(y), E(w), E(h))
    if col: sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(col)
    else: sh.fill.background()
    if line: sh.line.color.rgb = RGBColor.from_string(line); sh.line.width = Pt(lw)
    else: sh.line.fill.background()
    sh.shadow.inherit = False
    st = sh._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}style")
    if st is not None: sh._element.remove(st)   # no theme effect (shadow) from the shape style
    return sh
def text(x, y, w, h, runs, size=13.5, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE, wrap=False, sp=None, shape=None):
    tb = shape or s.shapes.add_textbox(E(x), E(y), E(w), E(h))
    tf = tb.text_frame; tf.word_wrap = True if align == PP_ALIGN.LEFT else wrap; tf.vertical_anchor = anchor
    for a in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, a, 0)
    paras = runs if isinstance(runs[0], list) else [runs]
    for i, pr in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align
        if sp: p.line_spacing = Pt(sp * 72 / 110.3)   # sp in page px
        for t, b, col in pr:
            r = p.add_run(); r.text = t; f = r.font; f.size = Pt(size); f.name = "Arial"; f.bold = b
            f.color.rgb = RGBColor.from_string(col)
    return tb
def bullets(x, y, w, h, lines, size=13.5, sp=21):
    tb = text(x, y, w, h, [[(l, False, TXT)] for l in lines], size, anchor=MSO_ANCHOR.TOP, wrap=True, sp=sp)
    A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
    for p in tb.text_frame.paragraphs:
        pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(E(17)))); pPr.set("indent", str(-int(E(17))))
        lsp = pPr.find(A + "lnSpc"); bf = etree.Element(A + "buFont", typeface="Arial"); bc = etree.Element(A + "buChar", char="\u2022")
        (lsp.addnext(bf) if lsp is not None else pPr.insert(0, bf)); bf.addnext(bc)
    return tb
# breadcrumb
text(32, 7, 600, 20, [("Market Analysis >> ", False, "E5E5E5"), ("Strategy Recommendation", True, "000000"), (" >> Implementation", False, "E5E5E5")], 12)
# badges, headings, + signs
for x, y, n in ((37, 137, "1"), (38, 446, "2"), (614, 137, "3")):
    b = fillshape(MSO_SHAPE.RECTANGLE, x, y, 40, 40, RED); text(0, 0, 0, 0, [(n, True, "FFFFFF")], 20, PP_ALIGN.CENTER, shape=b)
text(93, 128, 460, 66, [[("Increased Willingness of HK residents", True, "000000")], [("to seek eldercare in Guangdong", True, "000000")]], 16.5, anchor=MSO_ANCHOR.MIDDLE, sp=34)
text(671, 142, 300, 32, [("Supportive Policies", True, "000000")], 16.5)
text(93, 451, 520, 32, [("Vacant Units in Guangdong Communities", True, "000000")], 16)
for cx, cy in ((579.5, 157.5), (298.5, 425)):
    fillshape(MSO_SHAPE.RECTANGLE, cx - 16.5, cy - 3.5, 33, 7, RED); fillshape(MSO_SHAPE.RECTANGLE, cx - 3.5, cy - 15, 7, 30, RED)
# section 1
for y in (219, 370):
    t = fillshape(MSO_SHAPE.ISOSCELES_TRIANGLE, 67, y, 20, 17, RED); t.rotation = 90
text(110, 216, 460, 26, [("Benefit of moving into mainland eldercare homes", False, "000000")], 13.5)
text(110, 367, 460, 26, [("Over ", False, "000000"), ("80%", True, "000000"), (" of seniors willing to move to GBA", False, "000000")], 13.5)
for y, t in ((262, "Spacious room"), (300, "Nice environment"), (338, "Lower price")):
    text(112, y - 12, 170, 24, [(t, False, "000000")], 13.5)
cd = CategoryChartData(); cd.categories = ["Lower price", "Nice environment", "Spacious room"]; cd.add_series("Share", (0.70, 0.77, 0.86))
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, E(287), E(243), E(279), E(114), cd); gf.name = "chart: benefits"
ch = gf.chart; ch.has_legend = False; ch.has_title = False
pl = ch.plots[0]; pl.gap_width = 19; pl.vary_by_categories = False
ser = pl.series[0]; ser.format.fill.solid(); ser.format.fill.fore_color.rgb = RGBColor.from_string(RED)
pl.has_data_labels = True; dl = pl.data_labels; dl.number_format = "0%"; dl.number_format_is_linked = False
dl.position = XL_LABEL_POSITION.CENTER; dl.font.size = Pt(12); dl.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF); dl.font.name = "Arial"
va = ch.value_axis; va.minimum_scale = 0; va.maximum_scale = 1.0; va.visible = False; va.has_major_gridlines = False
ca = ch.category_axis; ca.visible = False
def inner_full(chart):
    pa = chart._chartSpace.find(".//" + C_ + "plotArea"); lay = pa.find(C_ + "layout")
    if lay is None: lay = etree.Element(C_ + "layout"); pa.insert(0, lay)
    for c in list(lay): lay.remove(c)
    ml = etree.SubElement(lay, C_ + "manualLayout"); etree.SubElement(ml, C_ + "layoutTarget").set("val", "inner")
    for t, v in (("xMode", "edge"), ("yMode", "edge"), ("x", "0"), ("y", "0"), ("w", "1"), ("h", "1")): etree.SubElement(ml, C_ + t).set("val", v)
inner_full(ch)
# section 2: pies (red share measured from the original arcs)
for cx, share, num, nx, ny, city in ((153, 0.71, "325", 123, 535, "Guangzhou"), (325, 0.18, "1055", 302, 566, "Shenzhen"), (500, 0.10, "590", 479, 568, "Foshan")):
    cd = CategoryChartData(); cd.categories = ["Share", "Rest"]; cd.add_series(city, (share, round(1 - share, 2)))
    g = s.shapes.add_chart(XL_CHART_TYPE.PIE, E(cx - 62), E(491), E(124), E(124), cd); g.name = "chart: " + city
    c2 = g.chart; c2.has_legend = False; c2.has_title = False; inner_full(c2)
    pts = c2.plots[0].series[0].points
    for i, col in ((0, RED), (1, GREY)):
        pts[i].format.fill.solid(); pts[i].format.fill.fore_color.rgb = RGBColor.from_string(col)
        pts[i].format.line.color.rgb = RGBColor(0xFF, 0xFF, 0xFF); pts[i].format.line.width = Pt(1)
    text(nx - 30, ny - 11, 60, 22, [(num, False, "3C3C3C")], 12, PP_ALIGN.CENTER)
    text(cx - 60, 628, 120, 22, [(city, False, "242424")], 12.5, PP_ALIGN.CENTER)
# section 3: timeline
ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(694), E(210), E(694), E(568)); ln.line.color.rgb = RGBColor.from_string(CRIM); ln.line.width = Pt(2)
for y, yr, t in ((248, "2014", ["Residential Care Services", "Scheme in Guangdong"]),
                 (353, "2019", ["Interim Measures for Participation", "in Social Insurance by Hong Kong", "Residents in the Mainland"]),
                 (458, "2023", ["Memorandum of Cooperation", "on Care for the Elderly"]),
                 (563, "2024", ["Elderly Health Care", "Voucher GBA Pilot Scheme"])):
    fillshape(MSO_SHAPE.OVAL, 688, y - 6, 12, 12, RED)
    text(614, y - 12, 60, 24, [(yr, True, "000000")], 14.5, PP_ALIGN.CENTER)
    text(718, y - 14 * len(t), 320, 28 * len(t), [[(l, False, TXT)] for l in t], 13.5, sp=28.5)
for y, h, lines in ((185, 141, ["24-hour care and nursing", "Individual care plan formulation", "Monthly medical consultation", "Transport and escort to hospitals"]),
                    (331, 141, ["Corporate with TAIKANG PENSION, providing consultation to younger potential customers e.g. children of current customers"]),
                    (478, 141, ["Provide transport to eligible medical institutions", "Help the elderly in need use medical vouchers"])):
    fillshape(MSO_SHAPE.RECTANGLE, 1049, y, 355, h, None, CRIM, 2)
    tb = bullets(1066, y + 14, 330, h - 20, lines, 13.5, 28.5)
vt = text(1421 - 150, 397 - 15, 300, 30, [("Corresponding strategies", True, "000000")], 16, PP_ALIGN.CENTER); vt.rotation = 90
# outcome and chevron band
fillshape(MSO_SHAPE.RECTANGLE, 540, 660, 28, 4.5, RED); fillshape(MSO_SHAPE.RECTANGLE, 540, 669, 28, 4.5, RED)
text(588, 652, 320, 32, [("Positive Outcome", True, "9A0E2D")], 20)
sep = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(33), E(690), E(1440), E(690)); sep.line.color.rgb = RGBColor(0xEE, 0xEE, 0xEE); sep.line.width = Pt(1)
for kind, x0, x1, col in ((MSO_SHAPE.PENTAGON, 30, 510, "BEBEBE"), (MSO_SHAPE.CHEVRON, 448, 958, RED), (MSO_SHAPE.CHEVRON, 890, 1440, DARK)):
    sh = fillshape(kind, x0, 706, x1 - x0, 61, col, "FFFFFF" if kind == MSO_SHAPE.CHEVRON else None, 1.5)
    sh.adjustments[0] = 60 / 61
for cx, t in ((255, "Lowering bed vacancy rate in community"), (715, "Improved asset utilization efficiency"), (1183, "Shortening payback period")):
    text(cx - 220, 724, 440, 28, [(t, True, "FFFFFF")], 13.5 if cx < 300 else 14.5, PP_ALIGN.CENTER)
# source line
bl = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(33), E(784), E(1320), E(784)); bl.line.color.rgb = RGBColor(0xD4, 0xD4, 0xD4); bl.line.width = Pt(0.75)
text(32, 792, 900, 22, [("Source: GovHK, Xinhuanet, HKFTU Greater Bay Area Social Service, Basil Analysis", False, "BCBCBC")], 13.5)
text(1438, 793, 22, 20, [("6", False, "B9B9B9")], 12, PP_ALIGN.CENTER)
for sh in s.shapes:   # connectors too: drop the theme style (its effect draws a shadow under the line)
    st = sh._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}style")
    if st is not None and sh.shape_type == 9: sh._element.remove(st)
prs.save(sys.argv[2])
# BASIL logo: it was inside the chevron-band picture; same pixels cropped out of it (no rescale), same place
import os
prs2 = Presentation(sys.argv[2]); s2 = prs2.slides[6]
lg = s2.shapes.add_picture(os.path.join(os.path.dirname(os.path.abspath(__file__)), "basil7_logo.png"), E(1322), E(771), E(102), E(31)); lg.name = "logo"
prs2.save(sys.argv[2])
