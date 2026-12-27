"""CVCJ slide 12, second pass: title, header bands, chips, side labels, captions, EBIT chart, small labels."""
import sys, json
sys.path.insert(0, "/tmp/nr/nat")
import nativize, boxrun
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
src, out = sys.argv[1:3]
prs = Presentation(src); s = prs.slides[11]; px = prs.slide_width / 1440; E = lambda v: Emu(int(round(v * px)))
RED, BLACK, WHITE, GREY = RGBColor(0xA5, 0x1C, 0x30), RGBColor(0x1A, 0x1A, 0x1A), RGBColor(0xFF, 0xFF, 0xFF), RGBColor(0xA6, 0xA6, 0xA6)
def drop_names(*names):
    for sh in list(s.shapes):
        if sh.name in names: sh._element.getparent().remove(sh._element)
def drop_glyphs(x0, y0, x1, y1):
    for sh in list(s.shapes):
        x, y, w, h = sh.left / px, sh.top / px, sh.width / px, sh.height / px
        if sh.shape_type == 5 and x >= x0 and y >= y0 and x + w <= x1 and y + h <= y1 and w < 300 and h < 60:
            sh._element.getparent().remove(sh._element)
def text(x0, y0, x1, y1, runs, size, align=PP_ALIGN.CENTER, name="text", anchor=MSO_ANCHOR.MIDDLE, wrap=True):
    tb = s.shapes.add_textbox(E(x0), E(y0), E(x1 - x0), E(y1 - y0)); tf = tb.text_frame
    tf.word_wrap = wrap; tf.vertical_anchor = anchor; tf.auto_size = None
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    lines = runs if isinstance(runs[0], list) else [runs]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align
        for t, bold, col in ln:
            r = p.add_run(); r.text = t; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = col; r.font.name = "Arial"
    tb.name = name; return tb
# title
drop_names("ocr b0", "ocr b1", "ocr b2"); drop_glyphs(0, 0, 1440, 105)
text(13, 10, 1395, 102, [[("Hindsight & Forecast – ", True, RED), ("A regular strategic evaluation mechanism and joint", False, BLACK)],
                         [("venture strategy will run in parallel, we have predicted the future running status", False, BLACK)]], 24.5, PP_ALIGN.LEFT, "title", MSO_ANCHOR.TOP)
def paint(box, col): boxrun.punch(s, box, px, col)
# header bands (the page picture still holds faded text there: paint it with the band colour first)
paint((128, 116, 640, 143), "AE303B"); paint((782, 114, 1380, 140), "AF3039"); paint((415, 486, 728, 512), "B52E31")
drop_names("ocr b3", "ocr b4", "ocr b5", "ocr b6", "ocr b7", "ocr b28")
drop_glyphs(115, 108, 650, 150); drop_glyphs(770, 108, 1392, 148); drop_glyphs(405, 478, 740, 518)
text(115, 112, 647, 146, [("Hindsight: Monitor & Evaluate & Adjust", True, WHITE)], 18.5, name="band hindsight")
text(770, 111, 1390, 143, [("Revenue & return rate forecast", True, WHITE)], 18.5, name="band revenue")
text(405, 482, 738, 515, [("Joint venture strategy", True, WHITE)], 17.5, name="band joint venture")
# chips
for bx, col in (((614, 265, 728, 288), "AE3232"), ((339, 296, 430, 318), "A4A4A4"), ((439, 296, 516, 318), "AD3234"), ((524, 296, 578, 318), "A5A3A8"), ((587, 296, 688, 318), "B03233")): paint(bx, col)
drop_names("ocr b12", "ocr b16", "ocr b18"); drop_glyphs(330, 258, 735, 325)
text(612, 263, 730, 290, [("Marketing", True, WHITE)], 14, name="chip Marketing")
for t, a, b in (("Innovate", 337, 432), ("Service", 437, 518), ("Staff", 522, 580), ("Location", 585, 690)):
    text(a, 294, b, 320, [(t, True, WHITE)], 14, name="chip " + t)
# 'Periodic evaluations are conducted to monitor the': colours as the original
for sh in s.shapes:
    if sh.name == "ocr b9":
        p = sh.text_frame.paragraphs[0]
        for r in list(p.runs): r._r.getparent().remove(r._r)
        for t, bold, col in (("Periodic evaluations", True, RED), (" are conducted to ", False, BLACK), ("monitor", True, RED), (" the", False, BLACK)):
            r = p.add_run(); r.text = t; r.font.bold = bold; r.font.color.rgb = col; r.font.size = Pt(14.5); r.font.name = "Arial"
        sh.width = E(495); sh.top = E(237)
        for r in p.runs: r.font.size = Pt(14)
    if sh.name == "ocr b36":                          # 'JDRU' misread
        rs = sh.text_frame.paragraphs[0].runs; rs[0].text = "JORU"; rs[0].font.bold = True; rs[0].font.size = Pt(17)
    if sh.name == "ocr b30":
        for r in sh.text_frame.paragraphs[0].runs: r.font.bold = True; r.font.size = Pt(16)
    if sh.name == "ocr b41":
        for r in sh.text_frame.paragraphs[0].runs: r.font.size = Pt(18)
        sh.top, sh.height, sh.width = E(693), E(32), E(300)
    if sh.name in ("ocr b15", "ocr b19"):              # 'double in the next', '5 years.' as the lines above
        for r in sh.text_frame.paragraphs[0].runs:
            r.font.size = Pt(15)
            if r.text.strip() == "double": r.font.bold = True; r.font.color.rgb = RED
            elif sh.name == "ocr b15": r.font.bold = False; r.font.color.rgb = BLACK
        sh.width = E(230)
    if sh.name == "ocr b29":
        for r in sh.text_frame.paragraphs[0].runs: r.font.bold = True; r.font.color.rgb = RED
    if sh.name == "ocr b48":
        for r in sh.text_frame.paragraphs[0].runs: r.font.bold = True; r.font.size = Pt(14.5)
        sh.top, sh.height = E(777), E(26)
    if sh.name in ("ocr b21", "ocr b22", "ocr b23", "ocr b24", "ocr b25", "ocr b26"):   # waterfall years wrapped: wider, centred
        cx = (sh.left + sh.width / 2) / px; sh.left = E(cx - 42); sh.width = E(84); sh.text_frame.word_wrap = False
        for p in sh.text_frame.paragraphs: p.alignment = PP_ALIGN.CENTER
# side labels Next / Period / Date and the chevron 'Criteria & Development'
drop_names("ocr b14", "ocr b55"); drop_glyphs(0, 280, 66, 390); drop_glyphs(68, 335, 200, 390)
paint((0, 283, 66, 385), "FFFFFF"); paint((76, 338, 196, 386), "BFBEC3")
for t, cy in (("Next", 296), ("Period", 333), ("Date", 371)):
    text(0, cy - 12, 70, cy + 12, [(t, True, RED)], 14, name="side " + t, wrap=False)
text(64, 336, 204, 388, [[("Criteria &", True, WHITE)], [("Development", True, WHITE)]], 13.5, name="chevron criteria")
# picture captions and note
drop_names("ocr b50", "ocr b51", "ocr b52", "ocr b53", "ocr b54", "ocr b56", "ocr b57", "ocr b58", "ocr b59", "ocr b60", "ocr b61", "ocr b62")
drop_glyphs(815, 150, 1120, 210); drop_glyphs(1090, 365, 1300, 422); drop_glyphs(810, 465, 1340, 498)
paint((826, 152, 1120, 206), "FFFFFF"); paint((1095, 368, 1292, 420), "FFFFFF"); paint((815, 468, 1335, 494), "FFFFFF")
text(828, 153, 1130, 205, [[("Picture 8: Predicted revenue of", False, GREY)], [("JORU in the future 5 years", False, GREY)]], 14, PP_ALIGN.LEFT, "caption 8")
text(1097, 369, 1300, 420, [[("Note: t=trillion,", False, GREY)], [("E=Estimate, T=Total", False, GREY)]], 14, PP_ALIGN.LEFT, "note")
text(817, 469, 1340, 494, [("Picture 9: Predicted EBIT of JORU in the future 5 years", False, GREY)], 14, PP_ALIGN.LEFT, "caption 9")
# EBIT chart: native columns with the YOY line on the EBIT scale (15% = 2.10t); right-hand % labels as text
for sh in list(s.shapes):
    if sh.has_chart and sh.name.startswith("chart: auto"): sh._element.getparent().remove(sh._element)
drop_names("ocr b31", "ocr b37", "ocr b40")
for bx in ((905, 505, 1368, 774), (803, 570, 905, 774)): boxrun.punch(s, bx, px, "FFFFFF")
yoy = [8.1, 13.0, 16.0, 15.1, 14.3]; k15 = 2.103
spec = {"name": "EBIT forecast", "type": "column", "categories": ["2024E", "2025E", "2026E", "2027E", "2028E"],
        "series": [{"name": "EBIT", "values": [1.19, 1.34, 1.55, 1.79, 2.0], "color": "9E203A", "labels": True, "label_pos": "outEnd", "label_color": "1A1A1A",
                    "label_size": 15, "label_bold": True, "texts": ["1.19t", "1.34t", "1.55t", "1.79t", "2t"]},
                   {"name": "YOY", "values": [round(v * k15 / 15, 4) for v in yoy], "color": "BFBFBF", "as_line": True, "width": 2.5}],
        "centers": [857, 1312], "bar": 62, "base": 742, "k": 97.0, "top": 515, "cat_size": 15, "axis_line": "404040",
        "clear": [905, 505, 1368, 774], "frame": [800, 505, 1370, 774],
        "note": "Native column chart: EBIT values are the original's labels. The YOY line is read off the original's right-hand axis (0-15%) and drawn on the EBIT scale (15% = 2.10t); its % axis labels are text boxes."}
gf_before = len(s.shapes); nativize.add_chart(s, spec, px)
gf = [sh for sh in s.shapes if sh.has_chart][-1]._element; tree = gf.getparent(); tree.remove(gf)
pics = [e for e in tree if e.tag.endswith("}pic")]; pics[0].addnext(gf)
for t, cy in (("15%", 538), ("10%", 606), ("5%", 674)):
    text(1378, cy - 13, 1436, cy + 13, [(t, False, BLACK)], 15, PP_ALIGN.LEFT, "axis " + t)
for sh in s.shapes:
    if sh.name == "text" and sh.has_text_frame and sh.text_frame.text == "1.79t":
        sh.left = E(800); sh.width = E(84); sh.text_frame.word_wrap = False
prs.save(out)
