"""detext.py: a picture that carries slide text (a page-snapshot patch from the PDF rebuild) keeps only its non-text
pixels; its text becomes native text boxes on the same lines.
For each OCR'd line cluster (tesseract words, split where the gap is wide, e.g. two boxes side by side) the words'
pixels are painted with the background sampled around them, at the picture's own resolution (no rescale).
Each cluster gets a text box at its place: text as written in SPEC (corrected by eye from the picture), size fitted to
the cluster's width (median per picture), colours sampled from the picture (ink = dark text colour, r = its red).
SPEC markup: **bold**, [r]red[/], a leading '• ' puts the bullet at the cluster's left and the text at the first
word after it."""
import io, re, statistics
from PIL import Image, ImageFont
import pytesseract
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR
FONTS = {("Arial", 0): "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", ("Arial", 1): "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
         ("Calibri", 0): "/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf", ("Calibri", 1): "/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf"}
_F = {}
def width(runs, font, pt):   # width in slide px (1471 px slide)
    w = 0
    for t, b, c in runs:
        k = (font, int(b)); _F.setdefault(k, ImageFont.truetype(FONTS[k], 1000)); w += _F[k].getlength(t) / 1000 * pt / 72 * 110.3
    return w
def parse(s):
    out = []; pos = 0
    for m in re.finditer(r"\*\*(.+?)\*\*|\[r\](.+?)\[/\]|\[rb\](.+?)\[/\]", s):
        if m.start() > pos: out.append((s[pos:m.start()], 0, "ink"))
        if m.group(1): out.append((m.group(1), 1, "ink"))
        elif m.group(2): out.append((m.group(2), 0, "red"))
        else: out.append((m.group(3), 1, "red"))
        pos = m.end()
    if pos < len(s): out.append((s[pos:], 0, "ink"))
    return out
def clusters(im, sc=3):
    big = im.resize((im.size[0] * sc, im.size[1] * sc), Image.LANCZOS)
    d = pytesseract.image_to_data(big, config="--psm 6", output_type=pytesseract.Output.DICT)
    L = {}
    for i, t in enumerate(d["text"]):
        if not t.strip(): continue
        k = (d["block_num"][i], d["par_num"][i], d["line_num"][i])
        L.setdefault(k, []).append([d["left"][i] / sc, d["top"][i] / sc, d["width"][i] / sc, d["height"][i] / sc, t])
    out = []
    for ws in L.values():
        ws.sort(key=lambda w: w[0]); h = statistics.median(w[3] for w in ws); cur = [ws[0]]
        for w in ws[1:]:
            if w[0] - (cur[-1][0] + cur[-1][2]) > 2.2 * h: out.append(cur); cur = [w]
            else: cur.append(w)
        out.append(cur)
    out.sort(key=lambda c: (round(min(w[1] for w in c) / 6), min(w[0] for w in c)))
    return out
def apply(slide, pic, spec, font="Arial", pad=2, keep=None, ink=None, red=None, size=None, erase=(), extra=()):
    """spec: list of strings, one per cluster in reading order (None = leave that cluster's pixels and add nothing,
    '' = erase only). keep: list of (x0,y0,x1,y1) picture-px boxes never painted (logos, badges)."""
    W = slide.part.package.presentation_part.presentation.slide_width / 1471
    im = Image.open(io.BytesIO(pic.image.blob)).convert("RGB"); px = im.load()
    sx = im.size[0] / (pic.width / W); sy = im.size[1] / (pic.height / W)
    cl = clusters(im)
    sizes = [x[1] if isinstance(x, tuple) else None for x in spec]; spec = [x[0] if isinstance(x, tuple) else x for x in spec]
    if len(cl) != len(spec): raise SystemExit("clusters %d != spec %d: %s" % (len(cl), len(spec), [" ".join(w[4] for w in c) for c in cl]))
    lum = lambda p: 0.3 * p[0] + 0.59 * p[1] + 0.11 * p[2]
    inks, reds, placed = [], [], []
    import difflib
    al = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
    def fit(c, s):
        if not s: return c
        ref = al(re.sub(r"\*\*|\[r\]|\[rb\]|\[/\]", "", s))
        keep_ = [w for w in c if len(al(w[4])) >= 1 and difflib.SequenceMatcher(None, al(w[4]), ref).find_longest_match(0, len(al(w[4])), 0, len(ref)).size >= max(1, 0.6 * len(al(w[4])))]
        return keep_ or c
    cl = [fit(c, s if isinstance(s, str) else None) for c, s in zip(cl, spec)]
    for c, s, zsz in zip(cl, spec, sizes):
        if s is None: continue
        x0 = max(0, int(min(w[0] for w in c)) - pad); y0 = max(0, int(min(w[1] for w in c)) - pad)
        x1 = min(im.size[0] - 1, int(max(w[0] + w[2] for w in c)) + pad); y1 = min(im.size[1] - 1, int(max(w[1] + w[3] for w in c)) + pad)
        ring = [px[x, y] for x in range(x0, x1 + 1) for y in (y0, y1)] + [px[x, y] for y in range(y0, y1 + 1) for x in (x0, x1)]
        bg = tuple(int(statistics.median(p[i] for p in ring)) for i in range(3))
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                if keep and any(a <= x <= b and c_ <= y <= d for a, c_, b, d in keep): continue
                p = px[x, y]
                if abs(lum(p) - lum(bg)) > 40:
                    (reds if p[0] > 120 and p[0] - max(p[1], p[2]) > 60 else inks).append(p)
                px[x, y] = bg
        placed.append((c, s, bg, zsz))
    for x0, y0, x1, y1 in erase:   # stray text marks OCR does not read (a lone bullet)
        ring = [px[x, y] for x in range(x0, x1 + 1) for y in (y0, y1)] + [px[x, y] for y in range(y0, y1 + 1) for x in (x0, x1)]
        bg = tuple(int(statistics.median(p[i] for p in ring)) for i in range(3))
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1): px[x, y] = bg
    pick = lambda L, f: tuple(int(statistics.median(p[i] for p in sorted(L, key=f)[:max(1, len(L) // 10)])) for i in range(3)) if L else None
    INK = ink or "%02X%02X%02X" % (pick(inks, lum) or (26, 26, 26)); RED = red or "%02X%02X%02X" % (pick(reds, lambda p: p[1] + p[2]) or (192, 40, 30))
    # font size: fitted per cluster to its width, median over the picture
    fits = []
    for c, s, bg, zsz in placed:
        if not s or zsz: continue
        runs = parse(s[2:] if s.startswith("• ") else s); ws = c[1:] if s.startswith("• ") and len(c) > 1 else c
        wpx = (max(w[0] + w[2] for w in ws) - min(w[0] for w in ws)) / sx
        if wpx > 40: fits.append(wpx / width(runs, font, 10) * 10)
    pt = size or round(statistics.median(fits) * 2) / 2
    b = io.BytesIO(); im.save(b, "PNG"); b.seek(0)
    new = slide.shapes.add_picture(b, pic.left, pic.top, pic.width, pic.height); new.name = pic.name + " (text removed)"
    new.crop_left, new.crop_right, new.crop_top, new.crop_bottom = pic.crop_left, pic.crop_right, pic.crop_top, pic.crop_bottom
    pic._element.addprevious(new._element); pic._element.getparent().remove(pic._element)
    boxes = []
    for c, s, bg, zsz in placed:
        if not s: continue
        pt_ = pt; pt = zsz or pt_
        bullet = s.startswith("• "); runs = parse(s[2:] if bullet else s)
        ws = c[1:] if bullet and len(c) > 1 else c
        tx = min(w[0] for w in ws) / sx + pic.left / W
        yc = statistics.median(w[1] + w[3] / 2 for w in ws) / sy + pic.top / W   # median word centre: one tall or low word does not move the line
        lh = pt / 72 * 110.3 * 1.2; top = yc - lh / 2 - (pt / 72 * 110.3) * 0.04
        parts = ([(min(w[0] for w in c) / sx + pic.left / W, [("•", 0, "ink")])] if bullet else []) + [(tx, runs)]
        for x, rr in parts:
            tb = slide.shapes.add_textbox(Emu(int(x * W)), Emu(int(top * W)), Emu(int((width(rr, font, pt) * 1.15 + 6) * W)), Emu(int(lh * W)))
            tb.name = "text from picture"; tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
            for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
            p = tf.paragraphs[0]
            for t, bold, col in rr:
                r = p.add_run(); r.text = t; f = r.font; f.size = Pt(pt); f.name = font; f.bold = bool(bold)
                f.color.rgb = RGBColor.from_string(RED if col == "red" else INK)
            boxes.append(tb)
        pt = pt_
    for x, yc, s_, sz in extra:   # text the picture lost (blurred in the rebuild), read from the original page
        rr = parse(s_); p_ = sz or pt; lh = p_ / 72 * 110.3 * 1.2
        tb = slide.shapes.add_textbox(Emu(int(x * W)), Emu(int((yc - lh / 2) * W)), Emu(int((width(rr, font, p_) * 1.15 + 6) * W)), Emu(int(lh * W)))
        tb.name = "text from original"; tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
        for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
        p = tf.paragraphs[0]
        for t, bold, col in rr:
            r = p.add_run(); r.text = t; f = r.font; f.size = Pt(p_); f.name = font; f.bold = bool(bold); f.color.rgb = RGBColor.from_string(RED if col == "red" else INK)
        boxes.append(tb)
    return dict(pt=pt, ink=INK, red=RED, clusters=len(cl), boxes=len(boxes))
