# H09 build B: same design, other content and one row fewer (5 -> 4). The deck's frame (unit line and footnote
# refilled), the slide's own object (row label 5 dropped, the rows closed up; headers and labels refilled) and its
# three vectorised charts (one bar with its number dropped from each, closed up; numbers refilled).
# The stored charts are shapes: no store tool changes a bar's length, so each chart's values keep the ratios of the
# bars it keeps; see the report's Tool gaps.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
CONV = os.environ.get("CONV", "/tmp/conv"); EMU = 914400
SW, SH = 8959850 / EMU, 6721475 / EMU

fr = o.frame_object(os.path.join(CONV, "McKinsey-frequently-used.pptx"), 274, "mck")
fr = o.set_texts(fr, [], fixed={"Unit of measure": "Customer service requests by type, Q3 2026",
                                "* Footnote\nSource: Source": ["\t*Median of requests closed in the quarter",
                                                               "Source:\tService desk logs; team analysis"]})
print(o.place(OUT, 1, fr, (0, 0, SW, SH), S, layer="back"))

main = o.get(S, "mck-274")
main = o.drop(main, [4], respace=True)          # part 4 = row label 5
main = o.set_texts(main, ["Minutes to resolve*", "Cost per request, USD", "Volume, thousand", "Complaint", "Refund", "Card block", "Address"])
x, y, w, h = [v / EMU for v in main["bbox"]]
print(o.place(OUT, 1, main, (x, y, w, h), S, colours="original", fonts="original"))

# per chart: the top bar ("50") dropped with its number label (part 6), the rows closed up, the four numbers
# refilled. Each panel is its own measure; the bars kept are 4:3:2:1, so each panel's values are too.
# (Dropping a middle bar instead left the numbers of the bars above it behind: see the report's Tool gaps.)
for cid, fx, bar, vals in (("mck-274c1", 1.825, 0, [28, 21, 14, 7]),
                           ("mck-274c2", 4.393, 0, [12, 9, 6, 3]),
                           ("mck-274c3", 6.962, 0, [16, 12, 8, 4])):
    ch = o.get(S, cid)
    ch0 = o.drop(ch, [bar, bar + 6], respace=True)
    nums = {i: str(v) for i, v in enumerate(vals)}
    ch0 = o.set_texts(ch0, [], fixed=nums)
    # keep the stored chart's scale: the dropped copy is placed in the same frame, scaled as the whole chart was
    k = 2.387 / (ch["bbox"][2] / EMU)
    bx = fx + (ch0["bbox"][0] - ch["bbox"][0]) / EMU * k; by = 1.889 + (ch0["bbox"][1] - ch["bbox"][1]) / EMU * k
    print(cid, o.elements(ch0))
    print(o.place(OUT, 1, ch0, (bx, by, ch0["bbox"][2] / EMU * k, ch0["bbox"][3] / EMU * k), S,
                  colours="original", fonts="original", scale_text=False))
