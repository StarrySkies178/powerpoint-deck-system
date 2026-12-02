# H02 Build B: the stored object ey-235 refilled with a new case (set_texts), one more bullet in "What we did"
# (4 steps instead of 3), placed at its own size in its source colours. Run after build.js, with B/ as working directory.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store")
obj = O.get(STORE, "ey-235")
texts = [
    "Can a retail bank stop card fraud without blocking its good customers?",
    "The challenge",
    "A regional retail bank with 2.4 million card holders saw card fraud losses rise 38% in two years, to "
    "$41 million a year, as criminals moved from stolen cards to account takeover and online purchases. Its "
    "rule-based alerts flagged one honest payment in 25, so customers were often declined at the till and call "
    "centre volumes grew 22%. The bank wanted to know how much of its loss it could prevent, and at what cost to "
    "the customer experience.",
    "What we did",
    ["EY worked with the bank's fraud, data and customer teams over 16 weeks to rebuild how card payments are screened:",
     "Brought 18 months of card, device and call-centre data into one view of each customer and payment",
     "Built and tested a machine-learning score that rates every payment in under 50 milliseconds",
     "Redesigned the alert queue so analysts review the riskiest 0.4% of payments first",
     "Set up a monthly model review with the risk committee to keep the score accurate and explainable"],
    "Result",
    "In the first year fraud losses fell 31%, saving $12.7 million, while false declines dropped by half. "
    "Customers now see fewer blocked payments, analysts handle 40% fewer alerts, and the bank has a model it can "
    "explain to its regulator and keep improving.",
]
r = O.place("candidate.pptx", 1, obj, (0, 0, 10, 6.843), STORE, colours="original", texts=texts)
print(r)
