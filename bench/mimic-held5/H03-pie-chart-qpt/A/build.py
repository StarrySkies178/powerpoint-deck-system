# H03 build A: stored objects placed as on the source slide (run with A/ as working directory, after build.js)
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(HERE, "candidate.pptx"); E = 914400
# the slide's OLE frame (embedded MS Graph doughnut) and the stored, vectorised chart's own box
OLE = (1950429, 1905003, 5575788, 4397375)
def ole_box(obj, ref=(3008239, 1280160, 6145041, 4846320)):
    """inches on the slide of a qpt-125c1 piece: its bbox mapped from the vectorised chart's frame to the OLE frame"""
    k = OLE[2] / ref[2]; x, y, w, h = obj["bbox"]
    return ((OLE[0] + (x - ref[0]) * k) / E, (OLE[1] + (y - ref[1]) * k) / E, w * k / E, h * k / E)

frame = o.frame_object(os.path.join(ROOT, "Templates/Quick-Presentation-Toolkit.pptx"), 125, "qpt")
o.place(DECK, 1, frame, (0, 0, 10, 7.5), S, layer="back")
chart = o.get(S, "qpt-125c1")        # rings, values, legend, Graph 1-3 names and leader lines (as the OLE preview draws them)
# the stored group already draws its text at the source slide's size (12 pt), so the text is not rescaled
o.place(DECK, 1, chart, ole_box(chart), S, colours="original", fonts="original", layer="top", scale_text=False)
# hints box from qpt-125; its Graph 1-3 text boxes and connectors (parts 1-6) repeat the chart's own names and lines
hints = o.drop(o.get(S, "qpt-125"), [1, 2, 3, 4, 5, 6])
o.place(DECK, 1, hints, tuple(v / E for v in hints["bbox"]), S, colours="original", fonts="original", layer="top")
