"""handover_check.py: look for the faults a person sees at once, on a built deck, BEFORE a picture of it goes to anyone (v2.90).

  python3 bench/scripts/handover_check.py <deck.pptx> [--slide N] [--old-names "Pandora,CTF"] [--keep "Polaris"] [--json out.json]
  python3 bench/scripts/handover_check.py --mimic <bench folder, e.g. mimic-8>     every A and B build of an open-book run

Checks (each finding is printed; exit code 1 when there is any):
  (a) TEXT OVERLAP / OUTSIDE: two pieces of drawn text overlap each other, or a text box's drawn text runs outside its own
      box (horizontally only when the box wraps; a wrap="none" label may run past its box sideways, as in PowerPoint).
  (b) ONE-LINE LABEL WRAPPED: a label whose box holds one line of text (one paragraph, box no taller than one line of its
      largest size: the store's own test, objstore._one_line) is drawn on two or more lines.
  (c) CHART BASELINE / PROPORTION: three or more columns of one chart (filled rectangles of one width side by side,
      stacked parts merged) do not stand on one baseline, or their heights are not in proportion to the number written
      just above each (tolerance 12%).
  (d) LEFT-OVER NAMES: for a build with new content, a word of the original client's or brand's names (--old-names) is
      still on the slide. Names in --keep (the authoring team) are allowed.
  (e) TEXT COVERED (v2.103): drawn text lies under a filled shape or picture that comes later in the shape order (it
      is hidden in the picture), e.g. a title under a header band.
  With --original <pptx> [--orig-slide N], for a copy of that slide (build A):
  (f) TEXT MISSING: a text box of the original (not a footer, date or page number) has no drawn text at its place.
  (g) CONNECTORS: fewer connector lines than the original, or a connector end tied to an id no shape on the slide has.
  (h) SYMBOL BOX: in any build, a symbol character (U+F000-F0FF) in a run without a symbol font (it draws as a box).
  (h?) FONT FELL BACK, a note that does not fail the check: runs the original sets in its own font (Tahoma, Calibri,
      ...) are in another font in the build (fonts that draw alike, e.g. Arial and Arial MT, count as the same).
The text checks read the deck as LibreOffice draws it (soffice -> PDF -> pdftotext -bbox-layout), so run it where the
pictures are made, after scripts/setup_render_fonts.sh, or the line breaks are not the ones in the picture."""
import json, os, re, subprocess, sys, tempfile, zipfile
from lxml import etree

NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main", "p": "http://schemas.openxmlformats.org/presentationml/2006/main"}
A, P = "{%s}" % NS["a"], "{%s}" % NS["p"]
EMU = 914400

# ------------------------------------------------------------------ shapes of the slide, in slide coordinates
def _xfrm(el):
    x = el.find("p:spPr/a:xfrm", NS)
    if x is None: x = el.find("p:grpSpPr/a:xfrm", NS)
    if x is None: x = el.find("p:xfrm", NS)
    if x is None: return None
    o, e = x.find("a:off", NS), x.find("a:ext", NS)
    if o is None or e is None: return None
    return [int(o.get("x")), int(o.get("y")), int(e.get("cx")), int(e.get("cy"))]

def _walk(tree, M=(1, 0, 1, 0)):
    """Yield (element, bbox) for every shape, with group transforms applied (M = sx, dx, sy, dy)."""
    sx, dx, sy, dy = M
    for el in tree:
        tag = etree.QName(el).localname
        if tag == "grpSp":
            xf = el.find("p:grpSpPr/a:xfrm", NS)
            if xf is None: yield from _walk(el, M); continue
            o, e, co, ce = (xf.find("a:" + t, NS) for t in ("off", "ext", "chOff", "chExt"))
            gx = int(o.get("x")) * sx + dx; gy = int(o.get("y")) * sy + dy
            ksx = int(e.get("cx")) / max(1, int(ce.get("cx"))) * sx; ksy = int(e.get("cy")) / max(1, int(ce.get("cy"))) * sy
            yield from _walk(el, (ksx, gx - int(co.get("x")) * ksx, ksy, gy - int(co.get("y")) * ksy))
        elif tag in ("sp", "cxnSp", "pic", "graphicFrame"):
            b = _xfrm(el)
            if b: yield el, [b[0] * sx + dx, b[1] * sy + dy, b[2] * sx, b[3] * sy]

def _ptext(p_): return "".join(t.text or "" for t in p_.iter(A + "t"))

def _filled(el):
    sp = el.find("p:spPr", NS)
    return sp is not None and sp.find("a:solidFill", NS) is not None or (sp is not None and sp.find("a:gradFill", NS) is not None)

SOLID_PRST = {"rect", "roundRect", "snip1Rect", "snip2SameRect", "round1Rect", "round2SameRect", "ellipse", "triangle", "rtTriangle",
              "parallelogram", "trapezoid", "diamond", "pentagon", "hexagon", "octagon", "homePlate", "chevron", "flowChartProcess",
              "flowChartAlternateProcess", "wedgeRectCallout", "wedgeRoundRectCallout", "plaque"}   # shapes that fill their whole box (a ring or a freeform does not)

def _font_key(f):
    """Font names that draw alike compare equal: 'Arial MT' = 'Arial', 'Arial-BoldMT' = 'Arial'."""
    f = (f or "").lower().replace(" ", "")
    f = {"微软雅黑": "microsoftyahei", "宋体": "simsun", "黑体": "simhei", "等线": "dengxian", "楷体": "kaiti", "仿宋": "fangsong",
         "ｍｓゴシック": "msgothic", "ｍｓ明朝": "msmincho", "맑은고딕": "malgungothic"}.get(f, f)
    for t in ("-boldmt", "-italicmt", "-bolditalicmt", "mt", "ps"):
        if f.endswith(t): f = f[: -len(t)]
    return f

def shapes(pptx, slide=1):
    z = zipfile.ZipFile(pptx)
    pres = etree.fromstring(z.read("ppt/presentation.xml")); sz = pres.find("p:sldSz", NS)
    rels = {r.get("Id"): r.get("Target") for r in etree.fromstring(z.read("ppt/_rels/presentation.xml.rels"))}
    sid = pres.find("p:sldIdLst", NS)[slide - 1].get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
    root = etree.fromstring(z.read("ppt/" + rels[sid]))
    out = []
    for el, bb in _walk(root.find(".//p:cSld/p:spTree", NS)):
        tb = el.find("p:txBody", NS)
        paras = [p_ for p_ in tb.findall("a:p", NS) if _ptext(p_).strip()] if tb is not None else []
        bp = tb.find("a:bodyPr", NS) if tb is not None else None
        szs = [int(r.get("sz")) for r in tb.iter(A + "rPr") if r.get("sz")] if tb is not None else []
        ins = lambda a, d: int(bp.get(a, d)) if bp is not None and bp.get(a) else d
        inner_h = bb[3] - ins("tIns", 45720) - ins("bIns", 45720)
        one_line = len(paras) == 1 and inner_h <= (max(szs) if szs else 1800) / 100 * 1.2 * 1.45 * 12700
        geom = el.find("p:spPr/a:prstGeom", NS)
        xf = el.find("p:spPr/a:xfrm", NS)
        turned = (xf is not None and int(xf.get("rot", "0")) % 21600000 != 0) or (bp is not None and bp.get("vert", "horz") not in ("horz",))
        if etree.QName(el).localname == "graphicFrame" and el.find(".//a:tbl", NS) is not None:   # table cells as text boxes
            tbl = el.find(".//a:tbl", NS); gw = [int(g.get("w")) for g in tbl.find("a:tblGrid", NS)]
            y = bb[1]
            for tr in tbl.findall("a:tr", NS):
                h = int(tr.get("h", "0")); x = bb[0]
                for ci, tc in enumerate(tr.findall("a:tc", NS)):
                    span = int(tc.get("gridSpan", "1")); w = sum(gw[ci:ci + span])
                    t_ = " ".join(_ptext(p_) for p_ in tc.iter(A + "p") if _ptext(p_).strip())
                    if t_: out.append(dict(tag="cell", bbox=[x, y, w, h], text=t_, wrap="square", one_line=False, filled=False, geom=None, name="cell", turned=False))
                    x += gw[ci] if ci < len(gw) else 0
                y += h
        rectlike = False
        cg = el.find("p:spPr/a:custGeom", NS)
        if cg is not None:
            pts = [(int(pt.get("x")), int(pt.get("y"))) for pt in cg.iter(A + "pt")]
            rectlike = 3 <= len(pts) <= 5 and len({x for x, _ in pts}) == 2 and len({y for _, y in pts}) == 2
        out.append(dict(tag=etree.QName(el).localname, bbox=bb, text=" ".join(_ptext(p_) for p_ in paras), turned=turned,
                        wrap=(bp.get("wrap", "square") if bp is not None else None), one_line=one_line,
                        filled=_filled(el), opaque=el.find(".//a:blip", NS) is not None or (_filled(el) and ((geom.get("prst") in SOLID_PRST) if geom is not None else rectlike)), geom=(geom.get("prst") if geom is not None else ("rect" if rectlike else ("custom" if cg is not None else None))),
                        name=(el.find("./*/p:cNvPr", NS).get("name") if el.find("./*/p:cNvPr", NS) is not None else "")))
    return out, int(sz.get("cx")), int(sz.get("cy")), root

# ------------------------------------------------------------------ the deck as LibreOffice draws it
def words(pptx, slide, sw, sh):
    t = tempfile.mkdtemp()
    subprocess.run(["soffice", f"-env:UserInstallation=file://{t}/lo", "--headless", "--convert-to", "pdf", "--outdir", t, pptx], capture_output=True, check=True)
    pdf = os.path.join(t, os.path.splitext(os.path.basename(pptx))[0] + ".pdf")
    subprocess.run(["pdftotext", "-bbox-layout", "-f", str(slide), "-l", str(slide), pdf, os.path.join(t, "w.html")], check=True)
    doc = etree.parse(os.path.join(t, "w.html"), etree.HTMLParser())
    page = doc.find(".//page"); pw, ph = float(page.get("width")), float(page.get("height"))
    kx, ky = sw / pw, sh / ph; out = []
    for li, line in enumerate(doc.iter("line")):
        for w in line.iter("word"):
            x0, y0, x1, y1 = (float(w.get(k)) for k in ("xmin", "ymin", "xmax", "ymax"))
            out.append(dict(w=(w.text or "").strip(), line=li, box=[x0 * kx, y0 * ky, x1 * kx, y1 * ky]))
    return out

norm = lambda s: re.sub(r"[^\w%¥$€£]+", "", s.lower())

def _inside(b, s, tx, ty):
    return b[0] >= s[0] - tx and b[2] <= s[0] + s[2] + tx and b[1] >= s[1] - ty and b[3] <= s[1] + s[3] + ty

def check(pptx, slide=1, old_names=(), keep=(), original=None, orig_slide=1):
    S, sw, sh, root = shapes(pptx, slide); W = words(pptx, slide, sw, sh); found = []
    found_more = more_checks(pptx, slide, S, W, sw, sh, root, original, orig_slide)
    texts = [s for s in S if s["text"].strip()]
    tok = [set(norm(x) for x in re.split(r"\s+", s["text"]) if norm(x)) for s in texts]
    # assign each drawn word to the text box that holds that word and lies nearest
    owner = []
    for w in W:
        k = norm(w["w"]); cx, cy = (w["box"][0] + w["box"][2]) / 2, (w["box"][1] + w["box"][3]) / 2
        cand = [i for i, t in enumerate(tok) if k and k in t]
        def dist(i):
            b = texts[i]["bbox"]; return max(b[0] - cx, 0, cx - b[0] - b[2]) + max(b[1] - cy, 0, cy - b[1] - b[3])
        owner.append(min(cand, key=dist) if cand else None)
    # (a) overlapping text
    for i in range(len(W)):
        for j in range(i + 1, len(W)):
            if W[i]["line"] == W[j]["line"]: continue
            # a word box from pdftotext is the font's full line height; the ink sits in roughly its middle 70%,
            # so trim 15% top and bottom: two lines set tight (an axis label just above a heading) do not touch
            a, b = ([x[0], x[1] + 0.15 * (x[3] - x[1]), x[2], x[3] - 0.15 * (x[3] - x[1])] for x in (W[i]["box"], W[j]["box"]))
            ix = min(a[2], b[2]) - max(a[0], b[0]); iy = min(a[3], b[3]) - max(a[1], b[1])
            if ix <= 0 or iy <= 0: continue
            small = min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1])) or 1
            if ix * iy > 0.15 * small:
                found.append(("a", f"text overlaps: '{W[i]['w']}' and '{W[j]['w']}'"))
    # (a) text outside its own box (not for chart text, drawn by the chart itself, nor for turned text)
    charts = [s["bbox"] for s in S if s["tag"] == "graphicFrame" and not s["text"]]
    in_chart = lambda b: any(_inside(b, c, 0, 0) for c in charts)
    tol = 0.08 * EMU; bad = {}
    for w, o in zip(W, owner):
        if o is None or in_chart(w["box"]): continue
        s = texts[o]
        if s["turned"] or not (s["filled"] or s["tag"] == "cell"): continue   # spill from an unfilled box is not seen unless it overlaps (above)
        tx = 10 * EMU if s["wrap"] == "none" else tol
        if not _inside(w["box"], s["bbox"], tx, tol + 0.04 * EMU): bad.setdefault(o, []).append(w["w"])
    for o, ws in bad.items():
        found.append(("a", f"text runs outside its box '{texts[o]['name']}': {' '.join(ws[:6])}"))
    # (b) one-line labels drawn on more lines
    for i, s in enumerate(texts):
        if not s["one_line"] or s["filled"] or s["turned"]: continue
        ys = sorted({round(((w["box"][1] + w["box"][3]) / 2) / (0.06 * EMU)) for w, o in zip(W, owner) if o == i})
        lines = [y for k, y in enumerate(ys) if k == 0 or y - ys[k - 1] > 1]
        if len(lines) > 1: found.append(("b", f"one-line label wrapped onto {len(lines)} lines: '{s['text'][:50]}'"))
    # (c) chart columns: filled rectangles without text, stacked parts merged into columns
    rects = [s["bbox"] for s in S if s["tag"] == "sp" and s["filled"] and s["geom"] == "rect" and not s["text"].strip()
             and s["bbox"][2] > 0.08 * EMU and s["bbox"][3] > 0.03 * EMU and s["bbox"][2] < 1.5 * EMU]
    cols = []
    for r in sorted(rects, key=lambda r: (r[0], r[1])):
        for c in cols:
            if abs(c[0] - r[0]) < 0.03 * EMU and abs(c[2] - r[2]) < 0.05 * c[2] and (r[1] <= c[1] + c[3] + 0.02 * EMU and r[1] + r[3] >= c[1] - 0.02 * EMU):
                y0 = min(c[1], r[1]); y1 = max(c[1] + c[3], r[1] + r[3]); c[1], c[3] = y0, y1 - y0; c[4] += 1; break
        else: cols.append([r[0], r[1], r[2], r[3], 1])
    used = set()
    for i, c in enumerate(cols):
        if i in used: continue
        grp = [j for j, d in enumerate(cols) if abs(d[2] - c[2]) < 0.06 * c[2] and abs((d[1] + d[3]) - (c[1] + c[3])) < 1.2 * EMU
               and abs(d[0] - c[0]) < 6 * EMU]
        grp = sorted(grp, key=lambda j: cols[j][0])
        if len(grp) < 3: continue
        # one chart's columns sit at a regular pitch: split the run where a gap is far wider than the usual gap,
        # so two charts side by side (or columns of two exhibits) are not read as one chart
        gaps = [cols[grp[k + 1]][0] - cols[grp[k]][0] for k in range(len(grp) - 1)]
        med = sorted(gaps)[len(gaps) // 2]; runs, cur = [], [grp[0]]
        for k, gp in enumerate(gaps):
            if gp > 1.6 * med: runs.append(cur); cur = []
            cur.append(grp[k + 1])
        runs.append(cur)
        grp = next((r for r in runs if i in r), grp)
        if len(grp) < 3: used.add(i); continue
        used.update(grp); G = [cols[j] for j in grp]
        if any(G[k + 1][0] - (G[k][0] + G[k][2]) < 0.05 * EMU for k in range(len(G) - 1)): continue   # touching cells: a grid, not a chart
        labelled = sum(1 for g in G if any(g[0] - 0.15 * EMU <= s["bbox"][0] + s["bbox"][2] / 2 <= g[0] + g[2] + 0.15 * EMU
                       and -0.1 * EMU <= g[1] - (s["bbox"][1] + s["bbox"][3]) <= 0.45 * EMU and re.fullmatch(r"[\d.,]+", s["text"].strip()) for s in texts))
        if labelled < 0.6 * len(G): continue                                                              # a chart has its values written on top
        bottoms = [g[1] + g[3] for g in G]; hmax = max(g[3] for g in G)
        if max(bottoms) - min(bottoms) > max(0.03 * EMU, 0.03 * hmax):
            found.append(("c", f"{len(G)} columns at x {G[0][0] / EMU:.2f}-{(G[-1][0] + G[-1][2]) / EMU:.2f} in do not share a baseline "
                               f"(bottoms {min(bottoms) / EMU:.2f} to {max(bottoms) / EMU:.2f} in)"))
            continue
        vals, labels = [], []
        for g in G:
            near = [s for s in texts if g[0] - 0.15 * EMU <= s["bbox"][0] + s["bbox"][2] / 2 <= g[0] + g[2] + 0.15 * EMU
                    and -0.1 * EMU <= g[1] - (s["bbox"][1] + s["bbox"][3]) <= 0.45 * EMU and re.fullmatch(r"[\d.,]+", s["text"].strip())]
            vals.append(float(near[0]["text"].replace(",", "")) if near else None)
            labels.append(len(near[0]["text"].strip().split(".")[1]) if near and "." in near[0]["text"] else 0)
        pairs = [(g[3], v, t) for g, v, t in zip(G, vals, labels) if v]
        if len(pairs) >= 3:
            # each label is rounded: its true value lies within half its last digit; the columns are in proportion when
            # one scale (height per unit) fits every column within that rounding and a 12% drawing tolerance
            lo = max(h / ((v + 0.5 * 10 ** -d) * 1.12) for h, v, d in pairs); hi = min(h / max(v - 0.5 * 10 ** -d, 1e-9) * 1.12 for h, v, d in pairs)
            if lo > hi:
                found.append(("c", f"{len(G)} columns at x {G[0][0] / EMU:.2f} in: heights not in proportion to their labels "
                                   f"({', '.join(str(v) for _, v, _ in pairs)})"))
    # (d) left-over names of the original client or brand
    alltext = " ".join(s["text"] for s in texts)
    keepset = {norm(k) for k in keep}
    for n in old_names:
        for part in re.split(r"\s+", n.strip()):
            if len(norm(part)) >= 3 and norm(part) not in keepset and re.search(r"\b" + re.escape(part) + r"\b", alltext, re.I):
                found.append(("d", f"old client or brand name still on the slide: '{part}'")); break
    return found + found_more

SYMBOL_FONTS = ("wingdings", "webdings", "symbol", "marlett", "zapf")

def _theme_fonts(z):
    try:
        t = etree.fromstring(z.read("ppt/theme/theme1.xml"))
        return {"+mj-lt": t.find(".//a:majorFont/a:latin", NS).get("typeface"), "+mn-lt": t.find(".//a:minorFont/a:latin", NS).get("typeface")}
    except Exception: return {}

def _runs(root):
    for r in root.iter(A + "r"):
        t = r.find("a:t", NS); rp = r.find("a:rPr", NS)
        lat = rp.find("a:latin", NS) if rp is not None else None; sym = rp.find("a:sym", NS) if rp is not None else None
        yield (t.text or "") if t is not None else "", (lat.get("typeface") if lat is not None else None), (sym.get("typeface") if sym is not None else None)

def more_checks(pptx, slide, S, W, sw, sh, root, original, orig_slide):
    found = []
    # (e) text under a later filled shape or picture
    for i, s in enumerate(S):
        if not s["text"].strip() or s["tag"] == "cell": continue
        toks = set(norm(x) for x in s["text"].split() if norm(x))
        mine = [w for w in W if norm(w["w"]) in toks and _inside(w["box"], s["bbox"], 0.1 * EMU, 0.1 * EMU)]
        for L in S[i + 1:]:
            if not L.get("opaque") or L["text"].strip(): continue
            hid = [w for w in mine if _inside(w["box"], L["bbox"], 0, 0)]
            if hid and len(hid) >= max(1, len(mine) // 2):
                found.append(("e", f"text covered by a later shape or picture '{L['name']}': '{s['text'][:50]}'")); break
    z = zipfile.ZipFile(pptx); th = _theme_fonts(z)
    ids = {c.get("id") for c in root.iter(P + "cNvPr")}
    for cx in root.iter(A + "stCxn", A + "endCxn"):
        if cx.get("id") not in ids: found.append(("g", f"connector end tied to id {cx.get('id')}, which no shape on the slide has"))
    for t, lat, sym in _runs(root):
        f = (sym or lat or "+mn-lt"); f = th.get(f, f) or ""
        if any(0xF000 <= ord(ch) <= 0xF0FF for ch in t) and not any(k in f.lower() for k in SYMBOL_FONTS):
            found.append(("h", f"symbol character U+{ord(next(ch for ch in t if 0xF000 <= ord(ch) <= 0xF0FF)):04X} in font '{f}': draws as a box"))
    if not original: return found
    O_, osw, osh, oroot = shapes(original, orig_slide); kx, ky = sw / osw, sh / osh
    # (f) text missing where the original has text
    for el, bb in _walk(oroot.find(".//p:cSld/p:spTree", NS)):
        ph = el.find(".//p:nvPr/p:ph", NS)
        if ph is not None and ph.get("type") in ("sldNum", "ftr", "dt"): continue
        tb = el.find("p:txBody", NS)
        txt = " ".join(_ptext(p_) for p_ in tb.findall("a:p", NS)).strip() if tb is not None else ""
        if len(norm(txt)) < 6: continue                     # a stray syllable of a PDF import is not a text block
        m = 0.15 * EMU
        box = [bb[0] * kx - m, bb[1] * ky - m, bb[2] * kx + 2 * m, bb[3] * ky + 2 * m]
        if not any(box[0] <= (w["box"][0] + w["box"][2]) / 2 <= box[0] + box[2] and box[1] <= (w["box"][1] + w["box"][3]) / 2 <= box[1] + box[3] for w in W):
            found.append(("f", f"no text where the original has '{txt[:50]}' (at {(box[0] + m) / EMU:.2f}, {(box[1] + m) / EMU:.2f} in)"))
    # (g) connectors lost
    n_o = len(list(oroot.iter(P + "cxnSp"))); n_b = len(list(root.iter(P + "cxnSp")))
    if n_b < n_o: found.append(("g", f"{n_o - n_b} of the original's {n_o} connector lines are missing"))
    # (h) font fell back to the theme font
    oz = zipfile.ZipFile(original); oth = _theme_fonts(oz)
    own = {}
    for t, lat, sym in _runs(oroot):
        f = sym or lat
        if sum(ch.isalnum() for ch in t) >= 2 and f and not f.startswith("+") and f != oth.get("+mn-lt") and f != oth.get("+mj-lt"): own.setdefault(t.strip(), f)
    seen = set()
    for t, lat, sym in _runs(root):
        k = t.strip()
        if k in own and k not in seen:
            f = sym or lat or "+mn-lt"; real = th.get(f, f) if f.startswith("+") else f
            if _font_key(real) != _font_key(own[k]) and (real, own[k]) not in seen:
                n = sum(1 for t2, l2, s2 in _runs(root) if t2.strip() in own and own[t2.strip()] == own[k] and (th.get(s2 or l2 or "+mn-lt", s2 or l2) if (s2 or l2 or "+mn-lt").startswith("+") else (s2 or l2)) == real)
                found.append(("h?", f"{n} run(s) in {real or 'the theme font'} where the original has {own[k]}, e.g. '{k[:30]}' (a note: does not fail the check)")); seen.add((real, own[k]))
    return found

def original_for(deck, slide, pptx_dir="/tmp/conv"):
    """The reference deck's .pptx for a case (a .ppt reference: <pptx_dir>/<name>.pptx, the store's conversion), or None."""
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    refs = json.load(open(os.path.join(root, "Style", "refs", "references.json"), encoding="utf-8"))["references"]
    r = next((r for r in refs if r["name"] == deck or r["key"] == deck), None)
    if not r: return None
    t = os.path.join(root, "Templates", r["template"])
    if t.lower().endswith(".pptx"): return t
    c = os.path.join(pptx_dir, os.path.splitext(r["template"])[0] + ".pptx")
    return c if os.path.exists(c) else None

def run_mimic(folder):
    B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    names = json.load(open(os.path.join(B, "mimic", "clients.json")))
    res = {}
    for cid in sorted(os.listdir(os.path.join(B, folder))):
        d = os.path.join(B, folder, cid)
        if not os.path.isdir(d) or not cid.startswith("C"): continue
        n = names.get(cid[:3], {})
        for k in ("A", "B"):
            f = os.path.join(d, k, "candidate.pptx")
            if not os.path.exists(f): continue
            cj = os.path.join(B, "cases", cid, "case.json"); orig = None
            if k == "A" and os.path.exists(cj):
                c = json.load(open(cj)); orig = original_for(c["deck"], int(c["slide"]))
            got = check(f, 1, n.get("old", []) if k == "B" else (), n.get("keep", []), orig, int(c["slide"]) if orig else 1)
            res[f"{cid[:3]} {k}"] = got
            print(f"{cid[:3]} {k}: " + ("pass" if not got else "; ".join(f"({c}) {m}" for c, m in got)))
    return res

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    if a[0] == "--mimic":
        r = run_mimic(a[1])
        if "--json" in a: json.dump(r, open(a[a.index("--json") + 1], "w"), indent=1, ensure_ascii=False)
        sys.exit(1 if any(c != "h?" for v in r.values() for c, _ in v) else 0)
    get = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    split = lambda s: [x.strip() for x in s.split(",") if x.strip()] if s else []
    f = check(a[0], int(get("--slide", 1)), split(get("--old-names")), split(get("--keep")), get("--original"), int(get("--orig-slide", 1)))
    for c, m in f: print(f"({c}) {m}")
    fails = [x for x in f if x[0] != "h?"]
    print("pass" if not fails else f"{len(fails)} finding(s)", f"({len(f) - len(fails)} note(s))" if len(f) > len(fails) else "")
    if get("--json"): json.dump(f, open(get("--json"), "w"), indent=1, ensure_ascii=False)
    sys.exit(1 if fails else 0)
