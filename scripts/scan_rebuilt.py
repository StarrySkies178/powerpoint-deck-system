"""scan_rebuilt.py (v2.254): find the pages of the PDF-rebuilt decks that are still the automatic rebuild (OCR text laid
over picture pieces and traced shapes) and quarantine them as "needs redraw".

    python3 scripts/scan_rebuilt.py            report only
    python3 scripts/scan_rebuilt.py --write    also write review/needs-redraw.md and mark Objects/store/index.json

A page needs redraw when its text is still mostly the automatic rebuild's: at least 3 shapes named "ocr ...", "text from
page" or "table: table from page" (the rebuild's own names, at any depth in groups) and no more shapes named by role than
those. A page redrawn natively (v2.215 on) names its shapes by role (title, stage label, ...); one or two OCR boxes it
kept (a footer, a breadcrumb) do not mark it. Marked pages get "needs_redraw": true in the store index (the whole-slide
object and every part of it): objstore.find and pick_heldout.py leave them out, and the skill redraws one from the
original page before it is used (DECK-SYSTEM.md)."""
import json, os, re, sys
from pptx import Presentation
ROOT = os.getcwd()
AUTO = re.compile(r"^(ocr\b|text from page|table: table from page)", re.I)
# names the automatic rebuild gives (or no name): everything else is named by role, as a native redraw does
GENERIC = re.compile(r"^(freeform|picture|photo \(original pixels\)|rectangle|rounded rectangle|dashed line|dashed box|rule|"
                     r"region|oval|text ?box|straight connector|connector|group)\b|^$", re.I)
# pages redrawn natively since v2.215 (changelog): the scan must not flag them
REDRAWN = {"case22-iiva": [7], "case22-shibaco": [2, 11], "case21-starlight": [9], "case21-whyconsulting": [6],
           "case20-tnt": [5], "case20-baincraft": [10, 20, 26], "case24-yess": [9, 14], "case21-chillchili": [5, 12],
           "case24-cvcj": [4, 12, 14], "case24-bstorm": [2, 5, 8, 15], "case20-vaccine": [12], "case22-beaninnovator": [6],
           "case24-basil": [5, 10], "case21-truenorth": [6, 12, 21, 22], "case20-doubleclick": [7, 11, 13, 23]}
MUST = {("case24-yess", 21), ("case22-wxyz", 10), ("case21-chillchili", 13)}


def names(shapes):
    for s in shapes:
        yield s.name or ""
        if s.shape_type == 6: yield from names(s.shapes)


def scan():
    refs = json.load(open(os.path.join(ROOT, "Style", "refs", "references.json"), encoding="utf-8"))["references"]
    out = {}
    for r in refs:
        if "rebuilt" not in r["template"]: continue
        f = os.path.join(ROOT, "Templates", r["template"])
        if not os.path.exists(f): continue
        for n, sl in enumerate(Presentation(f).slides, 1):
            nm = [x.strip() for x in names(sl.shapes)]
            k = sum(1 for x in nm if AUTO.match(x)); role = sum(1 for x in nm if not AUTO.match(x) and not GENERIC.match(x))
            if k >= 3 and k >= role: out[(r["key"], n)] = k
    return out


def listed():
    t = open(os.path.join(ROOT, "review", "picture-text-remaining-by-value.md"), encoding="utf-8").read()
    return set(re.findall(r"\b([a-z][a-z0-9]*(?:-[a-z0-9]+)*-\d{3})\b", t))


if __name__ == "__main__":
    hits = scan()
    ids = {f"{d}-{n:03d}" for d, n in hits}
    bad_redrawn = [(d, n) for d, ns in REDRAWN.items() for n in ns if (d, n) in hits]
    missed_must = [x for x in MUST if x not in hits]
    L = listed(); missed_listed = sorted(n for n in L if not any(i == n or i.endswith("-" + n) for i in ids))
    print(f"needs redraw: {len(hits)} pages in {len({d for d, _ in hits})} rebuilt decks")
    print("must-catch missed:", missed_must, "| redrawn pages flagged:", bad_redrawn)
    print("listed in picture-text-remaining-by-value.md but not flagged:", missed_listed)
    if "--write" in sys.argv:
        ip = os.path.join(ROOT, "Objects", "store", "index.json"); idx = json.load(open(ip))
        n = 0
        for o in idx:
            sid = o["id"].split("p")[0] if o.get("part_of") else o["id"]
            key = (o["deck"], int(o.get("slide") or 0))
            if key in hits: o["needs_redraw"] = True; n += 1
            elif "needs_redraw" in o: del o["needs_redraw"]
        json.dump(idx, open(ip, "w"), ensure_ascii=False)
        by = {}
        for (d, p), k in sorted(hits.items()): by.setdefault(d, []).append(p)
        with open(os.path.join(ROOT, "review", "needs-redraw.md"), "w", encoding="utf-8") as f:
            f.write("# Pages that need a redraw before use (scripts/scan_rebuilt.py, v2.254)\n\n"
                    f"{len(hits)} pages of the PDF-rebuilt decks are still the automatic rebuild: OCR text laid over picture\n"
                    "pieces and traced shapes. They are quarantined: \"needs_redraw\": true in Objects/store/index.json, so\n"
                    "matching (objstore.find) and held-out picks (pick_heldout.py) leave them out. If the user names one, redraw it\n"
                    "natively from the original page first (as v2.215-v2.252 did), then run the scan again to lift the mark.\n\n")
            for d, ps in by.items(): f.write(f"- {d}: {', '.join(map(str, ps))}\n")
        print(f"marked {n} index entries; wrote review/needs-redraw.md")
