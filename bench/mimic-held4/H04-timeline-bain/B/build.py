# H04-timeline-bain, build B (run after build.js, in B/): same frame and stored timeline, new content, one period fewer
# (5 quarters with 5 milestones instead of 6 months with 6 events).
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o

STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Bain-concept-diagrams.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400

fr = o.frame_object(DECK, 40, "bain")
SW, SH = fr["bbox"][2] / EMU, fr["bbox"][3] / EMU
o.place(OUT, 1, fr, (0, 0, SW, SH), STORE, layer="back")

tl = o.get(STORE, "bain-040")
X0, Y0, W0, H0 = [v / EMU for v in tl["bbox"]]
# one item fewer: the last period (June bar, its marker and dotted leader, its photo, text panel and text slot)
tl = o.drop(tl, [8, 17, 26, 20, 19, 35])
# slots in reading order: top row (periods 1, 3, 5), then bottom row (periods 2, 4)
tl = o.set_texts(tl, [
    ["Anchor LPs in", "3 commitments", "USD 120m"],          # Q1 2027 (top)
    ["4 investments", "Seed to Series A", "USD 8m avg."],    # Q3 2027 (top)
    ["Mid-term review", "12 companies", "2 follow-ons"],     # Q1 2028 (top)
    ["First close", "USD 250m raised", "62% of target"],     # Q2 2027 (bottom)
    ["Final close", "USD 400m raised", "Hard cap hit"],      # Q4 2027 (bottom)
], fixed={"January": "Q1 2027", "February": "Q2 2027", "March": "Q3 2027", "April": "Q4 2027", "May": "Q1 2028"})
# the shorter timeline fills the original's width again (uniform scale, so photos keep their proportions)
X, Y, W, H = [v / EMU for v in tl["bbox"]]
k = W0 / W
r = o.place(OUT, 1, tl, (X0, Y0 + (H0 - H * k) / 2, W * k, H * k), STORE, colours="original", fonts="original", layer="top",
            scale_text=False)   # type stays at the deck's 14 / 12 pt (scaling + autofit gave 13-14 pt mixed sizes)
print("placed", tl["id"], "scale", round(k, 3), r)
