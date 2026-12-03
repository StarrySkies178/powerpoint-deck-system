"""H02 build B: deck frame (back, source line refilled) + stored object 007 refilled with invented content,
original colours and fonts, at its own place. One item more: four insight bullets instead of three."""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); E = 914400
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
DECK = os.path.join(ROOT, "Templates/Case-2017-OnTheNeptune-appliance-digital.pptx")

fr = o.frame_object(DECK, 7, "case-neptune-appliance")
fr = o.set_texts(fr, [None, None, "Source: illustrative test data, team estimates", "5"])
o.place(OUT, 1, fr, (0, 0, 10, 7.5), S, layer="back", colours="original", fonts="original")

ob = o.get(S, "case-neptune-appliance-007")
texts = [
    "Premium models gained share fastest in tier 3 & 4 cities from 2019 to 2022",   # 0 panel 1 heading
    "Meling outperforms its two national rivals in tier 3 & 4",                       # 1 panel 2 heading
    "% of unit sales",                                                                # 2 unit line
    "50%",                                                                            # 3 axis top
    "2019\t2020\t2021\t 2022",                                                        # 4 legend years
    "24.10%", "27.35%", "33.06%", "41.92%",                                           # 5-8 growth callouts
    "25%",                                                                            # 9 axis middle
    ["0%", "1st tier\t2nd tier\t3rd tier\t4th tier"],                                 # 10 axis foot + categories
    None,                                                                             # 11 panel number 3
    ["… and top-4 brands lead in every tier", "Others\t•\tTop 4"],        # 12 panel 3 heading + legend
    "Takeaways",                                                                      # 13 insights label
    ["Rising incomes keep tier 3 & 4 demand growing fastest.",                        # 14 four bullets (one more)
     "Rivals still fight on price in tier 1 & 2 cities.",
     "Meling's store network is thinnest where growth is highest.",
     "Online orders now reach most tier 4 counties."],
    ["Tier 1\tTier 2", "1st & 2nd tier city", "7.85 stores / city"],                  # 15
    None, None,                                                                       # 16-17 Tier 3 / Tier 4
    "We recommend opening 300 new stores in tier 3 & 4 cities by 2025.",             # 18 recommendation
    ["3rd & 4th tier city", "4.20 stores / city"],                                    # 19
    # table, row by row (5 rows x 3 columns)
    ["Share of sales", "in 3&4 / 1&2 tier"], "15% / 6.8%", "12% / 9.4% 13% / 10%",
    "Share gain in", None, None,
    "3&4 tier, 2022", "1.86%", "1.47%",
    "Average selling", None, None,
    "price (RMB)", "2915", "3120",
]
ob = o.set_texts(ob, texts)
X, Y, W, H = [v / E for v in ob["bbox"]]
o.place(OUT, 1, ob, (X, Y, W, H), S, colours="original", fonts="original")
