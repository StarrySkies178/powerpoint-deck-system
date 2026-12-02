# H08-gantt-mck, build B: the same stored object mck-266, one task row fewer (3 -> 2) with extend(),
# slots refilled with new content, original colours.
# Slot order after extend: week 1 header, week 2 header, task-column header, bullet 1-2.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as S

STORE = os.path.join(ROOT, "Objects/store")
EMU = 914400
obj = S.get(STORE, "mck-266")
X, Y, W, H = obj["bbox"]
rows = [i for i, e in enumerate(S.elements(obj)) if e["text"] == "" and e["geom"] == "rect" and e["bbox"][1] > 2.0e6]
print("task rows (bullet slots):", rows)          # [2, 4, 5]
obj = S.extend(obj, 2, indices=rows)
print("extended:", obj["id"], obj.get("extend_mode"), "slots", S.slots(obj))
box = (X / EMU, Y / EMU, W / EMU, H / EMU)
obj = S.set_texts(obj, ["Week 14", "Week 15", "Workstream", "Customer interviews", "Pricing model"], fixed={"Responsibility": "Owner"})   # v2.102 (fix A5)
r = S.place("candidate.pptx", 1, obj, box, STORE, colours="original")
print("placed", r)
