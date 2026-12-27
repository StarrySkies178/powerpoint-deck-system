"""BeAnInnovator slide 17: left assumptions panel rewritten as text, legend and badges redrawn, doubled year labels,
breadcrumb, CAGR line and the callout box."""
import sys
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from lxml import etree
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
src, out = sys.argv[1:3]
prs = Presentation(src); s = prs.slides[16]; px = prs.slide_width / 2236; E = lambda v: Emu(int(round(v * px)))
DR, RED, BLACK, GREY, WHITE = RGBColor(0x8B, 0x1A, 0x1A), RGBColor(0xC0, 0x28, 0x1E), RGBColor(0, 0, 0), RGBColor(0x80, 0x80, 0x80), RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Calibri"
def nostyle(sh):
    st = sh._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}style")
    if st is not None: sh._element.remove(st)
def kill(pred):
    for sh in list(s.shapes):
        x, y, w, h = sh.left / px, sh.top / px, sh.width / px, sh.height / px
        if pred(sh, x, y, w, h): sh._element.getparent().remove(sh._element)
def tb(x0, y0, x1, y1, paras, size, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, name="text", wrap=False, ls=None):
    t = s.shapes.add_textbox(E(x0), E(y0), E(x1 - x0), E(y1 - y0)); tf = t.text_frame
    tf.word_wrap = wrap; tf.vertical_anchor = anchor; tf.auto_size = None
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    for i, pr in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align
        if ls: p.line_spacing = Pt(ls)
        runs, opts = (pr, {}) if isinstance(pr, list) else (pr["runs"], pr)
        if opts.get("space"): p.space_before = Pt(opts["space"])
        if opts.get("bullet"):
            pPr = p._p.get_or_add_pPr(); ind = opts.get("ind", 0)
            pPr.set("marL", str(int(E(ind + 24)))); pPr.set("indent", str(-int(E(24))))
            bf = etree.SubElement(pPr, A + "buFont"); bf.set("typeface", "Arial"); bc = etree.SubElement(pPr, A + "buChar"); bc.set("char", "•")
        elif opts.get("ind"):
            pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(E(opts["ind"])))); pPr.set("indent", "0")
        for t_, b, c, it in runs:
            r = p.add_run(); r.text = t_; r.font.size = Pt(size); r.font.bold = b; r.font.italic = it; r.font.color.rgb = c; r.font.name = FONT
    t.name = name; return t
def dash_line(x0, y0, x1, y1, col, w=1.0, dash="dash", name="dashed line"):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(x0), E(y0), E(x1), E(y1)); c.line.color.rgb = col; c.line.width = Pt(w)
    ln = c._element.spPr.find(A + "ln"); d = etree.SubElement(ln, A + "prstDash"); d.set("val", dash); nostyle(c); c.name = name; return c
OCR = {f"ocr b{i}" for i in (0, 1, 2, 3, 4, 5, 8, 9, 12, 13, 15, 16, 18, 20, 21, 26, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 45, 48, 49, 50, 51, 52, 53, 59, 60, 64)}
kill(lambda sh, x, y, w, h: sh.name in OCR)
kill(lambda sh, x, y, w, h: sh.shape_type in (1, 5, 13) and not sh.has_chart and (x < 940 and 230 < y < 1170 or 915 < x < 990 and 215 < y < 480 or 930 < x < 1000 and 730 < y < 800))
kill(lambda sh, x, y, w, h: sh.shape_type == 9 and (y > 830 and x > 1700 or abs(y - 721) < 3 or y == 896 or abs(y - 896) < 2))
# breadcrumb
tb(62, 8, 1400, 38, [[("Market Analysis >> Strategy Design >> ", False, GREY, False), ("Implementation – Financial Prediction", True, RED, False),
                      (" – Risk Analysis – Timeline", False, GREY, False)]], 12, name="breadcrumb")
# left panel: dashed box and its three dashed headings
r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, E(60), E(235), E(858), E(920)); r.fill.background(); nostyle(r)
r.line.color.rgb = RGBColor(0x70, 0x10, 0x10); r.line.width = Pt(1); etree.SubElement(r._element.spPr.find(A + "ln"), A + "prstDash").set("val", "dash"); r.name = "assumptions box"
for t_, cy, half in (("Key Assumptions", 264, 122), ("Calculation", 567, 84), ("Main Growth Drivers", 717 + 180, 152)):
    cx = 489
    dash_line(78, cy, cx - half - 4, cy, DR, 2, "dash"); dash_line(cx + half + 4, cy, 912, cy, DR, 2, "dash")
    tb(cx - half - 4, cy - 18, cx + half + 4, cy + 18, [[(t_, True, DR, True)]], 15, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, "heading " + t_)
B, N = True, False
tb(72, 283, 912, 548, [
    [("Sales Volume", B, BLACK, False)],
    {"runs": [("= Net Revenue / Average Price", N, BLACK, False)], "bullet": True},
    [("Incremental Revenue:", B, BLACK, False)],
    {"runs": [("Based on the marginal sales volume per new channel", N, BLACK, False)], "bullet": True},
    [("New Product Revenue: ", B, BLACK, False), ("Benchmark", N, BLACK, False)],
    [("Terminal profit share of Genki Forest: ", B, BLACK, False), ("Constant at 58%", N, BLACK, False)]], 14.5, name="assumptions", ls=18.9)
tb(72, 600, 912, 865, [
    [("Incremental revenue=", B, BLACK, False)],
    {"runs": [("(Incremental price × Sales vol. last year", N, BLACK, False)], "ind": 32},
    {"runs": [("+ ", B, BLACK, False), ("Price × Incremental channels", N, BLACK, False)], "ind": 26},
    {"runs": [("× Marginal sales vol. per new channel)", N, BLACK, False)], "ind": 128},
    {"runs": [("×Profit-share of Genki Forest", N, BLACK, False)], "ind": 30},
    {"runs": [("×Multiple of new product", N, BLACK, False)], "ind": 30}], 14.5, name="calculation")
tb(72, 922, 912, 1152, [
    {"runs": [("Volume", B, BLACK, False)], "bullet": True, "ind": 30},
    {"runs": [("Consumer Base > Channel expansion in lower-tier cities", N, BLACK, False)], "bullet": True, "ind": 60},
    {"runs": [("Penetration > New Product", N, BLACK, False)], "bullet": True, "ind": 60},
    {"runs": [("Frequency > Channel expansion in 2B2C & New Product", N, BLACK, False)], "bullet": True, "ind": 60},
    {"runs": [("Unit Price", B, BLACK, False), (" > Pricing", N, BLACK, False)], "bullet": True, "ind": 30}], 14, name="growth drivers", ls=19.7)
# right panel frame pieces hidden by the left box removal, and the separator between the two charts
dash_line(884, 201, 884, 235, RGBColor(0x40, 0x40, 0x40), 1, "dash"); dash_line(884, 1155, 884, 1217, RGBColor(0x40, 0x40, 0x40), 1, "dash")
dash_line(918, 724, 2188, 724, RGBColor(0x40, 0x40, 0x40), 1, "dash")
# numbered badges
for n_, y0 in (("1", 224), ("2", 747)):
    b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, E(935), E(y0), E(48), E(46)); b.fill.solid(); b.fill.fore_color.rgb = RGBColor(0x9E, 0x25, 0x18); b.line.fill.background(); nostyle(b)
    tf = b.text_frame; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r_ = p.add_run(); r_.text = n_; r_.font.size = Pt(18); r_.font.bold = True; r_.font.color.rgb = WHITE; r_.font.name = FONT
    b.name = "badge " + n_
tb(1005, 750, 1800, 790, [[("Revenue breakdown in base scenario in 2026", B, BLACK, False)]], 15.5, anchor=MSO_ANCHOR.MIDDLE, name="heading 2")
for y in (270, 793):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(1000), E(y), E(2150), E(y)); c.line.color.rgb = RGBColor(0x40, 0x40, 0x40); c.line.width = Pt(1); nostyle(c)
# legend
for lbl, col, cy in (("Bearish", "8D8B8D", 380), ("Base", "C92F1D", 422), ("Bullish", "284E46", 463)):
    q = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, E(933), E(cy - 15), E(37), E(30)); q.fill.solid(); q.fill.fore_color.rgb = RGBColor.from_string(col); q.line.fill.background(); nostyle(q)
    tb(980, cy - 15, 1090, cy + 15, [[(lbl, N, BLACK, False)]], 13, anchor=MSO_ANCHOR.MIDDLE, name="legend " + lbl)
# CAGR
tb(1100, 385, 1430, 462, [[("CAGR in Base Scenario", N, BLACK, False)], [("(21-26E): ", N, BLACK, False), ("~29.3%", B, RED, False)]], 14, PP_ALIGN.CENTER, name="CAGR")
for sh in s.shapes:
    if sh.name == "CAGR": sh.text_frame.paragraphs[0].runs[0].font.underline = True
# callout
c = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, E(1752), E(842), E(398), E(282)); c.fill.background(); nostyle(c)
c.line.color.rgb = RGBColor(0xA0, 0x20, 0x20); c.line.width = Pt(1.25); etree.SubElement(c._element.spPr.find(A + "ln"), A + "prstDash").set("val", "sysDot"); c.name = "callout"
for (x0, y0, x1, y1) in ((1708, 921, 1752, 885), (1708, 921, 1752, 958)):
    l = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(x0), E(y0), E(x1), E(y1)); l.line.color.rgb = RGBColor(0xA0, 0x20, 0x20); l.line.width = Pt(1.25)
    etree.SubElement(l._element.spPr.find(A + "ln"), A + "prstDash").set("val", "sysDot"); nostyle(l)
tb(1772, 862, 2140, 1110, [
    {"runs": [("Channel expansion and New product launch: ", B, BLACK, False), ("main drivers of revenue growth", N, BLACK, False)], "bullet": True},
    {"runs": [("Pricing: ", B, BLACK, False), ("relieve the urgent need for liquidity", N, BLACK, False)], "bullet": True}], 14, name="callout text", wrap=True)
# note and source lines (were one box with mixed spacing)
tb(62, 1188, 1600, 1210, [[("Note: See Appendix D for details", N, BLACK, False)]], 9.5, name="note")
tb(62, 1218, 1600, 1240, [[("Source: Genki Forest Sales Analysis, Hua Chuang Securities, Consumer Analysis, BeAnINnovator Analysis", N, BLACK, False)]], 9.5, name="source")
kill(lambda sh, x, y, w, h: sh.name == "ocr b62")
for sh in s.shapes:
    if sh.name == "ocr b6":
        sh.text_frame.word_wrap = False
        for r_ in sh.text_frame.paragraphs[0].runs: r_.font.name = FONT; r_.font.size = Pt(26)
prs.save(out)
