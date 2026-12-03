# Build B: stored object atk-014 refilled with new content and one task line fewer (10 -> 9); its bars lifted out
# (element) and placed at the new dates; deck frame with new legend, notes and source.
import sys, os, json
sys.path.insert(0, os.path.abspath("../../../../Generators"))
import objstore as S
ST = os.path.abspath("../../../../Objects/store"); OUT = "candidate.pptx"; EMU = 914400
MEAS = len(sys.argv) > 1 and sys.argv[1] == "measure"     # first pass: no bars, to read the text line positions

fr = S.frame_object("/tmp/conv/AT-Kearney-charts.pptx", 14, "atk")
fr = S.set_texts(fr, [["Go-live dates subject to steering committee approval", "Source: Project management office"], None, None])
S.place(OUT, 1, fr, (0, 0, 10, 7.5), ST, layer="back")

o = S.get(ST, "atk-014")
months = ["Apr.", "May", "June", "July", "Aug.", "Sep.", "Oct.", "Nov.", "Dec.", "Jan.", "Feb.", "Mar."]
items = [["Finance core", "Process design", "System build", "Data migration", "Parallel run", "Cut-over test"],
         ["Supply chain", "Process design", "System build", "Warehouse pilot", "Site roll-out"]]   # 9 task lines, was 10
blank = [None] * 12
e = S.set_texts(o, ["Project plans", "FY2027/28 rollout", "To be confirmed", "Workstream", "FY2027/28"] + months
                + [items[0]] + blank + [items[1]] + blank)
bars = [i for i in range(1, 14) if i not in (10, 11, 12)]
body = S.drop(e, bars)                                # table, running head, sub-head, legend text: at scale 1, in place
S.place(OUT, 1, body, tuple(v / EMU for v in body["bbox"]), ST, colours="original", fonts="original")

if not MEAS:
    TX, TW = 250920 / EMU, 8642160 / EMU
    first = 1762200 / 8642160 * TW; mw = (TW - first) / 12; x0 = TX + first
    lines = json.load(open("lines.json"))            # y (in) of each task line, read from the measure pass
    plan = [[(0, 2), (2, 3), (4, 3), (7, 2), (9, 1)],
            [(1, 2), (3, 3), (6, 2), (8, 2, (10, 1.6))]]
    solid, dashed = S.element(o, 1), S.element(o, 13)
    k = 0
    for ws in plan:
        for b in ws:
            y = lines[k] + 0.05; k += 1
            S.place(OUT, 1, solid, (x0 + b[0] * mw, y, b[1] * mw, 0), ST, colours="original")
            if len(b) > 2:
                s, n = b[2]; S.place(OUT, 1, dashed, (x0 + s * mw + 0.14 * mw, y, n * mw, 0), ST, colours="original")
