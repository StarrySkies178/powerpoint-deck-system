# Build B: same design, changed content, from the same stored objects.
# The bubble-chart panel is left out (set_chart_data cannot refill a bubble chart: see report Tool gaps).
# One item fewer: XF's 4 weakness callouts become GL's 3 (callout 4 and table marker 4 dropped).
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
TPL = os.path.join(ROOT, "Templates/Case-2021-ChillChili-Xianfeng-rebuilt.pptx")
OUT = "candidate.pptx"

# --- deck frame (logo, rules, notes, source, page), notes and source refilled
fr = o.frame_object(TPL, 4, "case21-chillchili")
fr = o.set_texts(fr, [None] * len(o.slots(fr)), fixed={
    "Bubble": "Market",
    "size stands for store number; 2: Guoduomei was acquired by Pagoda": "share of 2023 revenue of fruit specialty chains; 2: GL = Greenland",
    "3: ARPC refers to average revenue per customer": "3: ratings from 14 expert interviews and 30 store visits",
    "Source: CCFA report, Lit research, Expert interview, ChillChili analysis":
        "Source: CCFA 2023 report, company filings, Expert interview, ChillChili analysis"})
o.place(OUT, 1, fr, (0, 0, 13.333, 7.5), STORE, layer="back", colours="original", fonts="original")

# --- the slide's object: texts, table looks, bar-chart data
ob = o.get(STORE, "case21-chillchili-004")
T = {21: "Fragmented market with TOP2 mkt share :~19%", 24: "12%", 25: "7%",
     26: "GL’s weakness", 28: "Manual quality", 36: "grading", 29: "2. Slow inventory", 37: "turnover",
     30: "Clunky ordering", 38: "app experience", 33: "Orchard", 34: "GL",
     40: "Greenland", 41: "Orchard", 42: "Dingdong",
     44: ["mid-market", "Fruit + juice"], 45: ["premium", "Imported fruit"], 46: ["mass", "Fresh grocery"],
     48: "Tier 2-3 city", 49: "Tier 1-2 city", 50: "Tier 1 city",
     52: ["Sourcing&", "Farming"], 53: "Weak", 54: "Strong", 55: "Medium",
     56: ["Quality", "grading"], 57: "Weak", 58: "Strong", 59: "Medium",
     60: "Cold storage", 61: "Strong", 62: "Medium", 63: "Strong",
     64: "Delivery to store", 65: "Medium", 66: "Medium", 67: "Strong",
     69: ["Inventory", "turnover"], 70: "Weak", 71: "Medium", 72: "Strong",
     74: "~18%", 75: "~35%", 76: "~75%",
     77: ["App ordering", "experience"], 78: "Weak", 79: "Medium", 80: "Strong",
     81: "Membership", 82: "Medium", 83: "Strong", 84: "Weak"}
ob = o.set_texts(ob, [None], fixed=T)
# rating cells take the look of an unchanged cell with the same rating (sources read before they change)
ob = o.set_cell_style(ob, [(10, 4)], like=(5, 3))                    # Weak
ob = o.set_cell_style(ob, [(3, 3), (4, 3), (5, 2)], like=(9, 4))     # Strong
ob = o.set_cell_style(ob, [(5, 3), (6, 3), (3, 4), (4, 4)], like=(7, 3))   # Medium
ob = o.set_cell_style(ob, [(10, 2)], like=(6, 2))                    # Medium, GL column
ob = o.set_chart_data(ob, ["Total", "Orchard", "GL", "others"],
                      [("base", [0, 88, 81, 0]), ("share of 2023 market", [100, 12, 7, 81])], chart="chart2")

# --- leave out the bubble panel (chart, its labels, axes, dashed box, picture fragments, link to the table)
BUBBLE = [5, 10, 14, 18, 19, 20] + list(range(23, 40)) + [56, 57, 60, 61, 62, 63, 69]
CALLOUT4 = [4, 13, 17, 47, 68]                                   # weakness 4 box, its marks, table marker "4"
els = o.elements(ob)
assert els[57]["kind"] == "graphicFrame" and els[47]["text"].startswith("4.") and els[68]["text"] == "4"
ob = o.drop(ob, BUBBLE + CALLOUT4)
o.place(OUT, 1, ob, tuple(v / EMU for v in ob["bbox"]), STORE, colours="original", fonts="original")
print("placed", ob["id"][:60], [round(v / EMU, 2) for v in ob["bbox"]])
