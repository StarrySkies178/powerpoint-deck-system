"""Build B: same design as A (deck frame + case22-beaninnovator-003 with original colours and fonts), new content.
Every text is refilled through set_texts(fixed=...), keeping each paragraph's and run's own format; the Consumer
Survey box carries one bullet more than the original (3 instead of 2)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); CAND = os.path.join(HERE, "candidate.pptx")
REF = os.path.join(ROOT, "Templates/Case-2022-BeAnInnovator-GenkiForest-rebuilt.pptx")
E = O.EMU

fr = O.frame_object(REF, 3, "case22-beaninnovator")
fr = O.set_texts(fr, [], fixed={"Source: BeAniNnovator Analysis": "Source: Team analysis; consumer survey (n=1,200)"})
O.place(CAND, 1, fr, (0, 0, fr["bbox"][2] / E, fr["bbox"][3] / E), STORE, out_path=CAND, layer="back")

o = O.get(STORE, "case22-beaninnovator-003")
new = {   # index into fixed_texts(o) -> new text (one entry per paragraph; a list inside = runs of different format)
    0: "Goal: Build a growth plan for Lumi Tea to raise revenue by 30% by 2025",
    1: "Market Trends",
    2: "Competitor Review",
    3: "Consumer Survey",
    4: ["Ready-to-drink tea market grows 8% a year",
        "Growth led by convenience stores and",
        "sugar-free variants"],
    5: ["Cold-brew tea segment is still open",
        "Lumi Tea trails leaders in convenience",
        "stores and in office vending channels"],
    6: ["5 drinking occasions found in 1,200 interviews",       # one bullet more than the original
        "2 core target groups for Lumi Tea",
        "Office workers buy 3 bottles a week"],
    7: "Growth Plan",
    8: "Core Business",
    9: "New Growth Areas",
    10: "Retail Reach",
    11: "Pricing",
    12: "Cold-Brew Launch",
    13: ["Follow the 5-step plan to add 40,000 convenience",
         "store doors in Tier 3&4 cities by 2025"],
    14: ["Raise the six-pack price",
         "once in early 2025 by",
         ["2.00-2.50 ", "CNY/pack in Tier"],
         "1&2 cities only"],
    15: ["Follow the 2-step approach to",
         ["launch ", "COLDLEAF ", "in the cold-brew"],
         "tea segment"],
    16: [["Partner with ", "national office caterers ", "to place vending"],
         "machines in 2,000 office towers within two years"],
    17: ["Add 15% to revenue on",
         "top of the core business"],
    18: "Sales Volume in New Doors",
    19: "Pack Price",
    20: "Sales Volume for Cold Brew",
}
o = O.set_texts(o, [], fixed=new)
O.place(CAND, 1, o, [v / E for v in o["bbox"]], STORE, out_path=CAND, colours="original", fonts="original")
