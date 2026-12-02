# H01 build B: the same stored slide object, refilled with new content and one more year (2026E -> 2027E)
# no bridge change (tool gap). Only store tools: set_chart_data, set_texts, place(colours="original").
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o

STORE = os.path.join(ROOT, "Objects/store")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400

obj = o.get(STORE, "case22-beaninnovator-017")

# 1. one more year (2027E) goes into the native chart (step 2). The original's second, duplicate row of year labels
#    (text boxes, shapes 37-41) cannot be made a row of 6: extend(obj, 6, indices=[37..41]) also moves and shrinks the
#    waterfall heading "Revenue breakdown ..." (taken as part of a year label's unit). So that duplicate row is left
#    out (emptied with set_texts); the chart's own axis labels carry the years. See report.md, Tool gaps.

# 2. scenario chart: 6 years, 3 scenarios (cached values and workbook)
years = ["2022E", "2023E", "2024E", "2025E", "2026E", "2027E"]
obj = o.set_chart_data(obj, years, [
    ("Downside", [6.2, 7.4, 8.7, 10.1, 11.2, 11.8]),
    ("Base",     [6.4, 8.3, 10.9, 13.8, 17.5, 21.8]),
    ("Upside",   [6.6, 9.1, 12.6, 16.9, 22.4, 28.7]),
], chart="chart1")

# 3. revenue bridge: NOT refilled. set_chart_data(obj, cats, [3 series], chart="chart2") fails (ValueError: the
#    label series sits in the chart's lineChart group), and with all 4 series the value labels stay the old fixed
#    text (7.0 / 6.0 / 1.9 / 10.4). Neither element()+place() nor any other store call can leave the chart out
#    (place() divides by zero on the object's zero-height rules). So the bridge keeps its original data and title;
#    see report.md, Tool gaps.

# 4. texts, matched to the boxes by their current text (reading order read from the object itself)
NEW = {
    "Market Analysis": "Market Scan", "Strategy Design": "Customer Insight", "Implementation": "Go-to-Market",
    "Financial Prediction": "Financial Outlook", "Risk Analysis": "Risks", "Timeline": "Roadmap", "1": "2",
    "Revenue forecast by scenarios": "Tea-line revenue by scenario",
    "Key Assumptions": "Core Assumptions",
    "Sales  Volume": [["Store ", "Count"]],
    "2022E-2026E Genki Forest Revenue Forecast (Unit: Bn CNY)": "2022E-2027E Genki Forest Tea Revenue Forecast (Unit: Bn CNY)",
    "Revenue": "Sales", "Average Price": "Basket Size",
    "Incremental Revenue:": "Channel Revenue:",
    "Bearish ‘Ms  Base Bullish": ["Downside", ["", "Base"], "Upside"],
    "Based on the marginal sales volume per new channel": "Based on the sales per new outlet in similar cities",
    "CAGR in Base Scenario": "CAGR in Base Scenario",
    "(21-26E):  ~29.3%": [["(21-27E): ", "~30.1%"]],
    "New Product Revenue: Benchmark Terminal profit share of Genki Forest: Constant at 58%":
        ["Overseas Revenue: Benchmark", "Tea share of Genki Forest sales: rising to 35%"],
    "Calculation": "Method",
    "Incremental  revenue=": [["Channel ", "revenue="]],
    "(Incremental price X Sales vol. last year": "(New outlets X Sales per outlet last year",
    "X Incremental channels X  Marginal sales vol. per new channel)": ["X Outlet ramp-up rate", "X Repeat-purchase uplift)"],
    "Revenue breakdown in base scenario in 2026": None,   # the bridge is unchanged (tool gap)
    "Profit-share of Genki Forest Multiple of new product": ["Tea share of total sales", "Ramp-up of new SKUs"],
    "Main Growth Drivers": "Key Revenue Levers",
    "Channel  expansion  and New  product  launch: main drivers of revenue growth Pricing:  relieve the urgent need for liquidity":
        ["Channel expansion and", "new SKUs: 60% of the", "revenue added by", "2027", "Overseas: a new", "growth leg from 2025"],
    "Volume": "Reach", "Consumer Base": "Store Base",
    "Channel  expansion in  lower-tier  cities": [["Outlet ", "openings in ", "county-level ", "towns"]],
    "New Product Channel expansion in  2B2C": ["New SKUs", "Office channels"],
    "Penetration": "Coverage", "New Product": "Overseas", "Frequency": "Loyalty",
    "Unit Price": "Basket Price", "Pricing": "Premium SKUs",
}
MARK = "⁣"
probe = o.set_texts(obj, [MARK + str(i) for i in range(500)])
order = {}                                   # slot number -> (its current text, its left edge)
for el0, el in zip(o._frag(obj), o._frag(probe)):
    t = o._text(el)
    if t.startswith(MARK): order[int(t[1:])] = (o._text(el0), o._xfrm(el0)[0])
texts = [None] * len(order)
year_slots = sorted((k for k, (t, x) in order.items() if t in ("2022E", "2023E", "2024E", "2025E", "2026E")), key=lambda k: order[k][1])
for k in year_slots: texts[k] = ""          # duplicate year row left out (see step 1)
missing = []
for k, (t, x) in order.items():
    if k in year_slots: continue
    if t in NEW: texts[k] = NEW[t]   # None leaves the box as it is
    else: missing.append(t)
if missing: print("no new text for:", missing)
obj = o.set_texts(obj, texts)

box = [v / EMU for v in obj["bbox"]]
r = o.place(OUT, 1, obj, box, STORE, colours="original")
print("placed", obj["id"], r)
