"""Build B for H02 (Case-2019-Bainology slide 5): fresh clone, content changed in place.

New content: the same market and brands (logos and trend icons are pictures), moved one year on (2016-2024E),
other units/numbers, new title, headers and trend texts. One item fewer: the market-share panel goes from top 5 to
top 4 brands (the Italina row is removed and the four rows are spread over the panel's height).
Bars and the SSSG line are freeforms that cannot change, so every new number is the old one times a unit factor
(chart 1 x0.7, chart 2 x1.4, chart 3 SSS x0.8) and the axes are relabelled to match: bars stay true to their labels.
Derived numbers (growth %, CAGR, SSSG, totals, CR4) are computed from the new labels.
"""
import os, sys, copy
from types import SimpleNamespace
from lxml import etree

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
from slideclone import (clone_slide, check_clean, replace_text, set_paragraphs, set_cell, remove_shape,
                        _iter_shapes, A_NS)
from pptx import Presentation
from pptx.util import Emu, Inches

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "candidate.pptx")
clone_slide(os.path.join(ROOT, "Templates/Case-2019-Bainology.pptx"), 5, OUT)

prs = Presentation(OUT)
slide = prs.slides[0]
S = {sh.shape_id: sh for sh in _iter_shapes(slide.shapes)}

# Arial advance widths (em), to pad a shorter number with spaces so it keeps the old label's width and centre
W = {**{d: .556 for d in "0123456789"}, ".": .278, " ": .278, "+": .584, "-": .333, "%": .889}
def pad(new, old):
    k = round((sum(W[c] for c in old) - sum(W[c] for c in new)) / W[" "])
    return " " * (k // 2) + new + " " * (k - k // 2) if k > 0 else new

def rep(sid, old, new, keep_width=False):
    replace_text(SimpleNamespace(shapes=[S[sid]]), old, pad(new, old) if keep_width else new)

def move(sid, dy_in=0.0, dx_in=0.0):
    sh = S[sid]; sh.top = sh.top + int(dy_in * 914400); sh.left = sh.left + int(dx_in * 914400)

# ---------------- header strip, title, footer ----------------
rep(80, "Case", "Market"); rep(80, "Background", "Context")
rep(80, "Strategy and Implementation Plan", "Growth Strategy")
rep(80, "Risk and Mitigation", "Risks and Next Steps")
set_paragraphs(S[75], ["Pandora\u2019s growth in Mainland China is slowing as same-store sales fall in a "
                       "fragmented fashion jewelry market"])
set_paragraphs(S[79], ["Pandora Group took over the China business from its distributor in 2016",
                       "DKK/CNY=1.0512   3. SSS: Same Store Sales   4. SSSG: Same Store Sales Growth"])
set_paragraphs(S[74], ["Source: Company Filings, Euromonitor, Deloitte, Morgan Stanley, Jing Daily, Bainology Analysis"])

# ---------------- section 1: market size (stacked bars are one freeform: values x0.7, axis relabelled) -----
set_paragraphs(S[122], ["Fashion jewelry keeps outgrowing fine jewelry in a market no brand dominates"])
rep(107, "2015-", "2016-"); rep(107, "2023E", "2024E"); rep(107, "USD", "EUR")
f1 = 0.7
fine_old = [81.1, 81.2, 86.3, 92.0, 97.5, 104.8, 110.9, 119.3, 127.2]
fash_old = [12.3, 13.2, 14.1, 15.1, 16.1, 17.4, 18.4, 19.8, 21.0]
fine = [round(v * f1, 1) for v in fine_old]; fash = [round(v * f1, 1) for v in fash_old]
tot = [round(a + b, 1) for a, b in zip(fine, fash)]
tot_old = [93.4, 94.4, 100.4, 107.2, 113.6, 122.2, 129.3, 139.1, 148.2]
s = lambda v: f"{v:.1f}"
for i, c in enumerate([1, 3, 5, 7]):                       # table under the first four bars
    set_cell(S[103].table, 0, c, s(fine[i])); set_cell(S[103].table, 1, c, str(2016 + i))
rep(81, "97.5", s(fine[4]), True); rep(98, "104.8", s(fine[5]), True)
for k, i in zip(("110.9", "119.3", "127.2"), (6, 7, 8)): rep(102, k, s(fine[i]), True)
for sid, i in zip((96, 94, 82, 83, 84, 85, 86, 87, 88), range(9)): rep(sid, s(fash_old[i]), s(fash[i]), True)
for sid, idx in ((106, (0, 1)), (101, (2, 3, 4)), (100, (5, 6)), (104, (7, 8))):
    for i in idx: rep(sid, s(tot_old[i]), s(tot[i]), True)
    move(sid, -0.05)                                       # totals sat 0.01-0.03 in on the navy labels
for y in ("2023E", "2022E", "2021E", "2020E", "2019E"):
    rep(105, y, f"{int(y[:4]) + 1}E")
rep(90, "50", "35"); rep(91, "100", "  70"); rep(92, "150", "105")
cagr = lambda a, b, n: (b / a) ** (1 / n) - 1
rep(109, "15-", "19-"); rep(109, "23E", "24E")
rep(113, "7.0", f"{cagr(fash[3], fash[8], 5) * 100:.1f}"); rep(117, "5.8", f"{cagr(fine[3], fine[8], 5) * 100:.1f}")
set_paragraphs(S[182], ["Key Demand Drivers"])
set_paragraphs(S[174], ["Domestic spending", "Shoppers buy at home as price gaps close"])
set_paragraphs(S[176], ["Self-expression", "Buyers choose style over the logo"])
set_paragraphs(S[175], ["Social commerce", "Live-stream sales send shoppers into stores"])
set_paragraphs(S[177], ["Rising incomes", "More first-time buyers enter affordable luxury"])

# ---------------- market share panel: top 5 -> top 4 (one row fewer) ----------------
rep(141, "5", "4"); rep(139, "2018", "2019"); rep(139, "2015", "2016"); rep(140, "2018", "2019")
UNIT = S[126].width / 2.8                                  # EMU per share point (bars are filled text boxes)
share = {  # navy box, pink box: (new 2019, new 2016)
    0: (126, 131, 2.7, 2.1), 1: (127, 132, 1.7, 2.0), 2: (128, 133, 1.5, 1.7), 3: (129, 134, 1.3, 0.7)}
# Pandora had no 2015 bar (a zero tick); the removed Italina row's pink box moves up to hold its 2016 share
S[134].top = S[129].top + S[129].height
for sid in (135, 136): remove_shape(S[sid])
old_txt = {126: "2.8", 131: "2.3", 127: "2.1", 132: "2.3", 128: "1.4", 133: "1.5", 129: "1.4", 134: "0.8"}
for r, (nv, pk, a, b) in share.items():
    for sid, v in ((nv, a), (pk, b)):
        rep(sid, old_txt[sid], s(v)); S[sid].width = int(v * UNIT)
for sid, old, r in ((154, "+0.5", 0), (158, "-0.2", 1), (162, "-0.1", 2), (166, "+1.4", 3)):
    d = share[r][2] - share[r][3]; rep(sid, old, f"{d:+.1f}")
rep(144, "CR5=8.4%", f"CR4={sum(v[2] for v in share.values()):.1f}%")
for sid in (150, 130, 167, 170): remove_shape(S[sid])         # Italina row: logo, bar, badge, badge text
rows = {0: (146, 126, 131, 151, 152, 154), 1: (147, 127, 132, 155, 158), 2: (148, 128, 133, 159, 162),
        3: (149, 129, 134, 163, 166, 173)}
for r, ids in rows.items():                                # spread the four rows over the five-row height
    for sid in ids: move(sid, r * 0.09)

# ---------------- section 2: revenue (bars freeform: values x1.4, axis relabelled) ----------------
set_paragraphs(S[8], ["Pandora\u2019s revenue growth in Mainland China slowed sharply after 2017"])
rep(36, "2015", "2016"); rep(36, "2018", "2019")
set_paragraphs(S[20], ["3.5", "2.8", "2.1", "1.4", "0.7", "0.0"])
rev = [0.4, 1.3, 2.2, 2.8]                                 # 0.3, 0.9, 1.6, 2.0 x1.4, rounded
rep(23, "0.9", s(rev[1])); rep(21, "1.6", s(rev[2])); rep(22, "2.0", s(rev[3]))
for sid, old, i in ((27, "+198%", 1), (31, "+75%", 2), (35, "+24%", 3)):
    rep(sid, old, f"{(rev[i] / rev[i - 1] - 1) * 100:+.0f}%")
# text box 77 holds the 2015 bar label, the year axis and section 3's header: edited run by run
ps77 = S[77].text_frame.paragraphs
ps77[0].runs[0].text = s(rev[0])
yr = ps77[2].runs                                          # 2015, tab, 2016, tab, 2017, tab, 2018
for i, r in enumerate(yr):
    r.text = str(2016 + i // 2) if i % 2 == 0 else " " * 30
# (tabs replaced by 30 spaces each, the same width within 0.02 in: PowerPoint counts these tab stops from the box
#  edge, LibreOffice from the indent, which pushed 2016-2018 off their bars in A; spaces land alike in both)
hr = ps77[4].runs; hr[0].text = "Offline same-store sales fell by 10% in 2019"
for r in hr[1:]: r._r.getparent().remove(r._r)

# ---------------- section 3: SSS (bars freeform: x0.8, axis relabelled), SSSG from the new SSS -----------
rep(58, "2015-", "2016-"); rep(58, "2018", "2019")
sss = [4.7, 7.4, 7.8, 7.0]
for sid, old, v in ((42, "5.9", sss[0]), (43, "9.2", sss[1]), (44, "9.8", sss[2]), (45, "8.7", sss[3])):
    rep(sid, old, s(v))
g = [(sss[i] / sss[i - 1] - 1) * 100 for i in (1, 2, 3)]
rep(53, "54.8%", f"{g[0]:.1f}%"); rep(54, "6.4%", f"{g[1]:.1f}%"); rep(51, "11.0%", f"{-g[2]:.1f}%")
rep(49, "5", "4")
# legend box 56: "SSS <tab> SSSG" then the axis label wraps to line 2. Tab replaced by spaces of the same width
# and the wrap made an explicit line break, so both renderers place it alike; box 0.2 in wider for the legend
runs = S[56].text_frame.paragraphs[0].runs
runs[1].text = " " * 9; runs[2].text = "SSSG"; runs[3].text = "  8"
runs[3]._r.addprevious(etree.Element(f"{{{A_NS}}}br")); runs[3]._r.getprevious().append(copy.deepcopy(runs[3]._r.find(f"{{{A_NS}}}rPr")))
S[56].width = S[56].width + Inches(0.2)
stores = [61, 104, 168, 231]
for i in range(4):
    set_cell(S[73].table, 0, i, str(2016 + i)); set_cell(S[73].table, 1, i, str(stores[i]))
set_cell(S[73].table, 1, 4, f"+{(stores[3] / stores[0] - 1) * 100:.0f}%")

prs.save(OUT)
print("check_clean:", check_clean(OUT))
