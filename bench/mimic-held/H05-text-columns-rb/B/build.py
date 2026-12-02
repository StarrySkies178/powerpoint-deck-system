# H05 Build B, step 2: the same stored object rb-217, refilled with new content through its slots.
# The phase count could not be changed: extend() raises NeedsGenerator for this object (see report.md, Tool gaps),
# so B keeps 3 phase rows / 4 feature boxes and adds items inside the boxes (2-3 bullets instead of 1).
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store")
here = os.path.dirname(os.path.abspath(__file__))
deck = os.path.join(here, "candidate.pptx")
obj = O.get(STORE, "rb-217")
box = tuple(v / O.EMU for v in obj["bbox"])
# slots in reading order (O.slots): box 1 head, box 2 head, Phase I, bullet 1, bullet 2, weeks I, box 3 head,
# Phase II, bullet 3, weeks II, box 4 head, Phase III, weeks III, bullet 4
TEXTS = ["Market scan", "Cost baseline",
         ["Phase I", "", "Diagnosis"],
         ["Size and growth of 6 target segments", "Interviews with 25 key customers"],
         ["Cost structure of the 3 plants", "Benchmark against 5 peers"],
         ["4", "weeks"],
         "Target operating model",
         ["Phase II", "", "Concept"],
         ["Two design options for the plant and sales network",
          "Business case per option: savings of EUR 12-15 m a year",
          "Steering committee picks the preferred option"],
         ["6", "weeks"],
         "Implementation plan",
         ["Phase III", "", "Roll-out"],
         ["8", "weeks"],
         ["Wave plan for 3 plants and 14 sales offices", "Monthly KPI tracking and progress review"]]
obj = O.set_texts(obj, TEXTS, fixed={"Project features": "Workstreams", "Time required": "Duration"})   # v2.102 (fix A5)
r = O.place(deck, 1, obj, box, STORE, colours="original")
print("placed rb-217", r)
