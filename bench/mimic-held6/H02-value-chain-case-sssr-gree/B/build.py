# H02 build B: same design from the same stored object, new content, value chain one row shorter (8 -> 7).
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2017-SSSR-GREE-online.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
E = o.EMU

# 1. the deck's own frame, behind everything, with a new source line
fr = o.frame_object(DECK, 10, "case-sssr-gree")
fr = o.set_texts(fr, [], fixed={"Source: Company data, sssr analysis": "Source: Company reports, team analysis"})
o.place(OUT, 1, fr, (0, 0, 13.333, 7.5), STORE, layer="back", colours="original", fonts="original")

# 2. the slide's object, groups opened so the value chain's rows are separate parts
obj = o.explode(o.get(STORE, "case-sssr-gree-010"))
els = o.elements(obj)
at = lambda e, x, y: abs(e["bbox"][0] / E - x) < 0.03 and abs(e["bbox"][1] / E - y) < 0.03
row = [e["i"] for e in els if e["text"].strip() == "Customer"]                  # the last row: label box
row += [e["i"] for e in els if e["kind"] == "pic" and (at(e, 9.19, 5.18) or at(e, 12.59, 5.20))]   # its icon and its dot
row += [e["i"] for e in els if at(e, 9.21, 5.04) and e["bbox"][3] < 1000]        # the rule above it
assert len(row) == 4, row
obj = o.drop(obj, row)

# 3. new text: (old text, new item) in reading order; repeated old texts are matched in turn
NEW = [
    ("Proposal: Channel Management", "Proposal: Service Network"),
    ("Gree formed interest alliance with Broad offline store coverage and strong",
     [["Haier built a service alliance with\t", "Wide service coverage and fast"]]),
    ("Gree should utilize its offline strengths", "Haier should use its service network"),
    ("distributors", "installers"),
    ("bargaining power show offline strength", "delivery show offline strength"),
    ("to build online channel", "to grow online sales"),
    ("Back to 1990s, Gree started forming regional sales companies with large regional distributors, marking the beginning of Gree’s rapid expansion\nGree",
     [["Back in 2005, Haier started signing service partners with ", "exclusive ",
       "regional installers, laying the ground for Haier’s nationwide coverage"], "Haier"]),
    ("White Goods Industry Chain Online Offline", [["Home Appliance Value Chain ", "Online  Offline"]]),
    ("Manufacturer", "Factory"), ("Product", "Display"), ("SSHX Gree", "QD Haier"), ("Storage", "Warehouse"),
    ("8.91%", "6.40%"), ("Control", "Manage"), ("Retail stores", "Showrooms"), ("Platforms", "Online stores"),
    ("27 Regional sales companies", "32 Provincial service centres"), ("Logistics", "Delivery"),
    ("Unit: day\n91", ["Unit: day", "82"]), ("Payment period", "Payable days"), ("134", "121"),
    ("After-sales service", "Installation"), ("KA", "Malls"), ("Distributors", "Dealers"), ("Others", "Online"),
    ("67", "60"), ("77", "69"), ("64", "58"),
    ("Industry average\n58", ["Average", "64"]), ("Gree Midea", "Haier\tMidea"), ("Haier", "Gree"), ("Hisense Kelon", "TCL"),
    ("25,000 Specialty stores\n\nProduct flow Stock holding\nNote: The 8.91% stakes are ultimately held by 10 regional sales companies",
     ["2,800 Service outlets", "", "Product flow\tStock holding", "Note: The 6.40% stake is held through 12 provincial service centres"]),
    ("Collection period", "Receivable days"), ("Offline operation Online operation", "Offline-led step\tOnline-led step"),
    ("28", "31"), ("32", "35"), ("10\nGree", ["11", "Haier"]), ("27", "30"),
    ("In the process of embracing online channel, Gree should watch out for potential channel conflicts",
     [["While moving sales online, Haier should keep its installers paid to avoid ", "partner churn"]]),
    ("Industry average", "Average"), ("Haier", "Gree"), ("Hisense Kelon", "TCL"),
    ("Store #", "Outlet #"), ("City spread", "City coverage"), ("247", "222"), ("198", "178"), ("203", "183"),
    ("698", "412"), ("50", "45"), ("2367", "1,936"),
    ("BJ\n\n120", ["QD", "", "108"]), ("SH\n\n47", ["JN", "", "42"]), ("GZ\n383", ["SH", "345"]), ("SZ\n\n58", ["BJ", "", "52"]),
    ("TJ", "TJ"), ("HZ", "NJ"), ("CQ", "CD"), ("QD", "WH"), ("21,935", "18,420"),
    ("Deep offline channel penetration", "Dense coverage in core cities"),
]
fx = o.fixed_texts(obj); used = set(); fixed = {}
for old, new in NEW:
    k = next((k for k, t in fx if t == old and k not in used), None)
    if k is None: raise KeyError(old)
    used.add(k); fixed[k] = new
obj = o.set_texts(obj, [], fixed=fixed)
x, y, w, h = obj["bbox"]
o.place(OUT, 1, obj, (x / E, y / E, w / E, h / E), STORE, colours="original", fonts="original")
print("placed", obj["id"])
