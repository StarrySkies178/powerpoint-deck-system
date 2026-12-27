"""bs11_parts.py STORE : BSTORM slide 11 after the native redraw: the traced copies of the old wheel and Venn pictures
(011v1, 011v3) are dropped (their pictures are gone); the native wheel and Venn become parts 011p1 and 011p2."""
import sys, gzip, json, copy
sys.path.insert(0, "/tmp/nr/rx/gen"); import objstore as O
S = sys.argv[1]; key = "case24-bstorm"; fp = f"{S}/{key}.jsonl.gz"; objs = [json.loads(l) for l in gzip.open(fp, "rt")]
W = [o for o in objs if o["id"] == "case24-bstorm-011"][0]; wf = O._frag(W); px = 12191695 / 1471
PARTS = [("case24-bstorm-011p1", 1, "cycle", "five-segment wheel around a centre circle, labels along the segments (native, v2.160) (reviewed by eye)", (190, 376, 437, 616)),
         ("case24-bstorm-011p2", 2, "venn", "three-circle Venn, overlap darkened (native, v2.160) (reviewed by eye)", (582, 333, 865, 592))]
out = [o for o in objs if o["id"] not in ("case24-bstorm-011v1", "case24-bstorm-011v3")]
new = []
for pid, n, kind, note, (x0, y0, x1, y1) in PARTS:
    f = copy.deepcopy(wf)
    for el in list(f):
        b = O._xfrm(el)
        if not b: continue
        cx, cy = (b[0] + b[2] / 2) / px, (b[1] + b[3] / 2) / px
        if not (x0 <= cx <= x1 and y0 <= cy <= y1): f.remove(el)
    p = copy.deepcopy(W); p.pop("charts", None)
    for k in ("vector_of",): p.pop(k, None)
    p.update(id=pid, part_of=W["id"], part=n, kind=kind, note=note); O._store(p, f)
    p["n_shapes"] = len([e for e in f if O._xfrm(e)]); p["text"] = " | ".join(t for t in (O._text(e) for e in f) if t)[:400]
    p["media"] = []; p["charts"] = {}
    new.append(p); print(pid, p["n_shapes"], p["text"][:80])
i = [k for k, o in enumerate(out) if o["id"] == W["id"]][0]; out[i + 1:i + 1] = new
with gzip.open(fp, "wt", encoding="utf-8") as g:
    for o in out: g.write(json.dumps(o, ensure_ascii=False) + "\n")
idx = json.load(open(f"{S}/index.json")); res = []
KEYS = ("id", "deck", "slide", "title", "n_shapes", "text", "roles_used", "complete", "bbox", "src_slide", "part_of", "part", "kind")
tmpl = [r for r in idx if r["id"] == "case24-bstorm-011v1"]
for r in idx:
    if r["id"] in ("case24-bstorm-011v1", "case24-bstorm-011v3"): continue
    res.append(r)
    if r["id"] == W["id"]:
        for p in new:
            row = {k: (tmpl[0].get(k) if tmpl else None) for k in (tmpl[0].keys() if tmpl else KEYS)}
            row.update({k: p.get(k) for k in row if k in p}); row.pop("vector_of", None); row.update(part_of=p["part_of"], part=p["part"], kind=p["kind"], note=p["note"])
            res.append(row)
json.dump(res, open(f"{S}/index.json", "w"), ensure_ascii=False); print(len(idx), "->", len(res))
