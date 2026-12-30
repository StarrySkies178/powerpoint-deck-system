"""slideclone.py: the second copy route (v2.231, planner request of 2026-12-29; v2.243: PowerPoint .ppt conversions, OLE and slide-list checks, check_b and B helpers; v2.254: one footer kept, template text, old-word pictures and text at an edge in check_b, set_title with inherited sizes, table rows and columns).

A slide is copied by cloning it from its own file, not by extracting and re-placing its objects: the source deck is
opened, every other slide is removed, and the package is written again with only the parts this slide reaches (its
layout, master, theme, charts and their embedded workbooks, OLE objects and their preview pictures, pictures, media,
fonts, notes), so the page size, tab settings, default text styles and all positions are the source's own.

    source_for(template, root)                       -> the file to clone from: Templates/<deck>.pptx, or for an
                                                        old .ppt deck its PowerPoint conversion in
                                                        bench/ppt-render/conv/<deck>.pptx (never a LibreOffice one)
    clone_slide(src_pptx, slide_no, out_pptx)        -> out_pptx, a one-slide deck
    check_clean(pptx)                                -> [] or a list of problems (duplicate shape ids on a slide,
                                                        relationships to missing parts, parts no relationship reaches,
                                                        parts without a content type, OLE objects PowerPoint cannot
                                                        show: no preview picture or an empty spid, and
                                                        one chart part shown by two frames)
    check_b(a_pptx, b_pptx)                          -> [] or the B faults against its own A clone: text boxes made
                                                        narrower, a title moved or resized, a removed item that
                                                        leaves a hole, emptied runs left behind

Changing the content in place on the clone (build B), all with python-pptx objects of the cloned slide:

    replace_text(slide, old, new, all_=False)        text by run: the run(s) holding `old` keep their format
    set_paragraphs(shape, paras)                     a text frame's paragraphs refilled, each keeping the format
                                                     of the paragraph it replaces (the last one repeats)
    set_chart(chart, categories, series)             native chart data ({name: [values]}), via replace_data
    set_cell(table, r, c, text)                      a native table cell's text, keeping its first run's format
    remove_shape(shape)                              a shape or group taken off the slide (no hole check)
    remove_item(slide, shapes, close_gap=None)       an item (its shapes) taken off; refuses (HoleError) when the
                                                     rest would not cover its place, unless close_gap="up"/"left"
                                                     moves the items after it into its place
    repeat_shape(slide, shape, dx_in, dy_in)         a copy of a shape or group (new ids), moved by an offset
    fill_para(paragraph, text)                       a paragraph refilled from copies of its own runs: one run per
                                                     segment ((text, bold) pairs match a run of that weight), PDF
                                                     break runs and line breaks dropped, no empty runs left
    set_span(shape, left_in=, width_in=, top_in=, height_in=)   a bar's (or any shape's) span set directly
    reroute(connector, a, b, a_side="r", b_side="l") a connector re-drawn from a side of shape a to a side of b
                                                     (straight or elbow), its connection ids updated
    set_title(shape, text)                           the title's text changed in place: position and size are never
                                                     touched; raises TitleOverflow when the new text needs more lines
                                                     than the old one had, so the title stays in its band
    text_width_in(text, size_pt, bold, typeface)     a measured line width (real font files: Arial or Liberation
                                                     Sans, Calibri or Carlito)

v2.254:
    keep_one_footer(slide) / stacked_furniture(slide)   a slide's own footer or page number drawn on top of the
                                                     master's: the slide's copy is removed (clone_slide does it)
    set_title(shape, text | [line, ...])             measures at the size the title is really drawn at (inherited
                                                     from layout or master), writes into the dominant run, keeps a
                                                     section-letter marker run
    add_row / remove_row / add_column / remove_column (table, ...)   native table rows and columns
    placeholders_left(slide), old_word_pictures(a_slide, b_slide), text_at_edge(slide)   used by check_b

Box widths are kept: no helper narrows or widens a text box (a box narrowed to its text width wraps letter by letter in
another renderer); check_b flags any text box narrower than in A.

A deck holds one page size, so slides cloned from decks of other sizes cannot sit in one house deck as they are:
each would have to be scaled (every position, size and font) to the house page, which is no longer a clone. Cloned
slides stay one deck per source page size.
"""
import copy, os, re, shutil, tempfile, zipfile
from lxml import etree
from pptx import Presentation
from pptx.util import Emu

P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


MC_NS = "http://schemas.openxmlformats.org/markup-compatibility/2006"
CONV_DIR = os.path.join("bench", "ppt-render", "conv")      # .ppt decks converted by PowerPoint itself (v2.241)


def source_for(template, root="."):
    """The file a slide of `template` is cloned from. An old .ppt deck is cloned from PowerPoint's own conversion
    (LibreOffice's conversion drops OLE previews and progIds: McKinsey 282, BCG 22 would not open)."""
    stem, ext = os.path.splitext(template)
    if ext.lower() == ".ppt":
        f = os.path.join(root, CONV_DIR, stem + ".pptx")
        if not os.path.exists(f): raise FileNotFoundError(f"{f}: convert {template} with PowerPoint first")
        return f
    return os.path.join(root, "Templates", template)


def clone_slide(src_pptx, slide_no, out_pptx, keep_one=True):
    prs = Presentation(src_pptx)
    lst = prs.slides._sldIdLst
    ids = list(lst)
    if not 1 <= slide_no <= len(ids): raise IndexError(f"slide {slide_no} of {len(ids)}")
    for i, s in reversed(list(enumerate(ids, 1))):
        if i != slide_no:
            prs.part.drop_rel(s.rId); lst.remove(s)
    # sections list slide ids that are gone: drop the section list rather than leave dangling ids
    ext = prs.part._element.find(f"{{{P_NS}}}extLst")
    if ext is not None:
        for e in list(ext):
            if any(etree.QName(x).localname == "sectionLst" for x in e): ext.remove(e)
    # custom shows name slides too
    cs = prs.part._element.find(f"{{{P_NS}}}custShowLst")
    if cs is not None: prs.part._element.remove(cs)
    kept = prs.slides[0].part
    # other slides must not stay in the package through side doors: the outline view's slide list (viewProps, written
    # by PowerPoint's own .ppt conversion) and slide-jump hyperlinks on the kept slide. A slide part that is not in
    # the slide list makes PowerPoint repair the file.
    for rel in list(prs.part.rels.values()):
        if rel.reltype.endswith("/viewProps"):
            vp = rel.target_part
            for r in list(vp.rels.values()):
                if r.reltype.endswith("/slide") and r.target_part is not kept:
                    vp._blob = _drop_sld_refs(vp.blob, r.rId)
                    vp.drop_rel(r.rId) if hasattr(vp, "drop_rel") else vp.rels.pop(r.rId)
    for r in list(kept.rels.values()):
        if r.reltype.endswith("/slide") and r.target_part is not kept:
            for h in list(kept._element.iter()):
                if h.get(f"{{{R_NS}}}id") == r.rId and etree.QName(h).localname in ("hlinkClick", "hlinkHover"):
                    h.getparent().remove(h)
            kept.drop_rel(r.rId)
    if keep_one: keep_one_footer(prs.slides[0])       # v2.254: a slide footer stacked on the master's: keep one
    prs.save(out_pptx)
    return out_pptx


def _drop_sld_refs(blob, rid):
    """viewProps.xml without the outline-view slide entry that points at relationship `rid`."""
    x = etree.fromstring(blob)
    for e in list(x.iter(f"{{{P_NS}}}sld")):
        if e.get(f"{{{R_NS}}}id") == rid: e.getparent().remove(e)
    return etree.tostring(x, xml_declaration=True, encoding="UTF-8", standalone=True)


def _resolve(base, target):
    if target.startswith("/"): return target.lstrip("/")
    d = os.path.dirname(base)
    parts = []
    for seg in (d + "/" + target).split("/"):
        if seg == "..": parts and parts.pop()
        elif seg and seg != ".": parts.append(seg)
    return "/".join(parts)


def check_clean(pptx):
    """Problems that would make PowerPoint offer a repair, or leave dead weight: [] when clean."""
    z = zipfile.ZipFile(pptx); names = set(z.namelist()); probs = []
    ct = etree.fromstring(z.read("[Content_Types].xml"))
    defaults = {e.get("Extension").lower() for e in ct if etree.QName(e).localname == "Default"}
    overrides = {e.get("PartName").lstrip("/") for e in ct if etree.QName(e).localname == "Override"}
    reached = {"[Content_Types].xml"}; todo = ["_rels/.rels"]
    while todo:
        r = todo.pop()
        if r in reached or r not in names: continue
        reached.add(r)
        base = "" if r == "_rels/.rels" else r.replace("_rels/", "").rsplit(".rels", 1)[0]
        for rel in etree.fromstring(z.read(r)):
            if rel.get("TargetMode") == "External": continue
            t = _resolve(base if base else "x", rel.get("Target")) if base else rel.get("Target").lstrip("/")
            if t not in names: probs.append(f"{r}: relationship {rel.get('Id')} to missing part {t}"); continue
            reached.add(t)
            rr = os.path.join(os.path.dirname(t), "_rels", os.path.basename(t) + ".rels")
            if rr in names: todo.append(rr)
    for n in sorted(names - reached):
        if not n.endswith("/") and not n.startswith("docProps/thumbnail"):
            probs.append(f"orphan part {n}")
    for n in names:
        if n.endswith("/") or n == "[Content_Types].xml": continue
        ext = n.rsplit(".", 1)[-1].lower()
        if n not in overrides and ext not in defaults: probs.append(f"no content type for {n}")
    for n in names:
        if re.match(r"ppt/slides/slide\d+\.xml$", n):
            x = etree.fromstring(z.read(n))
            seen = {}
            for c in x.iter(f"{{{P_NS}}}cNvPr"):
                if any(a.tag == f"{{{P_NS}}}oleObj" for a in c.iterancestors()): continue   # OLE preview pictures carry id 0
                seen[c.get("id")] = seen.get(c.get("id"), 0) + 1
            d = [i for i, k in seen.items() if k > 1]
            if d: probs.append(f"{n}: duplicate shape ids {d[:8]}")
    for n in sorted(names):
        if not n.endswith(".xml") or "/_rels/" in n or n == "[Content_Types].xml": continue
        rels_n = os.path.join(os.path.dirname(n), "_rels", os.path.basename(n) + ".rels")
        ids = {r.get("Id") for r in etree.fromstring(z.read(rels_n))} if rels_n in names else set()
        used = set(re.findall(rb'r:(?:id|embed|link|pict|dm|lo|qs|cs)="(rId[0-9]+)"', z.read(n)))
        miss = sorted(u.decode() for u in used if u.decode() not in ids)
        if miss: probs.append(f"{n}: points at relationship ids it does not have {miss[:6]}")
    listed = set()
    if "ppt/presentation.xml" in names and "ppt/_rels/presentation.xml.rels" in names:
        prel = {r.get("Id"): _resolve("ppt/presentation.xml", r.get("Target"))
                for r in etree.fromstring(z.read("ppt/_rels/presentation.xml.rels"))}
        listed = {prel.get(e.get(f"{{{R_NS}}}id")) for e in etree.fromstring(z.read("ppt/presentation.xml")).iter(f"{{{P_NS}}}sldId")}
    for n in sorted(names):
        if re.match(r"ppt/slides/slide\d+\.xml$", n) and n not in listed:
            probs.append(f"slide part {n} is not in the presentation's slide list")
    for n in sorted(names):
        if re.match(r"ppt/(slides|slideLayouts|slideMasters)/[^/]+\.xml$", n):
            probs += _ole_problems(n, etree.fromstring(z.read(n)))
    # one chart part shown by two frames (a copied chart frame): PowerPoint repairs the file
    seen_chart = {}
    for n in sorted(names):
        m = re.match(r"(ppt/slides)/(slide\d+\.xml)$", n)
        if not m: continue
        rels_n = f"{m.group(1)}/_rels/{m.group(2)}.rels"
        rels = {r.get("Id"): _resolve(n, r.get("Target")) for r in etree.fromstring(z.read(rels_n))} if rels_n in names else {}
        for c in etree.fromstring(z.read(n)).iter("{http://schemas.openxmlformats.org/drawingml/2006/chart}chart"):
            t = rels.get(c.get(f"{{{R_NS}}}id"))
            if t in seen_chart: probs.append(f"{n}: chart part {t} shown by two frames")
            seen_chart[t] = n
    return probs


def _ole_problems(part, x):
    """PowerPoint draws an embedded (OLE) object from its preview picture. A p:oleObj with no p:pic preview (in itself,
    or in the Fallback of its mc:AlternateContent) or with an empty spid is what the LibreOffice .ppt conversion
    leaves: PowerPoint repairs the file ([Repaired], drawn blank: McKinsey 282) or does not open it (BCG 22). An empty
    progId alone is not a fault (think-cell layout objects carry one and open)."""
    out = []
    for o in x.iter(f"{{{P_NS}}}oleObj"):
        name = o.get("name") or ""
        if o.get("spid") is not None and not o.get("spid").strip(): out.append(f"{part}: OLE object {name!r} has an empty spid")
        has_pic = o.find(f"{{{P_NS}}}pic") is not None
        if not has_pic:
            ch = o.getparent()
            if ch is not None and ch.tag == f"{{{MC_NS}}}Choice":
                fb = ch.getparent().find(f"{{{MC_NS}}}Fallback")
                has_pic = fb is not None and fb.find(f".//{{{P_NS}}}oleObj/{{{P_NS}}}pic") is not None
        if not has_pic: out.append(f"{part}: OLE object {name!r} has no preview picture")
    return out


# ---- build B: content changed in place on the clone ----

def _runs(shape):
    if not shape.has_text_frame: return []
    return [r for p in shape.text_frame.paragraphs for r in p.runs]


def _iter_shapes(shapes):
    for sh in shapes:
        yield sh
        if sh.shape_type == 6:   # group
            yield from _iter_shapes(sh.shapes)


def replace_text(slide, old, new, all_=False):
    """Replace `old` by `new` in the slide's text, run by run: a match inside one run keeps that run's format; a
    match across runs of one paragraph goes into the first of them (the others are emptied). Tables included.
    Returns the number of replacements; raises KeyError when `old` is not found."""
    n = 0
    frames = []
    for sh in _iter_shapes(slide.shapes):
        if sh.has_text_frame: frames.append(sh.text_frame)
        if getattr(sh, "has_table", False) and sh.has_table:
            for row in sh.table.rows:
                for cell in row.cells: frames.append(cell.text_frame)
    for tf in frames:
        for p in tf.paragraphs:
            runs = p.runs
            for r in runs:
                if old in r.text:
                    r.text = r.text.replace(old, new) if all_ else r.text.replace(old, new, 1); n += 1
                    if not all_: return n
            full = "".join(r.text for r in runs)
            if old in full and len(runs) > 1:
                i = full.index(old); pos = 0; first = None
                for r in runs:
                    a, b = pos, pos + len(r.text); pos = b
                    if b <= i or a >= i + len(old): continue
                    lo, hi = max(a, i) - a, min(b, i + len(old)) - a
                    if first is None: r.text = r.text[:lo] + new + r.text[hi:]; first = r
                    else:
                        r.text = r.text[:lo] + r.text[hi:]
                        if not r.text: r._r.getparent().remove(r._r)      # no emptied runs left behind
                n += 1
                if not all_: return n
    if not n: raise KeyError(old)
    return n


def set_paragraphs(shape, paras):
    """Refill a shape's (or a cell's) text frame with `paras` (strings), each new paragraph a copy of the paragraph
    in its place (the last one repeats), keeping the first run's format; extra old paragraphs are removed."""
    tf = shape.text_frame if hasattr(shape, "text_frame") else shape
    body = tf._txBody; ps = body.findall(f"{{{A_NS}}}p")
    if not ps: raise ValueError("no paragraph")
    tmpl = [copy.deepcopy(p) for p in ps]
    for p in ps: body.remove(p)
    for i, t in enumerate(paras):
        p = copy.deepcopy(tmpl[min(i, len(tmpl) - 1)])
        rs = p.findall(f"{{{A_NS}}}r")
        for r in rs[1:]: p.remove(r)
        for x in p.findall(f"{{{A_NS}}}br") + p.findall(f"{{{A_NS}}}fld"): p.remove(x)
        if rs:
            rs[0].find(f"{{{A_NS}}}t").text = t
        else:
            r = etree.SubElement(p, f"{{{A_NS}}}r"); tt = etree.SubElement(r, f"{{{A_NS}}}t"); tt.text = t
            end = p.find(f"{{{A_NS}}}endParaRPr")
            if end is not None: p.remove(end); rp = copy.deepcopy(end); rp.tag = f"{{{A_NS}}}rPr"; r.insert(0, rp); p.append(end)
        body.append(p)


def set_chart(chart, categories, series):
    """Native chart data: categories and {series name: values}; formats of the existing series are kept in order."""
    from pptx.chart.data import CategoryChartData
    cd = CategoryChartData(); cd.categories = list(categories)
    for name, vals in series.items(): cd.add_series(name, list(vals))
    chart.replace_data(cd)


def set_cell(table, r, c, text):
    cell = table.cell(r, c); set_paragraphs(cell.text_frame, text if isinstance(text, list) else [text])


def remove_shape(shape):
    el = shape._element; el.getparent().remove(el)


def repeat_shape(slide, shape, dx_in, dy_in):
    """A copy of a shape or group, moved by (dx, dy) inches, placed just above it; every cNvPr gets a new id.
    Pictures and charts keep pointing at the same parts (shared, as PowerPoint does for a duplicated picture)."""
    el = copy.deepcopy(shape._element)
    ids = [int(c.get("id")) for c in slide.shapes._spTree.iter(f"{{{P_NS}}}cNvPr") if (c.get("id") or "").isdigit()]
    nid = max(ids + [1]) + 1
    for c in el.iter(f"{{{P_NS}}}cNvPr"): c.set("id", str(nid)); nid += 1
    xf = el.find(f".//{{{A_NS}}}xfrm") if etree.QName(el).localname != "graphicFrame" else el.find(f"{{{P_NS}}}xfrm")
    off = xf.find(f"{{{A_NS}}}off")
    off.set("x", str(int(off.get("x")) + int(dx_in * 914400))); off.set("y", str(int(off.get("y")) + int(dy_in * 914400)))
    shape._element.addnext(el)
    return el


# ---- v2.243: B helpers for the faults of clone9 B (PowerPoint drawn) ----

EMU = 914400


class HoleError(ValueError):
    """Removing the item would leave a hole the rest does not cover (RB 399's puzzle piece)."""


class TitleOverflow(ValueError):
    """The new title needs more lines than the old one: it would leave its band (Harvester 16 B)."""


_FONT_FILES = {
    ("arial", False): ["/System/Library/Fonts/Supplemental/Arial.ttf", "/Library/Fonts/Arial.ttf",
                       "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"],
    ("arial", True): ["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/Library/Fonts/Arial Bold.ttf",
                      "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"],
    ("calibri", False): ["/Applications/Microsoft PowerPoint.app/Contents/Resources/DFonts/Calibri.ttf",
                         "/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf"],
    ("calibri", True): ["/Applications/Microsoft PowerPoint.app/Contents/Resources/DFonts/Calibrib.ttf",
                        "/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf"],
}


def _font(typeface, bold, size_pt):
    from PIL import ImageFont
    fam = "calibri" if typeface and typeface.lower().startswith(("calibri", "carlito")) else "arial"
    for f in _FONT_FILES[(fam, bool(bold))]:
        if os.path.exists(f): return ImageFont.truetype(f, int(round(size_pt * 20)))   # 20 px per pt for precision
    raise FileNotFoundError(f"no font file for {typeface}")


def text_width_in(text, size_pt, bold=False, typeface="Arial"):
    """Width of one line of text in inches, measured with the real font file (or its metric twin)."""
    return _font(typeface, bold, size_pt).getlength(text) / 20 / 72


def fill_para(p, text):
    """Refill a paragraph (python-pptx _Paragraph or a:p) from copies of its own runs. `text` is a string or a list
    of (text, bold) segments; each segment copies the first run of the same weight (or the first run). Line breaks
    and PDF break runs (whitespace runs with a letter spacing of 3 pt or more) are dropped; no empty run is left."""
    el = p._p if hasattr(p, "_p") else p
    runs = el.findall(f"{{{A_NS}}}r")
    if not runs: raise ValueError("paragraph has no run to copy")
    def bold(r):
        rp = r.find(f"{{{A_NS}}}rPr"); return rp is not None and rp.get("b") in ("1", "true")
    def is_break(r):
        rp = r.find(f"{{{A_NS}}}rPr"); t = r.findtext(f"{{{A_NS}}}t") or ""
        return not t.strip() and rp is not None and abs(int(rp.get("spc", "0"))) >= 300
    real = [r for r in runs if not is_break(r) and (r.findtext(f"{{{A_NS}}}t") or "").strip()] or runs
    segs = [(text, None)] if isinstance(text, str) else list(text)
    new = []
    for t, b in segs:
        tm = next((r for r in real if b is None or bold(r) == b), real[0])
        r = copy.deepcopy(tm); rp = r.find(f"{{{A_NS}}}rPr")
        if rp is not None and abs(int(rp.get("spc", "0"))) >= 300: del rp.attrib["spc"]
        r.find(f"{{{A_NS}}}t").text = t; new.append(r)
    for x in el.findall(f"{{{A_NS}}}r") + el.findall(f"{{{A_NS}}}br") + el.findall(f"{{{A_NS}}}fld"): el.remove(x)
    end = el.find(f"{{{A_NS}}}endParaRPr")
    for r in new:
        if end is not None: end.addprevious(r)
        else: el.append(r)
    return el


def set_span(shape, left_in=None, width_in=None, top_in=None, height_in=None):
    """Set a bar's span directly (inches, in the coordinates of its parent: slide or group)."""
    if left_in is not None: shape.left = int(round(left_in * EMU))
    if width_in is not None: shape.width = int(round(width_in * EMU))
    if top_in is not None: shape.top = int(round(top_in * EMU))
    if height_in is not None: shape.height = int(round(height_in * EMU))
    return shape


_SITE = {"t": 0, "l": 1, "b": 2, "r": 3}   # rectangle connection sites


def _side_point(sh, side):
    x, y, w, h = sh.left, sh.top, sh.width, sh.height
    return {"t": (x + w // 2, y), "b": (x + w // 2, y + h), "l": (x, y + h // 2), "r": (x + w, y + h // 2)}[side]


def reroute(conn, a, b, a_side="r", b_side="l"):
    """Re-draw a connector from a side of shape `a` to a side of shape `b` (both in the connector's coordinates):
    its box, flips and connection ids follow the two points; an elbow keeps its middle at half way."""
    (x1, y1), (x2, y2) = _side_point(a, a_side), _side_point(b, b_side)
    el = conn._element; xf = el.find(f"{{{P_NS}}}spPr/{{{A_NS}}}xfrm")
    off, ext = xf.find(f"{{{A_NS}}}off"), xf.find(f"{{{A_NS}}}ext")
    off.set("x", str(min(x1, x2))); off.set("y", str(min(y1, y2)))
    ext.set("cx", str(abs(x2 - x1))); ext.set("cy", str(abs(y2 - y1)))
    for k, v in (("flipH", x2 < x1), ("flipV", y2 < y1)):
        if v: xf.set(k, "1")
        elif k in xf.attrib: del xf.attrib[k]
    nv = el.find(f"{{{P_NS}}}nvCxnSpPr/{{{P_NS}}}cNvCxnSpPr")
    if nv is not None:
        for tag, sh, side in (("stCxn", a, a_side), ("endCxn", b, b_side)):
            c = nv.find(f"{{{A_NS}}}{tag}")
            if c is None: c = etree.SubElement(nv, f"{{{A_NS}}}{tag}")
            c.set("id", str(sh.shape_id)); c.set("idx", str(_SITE[side]))
        st, en = nv.find(f"{{{A_NS}}}stCxn"), nv.find(f"{{{A_NS}}}endCxn"); nv.remove(st); nv.remove(en)
        nv.insert(0, en); nv.insert(0, st)      # schema order: locks, stCxn, endCxn
        lk = nv.find(f"{{{A_NS}}}cxnSpLocks")
        if lk is not None: nv.remove(lk); nv.insert(0, lk)
    return conn


def _rpr_attr(el_chain, name):
    for e in el_chain:
        if e is not None and e.get(name) is not None: return e.get(name)
    return None


def _ph_chain(shape):
    """The placeholder this shape inherits from on its layout and master (python-pptx objects), or []."""
    if not shape.is_placeholder: return []
    out = []
    try:
        lay = shape.part.slide_layout; idx = shape.placeholder_format.idx; typ = shape.placeholder_format.type
        for holder in (lay, lay.slide_master):
            hit = None
            for ph in holder.placeholders:
                if ph.placeholder_format.idx == idx or ph.placeholder_format.type == typ: hit = ph; break
            if hit is not None: out.append(hit)
    except Exception: pass
    return out


def run_style(shape, para=None, run=None):
    """(size_pt, bold, typeface) a run is drawn with, following inheritance: run, paragraph level of the shape's list
    style, the layout's and master's placeholder, the master's title/body/other text style, the deck default."""
    lvl = (para.level if para is not None else 0) + 1
    rpr = run._r.find(f"{{{A_NS}}}rPr") if run is not None else None
    chain = [rpr]
    if para is not None:
        ppr = para._p.find(f"{{{A_NS}}}pPr"); chain.append(ppr.find(f"{{{A_NS}}}defRPr") if ppr is not None else None)
    def lst_def(tx):
        if tx is None: return None
        ls = tx.find(f"{{{A_NS}}}lstStyle")
        return ls.find(f"{{{A_NS}}}lvl{lvl}pPr/{{{A_NS}}}defRPr") if ls is not None else None
    if shape.has_text_frame: chain.append(lst_def(shape.text_frame._txBody))
    for ph in _ph_chain(shape):
        chain.append(lst_def(ph._element.find(f"{{{P_NS}}}txBody")))
    try:
        master = shape.part.slide_layout.slide_master if hasattr(shape.part, "slide_layout") else None
        if master is not None:
            ts = master._element.find(f"{{{P_NS}}}txStyles")
            kind = "otherStyle"
            if shape.is_placeholder:
                t = shape.placeholder_format.type
                kind = "titleStyle" if t in (1, 3) else "bodyStyle" if t in (2, 7, 14, None) or t == 0 else "otherStyle"
            if ts is not None: chain.append(ts.find(f"{{{P_NS}}}{kind}/{{{A_NS}}}lvl{lvl}pPr/{{{A_NS}}}defRPr"))
            pres = shape.part.package.presentation_part._element.find(f"{{{P_NS}}}defaultTextStyle")
            if pres is not None: chain.append(pres.find(f"{{{A_NS}}}lvl{lvl}pPr/{{{A_NS}}}defRPr"))
    except Exception: pass
    sz = _rpr_attr(chain, "sz"); b = _rpr_attr(chain, "b")
    face = None
    for e in chain:
        if e is not None and e.find(f"{{{A_NS}}}latin") is not None: face = e.find(f"{{{A_NS}}}latin").get("typeface"); break
    if face and face.startswith("+"):
        try:
            th = [p for p in shape.part.package.iter_parts() if p.partname.endswith("theme1.xml")][0]
            x = etree.fromstring(th.blob); which = "majorFont" if face.startswith("+mj") else "minorFont"
            face = x.find(f".//{{{A_NS}}}{which}/{{{A_NS}}}latin").get("typeface")
        except Exception: face = None
    return (int(sz) / 100 if sz else 18.0), b in ("1", "true"), face or "Arial"


def _wrap_lines(text, width_in, size, bold, face):
    lines = []
    for line in text.split("\n"):
        cur = ""
        for w in line.split(" "):
            trial = (cur + " " + w) if cur else w
            if cur and text_width_in(trial, size, bold, face) > width_in: lines.append(cur); cur = w
            else: cur = trial
        lines.append(cur)
    return lines


def _insets(shape):
    bp = shape.text_frame._txBody.find(f"{{{A_NS}}}bodyPr")
    g = lambda k, d: int(bp.get(k, d)) if bp is not None else d
    return g("lIns", 91440), g("tIns", 45720), g("rIns", 91440), g("bIns", 45720), (bp.get("wrap") if bp is not None else None)


def _dominant(p):
    rs = [r for r in p.runs if r.text.strip()]
    return max(rs, key=lambda r: len(r.text)) if rs else (p.runs[0] if p.runs else None)


def _lines_needed(shape, texts=None):
    """Lines the title's paragraphs need at the box width, each measured with the size it is really drawn at
    (inherited sizes resolved: a title whose 30 pt comes from the master is measured at 30 pt)."""
    l, t, r, b, wrap = _insets(shape); width = (shape.width - l - r) / EMU
    ps = shape.text_frame.paragraphs
    texts = [p.text for p in ps] if texts is None else texts
    n = 0
    for i, t_ in enumerate(texts):
        p = ps[min(i, len(ps) - 1)]; size, bold, face = run_style(shape, p, _dominant(p))
        n += 1 if wrap == "none" else len(_wrap_lines(t_, width, size, bold, face))
    return n


def set_title(shape, text):
    """Change a title's text in place. The box is never moved or resized, so the title stays in its band. `text` is
    one string or one string per paragraph (a two-line title kept as two paragraphs, a green and a grey line). Each
    paragraph's text goes into its DOMINANT run (the longest: its size, weight and letter spacing), a leading marker
    run of another size (Harvester's section letter) is kept, other runs are removed. TitleOverflow when the new text
    needs more lines than the old one, measured at the size the title is really drawn at (inherited from layout or
    master when the runs carry none), or when a wrap="none" line gets wider than the box."""
    ps = shape.text_frame.paragraphs
    texts = [text] if isinstance(text, str) else list(text)
    if len(texts) > len(ps): raise TitleOverflow(f"{len(texts)} lines for a title of {len(ps)} paragraphs")
    before = _lines_needed(shape); after = _lines_needed(shape, texts + [p.text for p in ps[len(texts):]])
    if after > before: raise TitleOverflow(f"{texts!r} needs {after} lines, the band holds {before}")
    l, t, r, b, wrap = _insets(shape); width = (shape.width - l - r) / EMU
    for i, t_ in enumerate(texts):
        p = ps[i]; runs = list(p.runs)
        cand = [k for k, x in enumerate(runs) if x.text.strip()]
        if not cand: fill_para(p, t_); continue
        di = max(cand, key=lambda k: len(runs[k].text)); dom = runs[di]
        size, bold, face = run_style(shape, p, dom)
        ds = dom.font.size.pt if dom.font.size else size
        marker = [k for k in cand if k < di and runs[k].font.size is not None and abs(runs[k].font.size.pt - ds) >= 4]
        if wrap == "none":
            extra = sum(text_width_in(runs[k].text, *run_style(shape, p, runs[k])) for k in marker)
            if text_width_in(t_, size, bold, face) + extra > width + 0.01:
                raise TitleOverflow(f"{t_!r} is wider than the title box")
        dom.text = t_
        for k, x in enumerate(runs):
            if k != di and k not in marker: x._r.getparent().remove(x._r)
        for x in p._p.findall(f"{{{A_NS}}}br"): p._p.remove(x)
    return shape


def _bbox(sh):
    return (sh.left, sh.top, sh.left + sh.width, sh.top + sh.height)


def remove_item(slide, shapes, close_gap=None, siblings=None):
    """Take an item (one or more shapes in one parent) off the slide. When the shapes left beside it (`siblings`, by
    default the other shapes of the same parent that overlap the item's row or column band) would still enclose its
    place and cover less than 90 % of it, the removal would leave a hole: HoleError, unless close_gap="up" or "left"
    moves the siblings after the item (below it, or right of it) back by the item's size plus the gap before it."""
    shapes = list(shapes)
    box = (min(s.left for s in shapes), min(s.top for s in shapes),
           max(s.left + s.width for s in shapes), max(s.top + s.height for s in shapes))
    if siblings is None:
        own = {s.shape_id for s in shapes}; par = _pid(shapes[0])
        siblings = [s for s in _iter_shapes(slide.shapes) if _pid(s) == par and s.shape_id not in own]
    rest = [_bbox(s) for s in siblings]
    if close_gap in ("up", "left"):
        ax = 1 if close_gap == "up" else 0
        after = [s for s in siblings if _bbox(s)[ax] >= box[ax + 2] - 12700]
        before = [b for b in rest if b[ax + 2] <= box[ax] + 12700]
        gap = box[ax] - max([b[ax + 2] for b in before], default=box[ax])
        step = (box[ax + 2] - box[ax]) + max(gap, 0)
        for s in after:
            if ax: s.top = s.top - step
            else: s.left = s.left - step
    elif rest:
        u = (min(b[0] for b in rest), min(b[1] for b in rest), max(b[2] for b in rest), max(b[3] for b in rest))
        own = set().union(*[_mask(s, box) for s in shapes])
        cov = set().union(*[_mask(s, box) for s in siblings if _has_fill(s) and not _contains(_bbox(s), box)]) if own else set()
        if _contains(u, box) and own and len(own & cov) / len(own) < 0.8:
            raise HoleError(f"removing {[s.name for s in shapes]} leaves a hole: keep the count, or close_gap")
    for s in shapes: remove_shape(s)


def _has_fill(sh):
    sp = sh._element.find(f"{{{P_NS}}}spPr")
    if sp is None: return False
    if sp.find(f"{{{A_NS}}}noFill") is not None: return False
    if any(sp.find(f"{{{A_NS}}}{k}") is not None for k in ("solidFill", "gradFill", "blipFill", "pattFill")): return True
    fr = sh._element.find(f"{{{P_NS}}}style/{{{A_NS}}}fillRef")
    return fr is not None and fr.get("idx", "0") != "0"


def _mask(sh, box, n=120):
    """The shape's own area as a set of grid cells over `box` (its freeform path when it has one, else its box)."""
    from PIL import Image, ImageDraw
    X0, Y0, X1, Y1 = box; W, H = max(X1 - X0, 1), max(Y1 - Y0, 1)
    im = Image.new("1", (n, n), 0); d = ImageDraw.Draw(im)
    def px(x, y): return ((x - X0) * n / W, (y - Y0) * n / H)
    x, y, w, h = sh.left, sh.top, sh.width, sh.height
    paths = sh._element.findall(f".//{{{A_NS}}}custGeom/{{{A_NS}}}pathLst/{{{A_NS}}}path")
    if not paths:
        d.rectangle([px(x, y), px(x + w, y + h)], fill=1)
    for pth in paths:
        pw, ph = float(pth.get("w", w) or w) or 1, float(pth.get("h", h) or h) or 1
        pts, cur = [], (0, 0)
        def P(e): return (x + float(e.get("x")) * w / pw, y + float(e.get("y")) * h / ph)
        for c in pth:
            k = etree.QName(c).localname; q = [P(e) for e in c.findall(f"{{{A_NS}}}pt")]
            if k == "moveTo":
                if len(pts) > 2: d.polygon([px(*p) for p in pts], fill=1)
                pts = [q[0]]; cur = q[0]
            elif k == "lnTo": pts.append(q[0]); cur = q[0]
            elif k in ("cubicBezTo", "quadBezTo"):
                ctrl = [cur] + q
                for i in range(1, 9):
                    t = i / 8; pp = ctrl[:]
                    while len(pp) > 1: pp = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(pp, pp[1:])]
                    pts.append(pp[0])
                cur = q[-1]
        if len(pts) > 2: d.polygon([px(*p) for p in pts], fill=1)
    return {(i, j) for j in range(n) for i in range(n) if im.getpixel((i, j))}


def _pid(sh):
    p = sh._element.getparent()
    c = p.find(f"{{{P_NS}}}nvGrpSpPr/{{{P_NS}}}cNvPr")
    return c.get("id") if c is not None and p.tag == f"{{{P_NS}}}grpSp" else "tree"


def _contains(u, box, tol=0.02 * EMU):
    return u[0] <= box[0] + tol and u[1] <= box[1] + tol and u[2] >= box[2] - tol and u[3] >= box[3] - tol


def _touch(a, b, tol=0.02 * EMU):
    return a[0] <= b[2] + tol and b[0] <= a[2] + tol and a[1] <= b[3] + tol and b[1] <= a[3] + tol


def check_b(a_pptx, b_pptx):
    """B faults against its own A clone: [] when none. A plain text box (no fill) narrower than in A (a box cut to its
    text wraps letter by letter in another renderer), the title moved or resized (it leaves its band), a removed filled
    shape whose place the shapes left beside it do not cover (a hole, RB 399's puzzle piece), empty runs left behind by
    a cross-run replacement (not those A already had), and from v2.254: template text left in ('Axis Title', 'Text',
    'Chart title goes here', an axis title with no text), a slide footer stacked on the master's, text that reaches
    the edge of the box it is drawn in, and pictures kept from A that still show readable words (needs tesseract)."""
    sa, sb = Presentation(a_pptx).slides[0], Presentation(b_pptx).slides[0]
    A_ = {s.shape_id: s for s in _iter_shapes(sa.shapes)}; B_ = {s.shape_id: s for s in _iter_shapes(sb.shapes)}
    out = []
    for i, b in B_.items():
        a = A_.get(i)
        if a is None or not b.has_text_frame or not b.text_frame.text.strip() or _has_fill(b): continue
        if b.width < a.width - 6350: out.append(f"text box {b.name!r} narrower than in A ({a.width/EMU:.2f} -> {b.width/EMU:.2f} in)")
    t = _title_of(sa)
    if t is not None and t.shape_id in B_:
        tb = B_[t.shape_id]
        if (tb.left, tb.top, tb.width, tb.height) != (t.left, t.top, t.width, t.height):
            out.append(f"title {t.name!r} moved or resized ({(tb.top - t.top)/EMU:+.2f} in down, "
                       f"{(tb.height - t.height)/EMU:+.2f} in taller): it must stay in its band")
    for gid, g in A_.items():
        if gid in B_ or not _has_fill(g) or g.width * g.height < (0.2 * EMU) ** 2: continue
        par = _pid(g)
        sib_a = [s for s in A_.values() if _pid(s) == par and s.shape_id != gid and _has_fill(s)]
        # only a piece of a tiling can leave a hole: it must touch a filled sibling that is still there
        if not any(_touch(_bbox(g), _bbox(s)) and not _contains(_bbox(s), _bbox(g)) for s in sib_a if s.shape_id in B_): continue
        sib = [B_[s.shape_id] for s in sib_a if s.shape_id in B_]
        if not sib: continue
        box = _bbox(g); rest = [_bbox(s) for s in sib]
        u = (min(r[0] for r in rest), min(r[1] for r in rest), max(r[2] for r in rest), max(r[3] for r in rest))
        if not _contains(u, box): continue
        own = _mask(g, box)
        if not own: continue
        cov = set().union(*[_mask(s, box) for s in sib])
        if len(own & cov) / len(own) < 0.8: out.append(f"removed {g.name!r} leaves a hole ({len(own & cov) / len(own):.0%} of it covered)")
    for s in _iter_shapes(sb.shapes):
        if s.has_text_frame:
            ia = A_.get(s.shape_id)
            pa = {p_.text for p_ in ia.text_frame.paragraphs if any(not r.text for r in p_.runs)} if ia is not None and ia.has_text_frame else set()
            for p_ in s.text_frame.paragraphs:
                rs = p_.runs
                if len(rs) > 1 and any(not r.text for r in rs) and p_.text not in pa:   # v2.254: A's own empty runs are A's
                    out.append(f"empty runs left in {s.name!r}"); break
    # v2.254
    out += [f"template text left: {x}" for x in placeholders_left(sb)]
    out += [f"stacked footer: {s.name!r} on the master's {f.name!r}" for s, f in stacked_furniture(sb)]
    out += text_at_edge(sb)
    out += old_word_pictures(sa, sb)
    return out


def _title_of(slide):
    """The title: among text boxes in the top quarter of the slide (title placeholders included), the one drawn with
    the largest font, sizes resolved through layout and master (a title placeholder that carries no size of its own
    is measured at the size it inherits)."""
    best = None
    H = max((s.top + s.height for s in slide.shapes if s.top is not None), default=0)
    for s in _iter_shapes(slide.shapes):
        if not s.has_text_frame or not s.text_frame.text.strip() or s.top is None or s.top > H / 4: continue
        sz = max((run_style(s, p_, r)[0] for p_ in s.text_frame.paragraphs for r in p_.runs if r.text.strip()), default=0)
        if sz and (best is None or sz > best[0]): best = (sz, s)
    return best[1] if best else None


# ---- v2.254: stacked furniture, placeholders left, pictures with old words, text at its box edge, table rows ----

def _vis_furniture(slide):
    """Text shapes of the layout and master (not placeholders) that are drawn on this slide."""
    out = []
    if slide._element.get("showMasterSp") == "0": return out
    lay = slide.slide_layout
    for s in lay.shapes:
        if not s.is_placeholder and s.has_text_frame and s.text_frame.text.strip(): out.append(s)
    if lay._element.get("showMasterSp") != "0":
        for s in lay.slide_master.shapes:
            if not s.is_placeholder and s.has_text_frame and s.text_frame.text.strip(): out.append(s)
    return out


def _overlap(a, b):
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0])); iy = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    sm = min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1])) or 1
    return ix * iy / sm


def stacked_furniture(slide):
    """Slide text boxes drawn on top of a layout or master text shape at the same place (a slide's own footer or
    page number over the master's): [(slide shape, layout/master shape)]."""
    fur = [(f, _bbox(f)) for f in _vis_furniture(slide)]
    out = []
    for s in slide.shapes:
        if not s.has_text_frame or not s.text_frame.text.strip() or s.top is None: continue
        for f, fb in fur:
            if _overlap(_bbox(s), fb) > 0.5: out.append((s, f)); break
    return out


def keep_one_footer(slide):
    """Keep one of a stacked pair: the layout's or master's text (the deck's own footer and its live page number) is
    kept, the slide's copy on top of it is removed. Returns the names removed."""
    gone = []
    for s, f in stacked_furniture(slide):
        gone.append(s.name); remove_shape(s)
    return gone


PLACEHOLDER_TEXT = re.compile(r"^\s*(axis title|chart title|chart title goes here|text|text here|type text here|"
                              r"click to add (text|title)|title|subtitle|label( \d+)?|category \d+|series \d+|"
                              r"lorem ipsum.*|xx+|\.\.\.|…|insert [a-z ]+ here)\s*$", re.I)
C_NS = "http://schemas.openxmlformats.org/drawingml/2006/chart"


def placeholders_left(prs_or_slide):
    """Template filler still on the slide: text that is only 'Axis Title', 'Text', 'Chart title goes here' ...
    (shapes, table cells, chart text), and chart titles PowerPoint fills with its default words (an axis or chart
    title with no text of its own shows 'Axis Title' / 'Chart Title')."""
    slide = prs_or_slide.slides[0] if hasattr(prs_or_slide, "slides") else prs_or_slide
    out = []
    for s in _iter_shapes(slide.shapes):
        frames = []
        if s.has_text_frame: frames.append(s.text_frame)
        if getattr(s, "has_table", False) and s.has_table:
            frames += [c.text_frame for row in s.table.rows for c in row.cells]
        for tf in frames:
            for p in tf.paragraphs:
                if p.text.strip() and PLACEHOLDER_TEXT.match(p.text): out.append(f"{s.name!r}: '{p.text.strip()}'")
        if getattr(s, "has_chart", False) and s.has_chart:
            x = s.chart._chartSpace
            for t in x.iter(f"{{{C_NS}}}title"):
                par = etree.QName(t.getparent()).localname
                if t.find(f"{{{C_NS}}}tx") is None:
                    if par == "chart" and (x.find(f".//{{{C_NS}}}autoTitleDeleted") is not None and
                                           x.find(f".//{{{C_NS}}}autoTitleDeleted").get("val") in ("1", "true")): continue
                    out.append(f"{s.name!r}: {'axis' if par.endswith('Ax') else 'chart'} title with no text (shows the default words)")
                else:
                    txt = "".join(e.text or "" for e in t.iter(f"{{{A_NS}}}t"))
                    if PLACEHOLDER_TEXT.match(txt or "x"): out.append(f"{s.name!r}: chart text '{txt}'")
    return out


def _pic_blobs(slide):
    """(shape, image bytes) of every picture on the slide: p:pic and shapes filled with a picture."""
    out = []
    for s in _iter_shapes(slide.shapes):
        for bl in s._element.iter(f"{{{A_NS}}}blip"):
            rid = bl.get(f"{{{R_NS}}}embed")
            if rid and rid in s.part.rels: out.append((s, s.part.rels[rid].target_part.blob)); break
    return out


def picture_words(blob, min_conf=50):
    """Words (3+ letters with a vowel) tesseract reads in a picture at confidence min_conf or more. The picture is
    contrast-stretched and enlarged (small report covers are about 100 px wide) and read as it is and inverted."""
    import subprocess, tempfile, io
    from PIL import Image, ImageOps
    im = ImageOps.autocontrast(Image.open(io.BytesIO(blob)).convert("L"))
    k = max(1, min(5, 2400 // max(im.size))); im = im.resize((im.width * k, im.height * k), Image.BICUBIC)
    best = []
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "p.png")
        for x in (im, ImageOps.invert(im)):
            x.save(f)
            r = subprocess.run(["tesseract", f, "stdout", "--psm", "11", "tsv"], capture_output=True, text=True)
            w = []
            for line in r.stdout.splitlines()[1:]:
                c = line.split("\t")
                if len(c) == 12 and float(c[10] or -1) >= min_conf and re.fullmatch(r"[A-Za-z]{3,}", c[11].strip()) \
                        and re.search(r"[aeiouyAEIOUY]", c[11]):
                    w.append(c[11].strip())
            if len(w) > len(best): best = w
    return best


def old_word_pictures(a_slide, b_slide, min_area_in2=1.0, min_words=2):
    """Pictures B kept unchanged from A that still show readable words (the old content's): each needs a new
    picture or a crop to a part without words."""
    import hashlib, shutil
    if not shutil.which("tesseract"): return ["cannot check pictures for old words: tesseract is not installed"]
    ah = {hashlib.md5(b).hexdigest() for _, b in _pic_blobs(a_slide)}
    out = []
    for s, b in _pic_blobs(b_slide):
        if hashlib.md5(b).hexdigest() not in ah or s.width * s.height < min_area_in2 * EMU * EMU: continue
        w = picture_words(b)
        if len(w) >= min_words:
            out.append(f"picture {s.name!r} still shows words of the old content ({' '.join(w[:6])}): give it a new "
                       f"picture or crop it to a plain part")
    return out


def abs_bbox(sh):
    """A shape's box in slide coordinates, through the transforms of the groups it sits in."""
    x, y, w, h = sh.left, sh.top, sh.width, sh.height
    el = sh._element.getparent()
    while el is not None and el.tag == f"{{{P_NS}}}grpSp":
        xf = el.find(f"{{{P_NS}}}grpSpPr/{{{A_NS}}}xfrm")
        if xf is None: break
        o, e, co, ce = (xf.find(f"{{{A_NS}}}{k}") for k in ("off", "ext", "chOff", "chExt"))
        if None in (o, e, co, ce): break
        sx = int(e.get("cx")) / max(int(ce.get("cx")), 1); sy = int(e.get("cy")) / max(int(ce.get("cy")), 1)
        x = int(o.get("x")) + (x - int(co.get("x"))) * sx; y = int(o.get("y")) + (y - int(co.get("y"))) * sy
        w *= sx; h *= sy; el = el.getparent()
    return (x, y, x + w, y + h)


def _has_line(sh):
    sp = sh._element.find(f"{{{P_NS}}}spPr")
    if sp is None: return False
    ln = sp.find(f"{{{A_NS}}}ln")
    if ln is not None: return ln.find(f"{{{A_NS}}}noFill") is None and (ln.find(f"{{{A_NS}}}solidFill") is not None or ln.find(f"{{{A_NS}}}prstDash") is not None)
    lr = sh._element.find(f"{{{P_NS}}}style/{{{A_NS}}}lnRef")
    return lr is not None and lr.get("idx", "0") != "0"


def _drawn_edges(c, box, n=160):
    """Which of a text box's left and right edges coincide with an edge drawn by shape c (its outline, or the
    boundary of its filled path), in the rows of `box`: {'l': bool, 'r': bool}."""
    X0, Y0, X1, Y1 = box; pad = int(0.12 * EMU)
    ex = (X0 - pad, Y0, X1 + pad, Y1)
    m = _mask_abs(c, ex, n)
    if not m: return {"l": False, "r": False}
    W = ex[2] - ex[0]; col = lambda x: int((x - ex[0]) * n / W)
    tol = max(1, int(0.03 * EMU * n / W))
    def edge_at(x):
        k = col(x); hits = 0
        for j in range(n):
            vals = {(i, j) in m for i in range(max(0, k - tol), min(n, k + tol + 1))}
            if len(vals) == 2: hits += 1
        return hits >= n * 0.5
    return {"l": edge_at(X0), "r": edge_at(X1)}


def _mask_abs(c, box, n):
    """_mask of shape c in slide coordinates (group transforms applied to its box; its path scaled into it)."""
    x0, y0, x1, y1 = abs_bbox(c)
    class _S: pass
    t = _S(); t.left, t.top, t.width, t.height = int(x0), int(y0), int(x1 - x0), int(y1 - y0); t._element = c._element
    return _mask(t, box, n)


def text_at_edge(slide, gap_in=0.03, near_in=0.08):
    """Text of several words that reaches an edge: (1) a text box with its own outline or fill and no side margins
    whose text is wider than the room inside it (it runs over its own border);
    (2) a line that runs to within near_in of a drawn shape or picture beside it at the same height, on the side the
    line runs to (its end when left-aligned, both ends when centred: "engine fed by" in InnoVision 12 B, 0.08 in from
    the database drawing). A badge or legend key that a line starts after is design and is left alone. Single-word labels and numbers are left alone
    (PDF-derived decks size them to their text over bars and fills)."""
    out = []
    shapes = list(_iter_shapes(slide.shapes))
    drawn = [(c, abs_bbox(c)) for c in shapes if c.top is not None and c.shape_type != 6
             and (c.shape_type == 13 or _has_fill(c) or _has_line(c))]
    for s in shapes:
        if not s.has_text_frame or not s.text_frame.text.strip() or s.top is None or s.width == 0: continue
        l, t, r, b, wrap = _insets(s); W = (s.width - l - r) / EMU
        own = _has_fill(s) or _has_line(s)
        sb = [v / EMU for v in abs_bbox(s)]; y = sb[1] + t / EMU
        msg = None
        for p in s.text_frame.paragraphs:
            size, bold, face = run_style(s, p, _dominant(p)); lh = size * 1.2 / 72
            if not p.text.strip(): y += lh; continue
            ppr = p._p.find(f"{{{A_NS}}}pPr"); al = (ppr.get("algn") if ppr is not None else None) or "l"
            lines = [p.text] if wrap == "none" else _wrap_lines(p.text, W, size, bold, face)
            for ln in lines:
                if len(ln.split()) < 2: y += lh; continue
                w = text_width_in(ln, size, bold, face); g = W - w
                x0 = sb[0] + l / EMU + (0 if al == "l" else g if al == "r" else g / 2); x1 = x0 + w
                if own and (l + r) / EMU < gap_in and g < 0:
                    msg = f"text in {s.name!r} reaches the side of its box: '{ln[:40]}'"; break
                for c, cb in drawn:
                    if c.shape_id == s.shape_id: continue
                    cb = [v / EMU for v in cb]
                    if min(cb[3], y + lh) - max(cb[1], y) < lh * 0.5: continue          # not beside this line
                    if cb[0] <= x0 and cb[2] >= x1: continue                           # text sits on it
                    # only where the line runs to: its end (left-aligned), its start (right-aligned), both (centred);
                    # a badge or legend key a line starts after is design, not a collision
                    d = cb[0] - x1 if (cb[0] >= x1 - 0.005 and al != "r") else \
                        (x0 - cb[2] if (cb[2] <= x0 + 0.005 and al in ("r", "ctr")) else None)
                    if d is not None and d < near_in:
                        msg = f"text in {s.name!r} reaches {c.name!r} beside it ({d:.2f} in): '{ln[:40]}'"; break
                if msg: break
                y += lh
            if msg: break
        if msg: out.append(msg)
    return out


def add_row(table, after=-1, texts=None, frame=None):
    """A native table row copied from row `after` (its height, cell formats, borders) and put below it; `texts`
    fills its cells (set_cell keeps each cell's first run format). The table frame grows by the row's height."""
    tbl = table._tbl; rows = tbl.findall(f"{{{A_NS}}}tr"); src = rows[after]
    for tc in src.findall(f"{{{A_NS}}}tc"):
        if tc.get("rowSpan") or tc.get("vMerge"): raise ValueError("row is part of a vertical merge")
    new = copy.deepcopy(src); src.addnext(new)
    if frame is not None: frame.height = frame.height + int(src.get("h", "0"))
    i = rows.index(src) + 1
    if texts is not None:
        for c, t in enumerate(texts): set_cell(table, i, c, t)
    return i


def remove_row(table, idx, frame=None):
    """Take a native table row out (no hole: the frame shrinks by its height)."""
    tbl = table._tbl; rows = tbl.findall(f"{{{A_NS}}}tr"); tr = rows[idx]
    for tc in tr.findall(f"{{{A_NS}}}tc"):
        if tc.get("rowSpan") or tc.get("vMerge"): raise ValueError("row is part of a vertical merge")
    h = int(tr.get("h", "0")); tbl.remove(tr)
    if frame is not None: frame.height = max(0, frame.height - h)


def add_column(table, after=-1, texts=None, frame=None, keep_width=True):
    """A native table column copied from column `after` and put right of it. keep_width: all columns are scaled so
    the table keeps its width; otherwise the frame grows by the column's width."""
    tbl = table._tbl; grid = tbl.find(f"{{{A_NS}}}tblGrid"); cols = grid.findall(f"{{{A_NS}}}gridCol")
    k = after % len(cols); total = sum(int(c.get("w")) for c in cols)
    for tr in tbl.findall(f"{{{A_NS}}}tr"):
        tc = tr.findall(f"{{{A_NS}}}tc")[k]
        if tc.get("gridSpan") or tc.get("hMerge"): raise ValueError("column is part of a horizontal merge")
        tc.addnext(copy.deepcopy(tc))
    cols[k].addnext(copy.deepcopy(cols[k]))
    cols = grid.findall(f"{{{A_NS}}}gridCol")
    if keep_width:
        new_total = sum(int(c.get("w")) for c in cols)
        for c in cols: c.set("w", str(int(int(c.get("w")) * total / new_total)))
    elif frame is not None: frame.width = frame.width + int(cols[k].get("w"))
    if texts is not None:
        for r, t in enumerate(texts): set_cell(table, r, k + 1, t)
    return k + 1


def remove_column(table, idx, frame=None, keep_width=True):
    """Take a native table column out; keep_width scales the others to the table's width, else the frame shrinks."""
    tbl = table._tbl; grid = tbl.find(f"{{{A_NS}}}tblGrid"); cols = grid.findall(f"{{{A_NS}}}gridCol")
    total = sum(int(c.get("w")) for c in cols); w = int(cols[idx].get("w"))
    for tr in tbl.findall(f"{{{A_NS}}}tr"):
        tc = tr.findall(f"{{{A_NS}}}tc")[idx]
        if tc.get("gridSpan") or tc.get("hMerge"): raise ValueError("column is part of a horizontal merge")
        tr.remove(tc)
    grid.remove(cols[idx]); cols = grid.findall(f"{{{A_NS}}}gridCol")
    if keep_width:
        for c in cols: c.set("w", str(int(int(c.get("w")) * total / (total - w))))
    elif frame is not None: frame.width = frame.width - w
