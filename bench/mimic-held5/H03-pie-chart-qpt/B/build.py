# H03 build B: same design, new content, one graph (ring) fewer (run with B/ as working directory, after build.js)
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(HERE, "candidate.pptx"); E = 914400
OLE = (1950429, 1905003, 5575788, 4397375)
def ole_box(obj, ref=(3008239, 1280160, 6145041, 4846320)):
    """inches on the slide of a qpt-125c1 piece: its bbox mapped from the vectorised chart's frame to the OLE frame"""
    k = OLE[2] / ref[2]; x, y, w, h = obj["bbox"]
    return ((OLE[0] + (x - ref[0]) * k) / E, (OLE[1] + (y - ref[1]) * k) / E, w * k / E, h * k / E)

frame = o.frame_object(os.path.join(ROOT, "Templates/Quick-Presentation-Toolkit.pptx"), 125, "qpt")
o.place(DECK, 1, frame, (0, 0, 10, 7.5), S, layer="back")
# one graph fewer: the inner ring (parts 0-3), its four values (13, 14, 15, 22), its name (38) and leader line (37)
chart = o.drop(o.get(S, "qpt-125c1"), [0, 1, 2, 3, 13, 14, 15, 22, 37, 38])
# the chart is drawn shapes (set_chart_data cannot refill it), so the new values are each ring's shares in %,
# which keep the drawn slice angles true: outer ring = FY2023, middle ring = FY2024
chart = o.set_texts(chart, [None] * 0, fixed={
    "Graph 1": "FY2023", "Graph 2": "FY2024",
    "Label A": "North", "Label B": "South", "Label C": "East", "Label D": "West",
    "45.9": "25.3", "46.9": "25.8", "45": "24.8", "43.9": "24.1",
    "30.6": "22.6", "38.6": "28.5", "34.6": "25.6", "31.6": "23.3"})
o.place(DECK, 1, chart, ole_box(chart), S, colours="original", fonts="original", layer="top", scale_text=False)
hints = o.drop(o.get(S, "qpt-125"), [1, 2, 3, 4, 5, 6])
hints = o.set_texts(hints, [None] * 0, fixed={0: ["Notes:", "1\tShare of revenue by region, % of each year's total",
                                                  "2\tSouth gains 2.7 points; North loses 2.7 points"]})
o.place(DECK, 1, hints, tuple(v / E for v in hints["bbox"]), S, colours="original", fonts="original", layer="top")
