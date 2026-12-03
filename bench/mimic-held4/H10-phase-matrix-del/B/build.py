# Build B: same design, new content, one lane fewer (4 instead of 5): the stored part del-161p1 (lanes 1-4 with
# their cross-lane connectors and the graphic title), refilled, stretched down to the original's span.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); EMU = 914400
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
fr = o.frame_object(os.path.join(ROOT, "Templates/Deloitte-timesaver.pptx"), 161, "del")   # v2.168: whole (L.start deckFrame leaves the footer out)
print(o.place(out, 1, fr, tuple(v / EMU for v in fr["bbox"]), S, colours="original", fonts="original", layer="back"))
texts = ["Retail loan: application to payout in five working days",
    "Customer", "Apply online", "Upload ID", "Accept offer", "Sign contract", "Set up repayment", "Receive funds",
    "Branch", "Book meeting", "Check documents", "Make offer", "Request approval", "Open account", "Confirm payout",
    "Pull credit file", "Score applicant", "Set limit", "Price loan", "Check fraud", "Approve loan",
    "Credit risk",
    "Log case", "Verify income", "Draft contract", "File collateral", "Release funds", "Archive file",
    "Operations"]
ob = o.set_texts(o.get(S, "del-161p1"), texts)
x, y, w, h = (v / EMU for v in ob["bbox"])
full = o.get(S, "del-161")["bbox"]
print(o.place(out, 1, ob, (x, y, w, full[3] / EMU), S, keep_aspect=False, colours="original", fonts="original"))
