# Build B: the slide's stored object refilled with new content (set_texts: slot + fixed texts), one bubble of the
# portfolio map taken out (explode + drop: 9 brands -> 8), original colours and fonts; the deck's frame on top with
# its texts refilled.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2016-Synergy-KOSE-expansion.pptx")
OUT = "candidate.pptx"; EMU = 914400
obj = o.get(STORE, "case-synergy-kose-008")
fixed = {
  "Skin Care Market is fragmented and\nTop 10 players take 45% of total market":
    [["Mask Market is ", "concentrated ", "and"], ["Top 10 ", "brands take ", "62% ", "of all sales"]],
  "Western brands have an in-depth exploration for separate category, while emerging Asian brands of high growth rate are benefiting from a spot of star products in each category":
    [["Local specialists have a ", "first-mover lead ", "in sheet masks, while premium J/K and Western brands of high growth rate are winning with ", "hero products ", "in each channel"]],
  "2014 Retail Value RSP": "2019 Retail Value RSP",
  "CNY 132.8 bn": "CNY 28.4 bn",
  "AmorePacific Perfect\nShanghai Jahwa United Amway\nJala\nEstée Lauder Mary Kay\nProcter & Gamble Shiseido L’Oréal":
    ["Yunifang\v Pechoin", "Mask Family\v Herborist", "Chando", "SK-II\v Dr.Jart+", "Laneige\v L’Oréal\vMG"],
  "Top 10 Skincare Co.by revenue": "Top 10 Mask Brands by revenue",
  "Estée Lauder": "SK-II",
  "L’Oréal Paris": "Dr.Jart+",
  "MG Mamonde": [["MG ", "Pechoin"]],
  "Shiseido": "Chando",
  "Herborist": "Mask Family",
  "Laneíge": "Laneige",
  "Category Focus": "Range Focus",
  "Function Focus": "Claim Focus",
  "Focus on specific function, but lack of variation in each category": "Win with one hero\vmask, but thin range\vbeyond the best seller",
  "Lancôme BFocus on exploration in": [["Origins ", "B"]],
  "certain category but lack of distinctive functional position\nHave diversified SKU in separate category with clear functional positions":
    ["Broad mask range in\vmany needs but lack\vof a clear claim", "Have deep mask lines\vin each skin need\vwith clinical claims"],
  "Branding Strategy\nMultiple functions with diversified series in full-line categories\nFunction based\nproduct mix":
    ["Brand\vStrategy", ["Anti-ageing masks\v", "with clinical claims\v", "in premium lines"], "Sleeping mask", "as the hero item"],
  "Specific category with Partnership": [["Low-price ", "masks ", "with   ", "OEM"]],
  "Operation Model\nDirect investment": ["Market\vEntry", "Own\vsubsidiary"],
  "Export": "Licensed import",
  "Top-Performed Distribution\nCounter Online Store": ["Key Sales\vChannel", "Dept. store\vJD flagship"],
  "Online Store Counter": "Duty-free\vTmall store",
  "Specialty Store E-commerce": "Watsons\vTaobao stores",
  "Featured Marketing\ncelebrity endorsement": ["Core\vMarketing", "KOL live\vstreaming"],
  "Sales Promotion": "Bundle discounts",
  "Impressive Service\nSkin Evaluation": ["Consumer\vService", "Skin\vDiagnosis"],
  "Free try-out": "Free samples",
  "-": "Member points",
}
obj = o.set_texts(obj, ["K-drama\vplacement"], fixed=fixed)
# one item fewer: the Chcedo bubble (fill + outline + its white joint dot), its underline leader and its label
ex = o.explode(obj)
CHCEDO = {(5813722, 2994563), (5985295, 2983167), (6115811, 2991611), (6128765, 2972816)}
idx = [e["i"] for e in o.elements(ex) if tuple(e["bbox"][:2]) in CHCEDO]
print("drop", idx)
ex = o.drop(ex, idx)
X, Y, W, H = ex["bbox"]
o.place(OUT, 1, ex, (X / EMU, Y / EMU, W / EMU, H / EMU), STORE, colours="original", fonts="original", layer="back")
fr = o.frame_object(DECK, 8, "case-synergy-kose")
fr = o.set_texts(fr, [], fixed={"abundant functions": "big multi-packs",
                                "Synergy Consulting Group\nSource: CMRA, iResearch, CBNData": ["Synergy Consulting Group", "Source: Euromonitor, Kantar, Tmall"],
                                "6": "7"})
o.place(OUT, 1, fr, (0, 0, 10, 7.5), STORE, layer="top", colours="original", fonts="original")
print("placed", ex["id"])
