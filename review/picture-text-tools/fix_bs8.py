"""fix_bs8.py in.pptx out.pptx n8_native.png crops/ : BSTORM slide 8 (Place: city coverage) redrawn natively.
The rebuilt slide was OCR text over traced dots and a picture of the left panel: 'Criteria for Urban Senior Care
Center?', lost '+' signs and '(>=', city names at 7-13 pt, 'Talyuan', 'Huizho', Xi'an missing, a smeared footer.
Now native: title with its letter tag, current-performance bullets, the coverage panel (the two centre-type photos
are crops of the original with their text inpainted, the pin icon a crop), the call-out, the two red criteria banners
with their pink panels, and the city map: native axes, the L-shaped dashed 'Prioritized' frame, a dot and a label
for every city (label positions read from the original page by OCR, dots measured from its pixels)."""
import sys
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
sys.path.insert(0, "/tmp/bs/tools"); from bs_common import *
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[7]; P = Page(prs, s, native, crops); C = P.C
for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
RD, BAN, PINK, B = "B21F35", "B21F35", "FDEEF1", {"b": True}
def R(t, b=True): return (t, {"color": RD, "b": b})
def dash(ln, kind="dash"):
    etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + "prstDash").set("val", kind); return ln
def arrow(ln):
    etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + "tailEnd", type="triangle", w="med", len="med"); return ln
C.rect(8, 13, 32, 31, fill="C8102E", name="letter tag"); C.text(8, 13, 32, 31, "A", 17, "FFFFFF", bold=True, name="letter tag text")
C.text(52, 6, 1390, 94, [[("Place: ", B), ("DAJIA should leverage its light-asset model to increase city coverage,", {})], "growing two types of senior care centers in parallel"],
       25.5, "000000", align="l", name="title", spacing=0.95)
C.rect(0, 105, 1426, 2, fill="D24B5A", name="title rule")
# ---- left: current performance
C.ctext(368, 138, "DAJIA’s Current Performance", 16, "000000", w=500, h=28, bold=True, name="performance header"); C.line(43, 158, 686, 158, "404040", 1.25, name="performance rule")
P.bullets(46, 165, 640, 120, [[("Business Model: ", B), ("Build a ", {}), R("sustainable"), (" business model for senior living community with ", {}), R("a light-asset dominated model")],
          [("Layout Strategy: ", B), ("Starting ", {}), R("with small-scale pilot projects"), (", and promoting quick capital turnover to balance finances", {})]],
          14, nm="performance bullets", marl=34, ind=34, spacing=1.15)
C.rect(36, 293, 650, 217, fill="F2F1F6", name="coverage panel"); C.line(361, 298, 361, 505, "FFFFFF", 2.0, name="coverage panel divider")
C.ctext(198, 314, "Good Business Stream", 14.5, "1A1A1A", w=300, h=26, bold=True, name="stream heading")
for i, (b, t) in enumerate((((62, 335, 333, 413), "Travel Retirement Center\n(Located in Scenic Area)"), ((62, 422, 333, 502), "Urban Senior Care Center\n(Located in City Center)"))):
    P.picture(P.detext(b, thr=520, sat=60), b, "centre type photo %d (crop of the original, text removed)" % (i + 1))
    C.text(b[0], b[1], b[2] - b[0], b[3] - b[1], t, 13.5, "FFFFFF", name="centre type %d" % (i + 1), spacing=0.95)
C.rect(364, 396, 20, 44, fill="ADADAD", shape=MSO_SHAPE.CHEVRON, name="coverage chevron")
pin = (388, 387, 448, 447); P.picture(P.ncrop(pin), pin, "location pin icon (crop of the original)")
C.ctext(524, 314, "But Limited Coverage", 14.5, "6E6D71", w=300, h=26, bold=True, name="coverage heading")
C.ctext(533, 360, "3 Travel Retirement Centers", 14, "6E6D71", w=300, h=26, bold=True, name="coverage travel")
C.text(460, 407, 220, 26, "10 Urban Centers", 14, "6E6D71", align="l", bold=True, name="coverage urban")
C.ctext(513, 477, [[("Only 13 Centers", {"color": RD}), (" in Total", {})]], 14, "6E6D71", w=300, h=26, bold=True, name="coverage total")
C.rect(36, 521, 650, 74, fill="FFFFFF", line="D9D9D9", lw=1.0, name="call-out box")
C.text(40, 523, 642, 70, [[("DAJIA should leverage its light asset advantage to", {})], [("seize the market coverage promptly", {"color": RD})]], 16, "000000", bold=True, name="call-out", spacing=1.02)
C.poly([(331, 603), (401, 603), (366, 621)], "EA8697", name="call-out arrow")
# ---- criteria banners
def banner(x0, y0, x1, y1, n, t, cx, cy):
    C.rect(x0, y0, x1 - x0, y1 - y0, fill=BAN, name="criteria banner %s" % n)
    C.text(x0 + 22, y0, x1 - x0 - 26, y1 - y0, [[(t, {}), (n, {"size": 12, "b": True})]], 16, "FFFFFF", align="l", bold=True, name="criteria banner text %s" % n)
    C.rect(cx - 14, cy - 14, 28, 28, fill="C8102E", line="FFFFFF", lw=1.5, shape=MSO_SHAPE.OVAL, name="criteria badge %s" % n)
    C.text(cx - 14, cy - 15, 28, 28, n, 14, "FFFFFF", name="criteria badge number %s" % n)
banner(36, 630, 686, 672, "1", "City Selection Criteria for Travel Retirement Center", 38, 639)
banner(712, 119, 1427, 161, "2", "City Selection Criteria for Urban Senior Care Center", 718, 129)
for sh in s.shapes:
    if sh.name.startswith("criteria banner text"):
        r = sh.text_frame.paragraphs[0].runs[1]; r.font._rPr.set("baseline", "30000")
C.rect(36, 672, 650, 95, fill=PINK, name="travel criteria panel"); dash(C.line(333, 680, 333, 762, "D9A9B2", 1.0, name="travel criteria divider"))
C.text(60, 683, 270, 26, "1. Customer Preference", 14.5, RD, align="l", bold=True, name="customer preference")
C.text(60, 707, 270, 54, "✓   Natural scenery\n✓   Unique culture", 14, "1A1A1A", align="l", anchor="t", name="customer preference items", spacing=1.0)
C.text(357, 683, 320, 26, "2. Strategic Synergy", 14.5, RD, align="l", bold=True, name="strategic synergy")
C.text(357, 707, 325, 54, "✓   Encompassing cities where\n      DAJIA Insurance operates", 14, "1A1A1A", align="l", anchor="t", name="strategic synergy items", spacing=1.0)
C.rect(712, 161, 715, 129, fill=PINK, name="urban criteria panel"); dash(C.line(1166, 168, 1166, 285, "D9A9B2", 1.0, name="urban criteria divider"))
C.text(736, 178, 420, 26, [[("1. Market Attractiveness", {}), ("3", {"size": 10})]], 14.5, RD, align="l", bold=True, name="market attractiveness")
C.text(736, 203, 425, 80, ["+ No. of households with seniors aged 60+", [("+ No. of HNW", {}), ("4", {"size": 9}), (" (≥ 6 Mn RMB) households", {})], "+ WTP for city senior care center"],
       13.5, "1A1A1A", align="l", anchor="t", name="market attractiveness items", spacing=1.05)
C.text(1188, 178, 230, 26, "2. Feasibility", 14.5, RD, align="l", bold=True, name="feasibility")
C.text(1188, 203, 235, 55, ["+ No. of tier-3A hospital", "- Average rental price"], 13.5, "1A1A1A", align="l", anchor="t", name="feasibility items", spacing=1.05)
for sh in s.shapes:
    if sh.name in ("market attractiveness", "market attractiveness items"):
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                if r.text in ("3", "4"): r.font._rPr.set("baseline", "30000")
# ---- city map
arrow(C.line(731, 740, 731, 300, "232323", 1.25, name="attractiveness axis")); arrow(C.line(731, 740, 1414, 740, "232323", 1.25, name="feasibility axis"))
C.rect(725, 376, 13, 7, fill="FFFFFF", name="axis break gap"); C.line(724, 384, 738, 378, "232323", 1.0, name="axis break"); C.line(724, 380, 738, 374, "232323", 1.0, name="axis break")
for cy, t, b in ((330, "High", False), (520, "Market Attractiveness", True), (713, "Low", False)):
    tb = C.text(717 - 90, cy - 11, 180, 22, t, 12, "1A1A1A", bold=b, name="attractiveness " + t, wrap=False); tb.rotation = 270
C.ctext(755, 756, "Low", 12, "1A1A1A", w=60, h=22, name="feasibility low"); C.ctext(1072, 756, "Feasibility", 12, "1A1A1A", w=120, h=22, bold=True, name="feasibility label")
C.ctext(1385, 756, "High", 12, "1A1A1A", w=60, h=22, name="feasibility high")
fr = s.shapes.build_freeform(C.E(929), C.E(301))
fr.add_line_segments([(C.E(1427), C.E(301)), (C.E(1427), C.E(474)), (C.E(1207), C.E(474)), (C.E(1207), C.E(411)), (C.E(929), C.E(411))], close=True)
f = fr.convert_to_shape(); f.name = "prioritized frame"; f.fill.background(); f.line.color.rgb = __import__("pptx").dml.color.RGBColor.from_string("C0273F"); f.line.width = Pt(1.75); f.line.dash_style = 4
C.rect(1006, 400, 128, 22, fill="FFFFFF", name="prioritized label backing")
C.ctext(1070, 411, "Prioritized", 14, "B21F35", w=128, h=22, bold=True, name="prioritized label")
red_dots = ((1037, 309), (996, 325), (1067, 340), (1310, 357), (1226, 433), (1391, 451))
pink_dots = ((890, 490), (994, 532), (1068, 536), (964, 537), (1109, 546), (1392, 557), (1171, 560), (1246, 569), (1166, 573), (1039, 580), (1106, 586), (1262, 586), (1250, 586), (1238, 586),
             (1058, 601), (1396, 607), (1145, 612), (1206, 612), (986, 633), (1003, 640), (1222, 648), (1034, 651), (1178, 672), (1029, 677), (1334, 678), (1152, 686), (1015, 687), (1179, 695),
             (957, 700), (1037, 703), (912, 727), (1091, 733), (1123, 628), (1416, 558))
for x, y in red_dots: C.rect(x - 4.5, y - 4.5, 9, 9, fill="C8102E", shape=MSO_SHAPE.OVAL, name="city dot prioritized")
for x, y in pink_dots: C.rect(x - 3.5, y - 3.5, 7, 7, fill="F2B8C4", shape=MSO_SHAPE.OVAL, name="city dot")
C.line(1042, 309, 1058, 304, "1A1A1A", 0.75, name="Shanghai leader"); C.line(1395, 563, 1408, 560, "1A1A1A", 0.75, name="Xi'an leader")
big = (("Shanghai", 1061, 306), ("Shenzhen", 956, 332), ("Beijing", 1078, 332), ("Chongqing", 1320, 347), ("Chengdu", 1236, 423), ("Tianjin", 1361, 423), ("Guangzhou", 1292, 450))
for t, x, y in big: C.text(x, y, 110, 22, t, 12.5, "1A1A1A", align="l", name="city " + t)
small = (("Hangzhou", 898, 483), ("Suzhou", 1004, 525), ("Ningbo", 943, 544), ("Nantong", 1043, 539), ("Weifang", 1119, 539), ("Shijiazhuang", 1209, 548), ("Shenyang", 1352, 537),
         ("Dalian", 1066, 561), ("Nanjing", 1113, 557), ("Harbin", 1331, 553), ("Qingdao", 1180, 563), ("Xi’an", 1366, 568), ("Wenzhou", 975, 575), ("Yantai", 1061, 575),
         ("Baoding", 1125, 576), ("Jinan", 1205, 580), ("Xuzhou", 1273, 580), ("Wuhan", 1370, 585), ("Wuxi", 1066, 593), ("Fuzhou", 1152, 595), ("Changchun", 1219, 594),
         ("Zhengzhou", 1320, 600), ("Jinhua", 989, 613), ("Shaoxing", 1047, 612), ("Hefei", 1139, 620), ("Changsha", 1175, 618), ("Quanzhou", 916, 626), ("Kunming", 1231, 641),
         ("Jiaxing", 984, 646), ("Changzhou", 1044, 644), ("Nanning", 1134, 636), ("Nanchang", 1185, 664), ("Huizhou", 1038, 670), ("Taiyuan", 1344, 670), ("Guiyang", 1096, 680),
         ("Dongguan", 945, 679), ("Lanzhou", 1189, 689), ("Xiamen", 966, 694), ("Zhongshan", 1044, 696), ("Linyi", 1078, 716), ("Zhuhai", 921, 720))
for t, x, y in small: C.text(x, y - 1, 90, 17, t, 9.5, "404040", align="l", name="city " + t)
# ---- notes and footer
P.footer("9", "Source: National Bureau of Statistics, National Health Commission, Hurun Report, Creprice, BSTORM Analysis",
         "Notes: 1. See Appendix 6&7 for detailed expansion plan; 2. Only tier 1-2 cities where DAJIA’s target customers live are considered; 3. “+” means positively correlated relationship exists, “-” vice versa; 4. HNW means high-net-worth")
for sh in s.shapes:
    if sh.name == "notes":
        sh.top = C.E(772); sh.width = C.E(1395)
        for r in sh.text_frame.paragraphs[0].runs: r.font.size = Pt(8.5)
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_bs8.py). City label positions read from the original page; the original's 'relationship exits' corrected to 'exists'; the scroll bar over the screenshot's footer is not copied."
prs.save(out)
