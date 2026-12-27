"""fix_tn33.py in.pptx out.pptx : TrueNorth reference slide 33 (held3 H05), the questionnaire text redrawn.
The PDF rebuild split the two numbered lists into OCR boxes with traced number and letter glyphs (bullets printed
over option letters, numbers as pictures of glyphs, stray dashed lines, part of an underline, a traced '4n').
Both columns are now one text box each, Calibri 16 pt as in the original (Carlito measures the same), one paragraph
per original line on the original's 29.4-px pitch, hanging indents and tab stops for numbers and letters, bold and
underlined words as in the original."""
import sys
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from lxml import etree
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
prs = Presentation(sys.argv[1]); s = prs.slides[32]; px = prs.slide_width / 1471
E = lambda v: int(round(v * px))
drop_names = {"dashed line"} | {"Freeform %d" % i for i in list(range(4, 13)) + list(range(17, 22)) + list(range(22, 29))}
keep_ocr = {"ocr b0", "ocr b27", "ocr b28", "ocr b29"}
for sh in list(s.shapes):
    if sh.name in drop_names or (sh.name.startswith("ocr ") and sh.name not in keep_ocr):
        sh._element.getparent().remove(sh._element)
INK = "1A1A1A"
# segments: (text, bold, underline)
N = lambda t: [(t, False, False)]
L = [  # (kind, label, segments, label_bold)  kind: q = numbered, c = continuation, o = option, oc = option continuation
    ("q", "1.", [("On average, ", 0, 0), ("how many times a week", 1, 0), (" do you purchase", 0, 0)], 0),
    ("c", "", N("fruits?"), 0),
    ("q", "2.", N("In which way do you prefer to purchase fruits?"), 0),
    ("o", "A.", [("Online", 1, 0), (" (mini program mall, community group", 0, 0)], 1),
    ("oc", "", N("purchase, Tmall, Jingdong, etc.)"), 0),
    ("o", "B.", [("Offline stores", 1, 0)], 1),
    ("q", "3.", [("On ", 0, 0), ("what occasions", 1, 0), (" do you usually purchase fruits?", 0, 0)], 0),
    ("o", "A.", N("Buy fruit for the evening on the way home from work"), 0),
    ("o", "B.", N("Buy fruit around the CBD for afternoon eating"), 0),
    ("o", "C.", N("Buy fruit online whenever convenient"), 0),
    ("o", "D.", [("Others ", 0, 0), ("(Please specify)", 0, 1)], 0),
    ("q", "4.", N("Have you ever bought fruit from Xianfeng?"), 0),
    ("q", "5.", [("What is your impression of Xianfeng? ", 0, 0), ("(Please specify)", 0, 1)], 0),
    ("q", "6.", [("What are the most important factors", 1, 0), (" you consider when", 0, 0)], 1),
    ("c", "", N("buying fruits? (Please rank the top three in order of"), 0),
    ("c", "", N("importance)"), 0),
    ("o2", "A.", N("Variety"), 0), ("o", "B.", N("Healthiness"), 0), ("o", "C.", N("Freshness"), 0)]
R = [
    ("q", "1.", [("What is your ", 0, 0), ("gender", 1, 0), ("?", 0, 0)], 0),
    ("o", "A.", N("Male"), 0), ("o", "B.", N("Female"), 0),
    ("q", "2.", [("What is your ", 0, 0), ("year of birth", 1, 0), ("?", 0, 0)], 0),
    ("q", "3.", [("Which ", 0, 0), ("city", 1, 0), (" do you live in? ", 0, 0), ("(Province-City)", 0, 1)], 0),
    ("q", "4.", [("What is your current occupational status? ", 0, 0), ("(Please specify)", 0, 1)], 0),
    ("q", "5.", N("What is your household disposable monthly income?"), 0),
    ("c", "", N("Please consider your personal income and the income of"), 0),
    ("c", "", N("your household members (If you live in a household)"), 0),
    ("o", "A.", N("¥0-2,999"), 0), ("o", "B.", N("¥3,000-4,999"), 0), ("o", "C.", N("¥5,000-¥9,999"), 0),
    ("o", "D.", N("¥10,000-¥19,999"), 0), ("o", "E.", N("¥20,000 or more"), 0), ("o", "F.", N("Not to be disclosed"), 0)]
PITCH = 29.4
def column(x, lines, w, name, y0=175):
    tb = s.shapes.add_textbox(Emu(E(x)), Emu(E(y0 - PITCH / 2)), Emu(E(w)), Emu(E(PITCH * len(lines) + 10))); tb.name = name
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
    for a in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, a, 0)
    for i, (kind, lab, segs, lb) in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.line_spacing = Pt(PITCH * 72 / 110.3); p.space_before = Pt((34 - PITCH) * 72 / 110.3 if (kind == "o2" and lab == "A.") else 0)
        marL, ind = {"q": (41, -41), "c": (41, 0), "o": (96, -41), "oc": (96, 0), "o2": (96, -41)}[kind]
        pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(E(marL))); pPr.set("indent", str(E(ind)))
        tabs = [marL]
        tl = etree.SubElement(pPr, A + "tabLst")
        for t in tabs: etree.SubElement(tl, A + "tab", pos=str(E(t)), algn="l")
        etree.SubElement(pPr, A + "buNone")
        runs = ([(lab + "\t", lb, 0)] if lab else []) + list(segs)
        for t, b, u in runs:
            r = p.add_run(); r.text = t; f = r.font; f.size = Pt(16); f.name = "Calibri"; f.bold = bool(b); f.underline = bool(u)
            f.color.rgb = RGBColor.from_string(INK)
    return tb
column(85, L, 640, "list: part I")
column(755, R, 640, "list: part II")
column(321, [("o", "D.", N("Taste"), 0), ("o", "E.", N("Price"), 0), ("o", "F.", N("Convenience"), 0)], 300, "list: part I factors D-F", 649)
# part headings (the OCR split 'Part I.' and lost the bold)
for cx, a, b in ((398, "Part I.  ", "Consumer Preference"), (1066, "Part II.  ", "Demographic Information")):
    tb = s.shapes.add_textbox(Emu(E(cx - 300)), Emu(E(108)), Emu(E(600)), Emu(E(28))); tf = tb.text_frame; tf.word_wrap = True
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    for t, bold in ((a, False), (b, True)):
        r = p.add_run(); r.text = t; r.font.size = Pt(16); r.font.name = "Calibri"; r.font.bold = bold; r.font.color.rgb = RGBColor.from_string(INK)
# title in the original's font; '4n' page tag back as text in its circle
t = [sh for sh in s.shapes if sh.name == "ocr b0"][0]
for r in t.text_frame.paragraphs[0].runs: r.font.name = "Calibri"; r.font.size = Pt(28); r.font.bold = True
t.top = Emu(E(52)); t.text_frame.word_wrap = False
for nm, sz in (("ocr b27", 12), ("ocr b29", 12)):
    for r in [r for p in [sh for sh in s.shapes if sh.name == nm][0].text_frame.paragraphs for r in p.runs]: r.font.name = "Calibri"; r.font.size = Pt(sz)
tb = s.shapes.add_textbox(Emu(E(1400)), Emu(E(18)), Emu(E(52)), Emu(E(30))); tf = tb.text_frame
for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = "4n"; r.font.size = Pt(18); r.font.name = "Calibri"; r.font.color.rgb = RGBColor(0x26, 0x26, 0x26)
prs.save(sys.argv[2])
