"""clone11 H10 build B: InnoVision p8 (customer journey grid) with new content.
New topic: Velora e-bikes, three store formats over a 4-step rider journey (one step fewer than A's 5)."""
import shutil, sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import slideclone as sc
from pptx import Presentation

A = os.path.join(ROOT, "bench/clone11/ppt/clone11-H10-A.pptx")
B = os.path.join(ROOT, "bench/clone11/ppt/clone11-H10-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B); s = prs.slides[0]
sh = {x.name: x for x in sc._iter_shapes(s.shapes)}
P = lambda n, i=0: sh[n].text_frame.paragraphs[i]
E = sc.EMU

# --- headers and running text
sc.fill_para(P("object 62"), [("Market Scan>>", False), ("Retail Plan: Velora", True), (">>Rollout", False)])
sc.set_title(sh["object 13"], "FS1: A network of flagship hubs, test-ride vans and dealers will serve "
                              "every rider step and lift repeat sales")
sc.replace_text(s, "New store types can add value to the customer journey",
                "New formats can lift value along the rider journey")
sc.replace_text(s, "Store function on jewelry customer journey", "Store role along the e-bike rider journey")
sc.replace_text(s, "(AIETA Model)", "(DTPS Model)")
sc.fill_para(P("object 57"), "New store formats for Velora")
sc.fill_para(P("object 61"), "Format")
sc.fill_para(P("object 6"), "Velora should open each format in the cities where its riders need it most")
sc.fill_para(P("object 7"), "Source: Rider Survey, InnoVision Analysis")

# --- row labels
sc.fill_para(P("object 47", 0), "Flagship hub")
sc.fill_para(P("object 47", 2), "Test-ride van")
sc.fill_para(P("object 42"), "Dealer network")

# --- journey: 5 steps -> 4 (the last column taken off, the four left spread over the same width)
cells = [x for x in s.shapes if abs(x.width - 1003300) < 20000 and 2.8 * E < x.top < 4.6 * E]
cols = {}
for c in cells:
    k = min(cols, key=lambda v: abs(v - c.left), default=None)
    if k is None or abs(k - c.left) > 0.2 * E: k = c.left; cols[k] = []
    cols[k].append(c)
keys = sorted(cols); assert len(keys) == 5, keys
w = 1003300
L, R = min(c.left for c in cols[keys[0]]), max(c.left + c.width for c in cols[keys[4]])
pitch = (R - L - w) / 3
circles = sorted([x for x in sh["object 27"].shapes if x.shape_type == 13], key=lambda x: x.left)
# step labels: "Trial" (object 37) is the one taken off, as its first run is set 0.85 pt tighter (a kerned "T")
labels = [sh[n] for n in ("object 34", "object 35", "object 36", "object 38")]
steps = ["Discover", "Test ride", "Purchase", "Service"]
for i in range(4):
    for c in cols[keys[i]]:                       # each cell keeps its own small offset inside the column
        sc.set_span(c, left_in=(c.left - keys[i] + L + i * pitch) / E)
# the fifth column's place is now covered by the moved fourth one
sc.remove_item(s, cols[keys[4]] + [sh["object 37"]])
sc.remove_item(s, [circles[4]], close_gap="left")   # last circle in the arrow group: nothing after it moves
for i in range(4):
    cx = L + i * pitch + w / 2
    ci = circles[i]; sc.set_span(ci, left_in=(cx - ci.width / 2) / E)
    lb = labels[i]; sc.fill_para(lb.text_frame.paragraphs[0], steps[i])
    tw = sc.text_width_in(steps[i], 14, False, "Calibri") * E
    mar = int(lb.text_frame.paragraphs[0]._p.pPr.get("marL", "0"))
    width = max(lb.width, int(tw + mar + 0.12 * E))   # widened to fit the word, never narrowed
    sc.set_span(lb, width_in=width / E, left_in=(cx - mar - tw / 2) / E)

# cell words: dark fill = Drive (was Focus), light fill = Support (was Improve)
for c in cells:
    if c._element.getparent() is None: continue
    if c.has_text_frame and c.text_frame.text.strip():
        t = c.text_frame.text.strip()
        sc.fill_para(c.text_frame.paragraphs[0], {"Focus": "Drive", "Improve": "Support"}[t])

# --- right panel: two ticked points (P0 five lines, P1 one line with the second tick, P2 its continuation)
sc.fill_para(P("object 26", 0), [("Flagship hubs and test-ride vans ", False), ("cover the discover and ", True),
                                  ("test-ride steps ", True), ("that dealers miss, giving Velora ", False),
                                  ("one joined-up rider path", True)])
sc.fill_para(P("object 26", 1), "Velora should run a")
sc.fill_para(P("object 26", 2), [("mix ", True), ("of the 3 formats so each ", False), ("city network ", True),
                                  ("can ", False), ("lift repeat sales", True)])

# --- section 2 table (its rows sit under the band drawing of object 18, as in A)
t = sh["object 17"].table
rows = [["Store format", "Target city", "City profile"],
        ["Flagship hub", "Dense cities with a large base of daily bike commuters", "Core city"],
        ["Test-ride van", "Hilly or coastal cities with strong weekend leisure riding", "Leisure city"],
        ["Dealer network", "Cities where current shops cannot serve e-bike demand growth to 2030", "Growth city"]]
for r, vals in enumerate(rows):
    for c, v in enumerate(vals):
        if t.cell(r, c).text.strip(): sc.set_cell(t, r, c, v)

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
