"""fix_bs2.py in.pptx out.pptx n2_native.png crops/ : BSTORM slide 2 (DAJIA executive summary) redrawn natively.
The rebuilt slide kept the strategy photos with their text baked in under OCR text ('Piace Strategy', mixed sizes,
'Situational' over 'Analysis'). Now: native title, row labels with their icons (crops of the original), the grey
analysis boxes, the problem and goal boxes with the arrow, the three strategy photos (crops with the baked text
inpainted) with native badges, headings and bullets, the red arrows, the impact bar and the footer."""
import sys
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
import numpy as np
sys.path.insert(0, "/tmp/bs/tools"); from bs_common import *
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[1]; P = Page(prs, s, native, crops); C = P.C
B = {"b": True}
def shadow(sh):
    ef = etree.SubElement(sh._element.spPr, T.A + "effectLst"); o = etree.SubElement(ef, T.A + "outerShdw")
    for k, v in (("blurRad", "38100"), ("dist", "19050"), ("dir", "2700000"), ("algn", "tl"), ("rotWithShape", "0")): o.set(k, v)
    c = etree.SubElement(o, T.A + "srgbClr"); c.set("val", "000000"); etree.SubElement(c, T.A + "alpha").set("val", "30000")
    return sh
def tight_icon(box, nm):
    a = np.array(P.ncrop(box)).astype(int); m = a.sum(2) < 640; ys, xs = np.where(m); S = P.SC
    b = (box[0] + (xs.min() - 1) / S, box[1] + (ys.min() - 1) / S, box[0] + (xs.max() + 2) / S, box[1] + (ys.max() + 2) / S)
    P.picture(P.ncrop(b), b, nm + " icon (crop of the original)")
C.text(44, 14, 1390, 90, [[("Executive Summary: ", B), ("DAJIA is recommended to adopt a “POP” growth strategy,", {})], "aiming to seize revenues of 3.8 Bn RMB by 2029"],
       24.5, "000000", align="l", name="title", spacing=0.95)
# ---- row labels, icons, spine
C.line(118, 190, 118, 735, "D9D9D9", 1.0, name="row label spine").line.dash_style = 4
for box, nm, lines, y0, h in (((30, 133, 60, 168), "situational analysis", ["Situational", "Analysis"], 133, 50), ((26, 328, 64, 364), "problem and goal", ["Problem &", "Goal", "Statement"], 330, 78),
                             ((24, 486, 66, 527), "proposed strategy", ["Proposed", "Strategy"], 486, 50), ((32, 740, 70, 776), "impact", ["Impact"], 746, 26)):
    tight_icon(box, nm)
    C.rect(box[2], y0, 176 - box[2], h, fill="FFFFFF", name=nm + " label backing")
    C.text(box[2] - 4, y0, 180 - box[2], h, lines, 13.5, INK, bold=True, name=nm + " label", spacing=0.95, align="c" if len(lines) == 3 else "r" if nm != "impact" else "l")
for y0, y1, col in ((130, 299, "E3E3E3"), (313, 433, "BFBFBF"), (480, 720, "1A1A1A"), (742, 796, "1A1A1A")): C.rect(180, y0, 6, y1 - y0, fill=col, name="row bar")
# ---- situational analysis
for x0, head, items in ((193, "Market Overview", "The market is expected to thrive over the next five years, fueled by an aging population, rising disposable incomes, and supportive government policies"),
                        (613, "Competitor Analysis", "DAJIA faces fierce competition from Taikang and Vanke, hindered by weak brand recognition, operational inefficiency, and low city coverage"),
                        (1033, "Consumer Analysis", "Focus on active seniors and middle-aged consumers, targeting 3 KPCs¹ of convenient locations, quality services, and brand reputation")):
    shadow(C.rect(x0, 130, 396, 168, fill="EFEFEF", name=head + " box"))
    C.ctext(x0 + 198, 157, head, 14.5, "000000", w=390, h=26, bold=True, name=head + " heading")
    P.bullets(x0 + 9, 177, 384, 118, [items], 13.5, "262626", nm=head + " bullet", marl=17, ind=13, spacing=1.1)
C.poly([(763, 299), (859, 299), (811, 311)], "C6C5CA", name="analysis to problem chevron")
# ---- problem and goal
for x0, x1, head, item in ((193, 800, "Identified Problems/Opportunities", "Mitigate brand and operational weaknesses to capture opportunities in the growing senior living & care market"),
                           (824, 1429, "Goal Statement", "Become the leading senior care company for Chinese families in the next 5 years")):
    shadow(C.rect(x0, 313, x1 - x0, 120, fill="DEDEDE", name=head + " box"))
    C.ctext((x0 + x1) / 2, 341, head, 14.5, "000000", w=x1 - x0 - 10, h=26, bold=True, name=head + " heading")
    P.bullets(x0 + 22, 361, x1 - x0 - 30, 66, [item], 14.5, "262626", nm=head + " bullet", marl=24, ind=24, spacing=1.0)
C.poly([(808, 355), (826, 355), (846, 373), (826, 391), (808, 391), (828, 373)], "C9C8CD", name="problem to goal arrow")
C.poly([(213, 449), (1410, 449), (1428, 474), (193, 474)], "D4D3D8", name="strategy platform")
# ---- strategies
for i, (x0, x1, L, head, item) in enumerate(((193, 588, "A", "Place Strategy", "Leverage business model for rapid urban and tourist site expansion, targeting industry leadership and customer base growth"),
        (608, 1003, "B", "Operation Strategy", "Enhance services across eight dimensions and strengthen HRM for a sustainable community operation system, aiming to boost customer satisfaction and retention"),
        (1030, 1425, "C", "Promotion Strategy", "Solidify the “3Cs” brand identity, enhance recognition, and position it as the top choice for urban senior care and travel retirement through targeted consumer engagement"))):
    P.picture(P.detext((x0, 480, x1, 720), thr=500, sat=90), (x0, 480, x1, 720), "strategy photo %s (crop of the original, text removed)" % L)
    C.rect(x0 + 3, 484, 30, 30, fill="C0202E", line="FFFFFF", lw=1.0, name="strategy badge " + L)
    C.text(x0 + 3, 484, 30, 30, L, 15, "FFFFFF", name="strategy letter " + L)
    C.ctext((x0 + x1) / 2, 522, "", 1, w=10, h=2, name="spacer") if False else None
    C.text(x0 + 10, 503, x1 - x0 - 20, 40, [[(head[0], {"size": 20, "b": True}), (head[1:], {"size": 16, "b": True})]], 16, "FFFFFF", name="strategy heading " + L)
    P.bullets(x0 + 20, 547, x1 - x0 - 30, 170, [item], 14.5, "FFFFFF", nm="strategy bullet " + L, marl=17, ind=13, spacing=1.0)
    cx = (x0 + x1) / 2
    C.poly([(cx - 24, 722), (cx + 24, 722), (cx + 24, 732), (cx, 756), (cx - 24, 732)], "E47C8A", name="strategy arrow " + L)
C.rect(193, 742, 1238, 54, fill="A2161F", name="impact bar")
C.text(193, 742, 1238, 54, "2029 Revenue 3.8 Bn RMB", 16, "FFFFFF", bold=True, name="impact text")
for cx in (390.5, 805.5, 1227.5): C.poly([(cx - 24, 741), (cx + 24, 741), (cx, 756)], "E47C8A", name="strategy arrow tip")
P.footer("2", "", None)
for sh in list(s.shapes):
    if sh.name in ("source", "footer rule"): sh._element.getparent().remove(sh._element)
P.italic(C.text(41, 806, 600, 18, "Notes: 1. KPC refers to key purchasing criteria", 9, INK, align="l", name="notes"))
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_bs2.py). Strategy photos are crops of the original with their baked text removed. The original is a screenshot with a black scroll bar over its footer; that bar is not copied."
prs.save(out)
