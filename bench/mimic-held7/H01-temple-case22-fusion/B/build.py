# H01 build B, step 2: the deck frame at the back, then the slide's stored object (temple) refilled with new text and
# one more bullet (A3) in the left panel. The waterfall chart is left out (tool gap: set_chart_data keeps the static
# per-point labels "8" and "6", which show increments, not the plotted values), and with it the frame's row of chart
# labels and the dashed rule above the chart.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); OUT = "candidate.pptx"
DECK = os.path.join(ROOT, "Templates/Case-2022-Fusion-GenkiForest-rebuilt.pptx")
EMU = 914400

fr = o.frame_object(DECK, 7, "case22-fusion")
# frame parts: 1 "&" glyph, 2-3 end bars and 4-8 texts of the chart's second label row (they belong to the chart)
fr = o.drop(fr, [1, 2, 3, 4, 5, 6, 7, 8])
fr = o.set_texts(fr, [], fixed={"Source: Team Analysis": "Source: Team analysis; distributor interviews"})
o.place(OUT, 1, fr, tuple(v / EMU for v in fr["bbox"]), S, layer="back")   # dropped parts: its own box keeps scale 1

ob = o.get(S, "case22-fusion-007")
ob = o.drop(ob, [63, 64])            # dashed rule and the waterfall chart (see above)
ob = o.set_texts(ob, [], fixed={
    0: "Ambition",
    1: "PEAK SPRING",
    2: "The everyday low-sugar tea for every household",
    3: "“Expansion Battle (扩张战)”",
    4: "“Renewal Battle (焕新战)”",
    5: "Market Entry",
    6: [["Portfolio ", "Renewal"]],
    7: "Branding",
    8: ["Core", "Initiatives"],
    9: [["A1: ", "Enter ", "200 county towns in central China"],
        "A1-1: Rank towns by income and store density",
        "A1-2: Sign two distributors per province first",
        ["A2: ", "Open ", "convenience chains ", "in tier-1 cities"],
        ["A3: ", "Add ", "office vending machines ", "in 12 cities"]],
    10: [["B1: Cut the range to 24 SKUs ", "by sorting the portfolio into"],
         "3 price tiers with a clear role for each tier"],
    11: [["B2: ", "Launch ", "sparkling ", "tea ", "and a kids’ line within two years"],
         "to widen the portfolio and lift basket size"],
    12: "Rebuild the distributor system and enforce shelf standards",
})
o.place(OUT, 1, ob, tuple(v / EMU for v in ob["bbox"]), S, colours="original", fonts="original")
print("placed", ob["id"], fr["id"])
