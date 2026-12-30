"""fix_cvcj14.py in.pptx out.pptx : CVCJ reference slide 14 (JORU's potential Engine 2 / CSV), redrawn natively.
The rebuild kept the content as one page snapshot with OCR text over it (83 words only in its pixels: half-erased
bullets, 'Three ways to practice CSV' and parts of 'Value chain productivity' missing, mixed sizes and bold, the title
running into 'Potential Engine 2'). Now every band, box, label, bullet, dashed divider and the CSV > CSR line is
native, measured from the original page (the slide area of the 1754 px PDF page image, x 1.0222 to slide units).
Arial as in the original: title 26 pt, section heads 18 pt, panel heads 16 pt bold, body 14 pt, the three ways 16 pt."""
import sys, os, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
import tn_native as T
T.FONT = "Arial"
from tn_native import Canvas, A
prs = Presentation(sys.argv[1]); s = prs.slides[13]; W = prs.slide_width / 1471
for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
c = Canvas(prs, s)
DR, TXT, GRY = "A8323A", "1A1A1A", "B0B0B0"
R_ = {"b": True, "color": DR}; B_ = {"b": True}
def para(x, y, w, h, paras, size=14, bullets=False, marl=32, gap=0, anchor="t", align="l", spacing=1.0, name=None, color=TXT):
    tb = c.text(x, y, w, h, [[(t, {k: v for k, v in o.items()}) for t, o in p] for p in paras], size, color, align=align, anchor=anchor, name=name, spacing=spacing)
    for i, (src, p) in enumerate(zip(paras, tb.text_frame.paragraphs)):
        if i and gap: p.space_before = Pt(gap)
        isb = bullets and not any(o.get("nob") for _, o in src)
        if isb:
            pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(c.E(marl))); pPr.set("indent", str(-c.E(marl)))
            etree.SubElement(etree.SubElement(pPr, A + "buClr"), A + "srgbClr", val=TXT)
            etree.SubElement(pPr, A + "buFont").set("typeface", "Arial"); etree.SubElement(pPr, A + "buChar").set("char", "\u2022")
    for p in tb.text_frame.paragraphs:          # '\u00a6' = line break as in the original
        for r in list(p.runs):
            if "\u00a6" in r.text:
                parts = r.text.split("\u00a6"); r.text = parts[0]; prev = r._r
                for part in parts[1:]:
                    br = etree.Element(A + "br"); prev.addnext(br); nr = copy.deepcopy(r._r); nr.find(A + "t").text = part; br.addnext(nr); prev = nr
    return tb
def dashed(x1, y1, x2, y2, col=DR, lw=1.5):
    ln = c.line(x1, y1, x2, y2, col, lw, name="dashed divider"); etree.SubElement(ln._element.spPr.find(A + "ln"), A + "prstDash").set("val", "dash")
def vlabel(x0, y0, x1, y1, fill, text):
    c.rect(x0, y0, x1 - x0, y1 - y0, fill=fill, name="row box " + text.replace("\n", " "))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; w, h = y1 - y0, x1 - x0
    tb = c.text(cx - w / 2, cy - h / 2, w, h, text, 16, "FFFFFF", bold=True, name="row label " + text.replace("\n", " "), spacing=0.95); tb.rotation = 270
# title
c.text(14, 12, 1440, 96, ["JORU's potential Engine 2 are elderly care consulting, outsourcing services, and",
       "product distribution. Under CSV, we can balance economic & social value"], 26, "000000", align="l", anchor="t", name="title", spacing=0.98)
c.rect(0, 116, 1403, 2.5, fill=DR, name="title rule")
c.poly([(10, 132), (34, 132), (45, 142), (34, 152), (10, 152), (21, 142)], DR, "section chevron")
c.text(56, 128, 500, 28, "Potential Engine 2", 18, "000000", align="l", bold=True, name="section head")
c.rect(10, 159.5, 711, 3, fill=DR, name="section rule")
dashed(754, 130, 754, 775)
# left column
vlabel(23, 175, 92, 345, "A61E22", "Elderly care\nconsultant"); vlabel(23, 365, 92, 556, "595959", "Outsourcing\nservice"); vlabel(23, 568, 92, 767, "9B9B9B", "Product\ndistributor")
c.rect(100, 175, 648, 88, fill="DCDCDC", name="band own team"); c.rect(100, 265, 648, 80, fill="F3D5D8", name="band insurance")
para(104, 180, 642, 84, [[("JORU's own team:", R_), ("  Building a ", {}), ("personalized pension fund management consultant", B_), (" to give tailored financial plans: including insurance purchase,  suitable products and service plans", {})]], name="own team")
para(104, 270, 642, 76, [[("Cooperate with insurance companies:", R_), (" Providing ", {}), ("talent training", B_), (" and transportation for ", {}), ("wealth management consultant", B_), (";  the company will be prioritized for the purchase of insurance", {})]], name="insurance")
for (x0, x1, y0, y1, head, body) in ((100, 418, 365, 458, "Project Design Schemes", "Design scheme for the elderly care project building"),
                                     (425, 748, 365, 458, "Organization operation", "Contract operation management in PPP pattern"),
                                     (100, 418, 463, 556, "Data research report", "JORU\u2018s research center generate reports"),
                                     (425, 748, 463, 556, "Talent training course", "Charged for personnel training courses")):
    c.rect(x0, y0, x1 - x0, y1 - y0, fill="EFEFEF", name="service box")
    para(x0 + 1, y0 + 3, x1 - x0 - 2, y1 - y0 - 4, [[(head, {"b": True, "nob": True, "size": 16})], [(body, {})]], bullets=True, name="service " + head)
c.rect(100, 568, 648, 199, fill="FFFFFF", line="A6A6A6", lw=1.0, name="distributor box")
para(116, 580, 625, 186, [[("Cooperate with pension products companies to ", {"size": 16, "nob": True}), ("sell related products", {"b": True, "color": DR, "size": 16})],
                          [("Products list", {"b": True, "size": 16, "nob": True})],
                          [("Health equipment:", B_), (" Glucometer/Blood pressure monitor/Smart bracelet for the elderly", {})],
                          [("Daily use:", B_), (" Wheelchair/Massor/Hearing-aid", {})], [("Health food:", B_), (" Therapeutic diet/Herbal tea/Nutraceutical", {})]],
     bullets=True, marl=35, name="distributor", spacing=0.95)
# right column
b = c.rect(830, 122, 554, 42, fill=DR, name="philosophy bar", shape=MSO_SHAPE.ROUNDED_RECTANGLE); b.adjustments[0] = 0.15
c.text(830, 122, 554, 42, "JORU\u2018s Enterprise Philosophy", 18, "FFFFFF", bold=True, name="philosophy")
c.rect(762, 167, 690, 57, fill="F2D4D8", name="band csv")
tb = c.text(845, 150, 600, 78, [[("C", {"size": 42}), ("reating ", {"b": True, "size": 20}), ("S", {"size": 42}), ("hared ", {"b": True, "size": 20}), ("V", {"size": 42}), ("alue ", {"b": True, "size": 20}),
                                 (">", {"b": True, "size": 36}), (" CSR", {"b": True, "size": 34})]], 18, TXT, align="l", anchor="b", name="CSV > CSR")
for r in tb.text_frame.paragraphs[0].runs:
    if r.text in ("C", "S", "V"):
        r.font.color.rgb = __import__("pptx").dml.color.RGBColor(0xFF, 0xFF, 0xFF)
        rPr = r._r.get_or_add_rPr(); ln = etree.Element(A + "ln", w="9525"); etree.SubElement(etree.SubElement(ln, A + "solidFill"), A + "srgbClr", val="8C8C8C")
        rPr.insert(0, ln)
c.rect(762, 225, 690, 172, fill="EFEFEF", name="panel csv")
para(776, 231, 330, 165, [[("Create both ", {}), ("economic value", R_), (" and ", {}), ("society value", R_)], [("Discard the \"social responsibility\" mentality", {})],
                          [("Embedded ", {}), ("CSV mind", R_), (" into enterprise management", {})]], bullets=True, name="csv bullets")
dashed(1108, 229, 1108, 395)
para(1119, 231, 330, 165, [[("Traditional concept:", {"b": True, "color": DR, "size": 16})], [("Opposite relationship", B_), (" between enterprise and the society", {})],
                           [("CSV", {"b": True, "color": DR, "size": 16})], [("To be a ", {}), ("responsible enterprise", B_), (" ", {}), ("not", R_), (" a charitable donors", {})]], name="csr vs csv")
b = c.rect(772, 423, 680, 352, line="595959", lw=1.5, name="three ways frame", shape=MSO_SHAPE.ROUNDED_RECTANGLE); b.adjustments[0] = 0.12
b = c.rect(913, 403, 389, 37, fill=DR, name="three ways bar", shape=MSO_SHAPE.ROUNDED_RECTANGLE); b.adjustments[0] = 0.12
c.text(913, 403, 389, 37, "Three ways to practice CSV", 18, "FFFFFF", bold=True, name="three ways")
dashed(1008, 452, 1008, 765); dashed(1230, 452, 1230, 765)
for (cx, x0, x1, L, head, items, grey) in ((797, 780, 1003, "A", "Re-examine the\nproduct&market:", ["Product benefits\u00a6customers", "Create product\u00a6to meet\u00a6customer needs"], ["- SPV strategy", "- Technology\nstrategy"]),
                                           (1034, 1013, 1226, "B", "Value chain\nproductivity:", ["New ways of operating to deliver value in the enterprise value chain"], ["- Talent strategy", "- Marketing\nstrategy"]),
                                           (1254, 1236, 1448, "C", "Promote local\ndevelopment:", ["Improve the local business environment and bring benefits to the areas covered by enterprises"], ["- Location\nstrategy"])):
    c.rect(cx - 12, 457, 24, 24, fill=DR, line="FFFFFF", lw=1.5, name="letter circle", shape=9); c.ctext(cx, 469, L, 13, "FFFFFF", w=24, h=24, bold=True, name="letter " + L)
    c.text(cx + 8, 452, x1 - cx - 4, 58, head, 16, TXT, bold=True, name="way head " + L, spacing=0.98)
    para(x0 + 4, 514, x1 - x0 - 6, 160, [[(t, {"size": 15.5})] for t in items], bullets=True, marl=31, name="way bullets " + L, spacing=0.95)
    gl = []
    for g in grey: gl += g.split("\n")
    c.text(x0, 670 if L != "C" else 706, x1 - x0, 90, gl, 18, GRY, bold=True, name="way strategies " + L, anchor="t", spacing=0.95)
# footer
c.rect(0, 786, 1471, 1.5, fill="C8C8C8", name="footer rule")
c.text(23, 797, 400, 24, "Source: CVCJ-A Analysis", 14, GRY, align="l", name="source")
c.text(1100, 797, 220, 24, "Team: CVCJ-A", 14, DR, align="r", bold=True, name="team")
c.text(1420, 797, 40, 24, "12", 14, DR, align="r", bold=True, name="page number")
prs.save(sys.argv[2])
