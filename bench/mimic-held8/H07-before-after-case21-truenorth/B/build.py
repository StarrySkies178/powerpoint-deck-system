# H07 build B: the deck's own frame (back, source line refilled) + case21-truenorth-012 refilled with new content,
# original colours and fonts. Changed count: the FDC-side "Current situation" row loses its third item (text + icon),
# dropped with objstore.drop(respace=True). The two pictures that carry baked-in text (CGP business model / current
# situation strip) cannot be refilled and has no vectorised version in the store: left out (see below).
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2021-TrueNorth-Xianfeng-rebuilt.pptx")
OUT = "candidate.pptx"; SW, SH = 13.333, 7.5
EMU = 914400

fr = o.frame_object(DECK, 12, "case21-truenorth")
fr = o.set_texts(fr, [], fixed={"Source: Shenwan Hongyuan Securities, TrueNorth Analysis": "Source: Company interviews, iResearch, TrueNorth Analysis"})
o.place(OUT, 1, fr, (0, 0, SW, SH), S, colours="original", fonts="original", layer="back")

ob = o.get(S, "case21-truenorth-012")
T = [
    ["", "", ["1 ", "Membership Mini-Program (MMP)"], "Business"],            # title box (title from the harness)
    "2 Office Catering Service (OCS)",
    ["Subscription based on habits", "Weekly delivery with set baskets", ["KPC: ", "Loyalty"]],
    "Members",
    None,                                   # "Business" (CGP label)
    None,                                   # "with more SKUs" (sat beside the dropped picture's bullets): dropped
    "Offices as drop-",
    None,                                   # "Model"
    "Retention",
    "weekly baskets",
    None,                                   # "Model"
    None,                                   # "Variety" (ditto): dropped
    "off points",
    None,                                   # "Current Situation"
    "Repeat",
    ["Young", "families"],                  # third item: dropped below
    None,                                   # "Current Situation"
    "Office",
    "App",
    "Rate",
    "reach",
    "White-collar",
    [["More ", "accurate ", "Member Preference Model"]],
    [["Fast ", "rollout to ", "~12K ", "office parks"], "Fixed menus with fewer dishes"],
    None, None, None,                       # "Benchmark", "Benchmark", "Analysis"
    ["Send weekly fruit baskets to members. Model", "Raise basket size to lift order value"],
    None,                                   # "Analysis"
    "Launched OCS pilots in 2025",
    ["Central", "Kitchen"],
    "order hub.",
    "App  as",
    None,                                   # "End" (kept: "End members")
    "Office as drop",
    None,                                   # "End" (kept: "End staff")
    "members",
    "point",
    "staff",
    None,                                   # "Implication"
    [["Send weekly baskets ", "to ", "lift retention ", "and"], "order value with set menus",
     ["Use the Member Preference Model ", "for baskets"], "planning"],
    None,                                   # "Implication"
    [["Expand office reach ", "by ", "signing ", "park landlords"], "supporting OCS with fixed daily delivery slots",
     ["Fix ", "menus ", "to cut ", "kitchen waste"]],
    "Build a loyal weekly basket model for member households",
    [["Offices ", "will serve as fixed drop points for daily catering"]],
]
assert len(T) == 45, len(T)
ob = o.set_texts(ob, T)

def idx(obj, text=None, near=None):
    for e in o.elements(obj):
        if text is not None and e["text"].startswith(text): return e["i"]
        if near is not None and e["bbox"] and all(abs(a / EMU - b) < 0.03 for a, b in zip(e["bbox"], near)): return e["i"]
    raise KeyError(text or near)
# the picture strip of panel 2's business model and current situation carries baked-in text ("- Sales based on
# production / - Next-day delivery / - KPC: Price &", "SKU") and has no vectorised version to swap in: left out, with
# the two small labels that only continued its bullets. The flow picture of panel 2 (boxes, dashed frame, arrows,
# baked-in "Regional Storage") is kept: B's panel-2 flow starts at the same step, so its label still holds.
# v2.224 (coordinator, tuning after the held run): panel 2's business-model row and current-situation icons exist in
# the reference only as that blurred picture; panel 1 has the same form natively. clone_parts repeats panel 1's grey
# box and bullets, its two thermometer icons and its person icon in panel 2, where the picture showed them.
ob = o.clone_parts(ob, {2: (6.22, 0), 41: (6.22, 0), 19: (6.72, 0), 30: (6.72, 0), 22: (6.37, 0), 23: (6.37, 0),
                        31: (6.49, 0), 58: (7.88, 0)},
                   texts={41: ["Orders through office group chats", "Daily lunch delivery at fixed times", ["KPC: ", "Price & Variety"]],
                          58: "Menu"})
strip = [e["i"] for e in o.elements(ob) if e["kind"] == "pic" and e["bbox"][2] / EMU > 4.5]
ob = o.drop(ob, strip + [idx(ob, "with   more"), idx(ob, "Variety")])
# one item fewer: the third "Current situation" item of panel 1 (its label and its traced icon)
ob = o.drop(ob, [idx(ob, "Young"), idx(ob, near=(4.69, 2.74, 0.30, 0.30))], respace=True)
X, Y, W, H = [v / EMU for v in ob["bbox"]]
print(o.place(OUT, 1, ob, (X, Y, W, H), S, colours="original", fonts="original", layer="top"))
