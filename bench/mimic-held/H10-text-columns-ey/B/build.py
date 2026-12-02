"""H10 build B, step 2 (run in B/ after build.js): the stored object ey-242 with one column fewer
(extend to 3), refilled with new text (set_texts, in reading order: intro, then one [heading, subline]
per column), placed at its own size and position with its original colours."""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O

STORE = os.path.join(ROOT, "Objects", "store")
obj = O.extend(O.get(STORE, "ey-242"), 3)
print("extend ->", obj["id"], obj.get("extend_mode"))
texts = [
    "Our latest research pieces below look at the questions boards raise most often today, and at what "
    "those questions mean for growth, cost and risk. Each one ends with practical steps your teams can "
    "take in the next twelve months.",
    ["Data as a strategic asset", "Turning analytics into  board-level decisions"],
    ["The resilient supply chain", "Lessons from five years  of disruption"],
    ["Tax in a digital world", "Global Tax Survey 2026:  what 1,200 CFOs told us"],
]
X, Y, W, H = [v / O.EMU for v in obj["bbox"]]
r = O.place("candidate.pptx", 1, obj, (X, Y, W, H), STORE, colours="original", texts=texts)
print("placed at", [round(v, 3) for v in r["box"]], "warnings:", r["warnings"])
