"""H04 B: the stored slide object case24-bstorm-015 with new content: new labels and texts, new Gantt bar lengths
(set_bar_values), one Gantt row fewer (drop), and the deck frame with new chart categories and source."""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O

ST = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Case-2024-BSTORM-DAJIA-rebuilt.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400
SW, SH = 12191695 / EMU, 6857828 / EMU
YEAR = 0.8 * EMU          # the timeline's pitch: one year per 0.8 in (year labels 2024 .. 2029)

o = O.ungroup(O.get(ST, "case24-bstorm-015"))
parts = O.elements(o)

# Gantt bars (top-level parts): new lengths in years, each bar keeping its start (its left edge is its baseline)
bars = {7: 3.0,    # Open Flagship Stores   (was Expand USCCs, 5.0 years)
        8: 4.0,    # Add Kiosk Points       (was Lay Out TRCs)
        11: 1.5,   # Digitise Ordering      (was Upgrade System)
        10: 2.5,   # Run App                (was Operate)
        12: 3.0}   # Launch Brand Campaign  (was Develop Brand Identity)
for i, yrs in bars.items():
    old = parts[i]["bbox"][2] / YEAR
    o = O.set_bar_values(o, [i], [yrs], old_values=[old])

texts = [
    "Rollout Timeline",                                   # 0
    None, None,                                           # 1-2 Risk, Mitigation (header kept)
    "2025", "2026", "2027", "2028", "2029", "2030",       # 3-8
    "Network",                                            # 9
    "Open Flagship Stores",                               # 10
    "Add Kiosk Points",                                   # 11
    "Operations",                                         # 12
    "Delays in",                                          # 13 (risk b: "Delays in" + the picture's "Operation")
    "Digitise Ordering",                                  # 14
    "Run App",                                    # 15
    "Refine",                                             # 16
    "Marketing",                                          # 17
    [["Price ", "War"]],                                  # 18 risk c (grey run, bold run)
    "Launch Brand Campaign",                              # 19
    None,                                                 # 20 Deliverto: its row is dropped below
    None,                                                 # 21 Probability / Mitigation
    "Next Wave: Add delivery and subscriptions to lift repeat visits",   # 22
    None,                                                 # 23 Risk ID
    None,                                                 # 24 Cost (chart rows kept: see report)
    [["Clear ", "Recall: ", "Pull stock fast,"],          # 25 mitigation bullets
     "and tell customers what changed",
     ["Backup ", "Suppliers: ", "Two sources"],
     ["for ", "every key ingredient"],
     ["Daily ", "Dashboards: ", "Track waits"],
     ["and ", "stock-outs ", "per ", "store"],
     "with alerts to managers"],
    None,                                                 # 26 Sales
    None, None,                                           # 27-28 10%, 15%
    "Margin",                                             # 29
    "Traffic X Ticket",                                   # 30
    None,                                                 # 31 Cost
    [["Traffic: ", "Open more seats", ""],                # 32 reading under the formula
     "and longer evening hours",
     ["Ticket: ", "Bundle drinks with food"],
     ["for a higher ", "spend ", "per visit"],
     ["Cost: ", "Share roasting"],
     "across all stores"],
    None, None, None, None,                               # 33-36 chart rows and values kept
    "store staff",                                        # 37
    [["Fast ", "Price ", "Response: ", "Match key"],      # 38
     ["rival ", "offers ", "within one week"]],
]
o = O.set_texts(o, texts)

# one row fewer: the last Gantt row (Deliver to Consumers: its two bar shapes, its label and the picture "Consumers").
# respace=True is not used: it closed up the wrong list (the Future Engine banner moved up into the Gantt; see report)
o = O.drop(o, [3, 5, 26, 48])

X, Y, W, H = [v / EMU for v in o["bbox"]]
O.place(OUT, 1, o, (X, Y, W, H), ST, colours="original", fonts="original")

fr = O.frame_object(DECK, 15, "case24-bstorm")
fr = O.set_texts(fr, ["Flagship", "Kiosk", "Source: Company Filings, Team Analysis", None, None, None])
O.place(OUT, 1, fr, (0, 0, SW, SH), ST, colours="original", fonts="original", layer="top")
