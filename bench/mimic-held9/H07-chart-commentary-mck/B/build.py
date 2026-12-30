# H07 build B: deck frame refilled; mck-282 with its OLE frames and its 4th panel dropped, refilled; the three
# vectorised charts mck-282c1..c3 re-valued with set_bar_values. The three panels are centred on the slide.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
CONV = os.environ.get("CONV", "/tmp/conv")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
E = 914400.0

UNIT = "Public cloud spend*, USD billions"
FOOT = [["\t*\tInfrastructure and platform services only"], ["\tSource:\tAnalyst estimates"]]
PANELS = [("North America", [42, 47, 53, 58]), ("Europe", [21, 25, 29, 34]), ("Asia-Pacific", [14, 19, 26, 36])]
YEARS = ["2021", "2022", "2023", "2024"]

fr = o.frame_object(os.path.join(CONV, "McKinsey-frequently-used.pptx"), 282, "mck")
fr = o.set_texts(fr, [UNIT, UNIT, FOOT, FOOT, None])
o.place(OUT, 1, fr, tuple(v / E for v in fr["bbox"]), STORE, layer="back", colours="original", fonts="original")

obj = o.explode(o.get(STORE, "mck-282"))
parts = o.elements(obj)
frames = [e for e in parts if e["kind"] == "graphicFrame"]            # 4 empty OLE frames, one per panel
last = [e["i"] for e in parts if e["bbox"][0] >= frames[3]["bbox"][0]] # the 4th panel: its frame, labels, header, rule
obj = o.drop(obj, sorted(set([e["i"] for e in frames] + last)))
obj = o.set_texts(obj, [p[0] for p in PANELS] + YEARS * 3)
# centre the three panels on the four panels' old span
X, Y, W, H = obj["bbox"]
span0 = (frames[0]["bbox"][0], frames[3]["bbox"][0] + frames[3]["bbox"][2])
dx = (span0[0] + span0[1]) / 2 - (X + W / 2)
o.place(OUT, 1, obj, ((X + dx) / E, Y / E, W / E, H / E), STORE, colours="original", fonts="original")
for k, (fe, (name, vals)) in enumerate(zip(frames[:3], PANELS)):
    ch = o.get(STORE, f"mck-282c{k + 1}")
    X0, Y0, W0, H0 = ch["bbox"]                                       # the stored chart's box = the OLE frame's box
    bars = [e["i"] for e in o.elements(ch) if e["geom"] == "custom"]
    ch = o.set_bar_values(ch, bars, vals, old_values=[30, 40, 50, 60], labels=[str(v) for v in vals])
    # set_bar_values re-measures the box (shorter bars, smaller box): map the new box through the same scale as
    # the stored box -> the frame's box, so the baseline and the bar widths stay where the source had them
    x, y, w, h = fe["bbox"]; s = w / W0
    bx, by, bw, bh = ch["bbox"]
    nb = (x + dx + (bx - X0) * s, y + (by - Y0) * s, bw * s, bh * s)
    o.place(OUT, 1, ch, tuple(v / E for v in nb), STORE, colours="original", fonts="original", scale_text=False)
print("B placed; dx", round(dx / E, 3), "in")
