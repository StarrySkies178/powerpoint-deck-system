# H03 Build B: the same stored object atk-001 with new labels, original colours, every piece at its own position.
# Connectors left out (objstore.place() id gap, see report.md). The count change was tried with
# objstore.extend() and is blocked (see report.md): the count stays as in the original.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store")
E = 914400
texts = ["CEO",
         "Operations", "Commercial", "Finance",
         "Plants", "Supply chain", "Sales", "Controlling",
         "Plant North", "Logistics", "Marketing", "Treasury",
         "Plant South", "Purchasing", "Key accounts",
         "Quality"]
obj = O.set_texts(O.get(STORE, "atk-001"), texts)
for e in O.elements(obj):
    if e["kind"] == "cxnSp": continue
    piece = O.element(obj, e["i"])
    X, Y, W, H = [v / E for v in piece["bbox"]]
    r = O.place("candidate.pptx", 1, piece, (X, Y, W, H), STORE, colours="original")
    if r["warnings"]: print(e["i"], r["warnings"])
