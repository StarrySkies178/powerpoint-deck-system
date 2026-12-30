"""fix_sb11.py in.pptx out.pptx n11.png crops/ : Shibaco slide 11 (why / where / how vending machines) redrawn natively.
The original slide is one picture (2268 x 1280) and the rebuild kept most of it under OCR text: 'Genki's # of VM ='
lost its '=' and '*', 'Priority: Citye> City e>', the scatter's labels misplaced, the school panel's text smeared into
blotches. Now native: title, the three chevron heads, the why-panel (numbered reasons, arrows, result boxes, a
broken-axis VM-per-country bar), the VM-growth columns (heights measured from the original; it prints totals only),
key assumption, attractiveness text with coloured city dots, the max-VM x development scatter (every dot placed
from the original, dashed cluster boxes, labels), and the two format panels (photos are crops with their text
inpainted, labels native). Title badge and footer logos are crops."""
import sys, numpy as np, cv2
from PIL import Image
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
sys.path.insert(0, "/tmp/h3/tools"); import tn_native as T
T.FONT = "Arial"
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[10]
for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
s.background.fill.solid(); s.background.fill.fore_color.rgb = RGBColor.from_string("FFFFFF")
C = T.Canvas(prs, s); NAT = Image.open(native).convert("RGB"); SC = NAT.size[0] / 1471
INK, RD, RL, BL, GR, LG = "1A1A1A", "C62F1D", "CB301F", "2E3192", "A7A5A5", "D3D1D3"
B = {"b": True}; R = {"color": RD, "b": True}
def ncrop(b): return NAT.crop(tuple(int(round(v * SC)) for v in b))
def pic(img, b, nm):
    p = "%s/%s.png" % (crops, nm.split(" (")[0].replace(" ", "_")); img.save(p)
    sh = s.shapes.add_picture(p, C.E(b[0]), C.E(b[1]), C.E(b[2] - b[0]), C.E(b[3] - b[1])); sh.name = nm; return sh
def tight(b, thr=650):
    a = np.array(ncrop(b)).astype(int); m = a.sum(2) < thr; ys, xs = np.where(m)
    return (b[0] + (xs.min() - 1) / SC, b[1] + (ys.min() - 1) / SC, b[0] + (xs.max() + 2) / SC, b[1] + (ys.max() + 2) / SC)
def dash(ln, k="dash"): etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + "prstDash").set("val", k); return ln
def tri(x, y, sz=11, col=RD): C.poly([(x, y - sz / 2), (x + sz * 0.85, y), (x, y + sz / 2)], col, name="red pointer")
def bl(x, y, w, h, paras, size, nm, spacing=1.0, anchor="t"):
    tb = C.text(x, y, w, h, paras, size, INK, align="l", anchor=anchor, name=nm, spacing=spacing)
    for p in tb.text_frame.paragraphs:
        pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(C.E(32)))); pPr.set("indent", str(-int(C.E(32))))
        bu = etree.SubElement(pPr, T.A + "buFont"); bu.set("typeface", "Arial"); etree.SubElement(pPr, T.A + "buChar").set("char", "•")
    return tb
# ---- title
b = tight((6, 20, 34, 46), 700); pic(ncrop(b), b, "section B badge (crop of the original)")
C.text(40, 8, 1410, 92, ["In order to get closer to consumers, Genki needs to penetrate more occasions", "such as schools and CBDs with the help of vending machines"], 26, INK, align="l", name="title", spacing=0.98)
C.line(0, 104, 1320, 104, "891004", 1.75, name="title rule"); C.line(1436, 104, 1471, 104, "891004", 1.75, name="title rule end")
C.line(1323, 85, 1433, 85, "891004", 1.75, name="closer tab top"); C.line(1323, 122, 1433, 122, "891004", 1.75, name="closer tab bottom")
C.ctext(1378, 104, "Closer", 16, INK, w=110, h=30, bold=True, name="closer tab")
for x0, x1, a_, b_ in ((50, 452, "Why", " vending machine"), (480, 1018, "Where", " to lay out"), (1050, 1433, "What and how", " to sell")):
    C.text(x0, 128, x1 - x0, 32, [[(a_, {"color": RD}), (b_, {})]], 16, INK, align="l", bold=True, name="column head " + a_)
    C.line(x0 - 8, 167, x1, 167, "404040", 1.5, name="column head rule " + a_)
for x in (446, 1022): C.poly([(x, 133), (x + 8, 133), (x + 18, 144), (x + 8, 155), (x, 155), (x + 10, 144)], RD, name="column chevron")
# ---- why
C.rect(40, 176, 405, 564, line="404040", lw=1.0, dash="sysDot", name="why frame")
for cy, n, head, body, box in ((203, "1", "Closer to consumers", "More likely to feed\nconsumers’\nimmediate demand", "More\nPurchase"),
                               (345, "2", "Reduce reliance on distributors", "Direct sales to\nconsumers through\nself-owned POS", "Less\nReliance"),
                               (491, "3", "Occupy good positions in advance", "Compared with US &\nJapan, # of VM in\nChina is to grow", "Early\nMover")):
    C.rect(50, cy - 12, 24, 24, fill="BF5B47", shape=MSO_SHAPE.OVAL, name="reason badge " + n); C.text(50, cy - 12, 24, 24, n, 12, "FFFFFF", bold=True, name="reason number " + n)
    C.text(84, cy - 14, 362, 28, head, 14, RD, align="l", bold=True, name="reason " + n)
    bl(53, cy + 28, 240, 84, [body.replace("\n", " ")], 14, "reason text " + n, spacing=1.05)
    tri(297, cy + 70, 14)
    bx = C.rect(318, cy + 42, 115, 55, fill="FFFFFF", line="404040", lw=1.0, name="result box " + n)
    ef = etree.SubElement(bx._element.spPr, T.A + "effectLst"); o = etree.SubElement(ef, T.A + "outerShdw")
    for k, v in (("blurRad", "25400"), ("dist", "25400"), ("dir", "2700000"), ("algn", "tl"), ("rotWithShape", "0")): o.set(k, v)
    c = etree.SubElement(o, T.A + "srgbClr"); c.set("val", "000000"); etree.SubElement(c, T.A + "alpha").set("val", "35000")
    C.text(318, cy + 42, 115, 55, box, 14.5, INK, name="result " + n, spacing=0.95)
C.text(53, 598, 250, 26, [[("# of VM (10K)", B)]], 14.5, INK, align="l", name="VM per country title")
C.line(76, 712, 422, 712, "404040", 1.25, name="VM baseline")
for cx, val, col in ((134, 530, LG), (249, 415, LG), (364, 35, RL)):   # to scale (the original broke the US and Japan bars without need)
    h = val * 62 / 530; top = 712 - h; v = str(val)
    C.rect(cx - 33, top, 66, h, fill=col, name="VM bar " + v)
    C.ctext(cx, top - 13, v, 12.5, INK, w=60, h=20, name="VM value " + v)
for cx, t in ((134, "US"), (249, "Japan"), (364, "China")): C.ctext(cx, 726, t, 12.5, INK, w=80, h=20, name="country " + t)
# ---- where: VM growth
tri(472, 203); C.text(498, 189, 500, 28, "Genki’s # of VM in Tier 1-1.5 cities in 5 yrs.", 14.5, RD, align="l", bold=True, name="VM growth title")
C.line(480, 309, 960, 309, "404040", 1.25, name="VM growth baseline")
for cx, total, share, lab in ((558, 36710, 0.23, "36,710"), (720, 110131, 0.28, "110,131"), (880, 194717, 0.32, "194,717")):   # to scale; schools share measured
    h = total * 63 / 194717; top = 309 - h; red_to = top + h * share
    C.rect(cx - 44, top, 88, h, fill="C9C7C9", name="VM growth column " + lab); C.rect(cx - 44, top, 88, red_to - top, fill=RL, name="VM growth schools part " + lab)
    C.ctext(cx, top - 14, lab, 13, INK, w=100, h=22, name="VM growth total " + lab)
for cx, y in ((558, "2022"), (720, "2024"), (880, "2026")): C.ctext(cx, 325, y, 13.5, INK, w=80, h=22, name="VM growth year " + y)
C.text(938, 244, 80, 24, "Schools", 13, INK, align="l", name="VM growth legend schools"); C.text(938, 276, 80, 24, "CBDs", 13, INK, align="l", name="VM growth legend CBDs")
tri(472, 360); C.text(498, 346, 400, 28, "Key Assumption", 14.5, RD, align="l", bold=True, name="key assumption title")
C.text(489, 381, 520, 28, [[("Genki's # of VM ", {}), ("=", {"color": RD}), (" Max # of VM ", {}), ("∗", {"color": RD}), (" Distribution Rate", {})]], 14.5, INK, align="l", name="key assumption")
tri(472, 433); C.text(498, 419, 520, 28, "Attractiveness Landscape of Tier 1-1.5 Cities", 14.5, RD, align="l", bold=True, name="attractiveness title")
tb = bl(482, 452, 530, 80, [[("More attractive: high Max # of VM and economic development", {})],
        [("Priority: City", {}), ("●", {"color": RD}), ("> City", {}), ("●", {"color": BL}), ("> City", {}), ("●", {"color": GR}), (">City", {}), ("●", {"color": LG})]],
        14, "attractiveness points", spacing=1.0)
# ---- scatter
C.line(469, 563, 469, 740, "404040", 1.25, name="scatter y axis"); C.line(469, 740, 1020, 740, "404040", 1.25, name="scatter x axis")
C.text(489, 556, 200, 26, [[("Max # of VM", B)]], 14, INK, align="l", name="scatter y label")
C.text(770, 711, 250, 26, [[("Economic Development", B)]], 14, INK, align="r", name="scatter x label")
for (x0, y0, x1, y1, col, nm) in ((779, 559, 1020, 640, "B03A2E", "prioritized cluster"), (687, 628, 828, 707, "2E3192", "second cluster"),
                                  (624, 635, 686, 735, "8C8C8C", "third cluster"), (475, 677, 613, 737, "B7B5B5", "fourth cluster")):
    C.rect(x0, y0, x1 - x0, y1 - y0, line=col, lw=1.5, dash="dash", name=nm + " box")
dots = (((814, 586), RL), ((844, 591), RL), ((961, 608), RL), ((998, 610), RL), ((712, 640), BL), ((810, 657), BL), ((746, 688), BL), ((689, 691), BL),
        ((599, 671), GR), ((668, 682), GR), ((627, 689), GR), ((643, 698), GR), ((660, 701), GR), ((685, 671), GR),
        ((624, 676), LG), ((558, 709), LG), ((601, 712), LG), ((607, 710), LG), ((617, 706), LG))
for (x, y), col in dots: C.rect(x - 6, y - 6, 12, 12, fill=col, shape=MSO_SHAPE.OVAL, name="city dot")
for t, x, y, w in (("Guangzhou", 692, 574, 116), ("Shenzhen", 788, 599, 100), ("Beijing", 918, 570, 70), ("Shanghai", 926, 618, 94), ("Chengdu", 643, 598, 90),
                   ("Chongqing", 822, 645, 110), ("Suzhou", 772, 676, 90), ("Hangzhou", 638, 705, 100), ("Nanjing", 630, 638, 80), ("Shenyang", 489, 677, 110)):
    if t in ("Chongqing", "Suzhou", "Hangzhou", "Nanjing", "Guangzhou", "Shanghai"):   # these sit across a cluster box edge: a white ground keeps the dashes off the letters
        from PIL import ImageFont
        tw = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 1000).getlength(t) / 1000 * 14 / 0.6527
        C.rect(x - 1, y + 3, tw + 3, 19, fill="FFFFFF", name="city label ground " + t)
    C.text(x, y, w, 24, t, 14, INK, align="l", name="city " + t)
for (xa, ya, xb, yb) in ((952, 597, 958, 605), (986, 624, 994, 614), (752, 688, 770, 688)): C.line(xa, ya, xb, yb, INK, 0.75, name="city leader")
# ---- what and how
for y0, y1, head, rows in ((222, 457, "CBD Format", (("Location", "Office pantry", 269), ("Consumer", "New white collars", 310), ("Design", "Simple color", 351), ("Product", "70% common SKU\n30% new SKU", 402))),
                           (505, 740, "School Format", (("Location", "Classroom buildings,\ndormitories, stadiums", 553), ("Consumer", "Post-00s students", 605), ("Design", "Cool design", 646), ("Product", "60% common SKU\n40% new SKU", 697)))):
    tri(1048, y0 - 23); C.text(1075, y0 - 37, 300, 28, head, 15, INK, align="l", bold=True, name=head + " title")
    im = np.array(ncrop((1048, y0, 1433, y1))); hsv = cv2.cvtColor(im, cv2.COLOR_RGB2HSV)
    m = ((im.astype(int).sum(2) > 470) & (hsv[:, :, 1] < 70)).astype(np.uint8) * 255
    keep = np.zeros_like(m); xs0 = int((1060 - 1048) * SC); xs1 = int((1425 - 1048) * SC)
    for _, _, cy in rows: keep[int((cy - y0 - 22) * SC):int((cy - y0 + 22) * SC), xs0:xs1] = 255
    m = cv2.dilate(m & keep, np.ones((5, 5), np.uint8), 2)
    pic(Image.fromarray(cv2.inpaint(im, m, 6, cv2.INPAINT_TELEA)), (1048, y0, 1433, y1), head + " photo (crop of the original, text removed)")
    C.rect(1048, y0, 385, y1 - y0, fill="000000", name=head + " shade")
    sh = list(s.shapes)[-1]; sf = sh._element.spPr.find(T.A + "solidFill"); etree.SubElement(sf.find(T.A + "srgbClr"), T.A + "alpha").set("val", "35000")
    for lab, val, cy in rows:
        C.text(1066, cy - 14, 130, 28, lab, 14.5, "FFFFFF", align="l", bold=True, name=head + " " + lab)
        C.text(1201, cy - 30, 230, 60, val, 14.5, "FFFFFF", align="l", name=head + " " + lab + " value", spacing=0.98)
C.line(0, 795, 1471, 795, "BFBFBF", 1.0, name="footer rule")
C.text(40, 800, 600, 22, "Source: SHIBA analysis, Lit research, NBS", 11, INK, align="l", name="source")
b = tight((1290, 802, 1416, 822), 700); pic(ncrop(b), b, "Genki Forest and ShibaCo marks (crop of the original)")
C.line(1436, 803, 1436, 819, "8C8C8C", 0.75, name="footer divider"); C.text(1444, 800, 22, 22, "9", 11, "595959", name="page number")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_sb11.py). VM columns drawn to scale, schools/CBDs split measured from the original (it prints totals only); the original's broken US/Japan bars are drawn to scale; scatter dots placed from the original."
prs.save(out)
