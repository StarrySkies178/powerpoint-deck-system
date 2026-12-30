"""clone11 H05 build B: McKinsey 102 (2S-5S web) refilled as a marketing-lever web; one item fewer (Strategy)."""
import os, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import slideclone as sc
from pptx import Presentation

A = os.path.join(ROOT, "bench/clone11/ppt/clone11-H05-A.pptx")
B = os.path.join(ROOT, "bench/clone11/ppt/clone11-H05-B.pptx")
shutil.copy(A, B)
prs = Presentation(B); s = prs.slides[0]
by = {sh.name: sh for sh in s.shapes}

sc.set_title(by["Rectangle 36"], "Customer insight feeds five linked marketing levers")
sc.replace_text(s, "Unit of measure", "Qualitative framework, no units")
sc.replace_text(s, "Footnote", "Levers scored by the brand team each quarter")
sc.replace_text(s, "\t\tSource", "\t\tBrand team workshop, December 2026")

# oval labels (one run each)
for name, text in [("Oval 26", ["Product"]), ("Oval 27", ["Pricing"]), ("Oval 28", ["Channel"]),
                   ("Oval 29", ["Brand", "Promise"]), ("Oval 30", ["Service"]), ("Oval 33", ["Insight"])]:
    sc.set_paragraphs(by[name], text)

# descriptions: one paragraph per old hard line, kept no longer than the old ones
sc.set_paragraphs(by["Rectangle 3"], ["What the company sells:", "the range, its features and",
                                      "the quality buyers can see", "and touch"])
sc.set_paragraphs(by["Rectangle 6"], ["What buyers pay,", "with discounts,", "bundles and terms"])
sc.set_paragraphs(by["Rectangle 2"], ["The routes by", "which products", "reach buyers:",
                                      "own stores,", "online shops", "and partners"])
sc.set_paragraphs(by["Rectangle 5"], ["The one benefit", "every buyer should", "expect from the brand,",
                                      "said in a line that all", "staff can repeat", "and act on"])
sc.set_paragraphs(by["Rectangle 4"], ["The help given before", "and after a sale:",
                                      "advice, delivery,", "returns and the", "speed of each reply"])
sc.set_paragraphs(by["Rectangle 8"], ["What the team", "knows about its", "buyers: needs,", "habits and why",
                                      "they switch.", "It feeds each lever", "and is renewed", "every quarter"])

# one item fewer: the Strategy end of the chain (its oval, its text and its arrow); Insight now leads the web.
item = [by["Oval 34"], by["Rectangle 7"], by["Line 31"]]
top = min(x.top for x in item); bot = max(x.top + x.height for x in item)
band = [x for x in s.shapes if x not in item and x.top is not None and x.top < bot and x.top + x.height > top]
sc.remove_item(s, item, siblings=band)

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
