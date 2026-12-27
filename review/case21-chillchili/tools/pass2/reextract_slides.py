"""reextract_slides.py STORE_DIR key deck.pptx slide [slide ...] : re-extract only the named slides of a reference deck.
The whole-slide object of each slide is extracted again with the current objstore.extract (pattern, title, note kept);
its native-chart / native-table parts (K-NNNcM / K-NNNtM) are made again from it; every other object, and the other
parts and vectorised pictures (K-NNNpM / K-NNNvM), stay exactly as they are. New media are left in STORE_DIR/_newmedia."""
import sys, os, gzip, json, tempfile, shutil, glob, re
sys.path.insert(0, "/tmp/nr/rx/gen"); sys.path.insert(0, "/tmp/nr/nat")
import objstore as O
import restore as R
store, key, deck = sys.argv[1:4]; slides = [int(v) for v in sys.argv[4:]]
fp = os.path.join(store, f"{key}.jsonl.gz")
cur = [json.loads(l) for l in gzip.open(fp, "rt", encoding="utf-8")]
whole = {o["slide"]: o for o in cur if not o.get("part_of") and not o.get("vector_of")}
meta = {s: dict(pattern=o.get("pattern", ""), title=o.get("title", ""), note=o.get("note", "")) for s, o in whole.items()}
tmp = tempfile.mkdtemp(); new = {o["slide"]: o for o in O.extract(deck, key, tmp, meta)}
IDX = R.IDX_KEYS
out, report = [], []
for o in cur:
    s = o["slide"]
    if s not in slides: out.append(o); continue
    if not o.get("part_of") and not o.get("vector_of"):
        n = new[s]; out.append(n); report.append(f"{n['id']}: shapes {o['n_shapes']} -> {n['n_shapes']}")
        old_native = [x for x in cur if x.get("part_of") == o["id"] and re.search(r"[ct]\d+$", x["id"])]
        notes = {x["id"]: x.get("note", "") for x in old_native}
        for p in R.native_parts(n):
            if p["id"] in notes and "reviewed by eye" in notes[p["id"]]: p["note"] = notes[p["id"]]
            out.append(p); report.append(f"  part {p['id']} ({p['kind']})")
    elif re.search(r"[ct]\d+$", o["id"]) and o.get("part_of") == whole[s]["id"]:
        continue                                            # remade above
    else: out.append(o)                                     # pictured parts and vectorised pictures kept
os.makedirs(os.path.join(store, "_newmedia"), exist_ok=True)
used = set(m for s in slides for m in new[s].get("media", []))
for m in glob.glob(os.path.join(tmp, "media", "*")):
    if os.path.basename(m) in used: shutil.copy(m, os.path.join(store, "_newmedia"))
with gzip.open(fp, "wt", encoding="utf-8") as f:
    for o in out: f.write(json.dumps(o, ensure_ascii=False) + "\n")
ip = os.path.join(store, "index.json"); idx = json.load(open(ip))
ids_now = {o["id"] for o in out}; changed = {o["id"]: o for o in out if o["slide"] in slides}
idx = [r for r in idx if not (r["id"].startswith(key + "-") and r["id"] not in ids_now)]
pos = {r["id"]: i for i, r in enumerate(idx)}
for oid, o in changed.items():
    row = {x: o[x] for x in IDX if x in o}; row["charts"] = len(o.get("charts", {}))
    for x in ("part_of", "part", "kind", "vector_of"):
        if x in o: row[x] = o[x]
    if oid in pos: idx[pos[oid]] = {**idx[pos[oid]], **row}
    else: idx.append(row)
json.dump(idx, open(ip, "w"), ensure_ascii=False)
print("\n".join(report))
