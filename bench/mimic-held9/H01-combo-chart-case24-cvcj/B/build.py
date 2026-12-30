# Build B, step 2 (run in B/ after build.js): the same objects as A, refilled with new content.
# Changed: chart 1 has one year more (2017-2027E, 11 periods) and new numbers; chart 2 has new channel shares;
# every heading, caption and call-out text is new.
# Tried and taken back: chart 2 with a third column (Now / 2025E / Aim): the chart keeps its box, the columns get
# narrower than their white 22 pt-ish data labels, which then run off the bars onto the white page.
# set_chart_data writes a blank point (None) as the text "None" in the chart's cache (LibreOffice draws it as 0;
# the stored chart leaves its first rate out as a gap), so every year here has a rate.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
DECK = os.path.join(ROOT, "Templates/Case-2024-CVCJ-JORU-rebuilt.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
SW, SH = 13.333, 7.5
own = lambda o: tuple(v / EMU for v in o["bbox"])

fr = O.set_texts(O.frame_object(DECK, 4, "case24-cvcj"), [], fixed={"QIBCC, CIB": "Pet Industry White Paper, desk research"})
O.place(OUT, 1, fr, (0, 0, SW, SH), STORE, layer="back")
rule = O.element(O.get(STORE, "case24-cvcj-010"), 22)
O.place(OUT, 1, rule, own(rule), STORE, colours="original", fonts="original")

obj = O.get(STORE, "case24-cvcj-004")
PICTURE = [1]
TABLE_PIECES = [4, 5, 6, 8, 9, 10, 11, 13, 14, 16, 17, 18, 19, 22, 23, 24, 27, 28, 29, 30, 31, 32, 41, 45, 46]
MODE_TEXT_PIECES = [25, 26]
obj = O.drop(obj, PICTURE + TABLE_PIECES + MODE_TEXT_PIECES)

years = ["2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024E", "2025E", "2026E", "2027E"]
obj = O.set_chart_data(obj, years, [
    ("Market size (100 billion, yuan)", [3.1, 3.6, 4.2, 4.7, 5.3, 6.0, 6.8, 7.7, 8.7, 9.8, 11.0]),
    ("rate of increase (%)", [14.9, 16.1, 16.7, 11.9, 12.8, 13.2, 13.3, 13.2, 13.0, 12.6, 12.2])], chart="chart1")
obj = O.set_chart_data(obj, ["Now", "Aim"], [
    ("Home grooming", [70, 55]), ("Pet store", [20, 27]), ("Clinic", [10, 18])], chart="chart2")

obj = O.set_texts(obj, [], fixed={
    "The whole market": "The pet-care market",
    "Classification2: Consumption Level": [["Classification2: ", "Price Band"]],
    "Classification1: Mode types": [["Classification1: ", "Service channels"]],
    "Chart 1: market size": "Chart 1: pet-care spending",
    "(trillion, yuan)": "(100 billion, yuan)",
    "market": "Big base",
    "15trillion": "1.1trillion",
    "High growth rate": "Steady growth",
    "CAGR > 25%": "CAGR > 12%",
    "Good prospect": "Room to grow",
    "Chart 2: Pattern": "Chart 2: Channel",
    "comparison": "mix",
})
O.place(OUT, 1, obj, own(obj), STORE, colours="original", fonts="original")
print("placed", obj["id"])
