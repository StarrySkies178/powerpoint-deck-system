"""picscan.py deck.pptx out.json : pictures whose words/numbers are not also present as native text on the slide."""
import sys, io, json, re
from pptx import Presentation
from PIL import Image
import pytesseract
deck, outp = sys.argv[1:3]
p = Presentation(deck); W = p.slide_width / 1471
def norm(t): return re.sub(r"[^a-z0-9.%]", "", t.lower())
res = []
for si, s in enumerate(p.slides, 1):
    shapes = []
    for sh in s.shapes:
        if sh.shape_type == 6: shapes += [x for x in sh.shapes]
        else: shapes.append(sh)
    texts = []
    for sh in shapes:
        if sh.has_text_frame and sh.text_frame.text.strip(): texts.append((sh, sh.text_frame.text))
        if getattr(sh, "has_table", False) and sh.has_table:
            texts.append((sh, " ".join(c.text for r in sh.table.rows for c in r.cells)))
        if getattr(sh, "has_chart", False) and sh.has_chart:
            try:
                ch = sh.chart; t = " ".join(str(c) for pl in ch.plots for c in pl.categories) + " " + " ".join("%g" % v for pl in ch.plots for se in pl.series for v in se.values if v is not None)
                texts.append((sh, t))
            except Exception: pass
    for sh in shapes:
        if sh.shape_type != 13: continue
        w, h = sh.width / W, sh.height / W
        if w < 30 or h < 12: continue
        try: im = Image.open(io.BytesIO(sh.image.blob)).convert("RGB")
        except Exception: continue
        sc = max(1, min(4, 1200 / max(im.size)))
        im2 = im.resize((int(im.size[0] * sc), int(im.size[1] * sc)), Image.LANCZOS) if sc > 1 else im
        d = pytesseract.image_to_data(im2, config="--psm 11", output_type=pytesseract.Output.DICT)
        words = [t for t, c in zip(d["text"], d["conf"]) if t.strip() and float(c) >= 75 and len(norm(t)) >= 2]
        if not words: continue
        x0, y0, x1, y1 = sh.left, sh.top, sh.left + sh.width, sh.top + sh.height
        near = " ".join(t for o, t in texts if o.left < x1 and o.left + o.width > x0 and o.top < y1 and o.top + o.height > y0)
        nn = norm(near)
        miss = [t for t in words if norm(t) not in nn]
        nums = [t for t in miss if re.search(r"\d", t)]
        if len(miss) >= 3 or len(nums) >= 2:
            res.append(dict(slide=si, name=sh.name, box=[round(sh.left / W), round(sh.top / W), round(w), round(h)], words=len(words), uncovered=len(miss), numbers=len(nums), sample=" ".join(miss[:14])))
json.dump(res, open(outp, "w"), indent=1)
print(deck.split("/")[-1], len(res))
