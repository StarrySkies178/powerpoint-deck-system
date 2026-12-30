"""clone11 H02 build B: LittleBoat 14 customer journey re-used for an EV maker's channel plan (clone route)."""
import os, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
from pptx import Presentation
import slideclone as sc

PPT = os.path.join(ROOT, "bench", "clone11", "ppt")
A = os.path.join(PPT, "clone11-H02-A.pptx"); B = os.path.join(PPT, "clone11-H02-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B); s = prs.slides[0]
S = {x.shape_id: x for x in sc._iter_shapes(s.shapes)}

def para(sid, text, i=0):
    sc.fill_para(S[sid].text_frame.paragraphs[i], text)

# title band (two paragraphs: headline and sub-line), kept in its box
sc.set_title(S[83], ["EV buyers meet the brand online and in person at every step of the journey.",
                     "Give drivers one smooth service from first search to order and ownership, wherever they engage."])
# breadcrumb
para(69, "Market Review"); para(71, "Plan 1: Channel mix"); para(73, "Plan 2: Smart charging")
# side labels
para(54, "Digital Reach"); para(68, "Physical Reach")
# journey axis
para(63, "0d\t0d"); para(49, "90d"); para(64, "90d")
for sid, t in ((50, "Finding"), (65, "Finding"), (51, "Ordering"), (66, "Ordering"), (52, "Owning"), (67, "Owning")):
    para(sid, t)
# funnel stages
para(39, "Discovery"); para(40, "Comparison", 3); para(41, "Test drive", 1); para(41, "Order", 3)
para(42, "Charging", 0); para(42, "Referral", 2)
# digital tactics: six items (the seventh, the star row, is removed below)
for sid, t in ((18, "Grow a fan base through owner clubs on social media"),
               (19, "Show every trim in 3D with an online configurator"),
               (20, "Answer buyer questions by live video chat"),
               (21, "Let buyers pay a deposit and pick a loan plan online"),
               (22, "Reward referrals with charging credit and free service"),
               (23, "Invite owners to vote on new software features")):
    para(sid, t)
# physical tactics (native table, first column)
tbl = S[55].table
for r, t in enumerate(["Sponsor city marathons and air spots on local TV",
                       "Fund a green school bus program",
                       "Train mall staff as EV experts",
                       "Open coffee-bar test drive lounges",
                       "Offer delivery at home or at the store",
                       "Run mobile repair vans with set visits",
                       "Owner meetups"]):
    sc.set_cell(tbl, r, 0, t)
para(53, "Source: Voltra owner survey 2026, team analysis")

# one item fewer: the last digital row (icon tile, text tile, text, star icon); the rows above stay, none after it.
others = [S[i] for i in list(range(2, 14)) + list(range(18, 24))]
sc.remove_item(s, [S[14], S[24]], siblings=others)
sc.remove_item(s, [S[16]], siblings=[S[i] for i in (3, 5, 7, 9, 11, 13)])
sc.remove_item(s, [S[46]], siblings=[S[44], S[45]])

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
