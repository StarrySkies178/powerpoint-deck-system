# Build B: the same frame and stored object as A, refilled with new content (a coffee-chain survey) through set_texts.
# One item fewer: the ranking factors go from six (A-F) to five (A-E).
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Case-2021-TrueNorth-Xianfeng-rebuilt.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400
SW, SH = 13.333, 7.5

frame = O.frame_object(DECK, 33, "case21-truenorth")
frame = O.set_texts(frame, [], fixed={"Source: TrueNorth Analysis": "Source: TrueNorth Survey Analysis"})
# set_texts re-measures the object's bbox from its shapes (no longer the full slide), so the frame goes at that bbox:
# the same place and size as at (0, 0, slide width, slide height) before the refill.
O.place(OUT, 1, frame, tuple(v / EMU for v in frame["bbox"]), STORE, layer="back")

obj = O.get(STORE, "case21-truenorth-033")
# One item per text box, in the reading order of objstore.fixed_texts (no slots in this object).
# A paragraph given as a list of runs takes the original's run formats in turn (grey lead word, bold key words).
texts = [
    None,                                                      # 0  "Part"
    "Coffee Habits",                                           # 1
    [["Part ", "II. ", "Respondent Profile"]],                 # 2
    None,                                                      # 3  "1."
    [["On ", "average, how ", "many cups of coffee ", "do you buy"],   # 4  Q1 (two lines) and Q2
     "each week?",
     ["Where ", "do you usually buy your coffee?"]],
    [["Do ", "you work ", "full-time?"], "A."],                # 5
    ["Yes", "No"],                                             # 6
    None,                                                      # 7  "2."
    ["B.",                                                     # 8  right column questions
     ["Which ", "is your ", "age group?"],
     ["Which ", "district do you work in? (City-District)"],
     ["What ", "is your current job function? (Please specify)"],
     ["What ", "is ", "your personal monthly income after tax?"],
     ["Please include salary, bonuses and any other regular ", "pay"],
     ["from all of your jobs ", "(If ", "you have ", "more ", "than one)"],
     "A."],
    None,                                                      # 9  "A."
    [["Delivery ", "apps (Meituan, ", "Ele.me, ", "brand"],    # 10 Q2 options
     ["mini programs, ", "WeChat ", "orders, etc.)"],
     "In-store pick-up"],
    None,                                                      # 11 "B."
    None,                                                      # 12 "3."
    [["At ", "what times ", "of day do you usually buy coffee?"]],   # 13 Q3
    None,                                                      # 14 "A./B."
    ["Before work on the way to the office",                   # 15 Q3 options
     "After lunch near the office",
     "Online for delivery at weekends",
     ["Others ", "(Please specify)"]],
    None,                                                      # 16 "C."
    ["¥0-3,999", "¥4,000-6,999", "¥7,000-¥11,999",             # 17 income bands
     "¥12,000-¥24,999", "¥25,000 or more", "Prefer not to say"],
    None,                                                      # 18 "D."
    None,                                                      # 19 "4."
    [["Have you ever bought coffee ", "from ", "Brewline?"],  # 20 Q4-Q6
     ["What ", "is ", "your impression of Brewline? (Please specify)"],
     ["Which factors matter most ", "when you choose a"],
     ["coffee shop? (Please ", "rank ", "the top three in order of"],
     "importance)"],
    None,                                                      # 21 "6."
    None,                                                      # 22 "A./B./C."
    ["Price", "Taste", "Speed"],                               # 23 factors A-C
    ["D.", "E."],                                              # 24 letters: one item fewer (F. dropped)
    ["Location", "Ambience"],                                  # 25 factors D-E
    [["Note: N=312, Random sampling via ", "WeChat Survey"]],  # 26
]
obj = O.set_texts(obj, texts)
x, y, w, h = [v / EMU for v in obj["bbox"]]
O.place(OUT, 1, obj, (x, y, w, h), STORE, colours="original", fonts="original")
print("placed", obj["id"], (round(x, 3), round(y, 3), round(w, 3), round(h, 3)))
