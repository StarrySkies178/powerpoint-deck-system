"""clone10 H08 build B: Case-2019-InnoVision p12 (chevron-process / omni-channel diagram), new content in place.

New topic: Lumera (an invented jewelry chain) building a member data hub to lift repeat sales and move idle stock.
One item more: the hub's output list goes from 4 bullet rows to 5 (set_paragraphs; the 5th repeats the 4th's format).
"""
import os, shutil, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import slideclone as sc
from pptx import Presentation

A = os.path.join(ROOT, "bench", "clone10", "ppt", "clone10-H08-A.pptx")
B = os.path.join(ROOT, "bench", "clone10", "ppt", "clone10-H08-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B)
s = prs.slides[0]
sh = {x.name: x for x in sc._iter_shapes(s.shapes)}


def paras(name):
    return sh[name].text_frame.paragraphs


# title (placeholder): same band, two lines as before
sc.set_title(sh["object 4"], "FS3: Lumera can build a member data hub to lift repeat sales and move idle stock between stores")

# breadcrumb (mixed weight)
sc.fill_para(paras("object 97")[0], [("Company Overview>>", False), ("Future Sales Strategy: Membership", True),
                                     (">>Roadmap", False)])

# section 1
sc.fill_para(paras("object 7")[0], "Lumera can link every touchpoint to one member profile and a shared stock view")
sc.fill_para(paras("object 80")[0], "Member data hub")
sc.fill_para(paras("object 82")[0], "Sales Side")
sc.fill_para(paras("object 84")[0], "HQ Ops")
sc.fill_para(paras("object 13")[0], "Shopper")
sc.fill_para(paras("object 15")[0], "Outlet store")
sc.fill_para(paras("object 17")[0], "Club App")
sc.fill_para(paras("object 19")[0], "Online Shop")
sc.fill_para(paras("object 21")[0], "Tmall")
sc.fill_para(paras("object 21")[1], "Store")
sc.fill_para(paras("object 23")[0], "Live Sales")
sc.fill_para(paras("object 75")[0], "Member data")
sc.fill_para(paras("object 76")[0], "Smart offers")
sc.fill_para(paras("object 86")[0], "Key Data")
# one item more: 4 -> 5 output rows (rows 1-2 keep the line counts of A, so row 3 stays at the right-hand arrow;
# row 3 takes one line instead of two, so rows 4-5 end above where row 4 of A ended)
sc.set_paragraphs(sh["object 95"], ["Targeted coupons", "Birthday gift reminders", "Demand forecasts",
                                    "Idle stock alerts", "Store transfer plans"])

# section 2
sc.fill_para(paras("object 56")[0],
             "Lumera can use the hub to spot fading styles early and send idle stock to stronger stores")
p = paras("object 69")
sc.fill_para(p[0], "Spot fading styles")
sc.fill_para(p[1], [("Match new designs to past hits ", True), ("to forecast demand", False)])
sc.fill_para(p[2], [("If close to a weak seller, it is ", False), ("likely to sit idle in stores", True)])
sc.fill_para(p[3], [("Example:\t", True), ("Fading demand", False)])
sc.replace_text(s, "Good\tGood\t", "Fast\tFast\t")
sc.replace_text(s, "Medium", "Steady", all_=True)
sc.fill_para(paras("object 40")[1], "Source: InnoVision POS Analysis")
sc.fill_para(paras("object 60")[0], "Digital")
sc.fill_para(paras("object 61")[0], "In-store")
sc.fill_para(paras("object 63")[0], "Member & Stock Database")
sc.fill_para(paras("object 67")[0], [("Style scoring and demand forecast engine ", True),
                                     ("fed by sales history and member tags", False)])
sc.fill_para(paras("object 68")[0], [("Stock transfer and refill engine ", True),
                                     ("fed by each store\u2019s weekly sales", False)])
p = paras("object 70")
sc.fill_para(p[0], "Move idle stock")
sc.fill_para(p[1], "Rank every store\u2019s sell-through for each style by week")
sc.fill_para(paras("object 71")[0], "Send idle pieces to stores that sell that style fastest")

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
