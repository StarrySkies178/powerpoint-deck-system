# Build B (changed content, same design): run after build.js, with B/ as working directory.
# Same stored objects as A: the deck frame, and case21-truenorth-004 refilled (set_texts), its brand chart refilled
# with ONE BRAND FEWER (the slide's brand chart lifted out, refilled with 2 brands, placed beside it; Nayuki dropped).
# The market-size chart (chart1) keeps the original data: set_chart_data cannot change its per-point share labels
# (see the report's tool gaps), so its numbers and the texts tied to them (legend, years, totals, CAGRs) stay.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
DECK = os.path.join(ROOT, "Templates/Case-2021-TrueNorth-Xianfeng-rebuilt.pptx")
OUT = "candidate.pptx"

frame = O.frame_object(DECK, 4, "case21-truenorth")
frame = O.drop(frame, [1, 2, 3, 4, 5])   # the frame carries five small pieces of the Nayuki logo (dropped brand)
O.place(OUT, 1, frame, [v / EMU for v in frame["bbox"]], STORE, colours="original", fonts="original", layer="back")   # drop re-measures the box: place at its own box (scale 1)

obj = O.get(STORE, "case21-truenorth-004")
T = [None] * 62                      # set_texts reading order of the object (62 text boxes, no slots)
T[0] = ["As fruit retail growth recovers, chain stores have strong", "room for growth in both higher-tier"]
T[2] = "Chain stores keep winning share of fruit retail"
T[3] = [["Shoppers ", "trade up in every tier of city"]]
T[10] = [["Upgrade ", "in-store freshness and service in tier1-2 cities"]]
T[13] = "Retailer side"
T[14] = "Shopper side"
T[16] = "Before: price-led selling"
T[23] = "Now: brand-led loyalty"
T[24] = ["Own-label fruit lines", "Member apps", "Cold-chain freshness"]
T[25] = "Repeat rate +30%"
T[26] = [["Demand", " for freshness"], "Trust in fruit origin", ["Need", " for fast delivery"]]
T[29] = [["Bring ", "branded premium fruit ", "to ", "lower-tier cities"]]
T[32] = "Branded drinks store location by 2021.12"
T[35] = "Tier1"
T[36] = ["Room to grow in", "Premium fruit", "Gift boxes", "Branded chains", "in lower-tier cities"]
T[49] = "Fruit demand"
T[50] = "returns to pre-2020 growth by 2022"
T[51] = "Rising incomes"
T[53] = [["Specialty fruit chains ", "open 3,000+ stores a year"]]
T[54] = "Freshness"
T[55] = "Choice"
T[56] = "Starbucks"
T[57] = "Heytea"
T[59] = [["Online orders ", "grow fastest of all channels"]]
T[60] = "Speed"
T[61] = "Delivery"
obj = O.set_texts(obj, T)

# brand chart: ONE BRAND FEWER. Nayuki's label and logo, and the slide's chart2, come out of the slide object; the
# slide's own brand chart (part 157 of case21-truenorth-004, taken out alone with drop) is refilled with 2 brands and
# placed separately at 2/3 of its stored width from the same left edge, so its two bars keep the original bar pitch
# and stay under the Starbucks and Heytea labels. (The stored part case21-truenorth-004c2 was not used: its chart has
# no per-colour originals, so colours="original" gives the bars 4F81BD / 586A81 instead of 032064 / 758698.)
NAYUKI = [142] + list(range(55, 79))   # its label and its logo (vector shapes 55-78)
CHART2 = 157
full = obj
obj = O.drop(full, NAYUKI + [CHART2])
c2 = O.drop(full, [i for i in range(158) if i != CHART2])
c2 = O.set_chart_data(c2, ["Starbucks", "Heytea"],
                      [("Tier3+", [44, 33]), ("Tier2", [22, 19]), ("Tier1", [34, 48])])
box = [v / EMU for v in obj["bbox"]]
r = O.place(OUT, 1, obj, box, STORE, colours="original", fonts="original")
print("placed", obj["id"][:40], [round(v, 3) for v in r["box"]], r["warnings"])
x, y, w, h = [v / EMU for v in c2["bbox"]]
r = O.place(OUT, 1, c2, (x, y, w * 2 / 3, h), STORE, keep_aspect=False, colours="original", fonts="original")
print("placed brand chart", [round(v, 3) for v in r["box"]], r["warnings"])
