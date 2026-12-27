"""fix_rb433.py STORE : Roland Berger slide 433 rocket (rb-433c1, traced from the OLE frame's vector preview).
Its colours were stored as theme roles only, and the slide's role originals belong to the map (accent1 = map blue
3333FF, accent2 = Beijing teal 6CAAC0, accent3 none), so colours='original' drew the flame blue and teal and the fins
in the deck accent. Each colour now carries its own original (the store's per-colour attribute, v2.85), read from
the original slide as LibreOffice draws it: flame FF0000, inner flame FFFF00, fins and nose 0000FF, body FFFFFF,
outline 000000."""
import sys, gzip, json
sys.path.insert(0, "/tmp/nr/rx/gen"); import objstore as O
S = sys.argv[1]; fp = f"{S}/rb.jsonl.gz"; objs = [json.loads(l) for l in gzip.open(fp, "rt")]
ORIG = {"accent1": "FF0000", "accent2": "FFFF00", "accent3": "0000FF", "bg1": "FFFFFF", "tx1": "000000"}
for o in objs:
    if o["id"] == "rb-433c1":
        f = O._frag(o); n = 0
        for c in f.iter(O.A + "schemeClr"):
            if c.get("val") in ORIG: c.set(O.DS + "c", ORIG[c.get("val")]); n += 1
        O._store(o, f); o["note"] = "rocket on slide 433, vectorised from the embedded chart's vector preview (route A); per-colour originals red, yellow, blue as in the original (v2.160) (reviewed by eye)"
        print("colours tagged", n)
with gzip.open(fp, "wt", encoding="utf-8") as g:
    for o in objs: g.write(json.dumps(o, ensure_ascii=False) + "\n")
idx = json.load(open(f"{S}/index.json"))
for r in idx:
    if r["id"] == "rb-433c1": r["note"] = [o for o in objs if o["id"] == "rb-433c1"][0]["note"]
json.dump(idx, open(f"{S}/index.json", "w"), ensure_ascii=False)
