"""H07 B: slide 10's design with new content, from the same stored objects.
Run after build.js, with B/ as working directory."""
import os, sys
HELD = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(HELD, "Generators"))
import objstore as o

S = os.path.join(HELD, "Objects/store")
DECK = os.path.join(HELD, "Templates/Case-2021-TrueNorth-Xianfeng-rebuilt.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
E = o.EMU
inch = lambda b: tuple(v / E for v in b)

# 1. the deck's own frame (logo, rule, source line); the source line gets this slide's sources
fr = o.frame_object(DECK, 10, "case21-truenorth")
fr = o.set_texts(fr, ["Source: Company store lists, franchise disclosure filings, team analysis", None])
o.place(OUT, 1, fr, (0, 0, 13.333, 7.5), S, colours="original", fonts="original", layer="back")

# 2. the slide's stored object, refilled (indices = fixed_texts / set_texts reading order)
ob = o.get(S, "case21-truenorth-010")
T = {
    0: "3b",
    1: ["Western Zone", "Center: Chengdu", "Partly entered"],
    2: [["Provinces ", "served"]],
    3: "Provinces not served",
    4: "Capital Zone",
    5: "Store count forecast",
    6: [["New ", "Cities"]],
    7: ["Center: Beijing", "Already entered", "Priority:"],
    8: "Priority:",
    9: "Western Zone", 10: "Pearl River Zone", 12: "Capital Zone", 17: "Yangtze Zone",
    13: "Pearl River Zone",
    14: "Yangtze Zone",
    15: ["Center: Shenzhen", "Entering in Year 2", "Priority:"],
    16: ["Center: Shanghai", "Already entered", "Priority:"],
    18: [["First ", "wave"]], 20: "zones",
    19: ["Densify stores near entered centres", "Lift same-store sales first"],
    21: "Xianfeng should grow through sub-franchise partners",
    22: "Quality", 23: "Speed", 24: "Coverage",
    25: [["Second ", "wave"]], 28: "zones",
    26: ["Enter fast-growing tier-2 cities", "Sign regional partners under a", "sub-franchise agreement"],
    27: "Company-owned", 30: "Area franchise",
    11: "18",
}
ob = o.set_texts(ob, [T.get(i) for i in range(31)])

# chart: one more year (Year 4); series bottom to top = Yangtze (Core), Capital (Northern), Pearl River (Southern), Western
cats = ["Year 1", "Year 2", "Year 3", "Year 4"]
core, north, south, west = [180, 260, 350, 450], [40, 55, 72, 90], [18, 28, 39, 52], [55, 70, 88, 105]
total = [sum(v) for v in zip(core, north, south, west)]
ob = o.set_chart_data(ob, cats, [("Yangtze Zone", core), ("Capital Zone", north), ("Pearl River Zone", south),
                                 ("Western Zone", west), ("Total", total)])

# the Year-1 label of the thin Pearl River segment sits outside the bar (the chart hides that label): with four
# columns the bar moves, so the label (part 68) is lifted out and placed beside the new Year-1 column.
# The garbled rebuild remnant "adopt t su b" (parts 26, 46, 86) is not content and is left out.
lbl = o.element(o.drop(ob, [94]), 68)   # element() alone keeps the whole object's chart part, which place() then writes as an unused second chart; drop() of the chart (last part, 94) prunes it first
ob = o.drop(ob, [26, 46, 68, 86])
o.place(OUT, 1, ob, inch(ob["bbox"]), S, colours="original", fonts="original")

# label position from the chart's own geometry (frame, manual plot layout, gap width 69, value axis max 716.36)
fx, fy, fw, fh = 9595946, 1604369, 2224927, 3239010
px0, pw, ph = fx - 0.04124 * fw, 1.03316 * fw, 0.92056 * fh
cw = pw / len(cats); bar_right = px0 + cw / 2 + cw / 1.69 / 2
mid = core[0] + north[0] + south[0] / 2
yc = fy + ph * (1 - mid / 716.3636) - 37840          # the stored label sits 37,840 EMU above its segment's middle
lx, ly, lw, lh = lbl["bbox"]
o.place(OUT, 1, lbl, ((bar_right + 35092) / E, (yc - lh / 2) / E, lw / E, lh / E), S, colours="original", fonts="original")
print("placed", ob["id"], "and", lbl["id"])
