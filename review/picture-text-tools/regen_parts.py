"""regen_parts.py STORE key slide : after a whole-slide object was re-extracted, rebuild its single-diagram parts
(<key>-NNNpK) from the new object: each part keeps its id, kind, pattern and note, and takes the new object's
top-level shapes whose centre lies inside the part's old box (and that are not much larger than it) (so a part no longer carries pictures or traced
glyphs the slide has lost). Parts left empty are dropped. Updates the store file and index.json rows."""
import sys, gzip, json, copy, re
sys.path.insert(0, "/tmp/nr/rx/gen"); import objstore as O
S, key, sl = sys.argv[1], sys.argv[2], int(sys.argv[3])
fp = f"{S}/{key}.jsonl.gz"; objs = [json.loads(l) for l in gzip.open(fp, "rt")]
wid = f"{key}-{sl:03d}"; W = [o for o in objs if o["id"] == wid][0]; wf = O._frag(W)
out = []; changed = []
for o in objs:
    if o.get("part_of") == wid and re.search(r"p\d+$", o["id"]):
        bx, by_, bw, bh = o["bbox"]; tx, ty = bw * 0.02, bh * 0.02
        f = copy.deepcopy(wf)
        for el in list(f):
            b = O._xfrm(el)
            if not b: continue
            cx, cy = b[0] + b[2] / 2, b[1] + b[3] / 2
            if b[2] > bw * 1.2 or b[3] > bh * 1.2: f.remove(el); continue   # a page-wide plate is not part of the diagram
            if not (bx - tx <= cx <= bx + bw + tx and by_ - ty <= cy <= by_ + bh + ty): f.remove(el)
        if len([e for e in f if O._xfrm(e)]) == 0: changed.append((o["id"], "dropped")); continue
        n = copy.deepcopy(o); O._store(n, f)
        n["n_shapes"] = len([e for e in f if O._xfrm(e)]); n["text"] = " | ".join(t for t in (O._text(e) for e in f) if t)[:400]
        n["media"] = list(W.get("media", [])); O._used_media(n)
        n["charts"] = {k: v for k, v in (W.get("charts") or {}).items() if 'CHART:%s"' % k in n["xml"]}
        n["role_src"] = W.get("role_src"); n["roles_used"] = W.get("roles_used")
        changed.append((o["id"], f"{o.get('n_shapes')} -> {n['n_shapes']} shapes, media {len(o.get('media', []))} -> {len(n['media'])}"))
        out.append(n)
    else: out.append(o)
with gzip.open(fp, "wt", encoding="utf-8") as g:
    for o in out: g.write(json.dumps(o, ensure_ascii=False) + "\n")
idx = json.load(open(f"{S}/index.json")); byid = {o["id"]: o for o in out}; new = []
for r in idx:
    if r["id"] in byid and byid[r["id"]].get("part_of") == wid:
        o = byid[r["id"]]; r = {k: o.get(k, r.get(k)) for k in r}
    elif r["id"].startswith(wid + "p") and r["id"] not in byid: continue
    new.append(r)
json.dump(new, open(f"{S}/index.json", "w"), ensure_ascii=False)
for c in changed: print(*c)
