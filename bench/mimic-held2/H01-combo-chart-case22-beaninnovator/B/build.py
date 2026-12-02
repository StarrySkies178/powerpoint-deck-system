# Build B: the same stored objects as A, refilled with new content. Run with B/ as working directory, after build.js.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); EMU = 914400
DECK = os.path.join(ROOT, "Templates/Case-2022-BeAnInnovator-GenkiForest-rebuilt.pptx")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")

fr = o.frame_object(DECK, 14, "case22-beaninnovator")
fr = o.set_texts(fr, [], fixed={"Source: Great Voyage Institute, BeAniNnovator Analysis":
                                "Source: China Beverage Industry Association, BeAniNnovator Analysis"})
# set_texts re-measures the object's bbox from its shapes, so the refilled frame is placed at its own bbox (scale 1)
o.place(out, 1, fr, tuple(v / EMU for v in fr["bbox"]), S, layer="back")

ob = o.get(S, "case22-beaninnovator-014")
yrs = ["2023E", "2024E", "2025E", "2026E", "2027E"]
genki = [0.8, 1.2, 3.6, 6.4, 9.7]
other = [0.4, 0.7, 2.9, 7.9, 14.6]
total = [round(a + b, 1) for a, b in zip(genki, other)]          # 1.2, 1.9, 6.5, 14.3, 24.3
growth = [f"{round((total[i] / total[i - 1] - 1) * 100)}%" for i in range(1, 5)]   # 58%, 242%, 120%, 70%
share = [f"{round(g / t * 100)}%" for g, t in zip(genki, total)]                   # 67%, 63%, 55%, 45%, 40%
ob = o.set_chart_data(ob, yrs, [("Sizing of Genki Forest (Bn CNY)", genki), ("Sizing of Other Brands (Bn CNY)", other), ("Total", total)], chart="chart1")
# one bar more (5 -> 6); the first bar keeps the deck's red highlight
ob = o.set_chart_data(ob, ["Dairy Drink", "Soda Water", "Tea Drink", "Coffee", "Juice", "Others"],
                      [("C9C7C9", [61.4, 44.7, 35.2, 28.9, 24.6, 11.8])], chart="chart2")
# chart3 is left as stored: its value labels are fixed text that set_chart_data does not rewrite (report.md, Tool gaps)
ft = dict(o.fixed_texts(ob))
assert ft[11] == "305%" and ft[19] == "220%" and ft[30] == "40%", ft
fixed = {
    7: ["Sparkling milk market keeps growing fast and still has", ["ample ", "headroom"]],
    8: ["Sparkling milk ranks first with existing Genki consumers", "and with consumers who buy carbonated drinks"],
    9: "Sparkling Milk Market Forecast, 2023E to 2027E",
    10: "Preferred Beverage Types of Genki Forest Consumers",
    11: growth[1], 14: growth[2], 18: growth[3], 19: growth[0],
    12: "Source: BeAniNnovator Survey",
    31: ["Sparkling milk market is expected to reach 24 Bn CNY in 2027 with",
         "CAGR of 112%, which shows a high potential",
         "Backed by strong R&D and a large marketing budget, Genki",
         "Forest is expected to hold 40% market share in 2027"],
}
for k, y in enumerate(yrs): fixed[20 + k] = y
for k, s in enumerate(share): fixed[26 + k] = s
ob = o.set_texts(ob, [], fixed=fixed)
box = tuple(v / EMU for v in ob["bbox"])
o.place(out, 1, ob, box, S, colours="original", fonts="original")
print("totals", total, "growth", growth, "share", share)
