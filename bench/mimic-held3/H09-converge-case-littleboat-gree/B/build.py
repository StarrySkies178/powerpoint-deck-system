# H09 build B: the same frame and stored object as build A, refilled with new content (a retail bank's branch and
# app channels) through set_texts(fixed=...); the A2B list gets one bullet more (3 instead of 2).
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
DECK = os.path.join(ROOT, "Templates/Case-2017-LittleBoat-GREE-digital.pptx")
OUT = "candidate.pptx"
SW, SH = 17284700 / EMU, 12966700 / EMU

fr = o.frame_object(DECK, 13, "case-littleboat-gree")
fr = o.set_texts(fr, [], fixed={
    0: "Market Analysis",
    1: "Strategy 1: Phygital",
    2: "Strategy 2: Digital products",
    3: "Source: Central bank payment survey 2025, Team analysis"})
o.place(OUT, 1, fr, (0, 0, SW, SH), STORE, layer="back")

ob = o.get(STORE, "case-littleboat-gree-013")
ob = o.set_texts(ob, [], fixed={
    0: "run flagship branches to build customer trust",
    1: "Phygital: one journey across branch and app",
    2: "Branch network",
    3: "B2D",
    4: "Strong in advice, trust and complex product sales",
    5: "partner with a leading e-wallet and offer branch services through its payment & ID tools",
    6: "Route",
    7: "Personal advice & trust",
    8: "Omni-banking",
    9: "hand over",
    10: "Speed in opening, paying and transferring",
    11: "Speed: instant transfers; 24/7 self-service",
    12: ["branch visitors book and sign forms in the app before they arrive",
         "app users switch to a video call with a branch adviser",
         "loans started in the app are closed at the branch with one QR code"],
    13: "Digital channels",
    14: "A2B",
    15: "Route",
    16: "The mobile app links branch and digital journeys for each customer"})
X, Y, W, H = (v / EMU for v in ob["bbox"])
o.place(OUT, 1, ob, (X, Y, W, H), STORE, colours="original", fonts="original")
print("placed refilled frame + case-littleboat-gree-013")
