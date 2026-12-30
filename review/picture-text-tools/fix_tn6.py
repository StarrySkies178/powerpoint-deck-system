"""fix_tn6.py in.pptx out.pptx native6.jpg crops/ : TrueNorth slide 6 (customer types) redrawn natively.
The rebuilt slide kept a page snapshot under OCR text (labels at 7.5-9 pt, 'reshness', 'Criteria: Taste' over the
picture). Kept: the native stacked bar chart and the two dashed conclusion frames. New: title, page tag, section
headers, axis and category labels, red dashed highlight frames, a native radar chart (values measured from the
original page's polygons, 0-10 scale), criteria icons and person icons as crops of the original, legend, type cards,
chevrons, conclusions, source, logo crop. Calibri as in the original."""
import sys, numpy as np
from PIL import Image
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE
from lxml import etree
sys.path.insert(0, "/tmp/h3/tools"); import tn_native as T
T.FONT = "Calibri"
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[5]
KEEP = ("chart: custome", "dashed box")
for sh in list(s.shapes):
    if sh.name.startswith(KEEP) or (sh.name == "dashed line" and sh.width < sh.height): continue
    sh._element.getparent().remove(sh._element)
C = T.Canvas(prs, s); NAT = Image.open(native).convert("RGB"); SC = NAT.size[0] / 1471
NAVY, BLUE, UL, TXT, EM, PANEL, RD = "03205F", "11A7F4", "92B5C8", "262626", "1B2A6B", "E9E8EB", "E8262B"
def tight(box, thr=600):
    a = np.array(NAT.crop(tuple(int(round(v * SC)) for v in box))).astype(int); m = a.sum(2) < thr
    ys, xs = np.where(m); return (box[0] + (xs.min() - 1) / SC, box[1] + (ys.min() - 1) / SC, box[0] + (xs.max() + 2) / SC, box[1] + (ys.max() + 2) / SC)
def icon(box, nm, thr=600):
    b = tight(box, thr); p = "%s/%s.png" % (crops, nm.replace(" ", "_"))
    NAT.crop(tuple(int(round(v * SC)) for v in b)).save(p)
    pic = s.shapes.add_picture(p, C.E(b[0]), C.E(b[1]), C.E(b[2] - b[0]), C.E(b[3] - b[1])); pic.name = nm + " (crop of the original)"; return b
def rt(x, y, w, h, paras, size, color=TXT, align="l", anchor="m", spacing=1.0, name=None):
    tb = C.text(x, y, w, h, [[(t, {k: v for k, v in o.items() if k != "i"}) for t, o in p] for p in paras], size, color, align=align, anchor=anchor, spacing=spacing, name=name)
    for pi, p in enumerate(paras):
        for (t, o), r in zip(p, tb.text_frame.paragraphs[pi].runs):
            if o.get("i"): r.font.italic = True
    return tb
B = {"b": True}; BI = {"b": True, "i": True, "color": EM}
# ---- title and page tag
C.text(66, 33, 1340, 112, ["With changing trend of consumption, chain stores will acquire the white-", "collar and housewives in the lower-tier cities beyond current customer base"],
       27, "000000", align="l", anchor="t", bold=True, name="title", spacing=0.98)
C.poly([(1338, 0), (1467, 0), (1467, 119)], NAVY, "page tag corner"); C.rect(1467.5, 0, 3.5, 822, fill="0E1A3C", name="right edge")
C.rect(1401, 8, 58, 58, fill="FFFFFF", name="page tag circle", shape=9); C.ctext(1430, 37, "1c", 18, "262626", w=56, name="page tag")
for x0, y0, num, text, x1 in ((66, 145, "1", "Most customers are middle-aged white-collar women", 722), (761, 145, "2", "Customers pay attention to quality and convenience", 1407),
                              (66, 476, "3", "Type 2 and 3 customers have high growing potential", 707)):
    C.rect(x0, y0, 30.5, 37, fill=NAVY, name="section %s number box" % num); C.ctext(x0 + 15, y0 + 18.5, num, 18, "FFFFFF", w=30, name="section %s number" % num)
    C.line(x0, y0 + 37.5, x1, y0 + 37.5, UL, 1.5, name="section %s underline" % num)
    C.text(x0 + 46, y0, x1 - x0 - 44, 37, text, 18, "000000", align="l", bold=True, name="section %s heading" % num)
# ---- section 1: labels around the kept bar chart; its plot area made to fit inside its frame (LibreOffice clamps an
# inner layout that runs outside the frame), bars at the original's rows
CN0 = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
for sh in s.shapes:
    if sh.name.startswith("chart: custome"):
        sh.top = C.E(180.5); sh.height = C.E(276)
        ml = sh.chart._chartSpace.find(".//" + CN0 + "plotArea/" + CN0 + "layout/" + CN0 + "manualLayout")
        ml.find(CN0 + "y").set("val", "0"); ml.find(CN0 + "h").set("val", "1")
        sh.chart._chartSpace.find(".//" + CN0 + "gapWidth").set("val", "97")
        for dl in sh.chart._chartSpace.iter(CN0 + "dLbls"):
            for rp in dl.iter(T.A + "defRPr"): rp.set("b", "1")
C.line(175, 184, 175, 455, "404040", 1.0, name="bar axis")
for y, lab in ((214, "Age"), (283, "Income"), (353, "Occupation"), (422, "Gender")):
    C.text(40, y - 13, 115, 26, lab, 14, "000000", align="r", bold=True, name="row label " + lab)
for y, labs in ((248, ((177, "<24"), (275, "25~32"), (415, "33~40"), (566, "41~50"), (643, ">51"))),
                (317, ((176, "<3k"), (238, "3-5k"), (370, "5-10k"), (560, "10-20k"), (640, ">20k"))),
                (388, ((310, "White-collar"), (485, "Blue-collar"), (590, "Others"))), (457, ((358, "Female"), (608, "Male")))):
    for x, t in labs:
        if x < 200: C.text(x, y - 12, 60, 24, t, 14, TXT, align="l", name="category " + t)
        else: C.ctext(x, y, t, 14, TXT, w=120, h=24, name="category " + t)
for (x0, y0, x1, y1) in ((222, 189, 628, 232), (258, 258, 670, 301), (168, 328, 450, 377), (168, 398, 555, 446)):
    C.rect(x0, y0, x1 - x0, y1 - y0, line=RD, lw=2.0, dash="dash", name="highlight frame")
# ---- section 2: radar chart, icons, legend, comment
C.text(790, 191, 460, 22, "Decision criteria of target customers", 13.5, "000000", bold=True, name="radar title")
cd = CategoryChartData(); cd.categories = ["Freshness", "Convenience", "Price", "Taste", "Service", "Variety"]
cd.add_series("Xianfeng", (8.4, 8.1, 4.75, 5.9, 7.85, 7.0)); cd.add_series("Supermarkets", (7.75, 4.7, 6.9, 4.9, 7.15, 7.9)); cd.add_series("Traditional groceries", (6.3, 8.85, 8.85, 3.55, 5.8, 5.3))
CX, CY, RR = 1019.5, 378, 100
X0, Y0, X1, Y1 = CX - 125, CY - 125, CX + 125, CY + 125
gf = s.shapes.add_chart(XL_CHART_TYPE.RADAR_FILLED, C.E(X0), C.E(Y0), C.E(X1 - X0), C.E(Y1 - Y0), cd); gf.name = "decision criteria radar chart"
ch = gf.chart; ch.has_legend = False
CN = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
cs = ch._chartSpace
# the filled radar only for Xianfeng; the others as outline radars: one radar chart per style
rc = cs.find(".//" + CN + "radarChart"); sers = rc.findall(CN + "ser")
rc2 = etree.fromstring(etree.tostring(rc)); rc2s = rc2.findall(CN + "ser")
rc2.find(CN + "radarStyle").set("val", "marker")
for sr in sers[1:]: rc.remove(sr)
rc2.remove(rc2s[0]); rc.addnext(rc2)
for ax_id in rc2.findall(CN + "axId"): pass
def sline(ser, color, fill=None):
    sp = ser.find(CN + "spPr")
    if sp is None: sp = etree.SubElement(ser, CN + "spPr"); ser.find(CN + "tx").addnext(sp) if ser.find(CN + "tx") is not None else None
    for c in list(sp): sp.remove(c)
    if fill: f = etree.SubElement(sp, T.A + "solidFill"); etree.SubElement(f, T.A + "srgbClr").set("val", fill)
    ln = etree.SubElement(sp, T.A + "ln"); ln.set("w", "28575"); f = etree.SubElement(ln, T.A + "solidFill"); etree.SubElement(f, T.A + "srgbClr").set("val", color)
    ln2 = etree.SubElement(ln, T.A + "round")
    mk = ser.find(CN + "marker")
    if mk is None: mk = etree.Element(CN + "marker"); sp.addnext(mk)
    for c in list(mk): mk.remove(c)
    etree.SubElement(mk, CN + "symbol").set("val", "none")
sline(sers[0], NAVY, "DCE1F7")
for sr, col in zip(rc2.findall(CN + "ser"), (BLUE, "A0A0A0")): sline(sr, col)
# axes: no labels, no lines, max 10
for va in cs.iter(CN + "valAx"):
    sc = va.find(CN + "scaling"); [sc.remove(c) for c in sc.findall(CN + "max") + sc.findall(CN + "min")]
    etree.SubElement(sc, CN + "max").set("val", "10"); etree.SubElement(sc, CN + "min").set("val", "0")
    sc.find(CN + "orientation").addnext(sc.find(CN + "max")); sc.find(CN + "max").addnext(sc.find(CN + "min"))
for ax in list(cs.iter(CN + "valAx")) + list(cs.iter(CN + "catAx")):
    for t in ("majorGridlines",): [ax.remove(e) for e in ax.findall(CN + t)]
    d = ax.find(CN + "delete"); d.set("val", "1")
pa = cs.find(".//" + CN + "plotArea"); lay = pa.find(CN + "layout")
if lay is None: lay = etree.Element(CN + "layout"); pa.insert(0, lay)
for c in list(lay): lay.remove(c)
ml = etree.SubElement(lay, CN + "manualLayout"); etree.SubElement(ml, CN + "layoutTarget").set("val", "inner")
for t in ("xMode", "yMode"): etree.SubElement(ml, CN + t).set("val", "edge")
for t, v in zip("xywh", (25 / 250, 25 / 250, 200 / 250, 200 / 250)): etree.SubElement(ml, CN + t).set("val", "%.4f" % v)
for nm, box, lab, lx, ly in (("Freshness icon", (1000, 222, 1040, 255), "Freshness", 1020, 266), ("Variety icon", (884, 280, 922, 316), "Variety", 906, 329),
                             ("Convenience icon", (1131, 280, 1170, 318), "Convenience", 1155, 329), ("Service icon", (884, 380, 922, 417), "Service", 905, 430),
                             ("Price icon", (1105, 377, 1145, 415), "Price", 1125, 430), ("Taste icon", (1003, 447, 1037, 480), "Taste", 1020, 492)):
    icon(box, nm); C.ctext(lx, ly, lab, 12, "404040", w=120, h=20, name="radar label " + lab)
for y, col, lab in ((403, NAVY, "Xianfeng"), (433, BLUE, "Super-\nmarkets"), (478, "A0A0A0", "Traditional\ngroceries")):
    C.rect(762, y - 6, 13, 13, line=col, lw=2.25, name="legend key " + lab.replace("\n", ""))
    C.text(782, y - 12 if "\n" not in lab else y - 19, 110, 24 if "\n" not in lab else 38, lab, 12, "404040", align="l", name="legend " + lab.replace("\n", ""), spacing=0.85)
rt(1226, 242, 180, 236, [[("According to customer research (N=276), Xianfeng’s customers tend to consider ", {}), ("freshness taste, service and convenience", BI),
                          (" more in their decision-making process.", {})]], 14.5, anchor="t", spacing=1.08, name="radar comment")
# ---- section 3: type cards
cards = ((65, 487, "Type 1", "Lucy", "37", (76, 575, 136, 655), [[("- ", B), ("City", B), (": Hangzhou", {})], [("- ", B), ("Income", B), (": Middle+", {})],
          [("- ", B), ("Criteria", B), (": Freshness", {})], [("- ", B), ("Occasions to buy", B), (":", {})], [("   On the way from work / to", {})], [("pick up children", {})]], 216, 532),
         (494, 921, "Type 2", "Alice", "26", (502, 572, 567, 655), [[("- ", B), ("City", B), (": Shanghai", {})], [("- ", B), ("Income", B), (": Middle", {})],
          [("- ", B), ("Criteria", B), (": Taste & service", {})], [("- ", B), ("Occasions to buy", B), (":", {})], [("   For afternoon eating", {})]], 660, 536),
         (933, 1409, "Type 3", "Carol", "47", (940, 572, 1006, 655), [[("- ", B), ("City", B), (": Yangzhou (", {}), ("Tier3", BI), (")", {})], [("- ", B), ("Income", B), (": High", {})],
          [("- ", B), ("Criteria", B), (": Freshness & convenience", {})], [("- ", B), ("Occasions to buy", B), (":", {})], [("   On the way home from work", {})]], 1090, 536))
for x0, x1, ty, name, age, ibox, lines, tx, ty0 in cards:
    C.rect(x0, 528, x1 - x0, 145, fill=PANEL, name=ty + " card")
    C.text(x0 + 30 if ty == "Type 1" else x0 + 38, 538, 100, 34, ty, 18, "000000", bold=True, name=ty + " label", align="l")
    icon(ibox, ty + " person icon", thr=560)
    C.ctext(ibox[2] + 40 if ty == "Type 1" else ibox[2] + 40, 601, name, 18, "000000", w=90, h=30, bold=True, name=ty + " name")
    C.ctext(ibox[2] + 40, 634, age, 16, "000000", w=60, h=26, name=ty + " age")
    rt(tx, ty0, x1 - tx - 6, 134, lines, 14, spacing=0.93, anchor="t", name=ty + " profile")
for (cx, lab) in ((265, "Current Customer"), (710, "Promising Growing Potential"), (1170, "High Growing Potential")):
    C.poly([(cx - 135, 679), (cx + 135, 679), (cx + 115, 692), (cx - 115, 692)], "8EA0B8", name="chevron " + lab)
    C.ctext(cx, 710, lab, 15.5, "000000", w=360, h=26, bold=True, name="potential " + lab)
rt(66, 724, 418, 38, [[("✓   Consolidate Type 1 customer base", BI)]], 13.5, align="c", name="conclusion type 1")
rt(508, 725, 897, 38, [[("✓   Further capture Type 2 and Type 3 customers with store expansion & site selection", BI)]], 13.5, align="c", name="conclusion type 2 and 3")
C.text(65, 786, 700, 22, "Source: Customer Survey, iMedia Research, TrueNorth Analysis", 11.5, TXT, align="l", name="source")
icon((1286, 783, 1462, 820), "TrueNorth logo", thr=650)
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_tn6.py). Radar values measured from the original polygons on a 0-10 scale (the original shows no scale)."
prs.save(out)
