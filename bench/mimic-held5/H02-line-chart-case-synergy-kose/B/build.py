# H02 build B: run after build.js, with B/ as working directory.
# Same objects as A (deck frame + case-synergy-kose-016), new content:
#  - one series fewer: the "Total" line of the left chart (its line, 6 markers, legend marker) is dropped (objstore.drop)
#  - all labels refilled (set_texts fixed=...): new company, brands, years, axis scales, bar totals, CAGR, panel heads
#  - the stored lines and stacked bars are traced paths, not a chart: no store tool changes their values, so the new
#    numbers are the same drawn shapes read on rescaled axes (left x1.5, right x2); see report "Tool gaps"
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o

STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Case-2016-Synergy-KOSE-expansion.pptx")
OUT = "candidate.pptx"
E = 914400.0

# ---- deck frame, footer texts refilled
frame = o.frame_object(DECK, 16, "case-synergy-kose")
frame = o.set_texts(frame, [], fixed={
    0: [["AURA  Profile  |  Brand  |  Product  |  Distribution  |  Promotion  |  ", "Forecast", "  ", "|  Risks"]],
    1: ["Synergy Consulting Group", "Source: AURA reports, team analysis"],
    2: "14",
})
o.place(OUT, 1, frame, (0, 0, 10, 7.5), STORE, layer="back")

# ---- the slide's object: drop the Total series of the line chart
obj = o.explode(o.get(STORE, "case-synergy-kose-016"))
parts = o.elements(obj)
line = parts[83]; marks = list(range(84, 90)); legend_mark = 96
bx = lambda i: [round(v / E, 2) for v in parts[i]["bbox"]]
assert line["kind"] == "sp" and bx(83)[1] == 2.13, bx(83)                       # the top (Total) line
assert all(parts[i]["kind"] == "pic" for i in marks + [legend_mark])
assert [bx(i)[1] for i in marks] == [4.81, 3.84, 3.25, 2.67, 2.28, 2.09], [bx(i) for i in marks]
assert bx(legend_mark)[:2] == [0.86, 6.62]                                         # legend row "Total"
obj = o.drop(obj, [83] + marks + [legend_mark])

# ---- new labels (indices from objstore.fixed_texts)
ft = dict(o.fixed_texts(obj))
assert ft[42] == "Total" and ft[14] == "Penetration Rate Forecast" and ft[5] == "34.4%", ft
rev_axis = ["15", ["14\t", "by", " ", "brand", " ", "(CNY", " ", "bn)"]] + [str(v) for v in range(13, -1, -1)]
pen_axis = {15: "30.00%", 17: "27.00%", 19: "24.00%", 21: "21.00%", 23: "18.00%", 24: "15.00%",
            26: "12.00%", 27: "9.00%", 29: "6.00%", 30: "3.00%", 31: "0.00%"}
texts = {
    0: "Sales Forecast",
    1: rev_axis,
    2: "14", 6: "12", 7: "10", 8: "7", 9: "5", 10: "2",                    # bar totals 2021E ... 2016 (whole numbers, as the deck)
    3: "Sales AURA China",
    4: "CAGR 16-21E:",
    5: "47.6%",                                                            # (14 / 2) ^ (1/5) - 1
    11: ["2016\t2017E\t2018E", "MAISON ROUGE\vAQUALIS"],
    12: ["2019E", "HANAMI\vVELOUR"],
    13: ["2020E\t2021E", "NORTH MEN\vPETIT SOIN"],
    14: "Brand Market Share Forecast",
    16: " ", 18: " ", 20: " ", 22: " ", 25: " ", 28: " ",                   # the Total line's point labels go with it ("" collapses the row in LibreOffice)
    32: "2016\t2017E", 33: "2018E", 34: "2019E\t2020E", 35: "2021E",
    36: "MAISON ROUGE", 37: "AQUALIS", 38: "HANAMI", 39: "VELOUR", 40: "NORTH MEN", 41: "PETIT SOIN",
    42: " ",                                                                  # legend row of the dropped series
}
texts.update(pen_axis)
obj = o.set_texts(obj, [], fixed=texts)

X, Y, W, H = (v / E for v in o.get(STORE, "case-synergy-kose-016")["bbox"])   # same place and scale as the original
X2, Y2, W2, H2 = (v / E for v in obj["bbox"])
assert abs(X2 - X) < 0.01 and abs(Y2 - Y) < 0.01 and abs(W2 - W) < 0.01 and abs(H2 - H) < 0.01, (obj["bbox"],)
o.place(OUT, 1, obj, (X, Y, W, H), STORE, colours="original", fonts="original")
print("placed frame +", obj["id"])
