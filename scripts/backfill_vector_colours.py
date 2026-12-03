"""Give vectorised charts (route A of Generators/vectorize.py) their per-colour originals (v2.160).
Objects vectorised before the per-colour originals existed carry theme roles only, and some carry the source
slide's role_src, which is not the chart's: place(colours="original") then painted RB 433's rocket blue and
green-yellow (held4 H06). This re-runs route A for a deck, and for each object whose new run has the same
colour sequence, copies the original colour of every colour onto the stored object (its shapes are kept as they
are) and takes the new run's role_src. Objects whose sequence differs are listed and left alone.
Usage (from the Powerpoint folder): python3 scripts/backfill_vector_colours.py <deck key> [--pptx-dir D] [--pages a-b] [--dry-run]"""
import gzip, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O, vectorize as V
from lxml import etree
args = sys.argv[1:]; key = args[0]
opt = lambda k: args[args.index(k) + 1] if k in args else None
D = opt("--pptx-dir") or ""; pages = opt("--pages"); dry = "--dry-run" in args
ref = next(r for r in json.load(open(os.path.join(ROOT, "Style/refs/references.json")))["references"] if r["key"] == key)
orig = os.path.join(ROOT, "Templates", ref["template"]); stem = os.path.splitext(ref["template"])[0]
conv = os.path.join(D, stem + ".pptx") if ref["template"].lower().endswith(".ppt") else orig
if pages:
    lo, hi = map(int, pages.split("-")); _of = V.ole_frames
    V.ole_frames = lambda c: (lambda r: ([f for f in r[0] if lo <= f[0] <= hi], r[1], r[2]))(_of(c))
fp = os.path.join(ROOT, "Objects/store", key + ".jsonl.gz")
cur = [json.loads(l) for l in gzip.open(fp, "rt", encoding="utf-8")]
ids = {o["slide"]: o["id"] for o in cur if not o.get("part_of") and not o.get("vector_of")}
new = {o["id"]: o for o in V.route_a(orig, conv, key, ids)}
DS = O.DS; done, differ = [], []
for o in cur:
    n = new.get(o["id"])
    if not n or not o.get("vector_of"): continue
    a, b = O._frag(o), O._frag(n)
    ca, cb = list(a.iter(O.A + "schemeClr")), list(b.iter(O.A + "schemeClr"))
    if [c.get("val") for c in ca] != [c.get("val") for c in cb] or not any(c.get(DS + "c") for c in cb):
        differ.append(o["id"]); continue
    for x, y in zip(ca, cb):
        if y.get(DS + "c"): x.set(DS + "c", y.get(DS + "c"))
    o["xml"] = etree.tostring(a, encoding="unicode"); o["role_src"] = n.get("role_src") or o.get("role_src")
    done.append(o["id"])
print(json.dumps(dict(deck=key, pages=pages, rerun=len(new), backfilled=len(done), differ=differ[:20], n_differ=len(differ))))
if not dry and done:
    with gzip.open(fp, "wt", encoding="utf-8") as f:
        for o in cur: f.write(json.dumps(o, ensure_ascii=False) + "\n")
