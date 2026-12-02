# H03 Build A: the slide's own stored object atk-001, refilled, original colours, every piece at its own size and position.
# Tool gap (see report.md): objstore.place() renumbers shape ids but leaves the elbow connectors' stCxn/endCxn pointing
# at the old ids, so placed connectors attach to the wrong shapes. The connectors (cxnSp) are therefore left out;
# every other piece is lifted with element() and placed at its own position at scale 1.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store")
E = 914400
obj = O.set_texts(O.get(STORE, "atk-001"), ["XXX"] + ["XX"] * 15)
skipped = []
for e in O.elements(obj):
    if e["kind"] == "cxnSp": skipped.append(e["i"]); continue
    piece = O.element(obj, e["i"])
    X, Y, W, H = [v / E for v in piece["bbox"]]
    r = O.place("candidate.pptx", 1, piece, (X, Y, W, H), STORE, colours="original")
    if r["warnings"]: print(e["i"], r["warnings"])
print("connectors left out:", skipped)
