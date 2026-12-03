"""vector_line_widths.py: give a deck's vectorised charts their real line widths (v2.205, C22).

Usage (from the Powerpoint folder):
  python3 scripts/vector_line_widths.py <key> <deck.pdf> [--dry-run]

A chart vectorised from an embedded (OLE) chart (route A of Generators/vectorize.py, objects with vector_of
"OLE frame k on slide p") went through LibreOffice's PDF import, which writes every stroke as a hairline (1080 EMU,
about 0.09 pt); objstore._original_line_widths then lifts those to 0.75 pt. McKinsey 274's axes are 2.25 pt in the
deck's own render, so a copy drew them thin (held8 H09). This reads the strokes of each source page from the deck's
PDF (the LibreOffice render of the original deck, the same one route A imports: soffice --convert-to pdf deck.ppt)
and gives each stroked line or shape of the object the width of the PDF stroke at the same place. The object's own
coordinates are those of the imported page (EMU = PDF points x 12700), so the match is by position and size within
1.5 pt. Strokes with no match keep their width. The store file is copied to archive/ first.
Prints per object how many strokes it changed."""
import datetime, gzip, json, os, shutil, sys
import pdfplumber
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O  # noqa: E402

PT = 12700; TOL = 1.5

def strokes(page):
    """[(x0, top, w, h, width_pt)] of the page's stroked lines and rectangles."""
    out = []
    for l in page.lines:
        out.append((min(l["x0"], l["x1"]), l["top"], abs(l["x1"] - l["x0"]), l["bottom"] - l["top"], l["linewidth"]))
    for r in page.rects:
        if r.get("stroke"): out.append((r["x0"], r["top"], r["width"], r["height"], r["linewidth"]))
    for c in page.curves:
        if c.get("stroke"): out.append((c["x0"], c["top"], c["x1"] - c["x0"], c["bottom"] - c["top"], c["linewidth"]))
    return out

def fix(obj, page_strokes):
    f = O._frag(obj); n = 0
    for el in f.iter(O.P + "sp", O.P + "cxnSp"):
        ln = el.find("p:spPr/a:ln", O.NS)
        if ln is None or ln.find("a:noFill", O.NS) is not None or not ln.get("w"): continue
        bb = O._xfrm(el)
        if not bb: continue
        x, y, w, h = (v / PT for v in bb)
        hit = [s for s in page_strokes if abs(s[0] - x) <= TOL and abs(s[1] - y) <= TOL and abs(s[2] - w) <= TOL and abs(s[3] - h) <= TOL]
        if not hit: continue
        nw = str(int(round(max(s[4] for s in hit) * PT)))
        if nw != ln.get("w"): ln.set("w", nw); n += 1
    return (O._store(obj, f), n) if n else (obj, 0)

def main():
    key, pdf = sys.argv[1], sys.argv[2]; dry = "--dry-run" in sys.argv
    fp = os.path.join(ROOT, "Objects", "store", f"{key}.jsonl.gz")
    objs = [json.loads(l) for l in gzip.open(fp, "rt", encoding="utf-8")]
    doc = pdfplumber.open(pdf); cache = {}; total = 0
    for i, o in enumerate(objs):
        if "OLE" not in (o.get("vector_of") or ""): continue
        p = o["slide"]
        if p > len(doc.pages): continue
        if p not in cache: cache[p] = strokes(doc.pages[p - 1])
        objs[i], n = fix(o, cache[p])
        if n: print(f"{o['id']}: {n} strokes"); total += n
    print(f"{key}: {total} strokes changed")
    if dry or not total: return
    os.makedirs(os.path.join(ROOT, "archive"), exist_ok=True)
    shutil.copy(fp, os.path.join(ROOT, "archive", f"{key}_before-line-widths_{datetime.datetime.now():%Y-%m-%d_%H%M}.jsonl.gz"))
    with gzip.open(fp, "wt", encoding="utf-8") as g:
        for o in objs: g.write(json.dumps(o, ensure_ascii=False) + "\n")
    O._CACHE.clear()

if __name__ == "__main__":
    main()
