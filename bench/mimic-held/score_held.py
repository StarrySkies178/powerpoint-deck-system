"""Held-out open-book run (v2.92): score each case's build A against its original, run the hand-over check on A and B,
and make the review pictures. Builds are the builders' own candidate.pptx files; they are rendered here, not rebuilt.
  python3 bench/mimic-held/score_held.py [--pictures] [H01 ...]   numbers -> bench/mimic-held/results.json
  --pictures: bench/review-mimic-held/<case>.png (original | A) and bench/review-mimic-held-b/<case>.png (A | B)
Run after scripts/setup_render_fonts.sh (the builds and most originals are LibreOffice renders with the real fonts).
A blocked build (no candidate.pptx) is recorded as blocked; nothing is scored or drawn for it."""
import json, os, shutil, subprocess, sys, tempfile
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(B, "scripts"))
H = os.path.join(B, sys.argv[sys.argv.index("--dir") + 1]) if "--dir" in sys.argv else os.path.dirname(os.path.abspath(__file__))   # v2.114: other held sets
from bench_score import score_case, layout_raw
import handover_check as hc
a = sys.argv[1:]; pics = "--pictures" in a; a = [x for x in a if x != "--pictures"]
if "--dir" in a: i = a.index("--dir"); del a[i:i + 2]
cases = json.load(open(os.path.join(H, "cases.json"), encoding="utf-8"))
rf = os.path.join(H, "results.json"); res = json.load(open(rf)) if os.path.exists(rf) else {}
if pics:
    from PIL import Image, ImageDraw, ImageFont
    try: font = ImageFont.truetype("DejaVuSans-Bold.ttf", 28)
    except Exception: font = ImageFont.load_default()
    def pdfpng(pdf, page, dest):
        subprocess.run(["pdftoppm", "-png", "-r", "300", "-f", str(page), "-l", str(page), "-scale-to-x", "1920", "-scale-to-y", "-1", "-singlefile", pdf, dest], check=True)
        return Image.open(dest + ".png").convert("RGB")
    def render(pptx, t, tag):
        subprocess.run(["soffice", f"-env:UserInstallation=file://{t}/lo{tag}", "--headless", "--convert-to", "pdf", "--outdir", t, pptx], check=True, capture_output=True)
        return pdfpng(os.path.join(t, os.path.splitext(os.path.basename(pptx))[0] + ".pdf"), 1, f"{t}/{tag}")
    def pair(left, right, label, out):
        h = max(left.height, right.height); im = Image.new("RGB", (3880, h + 72), "white"); im.paste(left, (0, 72)); im.paste(right, (1960, 72))
        ImageDraw.Draw(im).text((20, 22), label, fill="black", font=font); im.save(out)
    nm = os.path.basename(H).replace("mimic-", "")
    ra, rb = os.path.join(B, f"review-mimic-{nm}"), os.path.join(B, f"review-mimic-{nm}-b"); os.makedirs(ra, exist_ok=True); os.makedirs(rb, exist_ok=True)
for c in cases:
    cid = c["id"]; d = os.path.join(H, cid)
    if a and cid[:3] not in a: continue
    A, Bd = os.path.join(d, "A"), os.path.join(d, "B"); r = dict(original_from=c.get("original_from"))
    for k, p in (("A", A), ("B", Bd)):
        f = os.path.join(p, "candidate.pptx")
        r[k] = "built" if os.path.exists(f) else "blocked"
        if os.path.exists(f):
            orig = hc.original_for(c["deck"], c["slide"]) if k == "A" else None   # v2.103: copy checks (f) to (h) against the original
            r[f"handover_{k}"] = [f"({x}) {m}" for x, m in hc.check(f, 1, (), (), orig, c["slide"] if orig else 1)]
    if r["A"] == "built":
        for f in ("case.json", "original.json", "original.png"): shutil.copyfile(os.path.join(d, f), os.path.join(A, f))
        s = score_case(A); r.update(layout_raw=round(layout_raw(os.path.join(A, "original.png"), os.path.join(A, "candidate.png")), 4),
                                    floor=json.load(open(os.path.join(d, "case.json")))["floor"]["layout"], std=f"{s['n_std_ok']}/{s['n_std']}")
    res[cid] = r; print(cid, r)
    if pics and r["A"] == "built":
        t = tempfile.mkdtemp(); orig = Image.open(os.path.join(d, "original-1920.png")).convert("RGB")
        ia = render(os.path.join(A, "candidate.pptx"), t, "a"); pair(orig, ia, cid[:3], os.path.join(ra, cid + ".png"))
        if r["B"] == "built":
            ib = render(os.path.join(Bd, "candidate.pptx"), t, "b"); pair(ia, ib, cid[:3] + " B", os.path.join(rb, cid + ".png"))
json.dump(res, open(rf, "w"), indent=1, ensure_ascii=False)
