# Build B: same frame and object, new content; mono-027 extended from 5 rows to 4.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
deck = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
fr = o.frame_object("/tmp/conv/Concept-graphics-mono.pptx", 27, "mono")
fr = o.set_texts(fr, [], fixed={
    "<Company Name>": "<Northbridge Capital>",
    "<Section Ghost>": "Fund screening",
    "<Message>": "Four screens decide which VC funds reach the investment committee",
    "<TITLE>": "SCREENING CRITERIA",
    3 + 1: "Last Modified: 2026-12-02  10:06",
    5: ["\t*\tTVPI: total value to paid-in capital", "\tSource:\tFund data rooms; team analysis"],
    7: "12",
    8: "2026-12-02",
})
# set_texts recomputes the frame's bbox from its shapes (it is no longer the slide box), so the frame is placed at
# its own bbox, i.e. unmoved at scale 1
fx, fy, fw, fh = [v / EMU for v in fr["bbox"]]
o.place(deck, 1, fr, (fx, fy, fw, fh), STORE, colours="original", fonts="original", layer="back")
ob = o.get(STORE, "mono-027")
ob = o.extend(ob, 4)
rows = [("Track record", "Net TVPI* above 2.0x across the last two funds"),
        ("Team stability", "Same three lead partners for at least eight years"),
        ("Strategy fit", "Early-stage focus, 60% of capital in Series A"),
        ("Terms", "Management fee at or below 2.0%, carry at 20%")]
# slot reading order per row: the description box (top edge higher) before the chevron label
texts = ["Criterion", "Threshold"] + [t for r in rows for t in (r[1], r[0])]   # v2.141: the two column headers are slots now (left, right)
x, y, w, h = [v / EMU for v in ob["bbox"]]
o.place(deck, 1, ob, (x, y, w, h), STORE, texts=texts, colours="original", fonts="original", layer="top")
print("ok")
