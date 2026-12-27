"""invis.py deck.pptx out.pptx report.txt: remove text boxes whose every run is white and that sit on white page
(nothing drawn under them), i.e. text nobody can see (left over from a template)."""
import sys, os, glob, subprocess, tempfile
import numpy as np
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
KEYS = dict(reversed(l.split()) for l in open("/tmp/nr/allkeys.txt").read().splitlines() if l.strip())
KEY = KEYS.get(os.path.basename(sys.argv[1]).replace("-rebuilt.pptx", "").replace(".2.pptx", ""))
PAGES = sorted(glob.glob(f"/tmp/nr/img/{KEY}/pg-*.png")) if KEY else []
def page_colour(si, sh):
    """the text's colour on the original page, if the page shows ink there; None when the page is blank there"""
    if not PAGES or si > len(PAGES): return None
    im = np.array(Image.open(PAGES[si - 1]).convert("RGB")).astype(int); H, W = im.shape[:2]
    x0, y0 = max(0, int(sh.left / SW * W)), max(0, int(sh.top / SH * H)); x1, y1 = min(W, int((sh.left + sh.width) / SW * W) + 1), min(H, int((sh.top + sh.height) / SH * H) + 1)
    reg = im[y0:y1, x0:x1].reshape(-1, 3)
    if len(reg) == 0: return None
    bg = np.median(reg, axis=0); ink = reg[np.abs(reg - bg).sum(1) > 120]
    if len(ink) < 0.03 * len(reg): return None
    c = np.median(ink, axis=0); return "%02X%02X%02X" % tuple(int(v) for v in c)
deck, out, rep = sys.argv[1:4]
T = tempfile.mkdtemp()
# render with the white text turned black-free: we need the page WITHOUT those boxes, so hide them first
prs = Presentation(deck); cand = []; SW, SH = prs.slide_width, prs.slide_height
for si, s in enumerate(prs.slides, 1):
    for sh in s.shapes:
        if not sh.has_text_frame or not sh.text_frame.text.strip(): continue
        rs = [r for p in sh.text_frame.paragraphs for r in p.runs if r.text.strip()]
        try: cols = [str(r.font.color.rgb).upper() if r.font.color and r.font.color.type is not None else None for r in rs]
        except Exception: continue
        if not rs or not all(c in ("FFFFFF", "FEFEFE", "FDFDFD") for c in cols): continue
        try: filled = sh.fill.type not in (None, 5)
        except Exception: filled = False
        if filled: continue
        cand.append((si, sh.shape_id))
hid = Presentation(deck)
for si, s in enumerate(hid.slides, 1):
    for sh in list(s.shapes):
        if (si, sh.shape_id) in cand: sh._element.getparent().remove(sh._element)
hid.save(f"{T}/h.pptx")
subprocess.run(["soffice", f"-env:UserInstallation=file://{T}/lo", "--headless", "--convert-to", "pdf", "--outdir", T, f"{T}/h.pptx"], capture_output=True, timeout=3000)
subprocess.run(["pdftoppm", "-r", "50", "-png", f"{T}/h.pdf", f"{T}/p"], check=True)
pages = sorted(glob.glob(f"{T}/p-*.png")); SW, SH = prs.slide_width, prs.slide_height
import shutil; shutil.copy(deck, f"{T}/o.pptx")
subprocess.run(["soffice", f"-env:UserInstallation=file://{T}/lo", "--headless", "--convert-to", "pdf", "--outdir", T, f"{T}/o.pptx"], capture_output=True, timeout=3000)
subprocess.run(["pdftoppm", "-r", "50", "-png", f"{T}/o.pdf", f"{T}/q"], check=True)
opages = sorted(glob.glob(f"{T}/q-*.png"))
gone = []; FR = []; LIM = float(os.environ.get("LIM", "0.002"))
for si, s in enumerate(prs.slides, 1):
    img = np.array(Image.open(pages[si - 1]).convert("L")).astype(int); H, W = img.shape
    oim = np.array(Image.open(opages[si - 1]).convert("L")).astype(int)
    for sh in list(s.shapes):
        if (si, sh.shape_id) not in cand: continue
        x0, y0 = max(0, int(sh.left / SW * W)), max(0, int(sh.top / SH * H))
        x1, y1 = min(W, int((sh.left + sh.width) / SW * W) + 1), min(H, int((sh.top + sh.height) / SH * H) + 1)
        d = np.abs(img[y0:y1, x0:x1] - oim[y0:y1, x0:x1])
        frac = float((d > 40).mean()) if d.size else 0; FR.append((si, round(frac, 4), sh.text_frame.text[:40]))
        if frac < LIM:
            col = page_colour(si, sh)
            if col:
                for p_ in sh.text_frame.paragraphs:
                    for r_ in p_.runs: r_.font.color.rgb = RGBColor.from_string(col)
                gone.append(f"slide {si}: recoloured '{sh.text_frame.text[:70]}' to {col} (white on white; the original page shows it)")
            else:
                gone.append(f"slide {si}: removed '{sh.text_frame.text[:70]}' (white on white; not on the original page)"); sh._element.getparent().remove(sh._element)
prs.save(out); open(rep, "w").write("\n".join(gone) + "\n"); print(os.path.basename(deck), len(cand), "white,", len(gone), "invisible removed")

