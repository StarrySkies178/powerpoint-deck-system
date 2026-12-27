"""fix_wc7.py in.pptx out.pptx page.jpg : WhyConsulting reference slide 7 (held3 H01).
The four persona cards were two overlapping snapshots of the page (texts in pixels), and a raster fragment of the old
chart B lay over its native chart (labels and years doubled). Now: persona texts are native text (Arial 12 pt, the
original's line breaks, bold and bold-italic labels), the four photos are cropped at full resolution from the
original page image (their white captions stay in the photos), grey panels, red edges and the price-sensitivity axis
are shapes; the chart fragment is gone ('//' break mark kept as text); chart C labels sit inside the bar tops as in
the original; traced bullet dots, traced footer glyphs and the two source-line pictures replaced by one source line
and the footer logos cropped from the original page; heading weights as in the original."""
import sys, io
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.chart import XL_LABEL_POSITION
from PIL import Image
from lxml import etree
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"; P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
prs = Presentation(sys.argv[1]); s = prs.slides[6]; px = prs.slide_width / 1471
E = lambda v: Emu(int(round(v * px)))
page = Image.open(sys.argv[3]).convert("RGB"); K = page.size[0] / 1471
by = {sh.name: sh for sh in s.shapes}
drop = ["Picture 392", "Picture 394", "Picture 396", "Picture 398", "Picture 399", "ocr b8", "ocr b10", "ocr b14", "ocr b35", "ocr b40", "ocr b41", "ocr b42"]
drop += ["Freeform %d" % i for i in list(range(31, 44)) + list(range(44, 53)) + list(range(53, 59))]
for n in drop:
    if n in by: by[n]._element.getparent().remove(by[n]._element)
def nostyle(sh):
    st = sh._element.find(P + "style")
    if st is not None: sh._element.remove(st)
def rect(x, y, w, h, col):
    sh = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, E(x), E(y), E(w), E(h)); sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(col); sh.line.fill.background(); nostyle(sh); return sh
def line(x0, y0, x1, y1, col, w):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(x0), E(y0), E(x1), E(y1)); c.line.color.rgb = RGBColor.from_string(col); c.line.width = Pt(w); nostyle(c); return c
def tbox(x, y, w, h, anchor=MSO_ANCHOR.TOP):
    tb = s.shapes.add_textbox(E(x), E(y), E(w), E(h)); tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    return tb
def crop(x0, y0, x1, y1):
    b = io.BytesIO(); page.crop((int(round(x0 * K)), int(round(y0 * K)), int(round(x1 * K)), int(round(y1 * K)))).save(b, "PNG"); b.seek(0); return b
# persona cards
ROWS = [(203.6, 339.9, [("b", "•", [("Esther, SZ, 25, KOL, 50k/m.", "b")]), ("b", "•", [("Motivation: Party, Tea Time, Beauty", "b")]),
                       ("b", "•", [("Behavior:", "b")]), ("d", "-", [("Social Need:", "bi"), (" always purchases and", "i")]),
                       ("c", "", [("shares comments with others", "i")]), ("d", "-", [("Rich:", "bi"), (" buy whatever they like", "i")])]),
        (346.0, 482.5, [("b", "•", [("Vivian, SH, 31, Consultant, 30k/m.", "b")]), ("b", "•", [("Motivation: Diet, Beauty", "b")]),
                       ("b", "•", [("Behavior:", "b")]), ("d", "-", [("Value customer experience:", "bi"), (" pays for", "i")]),
                       ("c", "", [("brand premium and good services", "i")])]),
        (490.0, 626.0, [("b", "•", [("Mary, BJ* 34, Fulltime mom, 9k/m.", "b")]), ("b", "•", [("Motivation: Family, Nutrition", "b")]),
                       ("b", "•", [("Behavior:", "b")]), ("d", "-", [("Fluctuating price sensitivity:", "bi")]),
                       ("c", "", [("generous for spending on family", "i")]), ("c", "", [("members, but not for themselves", "i")])]),
        (633.0, 769.0, [("b", "•", [("Tom, Chengdu, 66, Retired, 6k/m.", "b")]), ("b", "•", [("Motivation: Health, Networking", "b")]),
                       ("b", "•", [("Behavior:", "b")]), ("d", "-", [("Easily triggered consumer:", "bi"), (" discount", "i")]),
                       ("c", "", [("will generate unplanned purchase", "i")])])]
PITCH = 21.8
for y0, y1, lines in ROWS:
    rect(89, y0, 456, y1 - y0, "F2F2F2")
    pic = s.shapes.add_picture(crop(89, y0, 192.6, y1), E(89), E(y0), E(103.6), E(y1 - y0)); pic.name = "persona photo"
    line(545, y0, 545, y1, "C0283C", 1.5)
    first = y0 + (y1 - y0) / 2 - PITCH * len(lines) / 2
    tb = tbox(201.6, first, 342, PITCH * len(lines) + 4); tb.name = "persona text"
    for i, (kind, mark, segs) in enumerate(lines):
        p = tb.text_frame.paragraphs[0] if i == 0 else tb.text_frame.add_paragraph()
        p.line_spacing = Pt(PITCH * 72 / 110.3)
        pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(E(20)))); pPr.set("indent", str(int(E(-20)) if mark else 0))
        tl = etree.SubElement(pPr, A + "tabLst"); etree.SubElement(tl, A + "tab", pos=str(int(E(20))), algn="l"); etree.SubElement(pPr, A + "buNone")
        runs = ([(mark + "\t", "")] if mark else []) + segs
        for t, st in runs:
            r = p.add_run(); r.text = t; f = r.font; f.size = Pt(12); f.name = "Arial"; f.bold = "b" in st; f.italic = "i" in st
            f.color.rgb = RGBColor(0x0D, 0x0D, 0x0D)
# price-sensitivity axis and the heading rule
ax = line(72.7, 199, 72.7, 771, "000000", 1.75)
ln = ax.line._get_or_add_ln(); etree.SubElement(ln, A + "headEnd", type="triangle", w="sm", len="sm"); etree.SubElement(ln, A + "tailEnd", type="triangle", w="sm", len="sm")
for cy, t in ((231, "Low"), (462, "Price Sensitivity"), (735, "High")):
    tb = tbox(55 - 90, cy - 11, 180, 22, MSO_ANCHOR.MIDDLE); tb.rotation = 270
    p = tb.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = t; r.font.size = Pt(12); r.font.bold = True; r.font.name = "Arial"; r.font.color.rgb = RGBColor(0, 0, 0)
line(44, 191.5, 548, 191.5, "000000", 1.5)
# chart B: fragment removed, break mark back; chart C: labels inside the bar tops
tb = tbox(884, 532, 20, 20, MSO_ANCHOR.MIDDLE); p = tb.text_frame.paragraphs[0]; r = p.add_run(); r.text = "//"; r.font.size = Pt(11); r.font.name = "Arial"; r.font.color.rgb = RGBColor(0x40, 0x40, 0x40)
cc = by["chart: per capita disposable income"].chart
for e in cc._chartSpace.iter("{http://schemas.openxmlformats.org/drawingml/2006/chart}dLblPos"): e.set("val", "inEnd")
# heading weights as in the original
def setb(name, bold=None, only=None):
    for r in [r for p in by[name].text_frame.paragraphs for r in p.runs]:
        if only is None or r.text.strip() in only: r.font.bold = bold
for n in ("ocr b1", "ocr b13", "ocr b25", "ocr b5", "ocr b29"): setb(n, True)
for n in ("ocr b12", "ocr b30", "ocr b7", "ocr b22"): setb(n, False)
# source line and footer logos
tb = tbox(44, 799, 600, 14, MSO_ANCHOR.MIDDLE); p = tb.text_frame.paragraphs[0]
r = p.add_run(); r.text = "Source: WhyConsulting analysis, Questmobile, Consumer survey (n=255), Store visit, Expert interview"; r.font.size = Pt(7); r.font.name = "Arial"; r.font.color.rgb = RGBColor(0x59, 0x59, 0x59)
lg = s.shapes.add_picture(crop(1212, 797, 1436, 818), E(1212), E(797), E(224), E(21)); lg.name = "footer logos"
prs.save(sys.argv[2])
