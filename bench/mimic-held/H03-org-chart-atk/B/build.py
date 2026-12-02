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
         "Plant South", "Purchasing", "Key accounts", "Tax",
         "Quality"]
# v2.113 (fix A7c): one box more in the Finance branch, its connector copied with it
obj = O.extend(O.get(STORE, "atk-001"), 3, indices=[25, 26], strict=False)
obj = O.set_texts(obj, texts,   # v2.102 (fix A5): non-slot text reachable through fixed=
                  fixed={"Elbow connectors, boxes are rectangle or left-right arrows": "Three divisions after the restructuring",
                         "Organizational chart": "Group structure"})
# v2.101 (fix A2): place() now keeps connector links, so the object is placed whole, connectors included.
X, Y, W, H = [v / E for v in obj["bbox"]]
r = O.place("candidate.pptx", 1, obj, (X, Y, W, H), STORE, colours="original")
if r["warnings"]: print(r["warnings"])
