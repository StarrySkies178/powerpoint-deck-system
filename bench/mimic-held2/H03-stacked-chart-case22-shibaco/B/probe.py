# Build B probe: runs the store-tool calls build B needs and reports where they stop. Writes no candidate
# (B is blocked; see ../report.md, Tool gaps). Run from B/: python3 probe.py
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
from lxml import etree
S = os.path.join(ROOT, "Objects/store"); C = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
o = O.get(S, "case22-shibaco-014")
cats = ["2021A", "2022E", "2023E", "2024E", "2025E", "2026E"]
ser = [("Other", [2, 3, 5, 9, 14, 20]), ("Electrolyte water", [8, 12, 18, 24, 30, 36]), ("Milk Tea", [5, 7, 10, 13, 16, 22]),
       ("R Tea", [10, 14, 20, 27, 33, 41]), ("Sparkling Water", [45, 62, 85, 110, 140, 170])]
def labels(obj):
    ct = etree.fromstring(O.original_colours(obj)["charts"]["chart1"]["xml"].encode())
    return [t.text for t in ct.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}t")]
def colours(obj):
    ct = etree.fromstring(O.original_colours(obj)["charts"]["chart1"]["xml"].encode())
    return [s.find(C + "spPr").find(".//{http://schemas.openxmlformats.org/drawingml/2006/main}srgbClr").get("val") for s in ct.iter(C + "ser")]
print("1. set_chart_data, new values, 5 series: last-bar labels still", labels(O.set_chart_data(o, cats, ser)), "(data 2026E:", [v[-1] for _, v in ser], ")")
print("2. set_chart_data, one series fewer: series colours", colours(O.set_chart_data(o, cats, ser[1:])), "(red C62F1D of the top series is gone)")
for name, idx in (("gantt sections", [95, 101, 107]), ("risk rows", [115, 119, 123])):
    r = O.extend(o, 2, indices=idx)
    print(f"3. extend({name}, 2, indices={idx}): returns without error, but only the indexed boxes move; their bullets / bars / mitigation texts stay (render shows overlaps)")
for name, idx in (("key drivers", [11, 10, 16]), ("gantt bars", [1, 3, 5, 6, 2, 4])):
    try: O.extend(o, 2, indices=idx)
    except O.NeedsGenerator as e: print(f"4. extend({name}): NeedsGenerator:", e)
