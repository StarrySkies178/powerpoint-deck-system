"""H09 build B (clone route): LittleBoat-GREE slide 5 cloned afresh, content changed in place.

Chart 1 (freeform bars in a native group): 5 -> 4 categories (last bar pair removed, the rest re-spaced over the same
axis, bar heights and value labels set from new data on a 0-70 scale). Chart 2: new values on the same 0-30% axis.
Donuts are freeform arcs: their split cannot change, so only their names change (percentages kept). All text new.
Run: python3 -I bench/clone9/H09-column-chart-case-littleboat-gree/B/build.py   (from the repository root)
"""
import copy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
from slideclone import clone_slide, check_clean, remove_shape, replace_text, A_NS, _iter_shapes
from pptx import Presentation
from pptx.util import Emu
from lxml import etree

SRC = os.path.join(ROOT, "Templates", "Case-2017-LittleBoat-GREE-digital.pptx")
OUT = os.path.join(HERE, "candidate.pptx")
IN = 914400

clone_slide(SRC, 5, OUT)
prs = Presentation(OUT)
slide = prs.slides[0]
S = {sh.shape_id: sh for sh in _iter_shapes(slide.shapes)}


def fill(p, segs):
    """Refill one paragraph: segs = [(template run index, text)], each new run a copy of that run's format.
    Line-break/tab structure comes from the text itself; old runs are removed."""
    runs = list(p.runs)
    tm = [copy.deepcopy(r._r) for r in runs]
    for r in runs: p._p.remove(r._r)
    end = p._p.find(f"{{{A_NS}}}endParaRPr")
    for k, text in segs:
        r = copy.deepcopy(tm[k]); r.find(f"{{{A_NS}}}t").text = text
        rpr = r.find(f"{{{A_NS}}}rPr")
        if rpr is not None and rpr.get("spc") and int(rpr.get("spc")) < -20: rpr.attrib.pop("spc")
        if end is not None: end.addprevious(r)
        else: p._p.append(r)


def two_lines(p, text):
    """A second paragraph copied from p (same format), so neither line is a justified line before a break."""
    q = copy.deepcopy(p._p); p._p.addnext(q)
    q.findall(f"{{{A_NS}}}r")[0].find(f"{{{A_NS}}}t").text = text


def paras(sid): return S[sid].text_frame.paragraphs


def set_tabs(p, positions_in):
    tl = p._p.find(f"{{{A_NS}}}pPr/{{{A_NS}}}tabLst")
    for t in list(tl): tl.remove(t)
    for x in positions_in:
        etree.SubElement(tl, f"{{{A_NS}}}tab", pos=str(int(x * IN)), algn="l")


# ---- top bar, title, section numbers ----
fill(paras(98)[0], [(0, "Market Analysis: Smart Home")])
fill(paras(101)[0], [(0, "Strategy 1: Smart retail\tStrategy 2: Smart service")])
fill(paras(95)[0], [(0, "Smart-home buyers spend more, and they now choose appliances on smart features rather than on price")])
fill(paras(3)[0], [(0, "3")])            # the source numbers its third section "2" a second time

# ---- section 1: column chart, 5 -> 4 categories ----
fill(paras(51)[0], [(0, "Smart appliance ownership is rising in both large and smaller cities (%)")])
cats = ["2014", "2016", "2018", "2020E"]
tier1 = [24, 37, 49, 63]
lower = [7, 15, 26, 41]
grey = [15, 17, 19, 21]; red = [16, 18, 20, 22]          # bar pairs kept; 23/24 (2017E) removed
lab_g = [29, 28, 26, 27]; lab_r = [34, 33, 32, 31]       # value labels reused; 30 removed
remove_shape(S[23]); remove_shape(S[24]); remove_shape(S[30])
# the source puts the 2013 urban value "25" as a second paragraph of the legend box: drop it, label 26 takes its job
p25 = paras(48)[1]._p; p25.getparent().remove(p25)
fill(paras(48)[0], [(0, "Tier-1 city households"), (3, "Lower-tier city households")])
paras(48)[0].runs[0]._r.addnext(etree.Element(f"{{{A_NS}}}br"))   # line break: wrap would split "Lower-tier"
base1 = (S[15].top + S[15].height) / IN                  # bar bottom on the x axis
unit1 = (6.9116 - 3.0886) / 70                           # axis 0..70 over the same frame (was 0..35)
x0, x1 = (S[25].left + 76111) / IN, (S[25].left + S[25].width) / IN
slot = (x1 - x0) / 4; bw = S[15].width / IN; gap = (S[16].left - S[15].left) / IN
for i in range(4):
    left = x0 + i * slot + (slot - (gap + bw)) / 2
    for bar, lab, v, dx in ((grey[i], lab_g[i], tier1[i], 0), (red[i], lab_r[i], lower[i], gap)):
        b = S[bar]; h = v * unit1
        b.left = Emu(int((left + dx) * IN)); b.height = Emu(int(h * IN)); b.top = Emu(int((base1 - h) * IN))
        L = S[lab]; fill(L.text_frame.paragraphs[0], [(0, str(v))])
        w = 0.278 if v >= 10 else 0.155
        L.width = Emu(int(w * IN)); L.left = Emu(int((left + dx + bw / 2 - w / 2) * IN))
        L.top = Emu(int((base1 - h - 0.34) * IN))
# y axis 0..70: single-digit boxes widened to the two-digit boxes' place
for sid, t in zip((35, 36, 37, 38, 39, 40, 41, 42), ("0", "10", "20", "30", "40", "50", "60", "70")):
    fill(paras(sid)[0], [(0, t)])
    if t != "0": S[sid].left, S[sid].width = S[37].left, S[37].width
# category labels: box moved so each label centres under its pair; tabs re-set; box widened for "2020E"
cw = {"2014": 0.563, "2016": 0.563, "2018": 0.563, "2020E": 0.699}   # Calibri bold 20 pt
centers = [x0 + i * slot + slot / 2 for i in range(4)]
bl = centers[0] - cw[cats[0]] / 2 - 0.014
S[43].left = Emu(int(bl * IN)); S[43].width = Emu(int(7.0 * IN))
p = paras(43)[0]
set_tabs(p, [centers[i] - cw[cats[i]] / 2 - bl for i in range(1, 4)])
segs = []
for i, c in enumerate(cats):
    segs.append((0, c))
    if i < 3: segs.append((1, "\t"))
fill(p, segs)

# ---- section 2: donuts (freeform arcs: split fixed, names and years change) ----
fill(paras(59)[0], [(0, "Premium buyers who value design and service are the main smart-home users.")])
fill(paras(59)[1], [(0, "Year"), (1, " "), (2, "2016\t"), (3, "Year"), (4, " "), (5, "2020")])
fill(paras(49)[0], [(0, "Premium: 12%")]); two_lines(paras(49)[0], "Upper: 14%")
fill(paras(50)[0], [(0, "Premium: 22%")]); two_lines(paras(50)[0], "Upper: 20%")
S[50].left, S[50].width = Emu(int(15.20 * IN)), Emu(int(2.10 * IN))   # room for "Premium: 22%" on one line
fill(paras(52)[0], [(2, "Share of each buyer tier in smart-home spending")])
fill(paras(57)[0], [(0, "Premium\tUpper\tMiddle")])
fill(paras(58)[0], [(0, "Budget")])

# ---- section 3: column chart, same 5 categories and axis, new data ----
fill(paras(61)[0], [(0, "Buyers now weigh smart features more than price when choosing appliances (%)")])
fill(paras(94)[0], [(0, "2016")]); fill(paras(94)[1], [(0, "2020")])
y2016 = [14, 18, 12, 23, 11]; y2020 = [19, 27, 16, 25, 21]
lab16 = [78, 77, 76, 75, 74]; lab20 = [83, 82, 81, 80, 79]
base2 = (8315466 + 3533131) / IN; unit2 = 3533131 / IN / 30
for i in range(5):
    for bar, lab, v in ((63 + 2 * i, lab16[i], y2016[i]), (64 + 2 * i, lab20[i], y2020[i])):
        b = S[bar]; h = v * unit2
        b.height = Emu(int(h * IN)); b.top = Emu(int((base2 - h) * IN))
        fill(S[lab].text_frame.paragraphs[0], [(0, str(v))])
        S[lab].top = Emu(int((base2 - h - 0.28) * IN))
# category labels: the source starts the first label by marL and the others by tabs, which PowerPoint measures from
# the box edge and LibreOffice from the indent; marL set to 0 and a leading tab instead, so both agree
c85 = ["Energy use", "App control", "Voice control", "Self-clean", "Air quality"]
w85 = [1.121, 1.214, 1.357, 1.005, 1.078]                # Calibri bold 18 pt
p = paras(85)[0]; p._p.find(f"{{{A_NS}}}pPr").set("marL", "0")
pc = [(S[63 + 2 * i].left + S[64 + 2 * i].left + S[64 + 2 * i].width) / 2 / IN for i in range(5)]
set_tabs(p, [pc[i] - w85[i] / 2 - S[85].left / IN for i in range(5)])
fill(p, [(0, "\t" + "\t".join(c85))])
fill(paras(85)[2], [(0, "Source: Industry survey, Little Boat Analysis")])

# ---- definition box ----
fill(paras(97)[0], [(0, "smart-home buyers"), (3, ": households with two or more connected appliances that they run by app or voice; "
                     "they replace appliances sooner and pay more for design and after-sales service.")])
fill(paras(97)[1], [(0, "This group will lead the next wave of appliance upgrades.")])
S[97].text_frame._txBody.find(f"{{{A_NS}}}bodyPr").set("bIns", "91440")   # descenders clear the frame line

prs.save(OUT)
probs = check_clean(OUT)
print("check_clean:", probs)
