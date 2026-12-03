"""Write Objects/store/themes.json: for each reference deck, the theme fonts and text colour each slide inherits
(v2.144, G6), the theme's line widths (v2.162) and the deck's default text size and weight (v2.175, C8). place(fonts="original", colours="original") reads it, so a copy keeps the source deck's theme font
(text the deck sets in "+mn-lt", or in no named font at all) and its default text colour (tx1), instead of taking
the target deck's (house Arial, dark grey 313131).
Usage (from the Powerpoint folder): python3 scripts/build_store_themes.py [--pptx-dir D]
  --pptx-dir D: a .ppt reference is read from D/<name>.pptx, the conversion the store was built from."""
import json, os, re, sys, zipfile
from lxml import etree
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
PPTX_DIR = sys.argv[sys.argv.index("--pptx-dir") + 1] if "--pptx-dir" in sys.argv else ""
refs = json.load(open(os.path.join(ROOT, "Style", "refs", "references.json"), encoding="utf-8"))["references"]
def _line_widths(z, sname):
    rp = lambda part: os.path.dirname(part) + "/_rels/" + os.path.basename(part) + ".rels"
    def rel(part, typ):
        if not part or rp(part) not in z.namelist(): return None
        for x in etree.fromstring(z.read(rp(part))):
            if x.get("Type", "").endswith("/" + typ): return os.path.normpath(os.path.join(os.path.dirname(part), x.get("Target"))).replace("\\", "/")
    th = rel(rel(rel(sname, "slideLayout"), "slideMaster"), "theme")
    if not th: return []
    lst = etree.fromstring(z.read(th)).find(".//a:lnStyleLst", o.NS)
    return [int(l.get("w") or 0) for l in lst] if lst is not None else []

out, missing = {}, []
for r in refs:
    tpl = r.get("template") or ""; stem = os.path.splitext(tpl)[0]
    path = os.path.join(ROOT, "Templates", tpl)
    if tpl.lower().endswith(".ppt"): path = os.path.join(PPTX_DIR, stem + ".pptx") if PPTX_DIR else ""
    if not path or not os.path.exists(path): missing.append(r["key"]); continue
    z = zipfile.ZipFile(path)
    pres = etree.fromstring(z.read("ppt/presentation.xml"))
    prels = {x.get("Id"): x.get("Target") for x in etree.fromstring(z.read("ppt/_rels/presentation.xml.rels"))}
    themes, idx = [], []
    dt = o._pres_default_text(z)
    for s in pres.find("p:sldIdLst", o.NS):
        sname = "ppt/" + prels[s.get(o.RNS + "id")]
        t = dict(o._theme_font_names(z, sname)); c = o._theme_colors(z, sname)
        if c.get("tx1"): t["tx1"] = c["tx1"]
        lw = _line_widths(z, sname)                  # v2.162: the theme's line styles (chart series take style 2)
        if lw: t["lines"] = lw
        if dt: t["deftxt"] = dt                      # v2.175 (C8): presentation default text size and weight
        if t not in themes: themes.append(t)
        idx.append(themes.index(t))
    out[r["key"]] = {"themes": themes, "slides": idx}
json.dump(out, open(os.path.join(ROOT, "Objects", "store", "themes.json"), "w"), indent=0)
print(len(out), "decks;", "no file for:", ", ".join(missing) or "none")
