"""TrueNorth slide 20: dashed ovals and connector back, half-hidden city name, axis labels and OCR slips."""
import sys, copy
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from lxml import etree
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
src, out = sys.argv[1:3]
prs = Presentation(src); s = prs.slides[19]; PW = 1626; px = prs.slide_width / PW
E = lambda v: Emu(int(round(v * px)))
byname = {sh.name: sh for sh in s.shapes}
def drop(name):
    sh = byname[name]; sh._element.getparent().remove(sh._element)
drop("Picture 152")                                   # picture of the label 'Nanjing' that covered Hefei
for nm, txt, bold in (("ocr b11", "Chongqing", False), ("ocr b13", "Chengdu", False), ("ocr b8", "Qingdao", False), ("ocr b23", "TrueNorth", None)):
    tf = byname[nm].text_frame; r = tf.paragraphs[0].runs
    r[0].text = txt
    for x in r[1:]: x.text = ""
    if bold is not None: r[0].font.bold = bold
drop("ocr b6"); drop("ocr b7")                        # garbled 6 pt axis labels: replaced below
LINE = RGBColor(0x4A, 0x4E, 0x75); TXT = RGBColor(0x52, 0x58, 0x7C)
def axis_label(lines, x0, y0, x1, y1):
    cx, cy, w, h = (x0 + x1) / 2, (y0 + y1) / 2, y1 - y0, x1 - x0      # rotated 270: the box is laid out unrotated
    tb = s.shapes.add_textbox(E(cx - w / 2), E(cy - h / 2), E(w), E(h)); tb.rotation = 270
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    for i, t in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = t; r.font.size = Pt(15); r.font.color.rgb = TXT; r.font.name = "Calibri"
    tb.name = "axis label " + lines[0]
axis_label(["Relatively high", "market", "attractiveness"], 98, 222, 192, 390)
axis_label(["Relatively low", "market", "attractiveness"], 98, 463, 192, 625)
def dashed(sh):
    ln = sh.line; ln.color.rgb = LINE; ln.width = Pt(1.25)
    l = sh._element.spPr.find(A + "ln"); d = etree.SubElement(l, A + "prstDash"); d.set("val", "dash")
chart = [sh for sh in s.shapes if sh.has_chart][0]
anchor = chart._element
new = []
for x0, y0, x1, y1 in ((270, 155, 757, 362), (995, 128, 1457, 427), (1043, 435, 1452, 670)):
    o = s.shapes.add_shape(MSO_SHAPE.OVAL, E(x0), E(y0), E(x1 - x0), E(y1 - y0))
    o.fill.background(); dashed(o); o.name = "dashed group oval"
    o.text_frame.text = ""; new.append(o)
c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(975), E(540), E(1075), E(525)); dashed(c); c.name = "dashed link Sichuan"; new.append(c)
for sh in reversed(new):                               # just above the chart (masks go between)
    el = sh._element; el.getparent().remove(el); anchor.addnext(el)
prs.save(out)
# note lines: the OCR split them and the '&' / '#' were left as traced glyphs; one text box with the three full lines
prs = Presentation(out); s = prs.slides[19]; byname = {sh.name: sh for sh in s.shapes}
lines = ["Note: The size of balls means existed or expected # or stores in the city (No layout in Shenzhen & Guangzhou yet)",
         "1. Market attractiveness: Disposable income & Tendency of fruit purchase",
         "2. Ability to win: Existing footprint & Competition intensity"]
nb = byname["ocr b18"]; tf = nb.text_frame
for p, t in zip(tf.paragraphs, lines):
    p.runs[0].text = t
    for r in p.runs[1:]: r.text = ""
nb.width = Emu(int(1330 * px)); tf.word_wrap = False
for nm in ("ocr b19", "ocr b20", "ocr b21", "ocr b22"):
    sh = byname[nm]; sh._element.getparent().remove(sh._element)
for sh in list(s.shapes):                              # traced glyphs left in the note area
    x, y, w, h = sh.left / px, sh.top / px, sh.width / px, sh.height / px
    if sh.shape_type in (5,) and 100 < x < 1450 and 755 < y < 865 and w < 40 and h < 40:
        sh._element.getparent().remove(sh._element)
pPr = byname["ocr b5"].text_frame.paragraphs[0]._p.pPr        # stray bullet before 'Shijiazhuang'
for c in list(pPr):
    if c.tag.split("}")[1] in ("buClr", "buFont", "buChar"): pPr.remove(c)
etree.SubElement(pPr, A + "buNone")
prs.save(out)
# second pass: label colours as the other city names, Shijiazhuang clear of the oval line
prs = Presentation(out); s = prs.slides[19]
dark = RGBColor(0x40, 0x40, 0x40)
for sh in s.shapes:
    if sh.name in ("ocr b8", "ocr b13", "ocr b11", "ocr b4", "ocr b5", "ocr b9", "ocr b10", "ocr b12"):
        for p in sh.text_frame.paragraphs:
            for r in p.runs: r.font.color.rgb = dark; r.font.bold = False; r.font.name = "Calibri"
    if sh.name == "ocr b5": sh.left = Emu(int(302 * px))
    if sh.name == "ocr b11": sh.left = Emu(int(1236 * px))
    if sh.name == "ocr b13": sh.left = Emu(int(1244 * px))
prs.save(out)

# the original's plot clips the bubbles at its top and right edge: page-white masks just above the chart
prs = Presentation(out); s = prs.slides[19]
chart = [sh for sh in s.shapes if sh.has_chart][0]
for x0, y0, x1, y1 in ((222, 120, 1392, 190), (1389, 120, 1470, 690)):
    m = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, E(x0), E(y0), E(x1 - x0), E(y1 - y0))
    m.fill.solid(); m.fill.fore_color.rgb = RGBColor(0xFF, 0xFF, 0xFF); m.line.fill.background(); m.name = "plot edge mask"
    st = m._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}style")
    if st is not None: m._element.remove(st)
    el = m._element; el.getparent().remove(el); chart._element.addnext(el)
prs.save(out)
