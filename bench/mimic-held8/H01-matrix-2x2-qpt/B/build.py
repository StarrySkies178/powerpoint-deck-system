# H01 build B: run after build.js with B/ as working directory.
# Same objects as A (deck frame of QPT 118 + stored object qpt-118, original colours and fonts), new content:
# notes box refilled (3 lines instead of 4), quadrant / axis / scale labels changed through set_texts(fixed=...),
# the axis label under the chart changed in the frame object, and the native scatter refilled with 10 stores
# (one more point than the 9 on the slide) through set_chart_data; the grey tick series follows the new x values.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Quick-Presentation-Toolkit.pptx")
OUT = "candidate.pptx"; E = O.EMU

frame = O.frame_object(DECK, 118, "qpt")
frame = O.set_texts(frame, [], fixed={"X-Axis": "Footfall, share of the busiest store"})
O.place(OUT, 1, frame, (0, 0, 10, 7.5), STORE, layer="back")

# 10 stores: x = footfall index (share of the best store), y = gross margin
pts = [(0.22, 0.31), (0.35, 0.62), (0.41, 0.18), (0.48, 0.44), (0.57, 0.27),
       (0.63, 0.71), (0.69, 0.52), (0.76, 0.36), (0.84, 0.66), (0.91, 0.47)]
obj = O.get(STORE, "qpt-118")
obj = O.set_chart_data(obj, [], [("Margin", pts), ("Ticks", [(x, 0) for x, _ in pts])])
# the axes are fixed at 0-100% (set_chart_data does not rescale them), so the scale labels stay 0% / 100%
# fixed texts in reading order: 0 Low, 1 High (top), 2 100%, 3 High (right), 4 Y-Axis, 5 Low (right), 6 0%, 7 100%
obj = O.set_texts(obj, [["Notes:", "Each dot is one store, measured over the last 12 months",
                         "Footfall is shown as a share of the busiest store",
                         "Margin is gross margin after rent and staff costs"]],
                  fixed={0: "Quiet", 1: "Busy", 2: "100%", 3: "Rich", 4: "Gross margin", 5: "Thin", 6: "0%", 7: "100%"})
X, Y, W, H = obj["bbox"]
O.place(OUT, 1, obj, (X / E, Y / E, W / E, H / E), STORE, colours="original", fonts="original")
print("placed frame + qpt-118 (refilled)")
