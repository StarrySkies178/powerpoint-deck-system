# H04-gantt-rb, build B (run after build.js, with B/ as working directory): the same frame and stored timetable
# rb-252 as build A, refilled with other content: year, 15 calendar weeks, renamed headers, and two issues in the
# issues list instead of one (one item more). The week columns stay 15 (extend/drop cannot change the grid's
# column count). The year label is short on purpose: its slot is centred in a 0.24 in box and longer text
# ("January to April 2027") grows to the left over the "Month" header.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
CONV = os.environ.get("CONV", "/tmp/conv")
OUT = "candidate.pptx"
W, H = 10.835, 7.5
EMU = 914400

frame = o.frame_object(os.path.join(CONV, "Roland-Berger-modules.pptx"), 252, "rb")
o.place(OUT, 1, frame, (0, 0, W, H), STORE, colours="original", fonts="original", layer="back")

tt = o.get(STORE, "rb-252")
weeks = [str(k) for k in range(2, 17)]                      # calendar weeks 2 to 16 of 2027
issues = ["Market screen and expert interviews", "Business case and board decision"]
tt = o.set_texts(tt, ["2027"] + weeks + [issues],
                 fixed={"Month": "Year", "Wk": "CW", "Issues": "Workstreams"})
x, y, w, h = (v / EMU for v in tt["bbox"])
o.place(OUT, 1, tt, (x, y, w, h), STORE, colours="original", fonts="original")
print("placed frame and rb-252 (refilled) at", round(x, 3), round(y, 3), round(w, 3), round(h, 3))
