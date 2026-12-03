# Build B: same frame and stored object, new content, one trend row fewer (middle row taken out with objstore.drop).
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2020-Vaccine-rebuilt.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
SW, SH = 13.333, 7.5

fr = o.frame_object(DECK, 8, "case20-vaccine")
fr = o.set_texts(fr, [], fixed={"Source: customer interview, Supermonkey coach interview, team analysis":
                                "Source: member survey (n=420), HR manager interviews, team analysis"})
o.place(OUT, 1, fr, (0, 0, SW, SH), STORE, keep_aspect=False, colours="original", fonts="original", layer="back")

ob = o.get(STORE, "case20-vaccine-008")
ob = o.drop(ob, [2, 11, 16, 20, 23, 31, 46, 47, 48, 49], respace=True)      # middle trend row (v2.165: the other rows close up)
ob = o.set_texts(ob, [], fixed={
    "Trend": "Shift",
    "Supermonkey’s capability": "Pulse Studio’s strength",
    "Implication for Supermonkey": "Question for Pulse Studio",
    "Group\nClass": ["Digital", "Training"],
    "Developed a wide range of high-quality group\nclasses\nBest-in-class training program\nSlow expansion, as Supermonkey prioritizes\n"
    "store experience over the speed of geographic\nexpansion": [
        ["Built", " a", " large", " library", " of", " on-demand", " workout"],
        ["videos"],
        ["Top-rated", " coaching", " app"],
        ["Low", " retention,", " as", " trial users", " drop out"],
        ["after", " one month", " without", " a", " coach", " or", " a group"],
        ["routine"]],
    "How can Supermonkey best realize": [["How can Pulse Studio turn its", " app"]],
    "1) the value of its first-class courses": [["1)", " library into a lasting habit for"]],
    "and training?": "paying members?",
    "Community\nInfluence": ["Corporate", "Wellness"],
    "Customers have established informal social\nconnection through Wechat groups\nHigh social media exposure (posts and interaction)\n"
    "No brand-level active community management": [
        ["Employers", " have", " raised", " staff", " wellness"],
        ["budgets", " for", " office", " workers"],
        ["Three", " corporate", " pilots", " signed", " (banks", " and", " tech firms)"],
        ["No dedicated", " B2B", " sales", " team"]],
    "How can Supermonkey actively\nengage in its user community and\ngrant its users access to healthy\nlifestyle?": [
        "How can Pulse Studio",
        ["sell", " to", " corporate", " HR", " teams", " and"],
        ["turn their staff into", " loyal"],
        "members?"],
})
X, Y, W, H = [v / 914400 for v in ob["bbox"]]
o.place(OUT, 1, ob, (X, Y, W, H), STORE, colours="original", fonts="original", layer="back")
print("placed", ob["id"], [round(v, 3) for v in (X, Y, W, H)])
