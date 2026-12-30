"""pick_heldout.py: choose the slides of the held-out open-book run (v2.92) by a rule fixed BEFORE any result is seen.

  python3 bench/scripts/pick_heldout.py            print the choice and write bench/mimic-held/selection.json

THE RULE (written before the run; the seed and the order below are part of it):
  1. Pool: whole-slide objects in Objects/store/index.json (no parts, no vectorised pictures) of every reference in
     Style/refs/references.json EXCEPT the four decks of the C cases (case19-polaris, case19-ecluster, case19-mindcraft,
     case-truenorth-pola) and except slides already used as benchmark cases (bench/cases.json); the slide must have a
     REVIEWED row in Style/slide-map.csv (no "auto"), must not be tagged meta (cover, agenda, divider, thank-you), and the
     object must hold at least 4 shapes.
  2. Kinds that must be covered, in this order, each by one slide drawn at random from those of that kind:
     native chart (the object holds a native chart), table (a native table), connectors (2 or more connector lines),
     timeline (tag timeline or gantt), text-led (tag text-columns, exec-summary-tree, evidence-panels, quotes or
     case-study, and no chart or table), Chinese (20 or more CJK characters, from a deck whose source is a .pptx/.ppt).
     A kind with no slide in the pool is skipped and said so.
  3. Then the rest up to 10 slides, drawn at random from the pool.
  4. At most 2 slides per deck. Random draws use random.Random(20261124) over the pool sorted by id.

SECOND SET (v2.114, rule fixed before any build of it): `--seed 20261202 --exclude bench/mimic-held/selection.json
--out bench/mimic-held2`: the same rule with seed 20261202, and the ten slides of the first held-out set are left out
of the pool as well (the ten C-case slides already are: their decks are excluded).

THIRD SET (v2.136, fixed before any build of it): `--seed 20261203 --exclude bench/mimic-held/selection.json,bench/mimic-held2/selection.json
--out bench/mimic-held3`: the same rule, seed 20261203, the twenty slides of the first two held-out sets left out as well.
FOURTH SET (v2.149, fixed before any build of it): `--seed 20261204 --exclude bench/mimic-held/selection.json,bench/mimic-held2/selection.json,
bench/mimic-held3/selection.json --out bench/mimic-held4`: the same rule, seed 20261204, the thirty held-out slides left out as well.
FIFTH SET (v2.172, fixed before any build of it): `--seed 20261205 --exclude bench/mimic-held/selection.json,bench/mimic-held2/selection.json,
bench/mimic-held3/selection.json,bench/mimic-held4/selection.json --out bench/mimic-held5`: the same rule, the forty held-out slides left out.
SIXTH SET (v2.185, fixed before any build of it): `--seed 20261206 --exclude bench/mimic-held/selection.json,bench/mimic-held2/selection.json,
bench/mimic-held3/selection.json,bench/mimic-held4/selection.json,bench/mimic-held5/selection.json --out bench/mimic-held6`: the same
rule, the fifty held-out slides left out.
SEVENTH SET (v2.193, fixed before any build of it): `--seed 20261207 --exclude bench/mimic-held/selection.json,...,bench/mimic-held6/selection.json
--min-noprofile 3 --out bench/mimic-held7`: the same rule, the sixty held-out slides left out (seventy with the bench's
own), and at least three slides from decks with no style profile (drawn before the random fill, why "no profile").
EIGHTH SET (v2.201, fixed before any build of it): `--seed 20261208 --exclude bench/mimic-held/selection.json,...,bench/mimic-held7/selection.json
--min-noprofile 3 --out bench/mimic-held8`: the same rule, the seventy held-out slides left out (eighty with the bench's own).
NINTH SET (v2.228, fixed before any build of it): `--seed 20261209 --exclude bench/mimic-held/selection.json,...,bench/mimic-held8/selection.json
--min-dense 6 --max-template 4 --out bench/mimic-held9`: the same rule, the eighty earlier held-out slides left out (ninety
with the bench's own), and at least six DENSE slides and at most four NEAR-EMPTY TEMPLATES (held8: six of nine were
near-empty, so it said little). A slide is dense when its text holds at least 40 real words: words left after removing
template filler (type text here, or here, text, label n, category n, title, lorem ipsum, xx, "...", insert, click, n%).
Dense slides are drawn first, inside the kind rule (a kind draws from dense slides while the dense count is short and
from any once the templates cap is not reached), then the random fill keeps both limits.
TENTH SET (v2.243, fixed before any pick or build of it; built by the CLONE route, Generators/slideclone.py, not the
object store): `--seed 20261210 --exclude bench/mimic-held/selection.json,...,bench/mimic-held9/selection.json --min-dense 6
--max-template 4 --exclude-listed review/picture-text-remaining-by-value.md --exclude-decks case24-cvcj,case24-bstorm
--clonable --out bench/clone10`: the ninth set's rule (kinds in order, at most two slides a deck, at least six dense and
at most four near-empty), the ninety earlier held-out slides left out (a hundred with the bench's own; clone9 used
held9's ten); also left out: every slide NAMED in review/picture-text-remaining-by-value.md (sections A and B, slides
still broken by words that exist only in pixels; a name like wxyz-002 matches the store id case22-wxyz-002; section C
names no slide, so it excludes none), the two decks the reference chat is redrawing now (CVCJ-JORU and BSTORM-DAJIA:
left alone), and slides the clone route cannot reach (the source must be a .pptx in Templates, or a .ppt whose
PowerPoint conversion is in bench/ppt-render/conv).
ELEVENTH SET (v2.254, fixed before any pick or build of it; clone route): `--seed 20261211 --exclude bench/mimic-held/selection.json,
...,bench/mimic-held9/selection.json,bench/clone10/selection.json --min-dense 6 --max-template 4 --exclude-listed
review/picture-text-remaining-by-value.md --exclude-decks case24-cvcj,case24-bstorm --clonable --out bench/clone11`: the
tenth set's rule, the hundred earlier held-out slides left out, and every page quarantined as needs redraw
(scripts/scan_rebuilt.py, review/needs-redraw.md: "needs_redraw" in the store index; from v2.254 the pool always
leaves these out).
"""
import csv, json, os, random, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SEED, N, PER_DECK = 20261124, 10, 2
if "--seed" in sys.argv: SEED = int(sys.argv[sys.argv.index("--seed") + 1])
EXCLUDE = set()
if "--exclude" in sys.argv:
    EXCLUDE = {o["id"] for f_ in sys.argv[sys.argv.index("--exclude") + 1].split(",") for o in json.load(open(f_, encoding="utf-8"))["slides"]}
OUT = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else os.path.join("bench", "mimic-held")
MIN_NOPROF = int(sys.argv[sys.argv.index("--min-noprofile") + 1]) if "--min-noprofile" in sys.argv else 0
MIN_DENSE = int(sys.argv[sys.argv.index("--min-dense") + 1]) if "--min-dense" in sys.argv else 0
MAX_TEMPL = int(sys.argv[sys.argv.index("--max-template") + 1]) if "--max-template" in sys.argv else 99
EXCL_DECKS = set(sys.argv[sys.argv.index("--exclude-decks") + 1].split(",")) if "--exclude-decks" in sys.argv else set()
LISTED = set()
if "--exclude-listed" in sys.argv:
    LISTED = set(re.findall(r"\b([a-z][a-z0-9]*(?:-[a-z0-9]+)*-\d{3})\b", open(sys.argv[sys.argv.index("--exclude-listed") + 1], encoding="utf-8").read()))
CLONABLE = "--clonable" in sys.argv

def clonable(template):
    stem, ext = os.path.splitext(template)
    if ext.lower() == ".pptx": return os.path.exists(os.path.join(ROOT, "Templates", template))
    if ext.lower() == ".ppt": return os.path.exists(os.path.join(ROOT, "bench", "ppt-render", "conv", stem + ".pptx"))
    return False

FILLER = re.compile(r"type\s+text(\s+here)?|or\s+here|lorem|ipsum|dolor|\btext\b|\blabel\s*\d*|\bcategory\s*\d*|\btitle\b|\bxx+\b|"
                    r"\binsert\b|\bclick\b|\.\.\.|…|\b\d+(\.\d+)?\s*%|\bheading\b|\bsubtitle\b|\bitem\s*\d*|\bstep\s*\d+|\bphase\s*\d+", re.I)

def real_words(t):
    return len([w for w in re.findall(r"[A-Za-z]{2,}|[一-鿿]", FILLER.sub(" ", t or ""))])
C_DECKS = {"case19-polaris", "case19-ecluster", "case19-mindcraft", "case-truenorth-pola"}
TEXT_TAGS = {"text-columns", "exec-summary-tree", "evidence-panels", "quotes", "case-study"}

def pool():
    refs = json.load(open(os.path.join(ROOT, "Style", "refs", "references.json"), encoding="utf-8"))["references"]
    byname = {r["key"]: r for r in refs}
    idx = json.load(open(os.path.join(ROOT, "Objects", "store", "index.json")))
    cases = json.load(open(os.path.join(ROOT, "bench", "cases.json")))
    used = {(c["deck"], int(c["slide"])) for c in cases}
    rows = {}
    for r in csv.reader(open(os.path.join(ROOT, "Style", "slide-map.csv"), encoding="utf-8-sig")):
        if len(r) >= 5 and r[1].isdigit(): rows[(r[0], int(r[1]))] = r
    import gzip
    out = []
    for o in idx:
        k = o["deck"]
        if k in C_DECKS or k not in byname or o.get("part_of") or o.get("vector_of"): continue
        name = byname[k]["name"]; row = rows.get((name, o["slide"])) or rows.get((name.replace("-rebuilt", ""), o["slide"]))
        if not row or "auto" in row[4] or row[2] == "meta" or o.get("n_shapes", 0) < 4: continue
        if (name, o["slide"]) in used or (name.replace("-rebuilt", ""), o["slide"]) in used: continue
        if o["id"] in EXCLUDE: continue
        if o.get("needs_redraw"): continue                                               # v2.254: quarantined pages
        if k in EXCL_DECKS: continue                                                     # v2.243
        if any(o["id"] == n or o["id"].endswith("-" + n) for n in LISTED): continue      # v2.243
        if CLONABLE and not clonable(byname[k]["template"]): continue                    # v2.243
        out.append(dict(id=o["id"], deck=k, deck_name=name, template=byname[k]["template"], slide=o["slide"], pattern=row[2], title=row[3],
                        charts=o.get("charts", 0), text=o.get("text", "")))
    # features that need the object's XML
    decks = {}
    for o in out:
        if o["deck"] not in decks:
            decks[o["deck"]] = {j["id"]: j for j in map(json.loads, gzip.open(os.path.join(ROOT, "Objects", "store", o["deck"] + ".jsonl.gz"), "rt", encoding="utf-8"))}
        x = decks[o["deck"]][o["id"]]["xml"]
        o["table"] = "<a:tbl>" in x or "<a:tbl " in x
        o["connectors"] = x.count("<p:cxnSp") >= 2
        o["cjk"] = len(re.findall(r"[一-鿿]", re.sub(r"<[^>]+>", "", x))) >= 20
        o["native_source"] = o["template"].lower().endswith((".pptx", ".ppt")) and "rebuilt" not in o["template"].lower()
        o["words"] = real_words(re.sub(r"<[^>]+>", " ", x)); o["dense"] = o["words"] >= 40
    return sorted(out, key=lambda o: o["id"])

KINDS = [("native chart", lambda o: o["charts"] > 0), ("table", lambda o: o["table"]), ("connectors", lambda o: o["connectors"]),
         ("timeline", lambda o: o["pattern"] in ("timeline", "gantt")),
         ("text-led", lambda o: o["pattern"] in TEXT_TAGS and not o["charts"] and not o["table"]),
         ("Chinese", lambda o: o["cjk"] and o["native_source"])]

def pick():
    P = pool(); rng = random.Random(SEED); chosen, per, notes = [], {}, []
    ok = lambda o: per.get(o["deck"], 0) < PER_DECK and o not in chosen
    nd = lambda: sum(1 for c in chosen if c["dense"]); nt = lambda: sum(1 for c in chosen if not c["dense"])
    def fits(o):   # v2.228: keep room for MIN_DENSE dense slides and at most MAX_TEMPL near-empty ones
        if o["dense"]: return True
        return nt() < MAX_TEMPL and (N - len(chosen) - 1) >= MIN_DENSE - nd()
    for kind, test in KINDS:
        cand = [o for o in P if test(o) and ok(o) and fits(o)]
        if not cand: notes.append(f"no slide of kind '{kind}' in the pool"); continue
        o = rng.choice(cand); o = dict(o, why=kind); chosen.append(o); per[o["deck"]] = per.get(o["deck"], 0) + 1
    rest = [o for o in P if ok(o) and o["id"] not in {c["id"] for c in chosen}]
    # v2.193: --min-noprofile K: before the random fill, slides from decks with no style profile
    # (Style/refs/<deck name>.profile.json) are drawn until K of the set come from such decks
    noprof = lambda o: not os.path.exists(os.path.join(ROOT, "Style", "refs", o["deck_name"] + ".profile.json"))
    while sum(1 for c in chosen if noprof(c)) < MIN_NOPROF and len(chosen) < N:
        cand = [o for o in rest if noprof(o) and per.get(o["deck"], 0) < PER_DECK]
        if not cand: notes.append("not enough slides from decks with no profile"); break
        o = rng.choice(cand); rest.remove(o)
        if not fits(o): continue
        chosen.append(dict(o, why="no profile")); per[o["deck"]] = per.get(o["deck"], 0) + 1
    while len(chosen) < N and rest:
        o = rng.choice(rest); rest.remove(o)
        if per.get(o["deck"], 0) >= PER_DECK or not fits(o): continue
        chosen.append(dict(o, why="random")); per[o["deck"]] = per.get(o["deck"], 0) + 1
    return chosen, notes, len(P)

if __name__ == "__main__":
    chosen, notes, n = pick()
    for i, o in enumerate(chosen, 1):
        print(f"H{i:02d} {o['id']:32s} {o['why']:12s} {o['pattern']:18s} {'dense' if o['dense'] else 'templ'} {o['words']:4d} {o['title'][:50]}")
    for x in notes: print("NOTE", x)
    print("pool", n)
    if LISTED: print("listed names excluded:", len(LISTED))
    if "--write" in sys.argv:
        d = os.path.join(ROOT, OUT); os.makedirs(d, exist_ok=True)
        json.dump(dict(rule=__doc__, seed=SEED, pool=n, notes=notes, slides=[{k: v for k, v in o.items() if k != "text"} for o in chosen]),
                  open(os.path.join(d, "selection.json"), "w"), indent=1, ensure_ascii=False)
