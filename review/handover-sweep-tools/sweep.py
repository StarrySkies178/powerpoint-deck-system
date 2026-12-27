"""sweep.py deck.pptx out.json: handover_check on every slide, the deck converted to PDF once."""
import sys, os, json, tempfile, subprocess, zipfile, re
sys.path.insert(0, "/tmp/nr/hc"); import hc3 as H
deck, outp = sys.argv[1:3]
T = tempfile.mkdtemp()
subprocess.run(["soffice", f"-env:UserInstallation=file://{T}/lo", "--headless", "--convert-to", "pdf", "--outdir", T, deck], capture_output=True, check=True, timeout=3000)
PDF = os.path.join(T, os.path.splitext(os.path.basename(deck))[0] + ".pdf")
_orig_run = H.subprocess.run
def run(cmd, *a, **k):
    if cmd and cmd[0] == "soffice": return None                      # already converted
    if cmd and cmd[0] == "pdftotext":
        cmd = list(cmd); cmd[-2] = PDF
    return _orig_run(cmd, *a, **k)
H.subprocess.run = run
_t = H.tempfile.mkdtemp
def mk():
    d = _t(); os.symlink(PDF, os.path.join(d, os.path.splitext(os.path.basename(deck))[0] + ".pdf")); return d
H.tempfile.mkdtemp = mk
n = len(re.findall(r"<p:sldId ", zipfile.ZipFile(deck).read("ppt/presentation.xml").decode()))
_words = H.words
def words_nochart(pptx, slide, sw, sh):
    W = _words(pptx, slide, sw, sh); S = H.shapes(pptx, slide)[0]
    ch = [s["bbox"] for s in S if s["tag"] == "graphicFrame" and not s["text"]]
    inside = lambda w: any(c[0] <= (w["box"][0] + w["box"][2]) / 2 <= c[0] + c[2] and c[1] <= (w["box"][1] + w["box"][3]) / 2 <= c[1] + c[3] for c in ch)
    return [w for w in W if not inside(w)]
res = {}; fp = {}
for s in range(1, n + 1):
    try:
        H.words = _words; f = H.check(deck, s)
        H.words = words_nochart; g = H.check(deck, s)
    except Exception as e: f, g = [("x", f"check failed: {e}")], []
    keep_b = set(m for t, m in g if t == "b")
    real = [x for x in f if x[0] != "b" or x[1] in keep_b]
    false_b = [x for x in f if x[0] == "b" and x[1] not in keep_b]
    if real: res[s] = [list(x) for x in real]
    if false_b: fp[s] = [list(x) for x in false_b]
json.dump({"deck": os.path.basename(deck), "slides": n, "findings": res, "chart_word_flags": fp}, open(outp, "w"), indent=1)
print(os.path.basename(deck), n, sum(len(v) for v in res.values()))
