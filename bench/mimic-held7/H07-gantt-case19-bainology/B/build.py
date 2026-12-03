# H07 build B (run after build.js, with B/ as working directory): same design, new content, one task bar fewer.
# Deck frame (title band, rules, logo, source) as in A; the Gantt is the stored object case19-bainology-027:
# every text refilled with set_texts(fixed=...), and the last bar of the bottom row (its chevron and label)
# taken out with drop(). Bars sit on the time axis, so the row is not closed up (respace=False).
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2019-Bainology.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
from pptx import Presentation
prs = Presentation(OUT); SW, SH = prs.slide_width / O.EMU, prs.slide_height / O.EMU

g = O.get(STORE, "case19-bainology-027")
# (index in fixed_texts, old text as a check, new text). A list = one entry per paragraph; a list inside = runs
# (normal, superscript, normal); "\v" = line break inside a paragraph.
NEW = [
    (0, "WIP\nPlan", ["Live", "Next"]),
    (1, "Task", "Stream"),
    (2, "2019", "2024"), (3, "2020", "2025"), (4, "2021", "2026"), (5, "2022", "2027"), (6, "2023", "2028"),
    (7, "Team", "Owner"),
    # 8 (section labels "Store Expansion / Omni-channel Experience Upgrade / Sub-brand Launch") is NOT refilled:
    # set_texts rebuilds that box from its 3 text paragraphs and loses the 10 empty spacer paragraphs between them
    # (their own spacing), so the blue section band shrank by ~0.8 in and the labels left their rows (tool gap).
    (9, "Store Launch", "Platform Build"),
    (10, "Trail Run & Marketing", "Beta Test &\vPromotion"),
    (11, "Implementation Accomplished", "Go-live\vCompleted"),
    (12, None, ["HQ Digital\v& Pandora", "Pandora"]),
    (13, None, "Vendor\tScope\tBuild"),
    (14, "Internal Assistance", "Store Operations"),
    (15, "Team Building", "Staff Hiring"),
    (16, "Distributor", "Logistics"),
    (17, "Assessment and Monitoring", "Review and Optimisation"),
    (18, None, ["Points & Tier\vSystem", "Member Events\vPlan", "Birthday Gift", "Program", "Referral\vProgram"]),
    (19, "Selection", "Scoping"),
    (20, "Cooperation Establishment", "Vendor\vContract"),
    (21, None, [["Pilot in 3", "rd", "-tier Cities"]]),
    (22, None, ["CRM\v& Pandora", "Pandora"]),
    (23, "Activity & Tool & KPI", "Content & Channel"),
    (24, "Nation-wide Implementation", "Regional\vRollout"),
    (25, "Training", "Kick-off"),
    (26, "Design", "Planning"),
    (27, "Assessment and Continuous Motivation", "Review and Continuous Improvement"),
    (28, "Activity Design", "Gift Design"),
    (29, "Motivation System", "Supplier\vSelection"),
    (30, "Nation-wide Implementation", "National\vRollout"),
    (31, "Assessment and Continuous Motivation", "Tracking and Redemption Analysis"),
    (32, "Pandora", "CRM Team"),
    (33, "Long-term Arrangement", "Partner\vScreening"),
    (34, "Supply Chain", "App\vBuild"),
    (35, "Pandora", "Marketing"),
    (36, "Partner Approach", "Incentive Design"),
    (37, "Design", "Testing"),
    (38, "Distribution", "Soft Launch"),
    (39, "On Shelf & Marketing", "Full Launch & Tracking"),
    (40, "Product Launch", "Range Design"),
    (41, "Design", "Concept"),
    (42, "Further Profitability & Feasibility", "Margin & Supplier Feasibility"),
    (43, "HQ\nApproval", ["Board", "Sign-off"]),
    (44, "Design & Supply Chain", "Sourcing & Packaging"),
    (45, "Marketing", "Promotion"),
    (46, None, ["Bainology\v& Vendors", "Pandora"]),
    (47, "Analysis", "Check"),
    (48, "Store Launch", "Shelf Launch"),
    (49, "Location", "Listing"),
    (50, "Decoration", "Display"),
    (51, "Staff", "Pricing"),
    (53, None, ["2024/5/1", "Kick-off"]),
    (54, None, ["2025/6/1", "Loyalty Programme"]),
    (55, None, ["2025/12/1", "Online Store"]),
    (56, None, ["2027/9/1", ["Private-label Official Launch\v& 1", "st", ". Shelf Listing"]]),
    (57, None, "Goes Live Nationwide   Opens to All Cities"),
]
old = dict(O.fixed_texts(g))
for i, chk, _ in NEW:
    assert chk is None or old[i] == chk, (i, old[i], chk)
g = O.set_texts(g, [], fixed={i: t for i, _, t in NEW})

# one item fewer: the last bar of the bottom row ("Trail": its chevron and its label, parts 30 and 31)
parts = {e["i"]: e for e in O.elements(g)}
assert parts[31]["text"].strip() == "Trail" and parts[30]["kind"] == "grpSp", (parts[30], parts[31])
g = O.drop(g, [30, 31])

fr = O.frame_object(DECK, 27, "case19-bainology")
print("frame", O.place(OUT, 1, fr, (0, 0, SW, SH), STORE, keep_aspect=False, layer="back", colours="original", fonts="original"))
X, Y, W, H = [v / O.EMU for v in g["bbox"]]
print("gantt", O.place(OUT, 1, g, (X, Y, W, H), STORE, colours="original", fonts="original"))
