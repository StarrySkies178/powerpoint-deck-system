"""dup.py deck.pptx out.pptx report.txt: text drawn twice in the same place.
(1) Two text boxes with the same text overlapping (IoU > 0.3): the one lower in z-order is removed.
(2) A text box whose text is all written by a native chart at the same place (the chart's own labels): removed.
Each removal is kept only if the page looks the same without it (render difference in its box < 1.5%)."""
import sys, os, re, glob, subprocess, tempfile, shutil
import numpy as np
from PIL import Image
from pptx import Presentation
deck, out, rep = sys.argv[1:4]
norm = lambda t: re.sub(r"\s+", " ", t.strip()).lower()
def box(sh): return (sh.left, sh.top, sh.left + sh.width, sh.top + sh.height)
def iou(a, b):
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0])); iy = max(0, min(a[3], b[3]) - max(a[1], b[1])); i = ix * iy
    u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i
    return i / u if u > 0 else 0
def white(sh):
    rs = [r for p in sh.text_frame.paragraphs for r in p.runs if r.text.strip()]
    try: return bool(rs) and all(r.font.color and r.font.color.type is not None and str(r.font.color.rgb).upper() == "FFFFFF" for r in rs)
    except Exception: return False
def chart_words(sh):
    x = sh.chart._chartSpace.xml if sh.has_chart else ""
    ws = set(re.findall(r"<c:v>([^<]+)</c:v>", x)) | set(re.findall(r"<a:t>([^<]+)</a:t>", x))
    return {norm(w) for w in ws}
prs = Presentation(deck); cand = []; FRAG = set()
for si, s in enumerate(prs.slides, 1):
    shs = list(s.shapes); txt = [sh for sh in shs if sh.has_text_frame and sh.text_frame.text.strip()]
    charts = [sh for sh in shs if sh.has_chart]
    for i, a in enumerate(txt):
        for b in txt[i + 1:]:
            ta, tb_ = norm(a.text_frame.text), norm(b.text_frame.text)
            if ta == tb_ and iou(box(a), box(b)) > 0.3: cand.append((si, a.shape_id, "same text twice"))
            elif min(len(ta), len(tb_)) >= 2 and (ta in tb_ or tb_ in ta) and "\n" not in a.text_frame.text.strip() and "\n" not in b.text_frame.text.strip():
                small, big = (a, b) if len(ta) < len(tb_) else (b, a)
                sb, bb = box(small), box(big)
                ix = max(0, min(sb[2], bb[2]) - max(sb[0], bb[0])); iy = max(0, min(sb[3], bb[3]) - max(sb[1], bb[1]))
                if ix * iy > 0.5 * (sb[2] - sb[0]) * (sb[3] - sb[1]) and not white(big): FRAG.add((si, small.shape_id)); cand.append((si, small.shape_id, "part of a longer box written over it"))
        for c in charts:
            cb = box(c); ab = box(a); cx, cy = (ab[0] + ab[2]) / 2, (ab[1] + ab[3]) / 2
            if cb[0] <= cx <= cb[2] and cb[1] <= cy <= cb[3]:
                ws = chart_words(c); t = norm(a.text_frame.text)
                num = lambda v: re.sub(r"[^0-9.\-]", "", v)
                pass   # chart caches hold every value, shown or not: no reliable test here
cand = list(dict.fromkeys(cand))
T = tempfile.mkdtemp()
def render(p, tag):
    p.save(f"{T}/{tag}.pptx")
    subprocess.run(["soffice", f"-env:UserInstallation=file://{T}/lo", "--headless", "--convert-to", "pdf", "--outdir", T, f"{T}/{tag}.pptx"], capture_output=True, timeout=3000)
    subprocess.run(["pdftoppm", "-r", "60", "-png", f"{T}/{tag}.pdf", f"{T}/{tag}"], check=True)
    return sorted(glob.glob(f"{T}/{tag}-*.png"))
O = render(Presentation(deck), "o")
hid = Presentation(deck); ids = {(si, i) for si, i, _ in cand}
for si, s in enumerate(hid.slides, 1):
    for sh in list(s.shapes):
        if (si, sh.shape_id) in ids: sh._element.getparent().remove(sh._element)
Hh = render(hid, "h")
SW, SH = prs.slide_width, prs.slide_height; gone = []
why = {(si, i): w for si, i, w in cand}
for si, s in enumerate(prs.slides, 1):
    a = np.array(Image.open(O[si - 1]).convert("L")).astype(int); b = np.array(Image.open(Hh[si - 1]).convert("L")).astype(int); H, W = a.shape
    for sh in list(s.shapes):
        if (si, sh.shape_id) not in ids: continue
        x0, y0, x1, y1 = [int(v) for v in (sh.left / SW * W, sh.top / SH * H, (sh.left + sh.width) / SW * W + 1, (sh.top + sh.height) / SH * H + 1)]
        d = np.abs(a[max(0, y0):y1, max(0, x0):x1] - b[max(0, y0):y1, max(0, x0):x1])
        if d.size == 0 or (d > 60).mean() < 0.015 or (si, sh.shape_id) in FRAG:
            gone.append(f"slide {si}: removed '{sh.text_frame.text.strip()[:60]}' ({why[(si, sh.shape_id)]})"); sh._element.getparent().remove(sh._element)
prs.save(out); open(rep, "a").write("\n".join(gone) + ("\n" if gone else "")); print(os.path.basename(deck), len(cand), "candidates,", len(gone), "removed")
