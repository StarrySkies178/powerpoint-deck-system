"""objstore.py: the reusable object store.

Every drawing in the template libraries is saved as editable vector XML (DrawingML), with:
  * colours remapped to house THEME ROLES (schemeClr) -> recolour by changing the theme or a role map
  * fonts set to the theme font (+mn-lt / +mn-ea) -> follows Arial/YaHei or any reference font
  * a stored bounding box -> resize to any box (vector, lossless) via a scaling group
  * pictures kept as media files -> re-linked when placed

Operations (all return a new object; the store is never modified):
  resize      place(obj, box, keep_aspect=True)
  recolour    recolour(obj, {"accent1": "accent3", ...})  or set the deck theme
  flip/rotate transform(obj, flipH, flipV, rot)
  extend      extend(obj, n)        # 4 arrows -> 5 arrows: finds the repeated element, re-spaces it
  swap shape  swap_geom(obj, "chevron", where=...)    # transmute preset shapes
  combine     several place() calls on one slide, or combine([...]) into one object
  pick        element(obj, i)       # lift one shape out of an object to reuse on its own

CLI:
  python3 objstore.py extract <deck.pptx> <deck_key> <store_dir>
  python3 objstore.py find <store_dir> <words...>
"""
import copy, gzip, hashlib, json, math, os, re, sys, zipfile
from lxml import etree

NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main",
      "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
A, P, RNS = "{%s}" % NS["a"], "{%s}" % NS["p"], "{%s}" % NS["r"]
EMU = 914400
DS = "{urn:deck-system:src}"   # private attribute on a stored colour: the exact original colour (stripped by place())
SHAPE_TAGS = {P + "sp", P + "grpSp", P + "cxnSp", P + "pic", P + "graphicFrame"}

# ------------------------------------------------------------------ colour -> house role
def _rgb(h): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def _hsl(h):
    r, g, b = [c / 255 for c in _rgb(h)]
    mx, mn = max(r, g, b), min(r, g, b); l = (mx + mn) / 2
    s = 0 if mx == mn else (mx - mn) / (1 - abs(2 * l - 1))
    return s, l

def role_map(hexes_by_use):
    """Map each source colour to a house theme slot.
    Saturated colours by usage -> accent1 (main), accent2 (secondary), accent3 (accent);
    greys by lightness -> accent5 (dark grey), accent4, accent6, bg2 (lightest); black-ish -> tx1; white -> bg1."""
    m, sat = {}, []
    for h, _n in hexes_by_use:
        s, l = _hsl(h)
        if l > 0.96: m[h] = "bg1"
        elif l < 0.13: m[h] = "tx1"
        elif s > 0.22: sat.append(h)
        elif l < 0.42: m[h] = "accent5"
        elif l < 0.62: m[h] = "accent4"
        elif l < 0.80: m[h] = "accent6"
        else: m[h] = "bg2"
    # most-used saturated -> main; then secondary; then accent; others cycle main/secondary by lightness
    for i, h in enumerate(sat):
        m[h] = ["accent1", "accent2", "accent3"][i] if i < 3 else ("accent1" if _hsl(h)[1] < 0.5 else "accent2")
    return m

def _theme_font_names(z, slide_name):
    """The slide's theme fonts {"mj-lt", "mn-lt", "mj-ea", "mn-ea"}: names (v2.111)."""
    rp = lambda part: os.path.dirname(part) + "/_rels/" + os.path.basename(part) + ".rels"
    def rel_target(part, typ):
        if not part or rp(part) not in z.namelist(): return None
        for r in etree.fromstring(z.read(rp(part))):
            if r.get("Type", "").endswith("/" + typ):
                return os.path.normpath(os.path.join(os.path.dirname(part), r.get("Target"))).replace("\\", "/")
    th = rel_target(rel_target(rel_target(slide_name, "slideLayout"), "slideMaster"), "theme")
    out = {}
    if th:
        t = etree.fromstring(z.read(th))
        for k, tag in (("mj", "majorFont"), ("mn", "minorFont")):
            f = t.find(".//a:" + tag, NS)
            if f is None: continue
            for s_ in ("latin", "ea", "cs"):
                e = f.find("a:" + s_, NS)
                if e is not None and e.get("typeface"): out[f"{k}-{s_[:2] if s_ != 'latin' else 'lt'}"] = e.get("typeface")
    return out

SYMBOL_FONTS = ("wingdings", "webdings", "symbol", "marlett", "zapf", "monotype sorts")

def _keep_font(el, kind, theme_names):
    """v2.111: fonts at extraction. A symbol font (Wingdings ticks, Symbol arrows) is kept: its characters are pictures,
    any other font draws them as boxes. Any other font becomes the theme font of the deck the object goes into, as
    before; a font the deck names itself (Tahoma, Calibri on a run) is recorded in ds:f so place(fonts="original")
    can give it back for a copy."""
    tf = (el.get("typeface") or "").strip()
    if any(k in tf.lower() for k in SYMBOL_FONTS): return
    if tf and not tf.startswith("+") and tf not in theme_names: el.set(DS + "f", tf)
    el.set("typeface", "+mn-" + kind)

_THEMES = {}
def _src_theme(obj, store_dir):
    """v2.144 (G6): the theme the object's source slide inherits {"mn-lt", "mj-lt", "tx1", ...}, from
    Objects/store/themes.json (scripts/build_store_themes.py); {} when unknown."""
    if not store_dir: return {}
    p = os.path.join(store_dir, "themes.json")
    if p not in _THEMES: _THEMES[p] = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    d = _THEMES[p].get(obj.get("deck") or "")
    if not d: return {}
    n = obj.get("slide") or 1
    return d["themes"][d["slides"][n - 1]] if 0 < n <= len(d["slides"]) else d["themes"][0]

_RPR_BEFORE_LATIN = ("ln", "noFill", "solidFill", "gradFill", "blipFill", "pattFill", "grpFill", "effectLst", "effectDag",
                     "highlight", "uLnTx", "uLn", "uFillTx", "uFill")

def original_fonts(obj, theme=None):
    """The fonts the source deck named on the object's runs (ds:f), back in place (v2.111). With theme (v2.144, G6:
    the source slide's theme, _src_theme), text the source set in its theme font ("+mn-lt", "+mj-lt", or no font
    named at all) gets that font's name, so a copy does not take the target deck's theme font."""
    obj = copy.deepcopy(obj); f = _frag(obj)
    for e in f.iter(A + "latin", A + "ea", A + "cs"):
        if e.get(DS + "f"): e.set("typeface", e.get(DS + "f"))
        elif theme and e.tag == A + "latin" and e.get("typeface") in ("+mn-lt", "+mj-lt") and theme.get(e.get("typeface")[1:]):
            e.set("typeface", theme[e.get("typeface")[1:]])
    if theme and theme.get("mn-lt"):
        for rp in list(f.iter(A + "rPr", A + "defRPr", A + "endParaRPr")):
            if rp.find("a:latin", NS) is None:
                lat = etree.Element(A + "latin"); lat.set("typeface", theme["mn-lt"])
                kids = [c for c in rp if etree.QName(c).localname in _RPR_BEFORE_LATIN]
                (kids[-1].addnext(lat) if kids else rp.insert(0, lat))
    return _store(obj, f)

def _pres_default_text(z):
    """v2.175 (C8): the deck's presentation default text style, level 1 {"sz": 1600, "b": "1"} (only what it sets):
    text that sets no size or weight anywhere takes it, so a copy must carry it into a deck with another default."""
    try: pres = etree.fromstring(z.read("ppt/presentation.xml"))
    except KeyError: return {}
    d = pres.find("p:defaultTextStyle/a:lvl1pPr/a:defRPr", NS)
    return {k: d.get(k) for k in ("sz", "b") if d is not None and d.get(k)}

def _default_text(f, dt):
    """v2.175 (C8): give runs that set no size (and, outside tables, no weight) the source deck's default text style
    dt ({"sz", "b"}), unless the text body's own list style sets it for the paragraph's level. Placeholders and charts
    are left alone (they inherit from their master and chart part)."""
    if not dt: return
    for tb in list(f.iter(P + "txBody", A + "txBody")):
        sp = tb.getparent()
        if sp.tag == P + "sp" and sp.find("p:nvSpPr/p:nvPr/p:ph", NS) is not None: continue
        in_tbl = tb.tag == A + "txBody"
        ls = tb.find("a:lstStyle", NS)
        for p_ in tb.findall("a:p", NS):
            pp = p_.find("a:pPr", NS); lvl = int(pp.get("lvl") or 0) if pp is not None else 0
            ld = ls.find("a:lvl%dpPr/a:defRPr" % (lvl + 1), NS) if ls is not None else None
            for k in ("sz", "b"):
                if k not in dt or (k == "b" and in_tbl) or (ld is not None and ld.get(k)): continue
                for rp in [r.find("a:rPr", NS) for r in p_.findall("a:r", NS) + p_.findall("a:fld", NS) + p_.findall("a:br", NS)] + [p_.find("a:endParaRPr", NS)]:
                    if rp is None and k == "sz":
                        continue
                    if rp is not None and not rp.get(k): rp.set(k, dt[k])
                for r in p_.findall("a:r", NS) + p_.findall("a:fld", NS):
                    if r.find("a:rPr", NS) is None:
                        rp = etree.Element(A + "rPr"); rp.set(k, dt[k]); r.insert(0, rp)

_FILLS = ("noFill", "solidFill", "gradFill", "blipFill", "pattFill", "grpFill")
def _text_colour_tx1(f, hx):
    """v2.144 (G6): text that names no colour inherits tx1 of the deck it lands in; give it the source's tx1."""
    for sp in f.iter(P + "sp"):
        tb = sp.find("p:txBody", NS)
        if tb is None: continue
        fr = sp.find("p:style/a:fontRef", NS)
        if fr is not None and len(fr): continue                      # the shape's style gives its text a colour
        if any(c is not None for c in (d.find("a:" + x, NS) for d in tb.iter(A + "defRPr") for x in _FILLS)): continue
        for r in tb.iter(A + "r"):
            rp = r.find("a:rPr", NS)
            if rp is None: rp = etree.Element(A + "rPr"); r.insert(0, rp)
            if any(rp.find("a:" + x, NS) is not None for x in _FILLS): continue
            sf = etree.Element(A + "solidFill"); etree.SubElement(sf, A + "srgbClr", val=hx)
            ln = rp.find("a:ln", NS)
            (ln.addnext(sf) if ln is not None else rp.insert(0, sf))

def _theme_colors(z, slide_name):
    """Resolve the slide's theme (slide -> layout -> master -> theme) to {slot: hex} incl. clrMap aliases."""
    def rel_target(part, typ):
        rp = os.path.dirname(part) + "/_rels/" + os.path.basename(part) + ".rels"
        if rp not in z.namelist(): return None
        for r in etree.fromstring(z.read(rp)):
            if r.get("Type", "").endswith("/" + typ):
                return os.path.normpath(os.path.join(os.path.dirname(part), r.get("Target"))).replace("\\", "/")
    lay = rel_target(slide_name, "slideLayout"); mas = rel_target(lay, "slideMaster") if lay else None
    th = rel_target(mas, "theme") if mas else None
    cols = {}
    if th:
        t = etree.fromstring(z.read(th))
        cs = t.find(".//a:clrScheme", NS)
        if cs is not None:
            for el in cs:
                tag = etree.QName(el).localname; c = el[0]
                cols[tag] = c.get("val") if etree.QName(c).localname == "srgbClr" else (c.get("lastClr") or ("000000" if tag == "dk1" else "FFFFFF"))
    cmap = {"tx1": "dk1", "bg1": "lt1", "tx2": "dk2", "bg2": "lt2"}
    if mas:
        cm = etree.fromstring(z.read(mas)).find(".//p:clrMap", NS)
        if cm is not None: cmap = {k: cm.get(k) for k in ("tx1", "bg1", "tx2", "bg2")}
    for k, v in cmap.items():
        if v in cols: cols[k] = cols[v]
    return {k: v.upper() for k, v in cols.items() if v}

# ------------------------------------------------------------------ geometry helpers
def _xfrm(el):
    """(x, y, w, h) of a top-level shape in EMU, or None."""
    tag = etree.QName(el).localname
    if tag == "grpSp": x = el.find("p:grpSpPr/a:xfrm", NS)
    elif tag == "graphicFrame": x = el.find("p:xfrm", NS)
    else: x = el.find("./*/a:xfrm", NS)
    if x is None: return None
    off, ext = x.find("a:off", NS), x.find("a:ext", NS)
    if off is None or ext is None: return None
    return [int(off.get("x")), int(off.get("y")), int(ext.get("cx")), int(ext.get("cy"))]

def _set_xfrm(el, x, y, w, h):
    tag = etree.QName(el).localname
    xf = el.find("p:grpSpPr/a:xfrm", NS) if tag == "grpSp" else (el.find("p:xfrm", NS) if tag == "graphicFrame" else el.find("./*/a:xfrm", NS))
    off, ext = xf.find("a:off", NS), xf.find("a:ext", NS)
    if tag == "grpSp":  # keep children mapping: scale chExt/chOff stay, only frame moves
        pass
    off.set("x", str(int(x))); off.set("y", str(int(y))); ext.set("cx", str(max(1, int(w)))); ext.set("cy", str(max(1, int(h))))

def _text(el): return " ".join(t.text or "" for t in el.iter(A + "t")).strip()

# ------------------------------------------------------------------ EXTRACT
FILLER = re.compile(r"^(text( \d+)?|header|heading|headline|title( text)?|sub-?title|label( ?\d+)?|xx+|x+%?|\.\.\.|…|<[^>]{1,40}>|\?<[^>]+>|"
    r"type text here.*|or here|level \d text|text level \d|insert .*|lorem ipsum.*|this is (dummy|a level).*|placeholder.*|name( surname)?|"
    r"arrow \d+|step \d+|phase \d+|option \d+|factor( \d+)?|item( \d+)?|category( \d+)?|series( \d+)?|measure( \d+)?|"
    r"box title|heading \d|point \d|chart title|axis title|legend|value|text text text|\[insert your text\]|txt|文本|标题)$", re.I)
INSTRUCTION = re.compile(r"(subtitle runs here|^tip[:!]|right-click|use this slide|click (here|on)|"
    r"insert appropriate|member firms|place notes|subtitle is \d+ ?point|this is an example of a tombstone|check language settings|"
    r"assign .*template|use .*template|copy and paste|keep source formatting|all phrases can be replaced|n\.b\.|"
    r"last modified|<company name>|<message>|<footnote>|unit of measure|^\* ?\t?footnote|^source:? *source$|^source$)", re.I)

# v2.163 (copy fix 4): "chart title goes here" and "graphic title goes here" left the list too: they title a chart or
# a graphic on the slide (Deloitte 78, 161) and stay as text a copy shows and set_texts(fixed=) can change
# v2.141 (G3): "<title>" left the list: inside a slide it is a column or box header to fill in (mono 27, 93, 97 ...);
# the deck's own repeated "<TITLE>" box is frame (_frame_keys) and still leaves the content that way

def _frame_keys(z, order):
    """Elements repeated on >=40% of a deck's slides (logos, 'Last Modified', company-name boxes) = frame, not content."""
    cnt = {}
    for sname in order:
        tree = etree.fromstring(z.read(sname)).find(".//p:cSld/p:spTree", NS)
        seen = set()
        for el in tree:
            if el.tag not in SHAPE_TAGS: continue
            bb = _xfrm(el)
            if not bb: continue
            k = (etree.QName(el).localname, _text(el)[:30], round(bb[0] / 50000), round(bb[1] / 50000), round(bb[2] / 50000))
            seen.add(k)
        for k in seen: cnt[k] = cnt.get(k, 0) + 1
    n = len(order)
    return {k for k, c in cnt.items() if n >= 5 and c >= 0.4 * n}

def _clean_text(el):
    """Filler text -> empty fillable SLOT (hint kept in the shape name); returns 'drop' for instruction boxes."""
    t = _text(el)
    if not t: return None
    if INSTRUCTION.search(t) and etree.QName(el).localname == "sp" and _filled(el):
        # v2.110: a filled box (a banner, a callout) is part of the drawing even when its words are a note to the
        # template's user: the shape stays and its text becomes a fillable slot, the note kept in the shape's name
        for x in el.iter(A + "t"): x.text = ""
        c = el.find("p:nvSpPr/p:cNvPr", NS); c.set("name", "Slot: " + t[:40]); c.set("descr", "slot")
        return 1
    if INSTRUCTION.search(t) and (etree.QName(el).localname == "sp" or len(t) > 60): return "drop"
    nslots = 0
    shapes = [el] if etree.QName(el).localname == "sp" else list(el.iter(P + "sp")) + list(el.iter(P + "graphicFrame"))
    for sp in shapes:
        if etree.QName(sp).localname == "sp" and INSTRUCTION.search(_text(sp)) and not _filled(sp):
            sp.getparent().remove(sp); continue
        hint = _text(sp); n_here = 0
        for tb in list(sp.iter(P + "txBody")) + list(sp.iter(A + "txBody")):
            for para in tb.findall("a:p", NS):
                pt = "".join(x.text or "" for x in para.iter(A + "t")).strip()
                if pt and FILLER.match(pt):
                    ts = list(para.iter(A + "t")); ts[0].text = ""
                    for x in ts[1:]: x.text = ""
                    n_here += 1
        if n_here and etree.QName(sp).localname == "sp":
            c = sp.find("p:nvSpPr/p:cNvPr", NS); c.set("name", "Slot: " + hint[:40]); c.set("descr", "slot")
        nslots += n_here
    return nslots

NOT_CONTENT_PH = ("title", "ctrTitle", "subTitle", "dt", "ftr", "sldNum", "hdr")

def _ph_as_shape(z, sname, el):
    """v2.184 (C9): a body (or content) placeholder holding the slide's own text, as a plain shape with everything it
    inherits written on it: box, geometry, fill and outline, body properties, and the list style (the master's body
    style, then the master's and the layout's placeholder, then its own). None when it cannot be resolved."""
    rp = lambda part: os.path.dirname(part) + "/_rels/" + os.path.basename(part) + ".rels"
    def rel(part, typ):
        if not part or rp(part) not in z.namelist(): return None
        for x in etree.fromstring(z.read(rp(part))):
            if x.get("Type", "").endswith("/" + typ): return os.path.normpath(os.path.join(os.path.dirname(part), x.get("Target"))).replace("\\", "/")
    lay = rel(sname, "slideLayout"); mas = rel(lay, "slideMaster")
    lroot = etree.fromstring(z.read(lay)) if lay else None; mroot = etree.fromstring(z.read(mas)) if mas else None
    ph = el.find(".//p:nvPr/p:ph", NS); typ = ph.get("type") or "obj"; idx = ph.get("idx")
    def find(root, by_idx):
        if root is None: return None
        for c in root.find(".//p:cSld/p:spTree", NS):
            q = c.find(".//p:nvPr/p:ph", NS)
            if q is None: continue
            if by_idx and idx is not None and q.get("idx") == idx: return c
            if not by_idx and (q.get("type") or "obj") in ((typ,) if typ not in ("obj", "body") else ("obj", "body")): return c
        return None
    lsrc = find(lroot, True)
    if lsrc is None: lsrc = find(lroot, False)
    srcs = [x for x in (lsrc, find(mroot, False)) if x is not None]
    e = copy.deepcopy(el); sp = e.find("p:spPr", NS)
    if sp is None: sp = etree.SubElement(e, P + "spPr")
    def first(path):
        return next((x.find(path, NS) for x in srcs if x.find(path, NS) is not None), None)
    if sp.find("a:xfrm", NS) is None:
        xf = first("p:spPr/a:xfrm")
        if xf is None: return None
        sp.insert(0, copy.deepcopy(xf))
    if sp.find("a:prstGeom", NS) is None and sp.find("a:custGeom", NS) is None:
        g = first("p:spPr/a:prstGeom")
        if g is None: g = first("p:spPr/a:custGeom")
        if g is None: g = etree.Element(A + "prstGeom", prst="rect"); etree.SubElement(g, A + "avLst")
        sp.find("a:xfrm", NS).addnext(copy.deepcopy(g))
    fills = ("noFill", "solidFill", "gradFill", "blipFill", "pattFill", "grpFill")
    if not any(sp.find("a:" + t, NS) is not None for t in fills):
        for x in srcs:
            fl = next((c for c in x.find("p:spPr", NS) if etree.QName(c).localname in fills), None) if x.find("p:spPr", NS) is not None else None
            if fl is not None:
                ln_ = sp.find("a:ln", NS)
                (ln_.addprevious(copy.deepcopy(fl)) if ln_ is not None else sp.append(copy.deepcopy(fl))); break
    if sp.find("a:ln", NS) is None:
        ln_ = first("p:spPr/a:ln")
        if ln_ is not None: sp.append(copy.deepcopy(ln_))
    if e.find("p:style", NS) is None:
        st = first("p:style")
        if st is not None: sp.addnext(copy.deepcopy(st))
    tb = e.find("p:txBody", NS)
    if tb is not None:
        ls = None
        if mroot is not None and typ in ("obj", "body"):
            bs = mroot.find("p:txStyles/p:bodyStyle", NS)
            if bs is not None: ls = _merge_lststyle(None, bs); ls.tag = A + "lstStyle"
        for x in reversed(srcs):
            l_ = x.find("p:txBody/a:lstStyle", NS)
            if l_ is not None: ls = _merge_lststyle(ls, l_)
        own = tb.find("a:lstStyle", NS)
        if own is not None: ls = _merge_lststyle(ls, own); tb.remove(own)
        if ls is not None:
            for k in [c for c in ls if not etree.QName(c).localname.startswith("lvl")]: ls.remove(k)
            tb.find("a:bodyPr", NS).addnext(ls) if tb.find("a:bodyPr", NS) is not None else tb.insert(0, ls)
        bp = tb.find("a:bodyPr", NS)
        for x in reversed(srcs):
            b2 = x.find("p:txBody/a:bodyPr", NS)
            if b2 is None or bp is None: continue
            for k_, v in b2.attrib.items():
                if k_ not in bp.attrib: bp.set(k_, v)
            for c in b2:
                if bp.find(c.tag.replace(A, "a:"), NS) is None and not any(etree.QName(y).localname.endswith("Fit") for y in bp): bp.append(copy.deepcopy(c))
    e.find(".//p:nvPr", NS).remove(e.find(".//p:nvPr/p:ph", NS))
    return e

def extract(deck_path, deck_key, store_dir, slide_meta=None):
    z = zipfile.ZipFile(deck_path)
    pres = etree.fromstring(z.read("ppt/presentation.xml"))
    sz = pres.find("p:sldSz", NS); SW, SH = int(sz.get("cx")), int(sz.get("cy"))
    rels = etree.fromstring(z.read("ppt/_rels/presentation.xml.rels"))
    rid2t = {r.get("Id"): r.get("Target") for r in rels}
    order = ["ppt/" + rid2t[s.get(RNS + "id")] for s in pres.find("p:sldIdLst", NS)]
    os.makedirs(os.path.join(store_dir, "media"), exist_ok=True)
    frame = _frame_keys(z, order)
    out = []
    for si, sname in enumerate(order, 1):
        root = etree.fromstring(z.read(sname)); tree = root.find(".//p:cSld/p:spTree", NS)
        srels = {}
        rp = os.path.dirname(sname) + "/_rels/" + os.path.basename(sname) + ".rels"
        if rp in z.namelist():
            for r in etree.fromstring(z.read(rp)):
                srels[r.get("Id")] = (r.get("Type").split("/")[-1], os.path.normpath(os.path.join(os.path.dirname(sname), r.get("Target"))).replace("\\", "/"), r.get("TargetMode"))
        theme = _theme_colors(z, sname)
        keep, charts = [], {}
        # v2.184 (C9): body placeholders holding the slide's own text are kept, as plain shapes, after the other parts
        # (so the parts keep their numbers)
        late = []
        for el in tree:
            q = el.find("p:nvSpPr/p:nvPr/p:ph", NS) if el.tag == P + "sp" else None
            if q is not None and q.get("type") not in NOT_CONTENT_PH and _text(el).strip():
                c = _ph_as_shape(z, sname, el)
                if c is not None: late.append(c)
        for el in list(tree) + late:
            if el.tag not in SHAPE_TAGS: continue
            if el.find(".//p:nvPr/p:ph", NS) is not None and etree.QName(el).localname != "grpSp": continue  # title/footer placeholders
            bb0 = _xfrm(el)
            if bb0 and (etree.QName(el).localname, _text(el)[:30], round(bb0[0] / 50000), round(bb0[1] / 50000), round(bb0[2] / 50000)) in frame: continue
            if etree.QName(el).localname == "graphicFrame":
                cref = el.find(".//{http://schemas.openxmlformats.org/drawingml/2006/chart}chart", NS)
                ole = el.find(".//p:oleObj", NS)
                if cref is not None and cref.get(RNS + "id") in srels:      # native chart: keep, editable
                    charts[cref.get(RNS + "id")] = srels[cref.get(RNS + "id")][1]
                elif ole is not None:                                         # think-cell / MS Graph: keep preview image
                    pic = ole.find("p:pic", NS)
                    if pic is None: continue
                    pic = copy.deepcopy(pic); xf = el.find("p:xfrm", NS)
                    sp = pic.find("p:spPr", NS); old = sp.find("a:xfrm", NS)
                    if old is not None: sp.remove(old)
                    nx = etree.SubElement(sp, A + "xfrm"); sp.insert(0, nx)
                    for c in xf: nx.append(copy.deepcopy(c))
                    el = pic
                elif el.find(".//a:tbl", NS) is None: continue
            bb = _xfrm(el)
            # a straight line or divider has zero width or zero height (PDF imports draw them so): keep it; only a shape
            # with no size at all is dropped
            if bb is None or bb[2] < 0 or bb[3] < 0 or (bb[2] == 0 and bb[3] == 0): continue
            x, y, w, h = bb
            if y > SH * 0.91: continue                                                      # footer zone
            if y + h < SH * 0.17 and etree.QName(el).localname == "sp" and _text(el) and w > SW * 0.3: continue  # title-like text box
            keep.append(el)
        if not keep: continue
        # media + charts
        media, ok, chart_parts = {}, True, {}
        CH = "{http://schemas.openxmlformats.org/drawingml/2006/chart}chart"
        for el in keep:
            for b in el.iter(A + "blip"):
                rid = b.get(RNS + "embed") or b.get(RNS + "link")
                if rid not in srels or srels[rid][2] == "External": ok = False; continue
                data = z.read(srels[rid][1]); ext = os.path.splitext(srels[rid][1])[1].lower()
                hname = hashlib.sha1(data).hexdigest()[:16] + ext
                fp = os.path.join(store_dir, "media", hname)
                if not os.path.exists(fp): open(fp, "wb").write(data)
                media[rid] = hname
            for cr in el.iter(CH):
                rid = cr.get(RNS + "id")
                if rid in charts:
                    cname = charts[rid]; key = f"chart{len(chart_parts) + 1}"
                    part = {"xml": z.read(cname).decode("utf-8"), "rels": []}
                    rp = os.path.dirname(cname) + "/_rels/" + os.path.basename(cname) + ".rels"
                    if rp in z.namelist():
                        for r in etree.fromstring(z.read(rp)):
                            if r.get("TargetMode") == "External": continue
                            tgt = os.path.normpath(os.path.join(os.path.dirname(cname), r.get("Target"))).replace("\\", "/")
                            if tgt in z.namelist():
                                import base64
                                part["rels"].append({"id": r.get("Id"), "type": r.get("Type"), "ext": os.path.splitext(tgt)[1],
                                                     "data": base64.b64encode(z.read(tgt)).decode()})
                    chart_parts[key] = part; media[rid] = "CHART:" + key
        frag = etree.Element(P + "spTree", nsmap={"a": NS["a"], "p": NS["p"], "r": NS["r"], "ds": DS[1:-1]})
        for el in keep: frag.append(copy.deepcopy(el))
        for e in frag.iter():
            for att in list(e.attrib):
                if att.startswith(RNS):
                    v = e.get(att)
                    if v in media: e.set(att, media[v] if media[v].startswith("CHART:") else "MEDIA:" + media[v])
                    else: del e.attrib[att]
            if e.tag == A + "hlinkClick": e.getparent().remove(e)
        # filler text -> slots; instruction boxes dropped
        slots = 0
        for el in list(frag):
            r = _clean_text(el)
            if r == "drop": frag.remove(el)
            elif r: slots += r
        if not len(frag): continue
        # colours: resolve scheme refs to hex, count, remap to house roles
        use = {}
        for c in list(frag.iter(A + "schemeClr")):
            v = c.get("val")
            if v == "phClr": continue
            hx = theme.get(v) or theme.get({"tx1": "dk1", "bg1": "lt1", "tx2": "dk2", "bg2": "lt2"}.get(v, v))
            if not hx: continue
            c.tag = A + "srgbClr"; c.set("val", hx)
        for c in frag.iter(A + "srgbClr"):
            use[c.get("val").upper()] = use.get(c.get("val").upper(), 0) + 1
        for c in frag.iter(A + "sysClr"):
            c.tag = A + "srgbClr"; v = (c.get("lastClr") or "000000").upper()
            for k in list(c.attrib): del c.attrib[k]
            c.set("val", v); use[v] = use.get(v, 0) + 1
        chart_trees = {}
        for k, part in chart_parts.items():
            ct = etree.fromstring(part["xml"].encode("utf-8"))
            for c in ct.iter(A + "srgbClr"): use[c.get("val").upper()] = use.get(c.get("val").upper(), 0) + 1
            for c in list(ct.iter(A + "schemeClr")):
                hx = theme.get(c.get("val"))
                if hx: c.tag = A + "srgbClr"; c.set("val", hx); use[hx] = use.get(hx, 0) + 1
            chart_trees[k] = ct
        rm = role_map(sorted(use.items(), key=lambda kv: -kv[1]))
        role_src = {}                                   # slot -> the original colour it stands for (most used first)
        for hx, _n in sorted(use.items(), key=lambda kv: -kv[1]):
            if rm.get(hx) and rm[hx] not in role_src: role_src[rm[hx]] = hx
        for k, ct in chart_trees.items():
            for c in list(ct.iter(A + "srgbClr")):
                role = rm.get(c.get("val").upper())
                if role: c.set(DS + "c", c.get("val").upper()); c.tag = A + "schemeClr"; c.set("val", role)
            for t in ct.iter(A + "latin"): t.set("typeface", "+mn-lt")
            chart_parts[k]["xml"] = etree.tostring(ct, encoding="unicode")
        for c in list(frag.iter(A + "srgbClr")):
            role = rm.get(c.get("val").upper())
            if role: c.set(DS + "c", c.get("val").upper()); c.tag = A + "schemeClr"; c.set("val", role)
        # fonts -> theme fonts, except the fonts the deck names itself (v2.111)
        tfn = set(_theme_font_names(z, sname).values())
        for t in frag.iter(A + "latin"): _keep_font(t, "lt", tfn)
        for t in frag.iter(A + "ea"): _keep_font(t, "ea", tfn)
        for t in frag.iter(A + "cs"): _keep_font(t, "cs", tfn)
        bbs = [_xfrm(el) for el in frag]
        X0 = min(b[0] for b in bbs); Y0 = min(b[1] for b in bbs)
        X1 = max(b[0] + b[2] for b in bbs); Y1 = max(b[1] + b[3] for b in bbs)
        meta = (slide_meta or {}).get(si, {})
        obj = dict(id=f"{deck_key}-{si:03d}", deck=deck_key, slide=si, pattern=meta.get("pattern", ""),
                   title=meta.get("title", ""), note=meta.get("note", ""), bbox=[X0, Y0, X1 - X0, Y1 - Y0], src_slide=[SW, SH],
                   n_shapes=len(frag), text=" | ".join(filter(None, (_text(el)[:40] for el in frag)))[:200],
                   roles_used=sorted(set(rm.values())), media=sorted(set(v for v in media.values() if not v.startswith("CHART:"))), complete=ok,
                   slots=slots, charts=chart_parts, role_src=role_src,
                   xml=etree.tostring(frag, encoding="unicode"))
        out.append(obj)
    with gzip.open(os.path.join(store_dir, f"{deck_key}.jsonl.gz"), "wt", encoding="utf-8") as f:
        for o in out: f.write(json.dumps(o, ensure_ascii=False) + "\n")
    return out

# ------------------------------------------------------------------ LOAD / FIND
_CACHE = {}
def load_deck(store_dir, deck):
    k = (store_dir, deck)
    if k not in _CACHE:
        with gzip.open(os.path.join(store_dir, f"{deck}.jsonl.gz"), "rt", encoding="utf-8") as f:
            _CACHE[k] = {o["id"]: o for o in map(json.loads, f)}
    return _CACHE[k]
def get(store_dir, oid): return copy.deepcopy(load_deck(store_dir, oid.rsplit("-", 1)[0])[oid])
def find(store_dir, words, limit=20, include_needs_redraw=False):
    """v2.254: pages quarantined as needs_redraw (scripts/scan_rebuilt.py: still the automatic OCR rebuild) are left
    out unless asked for; redraw such a page natively from its original first."""
    idx = json.load(open(os.path.join(store_dir, "index.json")))
    if not include_needs_redraw: idx = [o for o in idx if not o.get("needs_redraw")]
    ws = [w.lower() for w in words]
    hits = [o for o in idx if all(w in (o["pattern"] + " " + o["title"] + " " + o["note"] + " " + o["text"]).lower() for w in ws)]
    return hits[:limit]

def _frag(obj): return etree.fromstring(obj["xml"])

FRAME_PH = ("ftr", "sldNum", "dt")

def _merge_lststyle(base, over):
    """v2.174 (C7): a list style with `over`'s levels laid over `base`'s: attributes of each level's pPr and of its
    defRPr are merged (over wins), other children of a level are replaced by tag. `base` may be None."""
    out = copy.deepcopy(base) if base is not None else etree.Element(A + "lstStyle")
    for lv in over:
        cur = out.find(lv.tag.replace(A, "a:"), NS)
        if cur is None: out.append(copy.deepcopy(lv)); continue
        cur.attrib.update(lv.attrib)
        for ch in lv:
            old = cur.find(ch.tag.replace(A, "a:"), NS)
            if ch.tag == A + "defRPr" and old is not None:
                old.attrib.update(ch.attrib)
                for g in ch:
                    o_ = old.find(g.tag.replace(A, "a:"), NS)
                    if o_ is not None: old.replace(o_, copy.deepcopy(g))
                    else: old.append(copy.deepcopy(g))
            elif old is not None: cur.replace(old, copy.deepcopy(ch))
            else: cur.append(copy.deepcopy(ch))
        _schema_order(cur, _PPR_ORDER)
        d_ = cur.find("a:defRPr", NS)
        if d_ is not None: _schema_order(d_, _RPR_ORDER)
    return out

_PPR_ORDER = ["lnSpc", "spcBef", "spcAft", "buClrTx", "buClr", "buSzTx", "buSzPct", "buSzPts", "buFontTx", "buFont",
              "buNone", "buAutoNum", "buChar", "buBlip", "tabLst", "defRPr", "extLst"]
_RPR_ORDER = ["ln", "noFill", "solidFill", "gradFill", "blipFill", "pattFill", "grpFill", "effectLst", "effectDag",
              "highlight", "uLnTx", "uLn", "uFillTx", "uFill", "latin", "ea", "cs", "sym", "hlinkClick", "hlinkMouseOver",
              "rtl", "extLst"]

def _schema_order(el, order):
    kids = list(el)
    kids.sort(key=lambda c: order.index(etree.QName(c).localname) if etree.QName(c).localname in order else len(order))
    for c in kids: el.remove(c)
    for c in kids: el.append(c)

def frame_object(deck_path, slide_no, deck_key="deck"):
    """v2.112: the slide's FRAME from its source deck, as an object to place at (0, 0, slide width, slide height):
    the master's and layout's own shapes (logo pictures, rules, footer texts; none when the slide or layout hides
    master shapes), the slide's elements the extraction leaves out as frame (repeated on 40% of the deck's slides),
    and the slide's footer, date and page-number placeholders with text, turned into plain text boxes in their
    master's format. Colours and fonts are the source deck's own (theme references resolved). Pictures are read from
    deck_path when placed (obj["media_src"]); nothing is written to the store. Title and body placeholders are not
    frame: the slide's title comes from the build's own frame."""
    z = zipfile.ZipFile(deck_path)
    pres = etree.fromstring(z.read("ppt/presentation.xml")); sz = pres.find("p:sldSz", NS); SW, SH = int(sz.get("cx")), int(sz.get("cy"))
    rid2t = {r.get("Id"): r.get("Target") for r in etree.fromstring(z.read("ppt/_rels/presentation.xml.rels"))}
    order = ["ppt/" + rid2t[x.get(RNS + "id")] for x in pres.find("p:sldIdLst", NS)]
    sname = order[slide_no - 1]
    def rels_of(part):
        rp = os.path.dirname(part) + "/_rels/" + os.path.basename(part) + ".rels"; out = {}
        if rp in z.namelist():
            for r in etree.fromstring(z.read(rp)):
                out[r.get("Id")] = (r.get("Type").split("/")[-1], os.path.normpath(os.path.join(os.path.dirname(part), r.get("Target"))).replace("\\", "/"), r.get("TargetMode"))
        return out
    srels = rels_of(sname); lay = next((t for ty, t, _ in srels.values() if ty == "slideLayout"), None)
    lrels = rels_of(lay) if lay else {}; mas = next((t for ty, t, _ in lrels.values() if ty == "slideMaster"), None)
    mrels = rels_of(mas) if mas else {}
    sroot = etree.fromstring(z.read(sname)); lroot = etree.fromstring(z.read(lay)) if lay else None; mroot = etree.fromstring(z.read(mas)) if mas else None
    show = lambda r: r is None or r.get("showMasterSp") != "0"
    picked = []                                          # (element, part, rels)
    def own(root, part, rels):
        for el in root.find(".//p:cSld/p:spTree", NS):
            if el.tag in SHAPE_TAGS and el.find(".//p:nvPr/p:ph", NS) is None: picked.append((copy.deepcopy(el), part, rels))
    if mroot is not None and show(sroot) and show(lroot): own(mroot, mas, mrels)
    if lroot is not None and show(sroot): own(lroot, lay, lrels)
    frame = _frame_keys(z, order)
    def ph_srcs(typ):   # v2.115: the layout's placeholder, then the master's: each property from the first that has it
        out = []
        for root in (lroot, mroot):
            if root is None: continue
            for el in root.find(".//p:cSld/p:spTree", NS):
                ph = el.find(".//p:nvPr/p:ph", NS)
                if ph is not None and ph.get("type") == typ: out.append(el); break
        return out
    for el in sroot.find(".//p:cSld/p:spTree", NS):
        if el.tag not in SHAPE_TAGS: continue
        ph = el.find(".//p:nvPr/p:ph", NS)
        if ph is not None:
            if ph.get("type") not in FRAME_PH or not _text(el): continue
            e = copy.deepcopy(el); srcs = ph_srcs(ph.get("type"))
            first = lambda path: next((x.find(path, NS) for x in srcs if x.find(path, NS) is not None and
                                       (len(x.find(path, NS)) or len(x.find(path, NS).attrib))), None)
            sp = e.find("p:spPr", NS)
            if sp.find("a:xfrm", NS) is None and first("p:spPr/a:xfrm") is not None:
                sp.insert(0, copy.deepcopy(first("p:spPr/a:xfrm")))
            if sp.find("a:prstGeom", NS) is None and sp.find("a:custGeom", NS) is None:   # a shape with geometry (lint, renderers)
                g = etree.SubElement(sp, A + "prstGeom"); g.set("prst", "rect"); etree.SubElement(g, A + "avLst")
                xf = sp.find("a:xfrm", NS)
                if xf is not None: xf.addnext(g)
            tb = e.find("p:txBody", NS)
            # v2.174 (C7): the list style is merged level by level, the layout's over the master's: a layout whose
            # lstStyle holds only an empty <lvl1pPr><defRPr/></lvl1pPr> no longer hides the master's size, alignment
            # and weight (QPT 125's footer texts came out at 18 pt, left, not bold)
            ls = None
            for x in reversed(srcs):
                l_ = x.find("p:txBody/a:lstStyle", NS)
                if l_ is not None: ls = _merge_lststyle(ls, l_)
            if ls is not None and tb is not None:
                old = tb.find("a:lstStyle", NS)
                if old is None or not len(old):
                    if old is not None: tb.remove(old)
                    tb.insert(1, copy.deepcopy(ls))
            bp = first("p:txBody/a:bodyPr")
            if bp is not None and tb is not None and tb.find("a:bodyPr", NS) is not None and not len(tb.find("a:bodyPr", NS).attrib):
                tb.replace(tb.find("a:bodyPr", NS), copy.deepcopy(bp))
            e.find(".//p:nvPr", NS).remove(e.find(".//p:nvPr/p:ph", NS))
            picked.append((e, sname, srels)); continue
        bb = _xfrm(el)
        if bb and ((etree.QName(el).localname, _text(el)[:30], round(bb[0] / 50000), round(bb[1] / 50000), round(bb[2] / 50000)) in frame
                   or bb[1] > SH * 0.91):                  # repeated frame elements, and the footer zone extraction leaves out
            picked.append((copy.deepcopy(el), sname, srels))
    for el, _p, _r in picked:                             # fields become the text they showed on this slide
        for f_ in list(el.iter(A + "fld")):
            slidenum = (f_.get("type") or "") == "slidenum"; f_.tag = A + "r"; f_.attrib.clear()
            for c in list(f_):
                if c.tag not in (A + "rPr", A + "t"): f_.remove(c)
            if f_.find("a:t", NS) is None: etree.SubElement(f_, A + "t")
            if slidenum: f_.find("a:t", NS).text = str(slide_no)
    frag = etree.Element(P + "spTree", nsmap={"a": NS["a"], "p": NS["p"], "r": NS["r"], "ds": DS[1:-1]})
    media, media_src = {}, {}
    theme = _theme_colors(z, sname); fonts = _theme_font_names(z, sname)
    for el, part, rels in picked:
        for e in el.iter():
            for att in list(e.attrib):
                if not att.startswith(RNS): continue
                rid = e.get(att)
                if rid in rels and rels[rid][2] != "External" and rels[rid][1] in z.namelist() and e.tag == A + "blip":
                    data = z.read(rels[rid][1]); h = hashlib.sha1(data).hexdigest()[:16] + os.path.splitext(rels[rid][1])[1].lower()
                    media_src[h] = (deck_path, rels[rid][1]); e.set(att, "MEDIA:" + h)
                else: del e.attrib[att]
            if e.tag == A + "hlinkClick": e.getparent().remove(e)
        frag.append(el)
    for c in list(frag.iter(A + "schemeClr")):
        v = c.get("val"); hx = theme.get(v) or theme.get({"tx1": "dk1", "bg1": "lt1", "tx2": "dk2", "bg2": "lt2"}.get(v, v))
        if hx: c.tag = A + "srgbClr"; c.set("val", hx)
    for t in frag.iter(A + "latin", A + "ea", A + "cs"):
        tf = t.get("typeface") or ""
        if tf.startswith("+"):
            k = tf[1:3] + "-" + ("lt" if tf.endswith("lt") else tf[-2:])
            if fonts.get(k): t.set("typeface", fonts[k])
    for rp in list(frag.iter(A + "rPr", A + "defRPr", A + "endParaRPr")):   # runs that name no font take the deck's
        if rp.find("a:latin", NS) is None and fonts.get("mn-lt"):
            lat = etree.Element(A + "latin"); lat.set("typeface", fonts["mn-lt"])
            kids = [c for c in rp if etree.QName(c).localname in ("ln", "noFill", "solidFill", "gradFill", "blipFill", "pattFill", "grpFill", "effectLst", "effectDag", "highlight", "uLnTx", "uLn", "uFillTx", "uFill")]
            (kids[-1].addnext(lat) if kids else rp.insert(0, lat))
    _default_text(frag, _pres_default_text(z))           # v2.175 (C8): the deck's default text size and weight
    if not len(frag): raise ValueError(f"slide {slide_no} of {os.path.basename(deck_path)} has no frame")
    return dict(id=f"{deck_key}-{slide_no:03d}-frame", deck=deck_key, slide=slide_no, pattern="frame", title="frame", note="",
                bbox=[0, 0, SW, SH], src_slide=[SW, SH], n_shapes=len(frag), text=" | ".join(filter(None, (_text(e)[:40] for e in frag)))[:200],
                roles_used=[], media=sorted(media_src), media_src=media_src, complete=True, slots=0, charts={}, role_src={},
                xml=etree.tostring(frag, encoding="unicode"))
def _store(obj, frag):
    obj["xml"] = etree.tostring(frag, encoding="unicode")
    if obj.get("pattern") == "frame" and obj.get("src_slide") and len(frag) == obj.get("n_shapes"):   # not element()
        # v2.143 (G7): a deck's frame keeps the slide's box after an edit (set_texts, recolour ...), so it is placed
        # at (0, 0, slide width, slide height) as before; re-measured, its box shrank to its shapes and that placing
        # stretched it (footer at mid-slide)
        obj["bbox"] = [0, 0] + list(obj["src_slide"]); return obj
    bbs = [_xfrm(el) for el in frag if _xfrm(el)]
    X0 = min(b[0] for b in bbs); Y0 = min(b[1] for b in bbs)
    obj["bbox"] = [X0, Y0, max(b[0] + b[2] for b in bbs) - X0, max(b[1] + b[3] for b in bbs) - Y0]
    return obj

# ------------------------------------------------------------------ OPERATIONS
def _original_line_widths(obj, theme):
    """v2.162 (copy fix 3), for a copy: (1) chart series lines that name no width take it from the deck's theme
    (line style 2, as a chart of style 2 does), so a Deloitte line chart keeps its 2 pt lines in a deck whose theme
    says 1 pt; (2) the hairlines a vectorised chart got from its preview (a cosmetic pen, about 0.09 pt) become
    0.75 pt, as the preview draws them."""
    obj = copy.deepcopy(obj); C_ = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
    lw = (theme or {}).get("lines") or []
    if len(lw) >= 2 and lw[1]:
        for part in (obj.get("charts") or {}).values():
            ct = etree.fromstring(part["xml"].encode("utf-8")); changed = False
            for kind in ("lineChart", "scatterChart", "radarChart", "stockChart"):
                for ser in ct.iter(C_ + kind):
                    for sp in ser.iter(C_ + "ser"):
                        ln = sp.find(C_ + "spPr/" + A + "ln")
                        if ln is not None and not ln.get("w") and ln.find(A + "noFill") is None: ln.set("w", str(lw[1])); changed = True
            if changed: part["xml"] = etree.tostring(ct, encoding="unicode")
    if obj.get("vector_of") and "OLE" in (obj.get("vector_of") or ""):
        f = _frag(obj)
        for ln in f.iter(A + "ln"):
            if ln.get("w") and 0 < int(ln.get("w")) < 3175 and ln.find(A + "noFill") is None: ln.set("w", "9525")
        obj = _store(obj, f)
    return obj

def original_colours(obj, theme=None):
    """Put back the colours the object had in its source slide (needs role_src, saved since 2026-11-23).
    Use when the user names that exact reference slide; otherwise objects follow the deck theme.
    theme (v2.144, G6): the source slide's theme; text that names no colour gets the source's tx1."""
    src = obj.get("role_src") or {}
    obj = copy.deepcopy(obj)
    def fix(tree):   # each colour's own original (kept per colour since v2.85), else the slot's most used original
        for c in list(tree.iter(A + "schemeClr")):
            hx = c.get(DS + "c") or src.get(c.get("val"))
            if hx: c.tag = A + "srgbClr"; c.set("val", hx)
            c.attrib.pop(DS + "c", None)
    f = _frag(obj); fix(f)
    if theme and theme.get("tx1"): _text_colour_tx1(f, theme["tx1"])
    for k, part in obj.get("charts", {}).items():
        ct = etree.fromstring(part["xml"].encode("utf-8")); fix(ct); part["xml"] = etree.tostring(ct, encoding="unicode")
    return _store(obj, f)

def recolour(obj, mapping):
    """mapping: {'accent1': 'accent3', ...} role->role, or role->'#RRGGBB' for a fixed colour."""
    obj = copy.deepcopy(obj); f = _frag(obj)
    for c in f.iter(A + "schemeClr"):
        v = mapping.get(c.get("val"))
        if v is None: continue
        c.attrib.pop(DS + "c", None)   # recoloured on purpose: no longer the original colour
        if v.startswith("#"): c.tag = A + "srgbClr"; c.set("val", v[1:].upper())
        else: c.set("val", v)
    return _store(obj, f)

def drop(obj, indices, respace=False):
    """v2.146 (G2): the object without its top-level parts `indices` (numbered as elements(obj) lists them): a
    picture fragment over a native chart, a chart's dashed connectors, picture charts whose numbers cannot change.
    The rest keeps its place; the box is re-measured, so place the result at its own bbox to keep scale 1.
    respace (v2.165, G12): the dropped parts were one item of a list (a row, an arrow, a period): the list's other
    items close up at their old gap and the list is centred in the span it had, so no blank band is left. Items are
    the parts beside the dropped ones across the flow, about the dropped item's size along it; headers, panels and
    frames around them stay."""
    obj = ungroup(obj); f = _frag(obj); kids = list(f)
    bad = [i for i in indices if not 0 <= i < len(kids)]
    if bad: raise ValueError(f"{obj.get('id')}: no part {bad}; it has {len(kids)} (see elements())")
    if len(set(indices)) >= len(kids): raise ValueError(f"{obj.get('id')}: dropping every part leaves nothing")
    dbb = [_xfrm(kids[i]) for i in set(indices) if _xfrm(kids[i])]
    for i in sorted(set(indices)): f.remove(kids[i])
    if respace and dbb:
        big = max((kids[i] for i in set(indices) if _xfrm(kids[i])), key=lambda e: _xfrm(e)[2] * _xfrm(e)[3])
        _respace(f, dbb, big.tag, _xfrm(big))
    obj["id"] += ".drop" + "-".join(str(i) for i in sorted(set(indices)))
    x = etree.tostring(f, encoding="unicode")
    obj["charts"] = {k: v for k, v in (obj.get("charts") or {}).items() if "CHART:" + k in x}
    return _used_media(_store(obj, f))

def _respace(f, dbb, big_tag=None, big_bb=None):
    """v2.165 (G12); v2.177 (B2): close up a list after one item was dropped.
    - The item is the largest cluster of dropped boxes (a far-off marker dropped with it does not count).
    - The list's direction is where the item has siblings (parts about its size, beside it across the flow and apart
      along it), not the item's shape: a row of wide callouts closes up sideways.
    - An item with siblings both ways is a cell of a grid: nothing moves (a gap in a grid is left as it is).
    - The items after the dropped one move back by its pitch and the list is then centred in its old span, so the
      list keeps its own spacing (a label and its value stay together). When a larger part beside the list covers
      only some of its items (a panel behind two of them, a chart), it is not centred: only the items after the gap close up."""
    grown = lambda b, m: (b[0] - m * b[2], b[1] - m * b[3], b[0] + b[2] * (1 + m), b[1] + b[3] * (1 + m))
    meet = lambda a, b: a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
    def near(a, b):                                    # touching, or side by side in one band (a label and its value)
        if meet(grown(a, 0.1), grown(b, 0.1)): return True
        gx = max(a[0], b[0]) - min(a[0] + a[2], b[0] + b[2]); gy = max(a[1], b[1]) - min(a[1] + a[3], b[1] + b[3])
        return (gy < 0 and gx <= 4 * max(a[2], b[2])) or (gx < 0 and gy <= 4 * max(a[3], b[3]))
    rest = sorted(dbb, key=lambda x: -x[2] * x[3]); cl = [rest.pop(0)]               # grow from the largest part
    while True:
        cb = (min(x[0] for x in cl), min(x[1] for x in cl), max(x[0] + x[2] for x in cl), max(x[1] + x[3] for x in cl))
        m = 0.5 * max(cb[2] - cb[0], cb[3] - cb[1])
        add = [x for x in rest if any(near(x, y) for y in cl) or meet((cb[0] - m, cb[1] - m, cb[2] + m, cb[3] + m), grown(x, 0))]
        if not add: break
        cl += add; rest = [x for x in rest if x not in add]
    dbb = cl
    X0 = min(b[0] for b in dbb); Y0 = min(b[1] for b in dbb); X1 = max(b[0] + b[2] for b in dbb); Y1 = max(b[1] + b[3] for b in dbb)
    def siblings(vert):
        k0, k1 = (1, 3) if vert else (0, 2); c0, c1 = (0, 2) if vert else (1, 3)
        lo, hi = (X0, X1) if vert else (Y0, Y1); d0, d1 = (Y0, Y1) if vert else (X0, X1); dsz = d1 - d0
        out = []
        for e in f:
            b = _xfrm(e)
            if not b: continue
            ov = min(b[c0] + b[c1], hi) - max(b[c0], lo)
            if ov <= 0.5 * max(1, min(b[c1], hi - lo)): continue
            if b[k0] < d1 and b[k0] + b[k1] > d0: continue                     # overlaps the item along the flow
            if 0.4 * dsz <= b[k1] <= 2.5 * dsz and 0.4 * (hi - lo) <= b[c1] <= 2.5 * (hi - lo): out.append(e)
        return out
    sv, sh = siblings(True), siblings(False)
    if sv and sh and big_tag is not None:
        # v2.192 (B-b): only siblings like the dropped item (same kind of part, about its size both ways) make a
        # grid: RB 420's three panels beside one bigger left box are a column, not a grid
        like = lambda e: e.tag == big_tag and all(0.6 <= _xfrm(e)[j] / max(big_bb[j], 1) <= 1.6 for j in (2, 3))
        lv, lh = [e for e in sv if like(e)], [e for e in sh if like(e)]
        if lv and not lh: sh = []
        elif lh and not lv: sv = []
    if sv and sh:                                                              # a cell of a grid: nothing moves,
        _regrid(f, (X0, Y0, X1 - X0, Y1 - Y0), big_tag)                        # unless its row now matches the others
        return
    if not sv and not sh: return
    vert = bool(sv)
    k0, k1 = (1, 3) if vert else (0, 2)               # along the flow: y,h (rows) or x,w (columns)
    c0, c1 = (0, 2) if vert else (1, 3)               # across it
    lo, hi = (X0, X1) if vert else (Y0, Y1); d0, d1 = (Y0, Y1) if vert else (X0, X1); dsz = d1 - d0
    parts = []
    for e in f:
        b = _xfrm(e)
        if not b: continue
        if e.tag == P + "cxnSp": continue                 # v2.192 (B-b): connectors are re-tied below, not list items
        ov = min(b[c0] + b[c1], hi) - max(b[c0], lo)
        if ov <= 0.5 * max(1, min(b[c1], hi - lo)): continue                       # not beside the dropped item
        if b[k0] <= d0 + 0.02 * dsz and b[k0] + b[k1] >= d1 - 0.02 * dsz: continue    # a panel around it: stays
        parts.append((e, b))
    rows = []                                                                         # parts overlapping along the flow
    for e, b in sorted(parts, key=lambda t: t[1][k0]):
        s0, s1 = b[k0], b[k0] + b[k1]
        if rows and s0 < rows[-1][1] - 0.1 * min(b[k1], rows[-1][1] - rows[-1][0]): rows[-1][1] = max(rows[-1][1], s1); rows[-1][2].append(e)
        else: rows.append([s0, s1, [e]])
    if len(dbb) > 1:
        # v2.207 (held8 B gap, H10): an item made of several parts side by side (a legend arrow and its label) is one
        # unit: rows as close as the dropped item's own parts are joined while the unit stays about its size, so
        # Deloitte 153's "Weak" arrow moves with its label (it stayed behind, on the "L" of the new "Low")
        ds_ = sorted(dbb, key=lambda b: b[k0])
        g_in = max([0] + [ds_[i + 1][k0] - (ds_[i][k0] + ds_[i][k1]) for i in range(len(ds_) - 1)])
        thr = max(1.5 * g_in, 0.05 * dsz); joined = []
        for r in rows:
            if joined and r[0] - joined[-1][1] <= thr and max(r[1], joined[-1][1]) - joined[-1][0] <= 1.3 * dsz:
                joined[-1][1] = max(joined[-1][1], r[1]); joined[-1][2] += r[2]
            else: joined.append([r[0], r[1], list(r[2])])
        rows = joined
    items = [r for r in rows if 0.4 * dsz <= r[1] - r[0] <= 2.5 * dsz]             # the list: items about the dropped one's size
    if not items: return
    before = [r for r in items if r[1] <= d0 + 0.02 * dsz]; after = [r for r in items if r[0] >= d1 - 0.02 * dsz]
    if not after and not before: return
    nxt = min(r[0] for r in after) if after else None; prv = max(r[1] for r in before) if before else None
    pitch = (nxt - d0) if nxt is not None else (d1 - prv)                           # the dropped item and one gap
    span0 = min([r[0] for r in items] + [d0]); span1 = max([r[1] for r in items] + [d1])
    freed = pitch if after else span1 - prv
    # centred in the old span, unless a part beside the list is larger than an item and covers only some of them (a
    # panel behind two callouts, a chart): then only the items after the dropped one close up (none if it was last)
    tol = 0.02 * dsz
    odd = [r for r in rows if r[1] - r[0] > 2.5 * dsz and not (r[0] <= span0 + tol and r[1] >= span1 - tol)]
    shift = 0 if odd else freed / 2
    moved = []                                            # (old box, delta along the flow)
    for r in items:
        dlt = shift - (pitch if r in after else 0)
        for e in r[2]:
            b = _xfrm(e); nb = list(b); nb[k0] = b[k0] + dlt; _set_xfrm(e, *nb); moved.append((b, dlt))
    # v2.192 (B-b): a connector with an end on a moved item keeps that end on it (RB 420's fork to its panels)
    tol = 0.02 * dsz
    for e in f:
        if e.tag != P + "cxnSp": continue
        b = _xfrm(e); xf = e.find("p:spPr/a:xfrm", NS)
        if not b or xf is None: continue
        fh, fv = xf.get("flipH") == "1", xf.get("flipV") == "1"
        ends = [[b[0] + (b[2] if fh else 0), b[1] + (b[3] if fv else 0)], [b[0] + (0 if fh else b[2]), b[1] + (0 if fv else b[3])]]
        hit = False
        for pt in ends:
            for ob_, dlt in moved:
                if dlt and ob_[0] - tol <= pt[0] <= ob_[0] + ob_[2] + tol and ob_[1] - tol <= pt[1] <= ob_[1] + ob_[3] + tol:
                    pt[0 if k0 == 0 else 1] += dlt; hit = True; break
        if not hit: continue
        (sx, sy), (ex, ey) = ends
        xf.set("flipH", "1") if ex < sx else xf.attrib.pop("flipH", None)
        xf.set("flipV", "1") if ey < sy else xf.attrib.pop("flipV", None)
        _set_xfrm(e, min(sx, ex), min(sy, ey), abs(ex - sx), abs(ey - sy))

def _regrid(f, db, tag=None):
    """v2.199 (held7 B gap, H09): a dropped item in a row (or column) that had one item more than the other rows of
    its grid: the row's remaining items take the other rows' column centres (AT Kearney 231: 4 graphics on top, 3 in
    each row below; one top graphic dropped). Items are parts like the dropped one (same kind, 0.6-1.6x its size).
    Nothing moves when the other rows differ in count or their columns do not line up, or when other parts share the
    row's band. Returns True when it moved the row."""
    like = []
    for e in f:
        b = _xfrm(e)
        if b and (tag is None or e.tag == tag) and all(0.6 <= b[j] / max(db[j], 1) <= 1.6 for j in (2, 3)): like.append((e, b))
    for k0, k1, c0, c1 in ((1, 3, 0, 2), (0, 2, 1, 3)):          # rows (bands along y), then columns (bands along x)
        bands = []
        for e, b in sorted(like, key=lambda t: t[1][k0]):
            if bands and b[k0] < bands[-1][1]: bands[-1][1] = max(bands[-1][1], b[k0] + b[k1]); bands[-1][2].append((e, b))
            else: bands.append([b[k0], b[k0] + b[k1], [(e, b)]])
        mid = db[k0] + db[k1] / 2
        mine = [bd for bd in bands if bd[0] <= mid <= bd[1]]
        if len(mine) != 1: continue
        mine = mine[0]; others = [bd for bd in bands if bd is not mine]
        n = len(mine[2])
        if n < 2 or not others or any(len(bd[2]) != n for bd in others): continue
        cols = [sorted(b[c0] + b[c1] / 2 for _, b in bd[2]) for bd in others]
        pitch = (cols[0][-1] - cols[0][0]) / (n - 1)
        if pitch <= 0 or any(max(c[j] for c in cols) - min(c[j] for c in cols) > 0.25 * pitch for j in range(n)): continue
        cx = [sum(c[j] for c in cols) / len(cols) for j in range(n)]
        ids = set(id(e) for e, _ in mine[2])
        if any(id(e) not in ids and _xfrm(e) and _xfrm(e)[k0] < mine[1] and _xfrm(e)[k0] + _xfrm(e)[k1] > mine[0]
               and _xfrm(e)[k1] < 2 * (mine[1] - mine[0]) for e in f): continue      # other parts in the band
        for j, (e, b) in enumerate(sorted(mine[2], key=lambda t: t[1][c0] + t[1][c1] / 2)):
            nb = list(b); nb[c0] = cx[j] - b[c1] / 2; _set_xfrm(e, *nb)
        return True
    return False

def set_bar_values(obj, bars, values, old_values=None, labels=None):
    """v2.208 (held8 B gap, H02/H09): new lengths for drawn bars (shapes, not a native chart: a vectorised chart, a
    chart drawn with rectangles). bars: top-level part indices (numbered as elements(obj) lists them), one per value.
    The bars' common edge is the baseline: a shared left edge makes them horizontal bars growing right, a shared
    bottom edge vertical bars growing up; that edge stays. The scale is old_values' (sum of lengths / sum of old
    values) when given, else the longest bar keeps its length for the largest new value (as a chart rescales). A text
    part just beyond a bar's end (its value label) moves with the end; labels (optional, one per bar) sets its text.
    Returns the object; raises ValueError when the bars share no edge."""
    obj = ungroup(obj); f = _frag(obj); kids = list(f)
    if len(bars) != len(values): raise ValueError("one value per bar")
    bbs = [_xfrm(kids[i]) for i in bars]
    if any(b is None for b in bbs): raise ValueError("a bar has no box")
    tol = 0.02 * max(max(b[2], b[3]) for b in bbs)
    horiz = max(b[0] for b in bbs) - min(b[0] for b in bbs) <= tol
    vert = max(b[1] + b[3] for b in bbs) - min(b[1] + b[3] for b in bbs) <= tol
    if not horiz and not vert: raise ValueError("the bars share no baseline (left or bottom edge)")
    L = [b[2] if horiz else b[3] for b in bbs]
    if old_values: k = sum(L) / max(1e-9, sum(old_values))
    else: j = max(range(len(L)), key=lambda i: L[i]); k = L[j] / max(1e-9, max(values))
    texts = [(e, _xfrm(e)) for e in kids if _text(e).strip() and _xfrm(e)]
    for n, (i, b, v) in enumerate(zip(bars, bbs, values)):
        nl = max(0, v * k); d = nl - (b[2] if horiz else b[3])
        if horiz: _set_xfrm(kids[i], b[0], b[1], nl, b[3]); end = b[0] + b[2]
        else: _set_xfrm(kids[i], b[0], b[1] - d, b[2], nl); end = b[1]
        for e, tb in texts:   # the value label just beyond the bar's end, across from the bar
            if horiz:
                c = tb[1] + tb[3] / 2
                hit = b[1] <= c <= b[1] + b[3] and end - 0.1 * b[3] <= tb[0] <= end + 2 * b[3]
            else:
                c = tb[0] + tb[2] / 2
                hit = b[0] <= c <= b[0] + b[2] and end - 2 * b[2] <= tb[1] + tb[3] <= end + 0.1 * b[2]
            if not hit: continue
            _set_xfrm(e, tb[0] + d, tb[1], tb[2], tb[3]) if horiz else _set_xfrm(e, tb[0], tb[1] - d, tb[2], tb[3])
            if labels is not None:
                ps = e.findall(".//a:p", NS)
                if ps:
                    rs = [r for r in ps[0].findall("a:r", NS)]
                    if rs:
                        rs[0].find("a:t", NS).text = str(labels[n])
                        for r in rs[1:]: ps[0].remove(r)
            break
    return _store(obj, f)

def flow_span(obj, _vis=None):
    """The left and right edge (EMU) of an object's parts as drawn (rotated parts measured turned), for stretch_flow."""
    if _vis is None:
        f = _frag(ungroup(obj)); _vis = []
        for e in f:
            b = _xfrm(e)
            if not b: continue
            x_ = e.find("p:spPr/a:xfrm", NS) if e.find("p:spPr/a:xfrm", NS) is not None else e.find("p:grpSpPr/a:xfrm", NS)
            q = round((int(x_.get("rot", 0)) if x_ is not None else 0) / 5400000) % 2 == 1
            _vis.append((b[0] + b[2] / 2, 0, b[3] if q else b[2]))
    xs = [v for v in _vis if v]
    return min(v[0] - v[2] / 2 for v in xs), max(v[0] + v[2] / 2 for v in xs)

def stretch_flow(obj, width_in, keep=None):
    """v2.225 (held8 B gap, H08): a flow drawn left to right (pipes, discs, an arrow: Bain 77's funnel) stretched to a new
    width along x only, so a drawing that lost an item fills its old span again instead of leaving white space. Each
    part's centre moves in proportion from the object's left edge; parts longer than tall as drawn (the pipes, the
    arrow) get longer in proportion; the rest (discs, labels, text boxes) keep their size. Rotated parts are measured
    as drawn (a can turned a quarter is as wide as its box is tall). keep: indices that keep their size whatever
    their shape. Place the result at its own bbox (scale 1)."""
    obj = ungroup(obj); f = _frag(obj); kids = list(f)
    vis = []
    for e in kids:
        b = _xfrm(e)
        if not b: vis.append(None); continue
        x_ = e.find("p:spPr/a:xfrm", NS) if e.find("p:spPr/a:xfrm", NS) is not None else e.find("p:grpSpPr/a:xfrm", NS)
        rot = int(x_.get("rot", 0)) if x_ is not None else 0
        q = round(rot / 5400000) % 2 == 1
        cx, cy = b[0] + b[2] / 2, b[1] + b[3] / 2
        vw, vh = (b[3], b[2]) if q else (b[2], b[3])
        vis.append((cx, cy, vw, vh, q, b))
    L, R = flow_span(obj, vis)
    k = (width_in * EMU) / max(1, R - L)
    for i, (e, v) in enumerate(zip(kids, vis)):
        if not v: continue
        cx, cy, vw, vh, q, b = v
        ncx = L + (cx - L) * k
        if (keep is None or i not in keep) and vw > vh: vw = vw * k
        if (keep is not None and i in keep) or not vw > vh: vw = vw
        bw, bh = (vh, vw) if q else (vw, vh)
        if e.tag == P + "grpSp" and (bw != b[2] or bh != b[3]): bw, bh = b[2], b[3]
        _set_xfrm(e, int(ncx - bw / 2), int(cy - bh / 2), int(bw), int(bh))
    return _store(obj, f)

def clone_parts(obj, parts, texts=None):
    """v2.224 (held8 B gap, H07): copies of parts of the object, each moved by its own offset: the slide's own native
    form repeated where the reference has only a picture of it (TrueNorth 12: panel 1's grey business-model box,
    its bullets and the thermometer icons, copied into panel 2, whose row is a blurred screenshot). parts: {index:
    (dx_in, dy_in)} with top-level part indices (numbered as elements(obj) lists them); each copy sits just above its
    original in the stacking. texts: {index: text} for the copies (as set_texts takes it: a string, a list of
    paragraphs, runs inside). Returns the object; the copies are named "<name> (copy)"."""
    obj = ungroup(obj); f = _frag(obj); kids = list(f)
    ids = [int(c.get("id")) for c in f.iter(P + "cNvPr") if (c.get("id") or "").isdigit()]; nid = max(ids + [1000]) + 1
    made = {}
    for i, (dx, dy) in parts.items():
        e = kids[i]; c = copy.deepcopy(e)
        for cn in c.iter(P + "cNvPr"):   # a copy is not one of the form's slots: set_texts(fixed=) reaches it
            cn.set("id", str(nid)); nid += 1; cn.set("name", (cn.get("name") or "") + " (copy)"); cn.attrib.pop("descr", None)
        b = _xfrm(c)
        if b: _set_xfrm(c, b[0] + int(dx * EMU), b[1] + int(dy * EMU), b[2], b[3])
        e.addnext(c); made[i] = c
    obj = _store(obj, f)
    if texts:
        f = _frag(obj)
        slot = [tb for tb in f.iter(P + "txBody") if (tb.getparent().find("p:nvSpPr/p:cNvPr", NS) is not None and tb.getparent().find("p:nvSpPr/p:cNvPr", NS).get("descr") == "slot")]
        bodies = _fixed_bodies(f, set(map(id, slot)), _reading_pos, empty=True)
        names = {i: made[i].find(".//p:cNvPr", NS).get("id") for i in texts}
        fixed = {}
        for k, tb in enumerate(bodies):
            cn = tb.getparent().find("p:nvSpPr/p:cNvPr", NS)
            for i, nm in names.items():
                if cn is not None and cn.get("id") == nm: fixed[k] = texts[i]
        missing = [i for i in texts if names[i] not in [tb.getparent().find("p:nvSpPr/p:cNvPr", NS).get("id") for tb in bodies if tb.getparent().find("p:nvSpPr/p:cNvPr", NS) is not None]]
        if missing: raise KeyError(f"copies of parts {missing} have no text body set_texts can reach")
        obj = set_texts(obj, [], fixed=fixed)
    return obj

def set_bridge(obj, total, steps, values, labels=None, links=None, top_link=None):
    """v2.214 (held8 B gap, H06): a drawn bridge (waterfall) of a total bar and the steps that build it up from the
    baseline, each step starting where the one before ends (BearingPoint 170), set to new step values, one step more
    or fewer included. total, steps: top-level part indices (numbered as elements(obj) lists them), steps left to
    right; values: one per new step, in the order they stack. The total bar and the baseline stay; the steps share
    the total's height in proportion to their values; the bars are spread evenly over the span from the total to the
    last old step (narrowed if the pitch shrinks). labels: the label above each bar, total first (moved with its bar;
    a new step copies the last label, emptied); links: the connectors from one step's top to the next (re-laid, copied
    or dropped); top_link: the connector from the total's top to the last step (its end follows the last step).
    Fill the new labels afterwards with set_texts. Raises ValueError when the steps do not stack on the total."""
    obj = ungroup(obj); f = _frag(obj); kids = list(f)
    if not steps or not values: raise ValueError("steps and values needed")
    tb = _xfrm(kids[total]); S = [kids[i] for i in steps]; sb = [_xfrm(e) for e in S]
    base = tb[1] + tb[3]; top = tb[1]; H = tb[3]
    if abs(sb[0][1] + sb[0][3] - base) > 0.05 * H: raise ValueError("the first step does not stand on the total's baseline")
    x_t = tb[0]; span = sb[-1][0] - x_t; n = len(values)
    p_old = span / max(1, len(S)); p = span / n; wk = min(1.0, p / p_old)
    ids = [int(c.get("id")) for c in f.iter(P + "cNvPr") if (c.get("id") or "").isdigit()]; nid = [max(ids + [1000]) + 1]
    def copy_of(e, empty=False):
        c = copy.deepcopy(e); cn = c.find(".//p:cNvPr", NS)
        if cn is not None: cn.set("id", str(nid[0])); nid[0] += 1
        if empty:
            for t in c.iter(A + "t"): t.text = ""
        e.addnext(c); return c
    def fit(lst, m, empty=False):
        lst = list(lst)
        while len(lst) < m: lst.append(copy_of(lst[-1], empty))
        for e in lst[m:]: e.getparent().remove(e)
        return lst[:m]
    Lb = [kids[i] for i in labels] if labels else None
    lab_old = [_xfrm(e) for e in Lb] if Lb else None
    bar_old = [tb] + sb
    Ln = [kids[i] for i in links] if links else None
    ln_old = [_xfrm(e) for e in Ln] if Ln else None
    S = fit(S, n)
    k = H / max(1e-9, sum(values)); y = base; new = []
    for i, (e, v) in enumerate(zip(S, values)):
        w = sb[min(i, len(sb) - 1)][2] * wk; x = x_t + (i + 1) * p
        h = v * k; y -= h; _set_xfrm(e, x, y, w, h); new.append((x, y, w, h))
    if Lb:
        Lb = fit(Lb, n + 1, empty=True)
        for j, e in enumerate(Lb):
            ob = lab_old[min(j, len(lab_old) - 1)]; bo = bar_old[min(j, len(bar_old) - 1)]
            bx = tb if j == 0 else new[j - 1]; dy = ob[1] - bo[1]
            _set_xfrm(e, bx[0] + bx[2] / 2 - ob[2] / 2, bx[1] + dy, ob[2], ob[3])
    def unhook(e):   # a re-laid connector keeps its place: no glue to shapes (renderers re-route glued ones)
        c = e.find("p:nvCxnSpPr/p:cNvCxnSpPr", NS)
        if c is not None:
            for x in list(c): c.remove(x)
    if Ln:
        Ln = fit(Ln, max(0, n - 1))
        for e in Ln: unhook(e)
        for j, e in enumerate(Ln):
            ob = ln_old[min(j, len(ln_old) - 1)]; a = bar_old[min(j + 1, len(bar_old) - 1)]; b2 = bar_old[min(j + 2, len(bar_old) - 1)]
            s0 = new[j][0] + (ob[0] - a[0]) * wk; s1 = new[j + 1][0] + (ob[0] + ob[2] - b2[0]) * wk
            _set_xfrm(e, s0, new[j][1], max(0, s1 - s0), ob[3])
    if top_link is not None:
        e = kids[top_link]; ob = _xfrm(e); last_old = bar_old[-1]; unhook(e)
        s1 = new[-1][0] + (ob[0] + ob[2] - last_old[0]) * wk
        _set_xfrm(e, ob[0], ob[1], max(0, s1 - ob[0]), ob[3])
    return _store(obj, f)

def set_columns(obj, lines, labels, n):
    """v2.209 (held8 B gap, H04): a grid of evenly spaced columns drawn as divider lines with a label in each column
    (Roland Berger 252's 15 week columns), re-divided into n columns over the same span. lines: top-level part
    indices of the vertical dividers; labels: indices of the column labels, one more than the lines (numbered as
    elements(obj) lists them). The span runs one mean pitch beyond the first and last divider. Dividers and labels
    are reused; more columns copy the last divider and label (labels emptied of text), fewer drop the last ones. Each
    label keeps its offset from its column's left edge and is narrowed to fit a narrower column. Parts spanning the
    grid (its frame, the header arrow, a rule) are left as they are. Fill the labels afterwards with set_texts."""
    obj = ungroup(obj); f = _frag(obj); kids = list(f)
    if len(labels) != len(lines) + 1: raise ValueError("one label more than dividers")
    if n < 1: raise ValueError("n >= 1")
    L = sorted((kids[i] for i in lines), key=lambda e: _xfrm(e)[0]); T = sorted((kids[i] for i in labels), key=lambda e: _xfrm(e)[0])
    xs = [_xfrm(e)[0] for e in L]
    pitch = (xs[-1] - xs[0]) / max(1, len(xs) - 1) if len(xs) > 1 else _xfrm(T[1])[0] - _xfrm(T[0])[0]
    x0, x1 = xs[0] - pitch, xs[-1] + pitch; p = (x1 - x0) / n
    off = _xfrm(T[0])[0] - x0; wl = max(_xfrm(t)[2] for t in T)
    ids = [int(c.get("id")) for c in f.iter(P + "cNvPr") if (c.get("id") or "").isdigit()]; nid = max(ids + [1000]) + 1
    def copy_of(e, empty=False):
        nonlocal nid
        c = copy.deepcopy(e); cn = c.find(".//p:cNvPr", NS)
        if cn is not None: cn.set("id", str(nid)); nid += 1
        if empty:
            for t in c.iter(A + "t"): t.text = ""
        e.addnext(c); return c
    while len(L) < n - 1: L.append(copy_of(L[-1]))
    while len(T) < n: T.append(copy_of(T[-1], empty=True))
    for e in L[n - 1:]: f.remove(e) if e.getparent() is f else e.getparent().remove(e)
    for e in T[n:]: f.remove(e) if e.getparent() is f else e.getparent().remove(e)
    L, T = L[:n - 1], T[:n]
    for i, e in enumerate(L):
        b = _xfrm(e); _set_xfrm(e, x0 + (i + 1) * p, b[1], b[2], b[3])
    for i, e in enumerate(T):
        b = _xfrm(e); w = min(b[2], max(0, p - off - 0.05 * p)); _set_xfrm(e, x0 + i * p + min(off, 0.2 * p), b[1], w if p < wl + off else b[2], b[3])
    return _store(obj, f)

def swap(obj, i, other):
    """v2.146 (G2): the object with its top-level part i (usually a picture: a chart or diagram kept as an image)
    replaced by the object `other` (its vectorised version, e.g. case22-beaninnovator-007v3 for part 18 of 007),
    fitted into that part's box. Text in `other` is scaled with it; pictures and native charts come along."""
    obj = ungroup(obj); f = _frag(obj); kids = list(f)
    if not 0 <= i < len(kids): raise ValueError(f"{obj.get('id')}: no part {i}; it has {len(kids)}")
    bb = _xfrm(kids[i])
    if not bb: raise ValueError(f"{obj.get('id')}: part {i} has no box")
    other = copy.deepcopy(other); of = _frag(other); X, Y, W, H = other["bbox"]
    osrc = other.get("role_src") or {}
    for c in of.iter(A + "schemeClr"):                          # its own original colours travel with its shapes
        if not c.get(DS + "c") and osrc.get(c.get("val")): c.set(DS + "c", osrc[c.get("val")])
    charts = dict(obj.get("charts") or {}); x = etree.tostring(of, encoding="unicode")
    for k, part in (other.get("charts") or {}).items():          # a chart name already used here gets a new one
        k2 = k
        while k2 in charts: k2 += "s"
        if k2 != k: x = x.replace("CHART:" + k + '"', "CHART:" + k2 + '"')
        charts[k2] = part
    of = etree.fromstring(x)
    k = min(bb[2] / W if W else 1, bb[3] / H if H else 1)
    if abs(k - 1) > 0.005:                                       # a group scales shapes, not type sizes
        for rp in of.iter(A + "rPr", A + "defRPr", A + "endParaRPr"):
            if rp.get("sz"): rp.set("sz", str(max(100, int(round(int(rp.get("sz")) * k / 50.0)) * 50)))
    g = _group(of, X, Y, W, H, (bb[0], bb[1]), (bb[2], bb[3]))
    kids[i].addprevious(g); f.remove(kids[i])
    obj["charts"] = charts
    obj["media"] = sorted(set(obj.get("media") or []) | set(other.get("media") or []))
    if other.get("media_src"): obj["media_src"] = dict(other["media_src"], **(obj.get("media_src") or {}))
    obj["id"] += f".swap{i}-{other.get('id')}"
    return _used_media(_store(obj, f))

def element(obj, i):
    """Lift top-level shape i out of an object."""
    obj = ungroup(obj); f = _frag(obj)
    for j, el in enumerate(list(f)):
        if j != i: f.remove(el)
    obj["id"] += f".e{i}"
    obj = _store(obj, f)
    return _used_media(obj)

def _used_media(obj):
    """Keep in obj["media"] only the pictures its XML still refers to ("MEDIA:<name>")."""
    if obj.get("media"):
        x = obj["xml"]; obj["media"] = [m for m in obj["media"] if "MEDIA:" + m in x]
    return obj

def elements(obj):
    f = _frag(ungroup(obj))
    return [dict(i=i, kind=etree.QName(el).localname, geom=_geom(el), bbox=_xfrm(el), text=_text(el)[:40]) for i, el in enumerate(f)]

def _geom(el):
    g = el.find(".//a:prstGeom", NS)
    return g.get("prst") if g is not None else ("custom" if el.find(".//a:custGeom", NS) is not None else etree.QName(el).localname)

def swap_geom(obj, prst, where=None):
    """Transmute preset/custom shapes into preset `prst` (e.g. 'chevron', 'roundRect', 'ellipse').
    where(element_info) -> bool selects which shapes (default: all simple shapes)."""
    obj = ungroup(obj); f = _frag(obj)
    for i, el in enumerate(f):
        if etree.QName(el).localname != "sp" or not _filled(el): continue
        info = dict(i=i, geom=_geom(el), bbox=_xfrm(el), text=_text(el))
        if where and not where(info): continue
        spPr = el.find("p:spPr", NS)
        for g in spPr.findall("a:prstGeom", NS) + spPr.findall("a:custGeom", NS): spPr.remove(g)
        ng = etree.SubElement(spPr, A + "prstGeom", prst=prst); etree.SubElement(ng, A + "avLst")
        xf = spPr.find("a:xfrm", NS); spPr.remove(ng); spPr.insert(list(spPr).index(xf) + 1 if xf is not None else 0, ng)
    return _store(obj, f)

def transform(obj, flipH=False, flipV=False, rot=0):
    """Flip/rotate the whole object about its centre (vector)."""
    obj = copy.deepcopy(obj); f = _frag(obj)
    X, Y, W, H = obj["bbox"]; cx, cy = X + W / 2, Y + H / 2
    for el in f:
        x, y, w, h = _xfrm(el); ex, ey = x + w / 2, y + h / 2
        if flipH: ex = 2 * cx - ex
        if flipV: ey = 2 * cy - ey
        if rot:
            a = math.radians(rot); dx, dy = ex - cx, ey - cy
            ex, ey = cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)
        _set_xfrm(el, ex - w / 2, ey - h / 2, w, h)
        xf = el.find("p:grpSpPr/a:xfrm", NS) if etree.QName(el).localname == "grpSp" else el.find("./*/a:xfrm", NS)
        if xf is None: continue
        if flipH: xf.set("flipH", "0" if xf.get("flipH") == "1" else "1")
        if flipV: xf.set("flipV", "0" if xf.get("flipV") == "1" else "1")
        if rot: xf.set("rot", str((int(xf.get("rot", "0")) + int(rot * 60000)) % 21600000))
    return _store(obj, f)

def ungroup(obj):
    """Dissolve top-level groups so their parts can be edited one by one (repeat until >1 part)."""
    obj = copy.deepcopy(obj); f = _frag(obj)
    changed = True
    while changed:
        changed = False
        kids = list(f)
        if len(kids) == 1 and etree.QName(kids[0]).localname == "grpSp":
            _ungroup_into(f, kids[0]); changed = True
    return _store(obj, f)

def _ungroup_into(parent, g):
    xf = g.find("p:grpSpPr/a:xfrm", NS)
    off, ext, cho, che = (xf.find("a:" + t, NS) for t in ("off", "ext", "chOff", "chExt"))
    ox, oy, ew, eh = int(off.get("x")), int(off.get("y")), int(ext.get("cx")), int(ext.get("cy"))
    cx, cy, cw, chh = int(cho.get("x")), int(cho.get("y")), max(1, int(che.get("cx"))), max(1, int(che.get("cy")))
    sx, sy = ew / cw, eh / chh
    pos = list(parent).index(g)
    for j, ch in enumerate([c for c in g if c.tag in SHAPE_TAGS]):
        bb = _xfrm(ch)
        if bb: _set_xfrm(ch, ox + (bb[0] - cx) * sx, oy + (bb[1] - cy) * sy, bb[2] * sx, bb[3] * sy)
        parent.insert(pos + j, ch)
    parent.remove(g)

def explode(obj):
    """Dissolve ALL groups recursively (e.g. map -> one shape per province)."""
    obj = copy.deepcopy(obj); f = _frag(obj)
    while True:
        gs = [e for e in f if etree.QName(e).localname == "grpSp"]
        if not gs: break
        for g in gs: _ungroup_into(f, g)
    return _store(obj, f)

def _filled(el):
    """True for a visible shape (fill, picture or non-rect geometry), False for a text-only box."""
    tag = etree.QName(el).localname
    if tag in ("grpSp", "pic", "graphicFrame", "cxnSp"): return True
    spPr = el.find("p:spPr", NS)
    if spPr is None: return False
    has_fill = any(spPr.find("a:" + t, NS) is not None for t in ("solidFill", "gradFill", "blipFill", "pattFill"))
    style_fill = el.find("p:style/a:fillRef", NS) is not None and spPr.find("a:noFill", NS) is None
    return has_fill or style_fill or _geom(el) not in ("rect", "custom")

def _repeated(f):
    """Largest set of visible siblings with the same geometry family and similar area (±60%).
    Rotated copies of a freeform (cycle segments) count as the same element."""
    kids = list(f); fam = {}
    for i, el in enumerate(kids):
        bb = _xfrm(el)
        if not bb or not _filled(el): continue
        if etree.QName(el).localname == "cxnSp" or _geom(el) in ("line", "straightConnector1", "bentConnector3"): continue
        if min(bb[2], bb[3]) < 0.06 * max(bb[2], bb[3]): continue      # thin bars / rules are dividers, not items
        fam.setdefault(_geom(el), []).append((bb[2] * bb[3], i))
    best = None
    for g, items in fam.items():
        items.sort(); cl = [[items[0]]]
        for a_, i in items[1:]:
            (cl[-1].append((a_, i)) if a_ <= cl[-1][0][0] * 1.6 else cl.append([(a_, i)]))
        for c in cl:
            if len(c) >= 3 and (best is None or (len(c), sum(x[0] for x in c)) > (len(best), sum(x[0] for x in best))): best = c
    return [i for _, i in best] if best else None

def _expand_groups(f):
    """If no repeats at top level, open the biggest group (its parts may be the repeats)."""
    kids = list(f)
    gs = [(_xfrm(e)[2] * _xfrm(e)[3], e) for e in kids if etree.QName(e).localname == "grpSp" and _xfrm(e)]
    if not gs: return False
    _ungroup_into(f, max(gs, key=lambda x: x[0])[1]); return True

def _lane_units(f, idx, unit):
    """Linear layouts: any other element whose span along the flow sits within one repeat's span
    (text under a chevron, the box beside a row tag) belongs to that repeat and moves with it."""
    kids = list(f); bbs = {i: _xfrm(kids[i]) for i in idx}
    cs = [(b[0] + b[2] / 2, b[1] + b[3] / 2) for b in bbs.values()]
    horiz = (max(c[0] for c in cs) - min(c[0] for c in cs)) >= (max(c[1] for c in cs) - min(c[1] for c in cs))
    lo = (lambda b: b[0]) if horiz else (lambda b: b[1]); sz = (lambda b: b[2]) if horiz else (lambda b: b[3])
    taken = {t for v in unit.values() for t in v} | set(idx)
    def peer(el, b):   # v2.105: an item of another lane (same form and size as a repeat) is not part of this one
        return any(_geom(el) == _geom(kids[i]) and abs(b[2] - rb[2]) <= 0.15 * rb[2] and abs(b[3] - rb[3]) <= 0.15 * rb[3] for i, rb in bbs.items())
    for j, el in enumerate(kids):
        if j in taken: continue
        b = _xfrm(el)
        if not b or peer(el, b): continue
        hits = []
        clo = (lambda b: b[1]) if horiz else (lambda b: b[0]); csz = (lambda b: b[3]) if horiz else (lambda b: b[2])
        for i, rb in bbs.items():
            ov = min(lo(b) + sz(b), lo(rb) + sz(rb)) - max(lo(b), lo(rb))
            gap = max(clo(b) - (clo(rb) + csz(rb)), clo(rb) - (clo(b) + csz(b)), 0)      # distance across the flow
            if ov > 0.6 * sz(b) and sz(b) <= 1.3 * sz(rb) and gap <= 0.5 * max(min(csz(rb), csz(b)), 1): hits.append(i)   # v2.105: min, not the repeat's own size
        if len(hits) == 1: unit[hits[0]].append(j)
    return unit

def _fresh_ids(f, placed, g):
    """v2.113: a copied unit gets ids no other shape has, and its connectors' ends follow its own shapes."""
    used = {int(c.get("id")) for c in f.iter(P + "cNvPr") if (c.get("id") or "").isdigit()}
    used |= {int(c.get("id")) for e in placed for c in e.iter(P + "cNvPr") if (c.get("id") or "").isdigit()}
    nxt = max(used | {0}) + 1; remap = {}
    for e in g:
        for c in e.iter(P + "cNvPr"):
            remap[c.get("id")] = str(nxt); c.set("id", str(nxt)); nxt += 1
    for e in g:
        for cx in e.iter(A + "stCxn", A + "endCxn"):
            if cx.get("id") in remap: cx.set("id", remap[cx.get("id")])

def _units(f, idx, columns=False):
    """Attach each repeated shape's label (text-only boxes inside or nearest to it) so they move together."""
    kids = list(f); reps = [kids[i] for i in idx]
    texts = [i for i, el in enumerate(kids) if i not in idx and not _filled(el) and _text(el) and _xfrm(el)]
    unit = {i: [] for i in idx}; free = set(texts)
    cen = lambda b: (b[0] + b[2] / 2, b[1] + b[3] / 2)
    for t in texts:
        tc = cen(_xfrm(kids[t]))
        for i in idx:
            b = _xfrm(kids[i]); mx, my = b[2] * 0.15, b[3] * 0.15
            if b[0] - mx <= tc[0] <= b[0] + b[2] + mx and b[1] - my <= tc[1] <= b[1] + b[3] + my:
                unit[i].append(t); free.discard(t); break
    if len(free) >= len(idx):  # pair outside labels by nearest distance
        paired = {}
        for i in idx:
            if unit[i] or not free: continue
            c = cen(_xfrm(kids[i])); b = _xfrm(kids[i])
            t = min(free, key=lambda t: math.dist(c, cen(_xfrm(kids[t]))))
            if math.dist(c, cen(_xfrm(kids[t]))) < 1.6 * max(b[2], b[3]): paired[i] = t; free.discard(t)
        # v2.105: outside labels belong to their repeats only when every repeat has one, at the same offset (a caption
        # under each box); otherwise they are other parts of the drawing (a header row, another chart) and stay put
        offs = [(cen(_xfrm(kids[t]))[0] - cen(_xfrm(kids[i]))[0], cen(_xfrm(kids[t]))[1] - cen(_xfrm(kids[i]))[1]) for i, t in paired.items()]
        bs = [_xfrm(kids[i]) for i in paired]
        tol = 0.25 * max(max(max(b[2], b[3]) for b in bs), 1) if bs else 0
        same = offs and all(abs(o[0] - offs[0][0]) <= tol and abs(o[1] - offs[0][1]) <= tol for o in offs)
        if paired and (len(paired) == len([i for i in idx if not unit[i]])) and same:
            for i, t in paired.items(): unit[i].append(t)
    # v2.192 (B-c), extend(columns=True): repeats in one row (or column): the parts standing in a repeat's column (a
    # milestone's number, rotated label, pointer and icon above and below its dot, Deloitte 199; a text column's rule
    # and bullets) move with it, so a milestone is one unit; parts wider than the pitch (the track, the callouts, a
    # heading) stay. Opt-in: builds that refill parts by number after extend keep their numbering
    if columns and len(idx) >= 2:
        cs_ = sorted((cen(_xfrm(kids[i])), i) for i in idx)
        xs = [c[0][0] for c in cs_]; ys = [c[0][1] for c in cs_]
        horiz = (max(xs) - min(xs)) >= (max(ys) - min(ys)); a, w_ = (0, 2) if horiz else (1, 3)
        pos = sorted((cen(_xfrm(kids[i]))[a], i) for i in idx)
        pitch = (pos[-1][0] - pos[0][0]) / (len(pos) - 1)
        if pitch > 0:
            taken = {t for v in unit.values() for t in v} | set(idx)
            for j, el in enumerate(kids):
                if j in taken or not _xfrm(el): continue
                b = _xfrm(el); c = cen(b)[a]
                inside = [i for i in idx if _xfrm(kids[i])[a] - 0.1 * _xfrm(kids[i])[w_] <= b[a] and
                          b[a] + b[w_] <= _xfrm(kids[i])[a] + 1.1 * _xfrm(kids[i])[w_]]   # within a repeat's own width
                near = [i for p_, i in pos if abs(c - p_) <= 0.35 * pitch] if b[w_] <= 0.9 * pitch else []
                hit = inside if len(inside) == 1 else near
                if len(hit) == 1: unit[hit[0]].append(j)
    return unit

class NeedsGenerator(ValueError):
    """The object's layout isn't regular enough to re-count safely; redraw it with the pattern's generator."""

def _form_check(obj, gen):
    """Does the object look like the form generator `gen` draws? (True, why) / (False, why) / (None, why) when not checked."""
    try: f = _frag(ungroup(obj))
    except Exception: return None, "could not read the object"
    X, Y, W, H = obj["bbox"]; area = max(1, W * H)
    tbls = [e for e in f if etree.QName(e).localname == "graphicFrame" and e.find(".//a:tbl", NS) is not None]
    charts = [e for e in f if e.find(".//{http://schemas.openxmlformats.org/drawingml/2006/chart}chart") is not None]
    big_tbl = any(_xfrm(t) and _xfrm(t)[2] * _xfrm(t)[3] > 0.4 * area for t in tbls)
    boxes = [(_xfrm(e), e) for e in f if e.tag in (P + "sp",) and _filled(e) and _xfrm(e) and _xfrm(e)[2] * _xfrm(e)[3] > 0.004 * area]
    conns = [e for e in f if etree.QName(e).localname == "cxnSp"]
    ell = [b for b, e in boxes if _geom(e) == "ellipse"]
    if big_tbl and gen not in ("dataTable", "scoringTable", "gantt", "phaseMatrix"): return False, "it is mainly a table"
    if charts and gen not in ("stackedCagr", "growthBars", "growthPairs"): return False, "it holds a native chart"
    def clusters(vals, tol):
        out = []
        for v in sorted(vals):
            if not out or v - out[-1][-1] > tol: out.append([v])
            else: out[-1].append(v)
        return out
    if gen == "matrix":
        bb = sorted((b for b, _ in boxes), key=lambda b: -b[2] * b[3])[:4]
        if len(bb) < 4: return False, "fewer than four boxes"
        a = [b[2] * b[3] for b in bb]
        if min(a) < 0.6 * max(a): return False, "its four largest boxes differ in size"
        cx = clusters([b[0] + b[2] / 2 for b in bb], W * 0.1); cy = clusters([b[1] + b[3] / 2 for b in bb], H * 0.1)
        return (len(cx) == 2 and len(cy) == 2), ("a 2 x 2 grid of boxes" if len(cx) == 2 and len(cy) == 2 else "its largest boxes are not a 2 x 2 grid")
    if gen == "targetOnion":
        for i, a in enumerate(ell):
            for b in ell[i + 1:]:
                if abs((a[0] + a[2] / 2) - (b[0] + b[2] / 2)) < 0.05 * W and abs((a[1] + a[3] / 2) - (b[1] + b[3] / 2)) < 0.05 * H and abs(a[2] - b[2]) > 0.1 * a[2]:
                    return True, "nested ellipses"
        return False, "no nested ellipses (rings around one centre)"
    if gen == "issueTree":
        cols = clusters([b[0] for b, _ in boxes], W * 0.05)
        counts = [len(c) for c in cols]
        branching = any(counts[i + 1] > counts[i] for i in range(len(counts) - 1))
        if conns or branching: return True, "boxes branch from left to right"
        return False, "no branching: its columns do not split into more boxes, and it has no connectors"
    if gen == "labelledRows":
        bb = [b for b, _ in boxes]
        if len(bb) < 2: return False, "fewer than two boxes"
        rows = clusters([b[1] + b[3] / 2 for b in bb], H * 0.06); cols = clusters([b[0] + b[2] / 2 for b in bb], W * 0.04)
        tall = sum(1 for b in bb if b[3] > b[2]) > len(bb) / 2
        if tall and len(cols) > len(rows): return False, "its boxes stand in columns (bars), not rows"
        return (len(rows) >= 2), ("boxes in rows" if len(rows) >= 2 else "no rows of boxes")
    if gen in ("cycle", "hubSpoke"):
        cs = [(b[0] + b[2] / 2, b[1] + b[3] / 2) for b, _ in boxes]
        if len(cs) < 3: return False, "fewer than three items"
        mx = sum(c[0] for c in cs) / len(cs); my = sum(c[1] for c in cs) / len(cs)
        r = [((c[0] - mx) ** 2 + (c[1] - my) ** 2) ** 0.5 for c in cs]; rm = sum(r) / len(r)
        ring = sum(1 for v in r if abs(v - rm) < 0.25 * rm) >= 3
        return ring, ("items around a centre" if ring else "its items do not sit around a centre")
    return None, "form not checked"

def _route(obj, why, default="build by hand"):
    """The NeedsGenerator message: which generator the tag points to, and whether the object looks like that form."""
    pat = obj.get("pattern") or "untagged"; gen = GEN_FOR.get(obj.get("pattern"))
    if not gen: return f"{pat}: {why} -> {default} (no generator for this tag)"
    ok, how = _form_check(obj, gen)
    note = "" if "auto" not in (obj.get("note") or "") else "; the tag was set automatically and not reviewed"
    if ok is False: return f"{pat}: {why}. The tag points to generator '{gen}', but the object does not look like that form ({how}{note}): re-tag it, or build by hand"
    if ok is None: return f"{pat}: {why} -> generator '{gen}' if the slide really is a {pat} ({how}{note})"
    return f"{pat}: {why} -> use generator '{gen}' ({how}{note})"

GEN_FOR = {"cycle": "cycle", "virtuous-cycle": "cycle", "chevron-process": "chevronProcess", "value-chain": "chevronProcess",
    "staircase": "staircase", "timeline": "timeline", "text-columns": "textColumns", "labelled-rows": "labelledRows",
    "hub-spoke": "hubSpoke", "impact-out": "hubSpoke", "honeycomb": "hubSpoke", "forces-in": "forcesIn", "pyramid": "pyramid",
    "funnel": "funnel", "matrix-2x2": "matrix", "converge": "converge", "synthesis": "converge", "venn": "venn",
    "issue-tree": "issueTree", "driver-tree": "issueTree", "temple": "temple", "before-after": "beforeAfter",
    "kpi-numbers": "kpiRow", "scoring-table": "scoringTable", "wedges": "cycle", "options-branch": "converge",
    "gantt": "gantt", "org-chart": "orgChart", "target-onion": "targetOnion", "nested-sizes": "targetOnion",
    "phase-matrix": "phaseMatrix", "swimlanes": "phaseMatrix", "table": "dataTable", "icon-infographic": "iconList",
    "puzzle": "puzzleGrid", "gap": "staircase", "balance": "beforeAfter", "pros-cons": "beforeAfter", "quotes": "textColumns",
    "tracker": "trackerBar", "case-study": "textColumns", "framework": "matrix", "filter": "funnel", "barrier": "converge",
    "chain-reaction": "chevronProcess", "exchange": "beforeAfter", "opposing": "beforeAfter", "separation": "beforeAfter",
    "change-direction": "beforeAfter", "flow-with-shock": "chevronProcess", "vertical-process": "labelledRows",
    "process-zoom": "chevronProcess", "input-into-cycle": "cycle", "feedback-loop": "cycle", "cube-3d": "matrix",
    "bubble-portfolio": "matrix", "scale-position": "staircase", "exec-summary-tree": "issueTree"}

def _points(el):
    """Outline points of a shape in slide coordinates (custom paths exactly; presets by bbox corners/mids)."""
    b = _xfrm(el); pts = []
    if b is None: return pts
    xf = el.find("./*/a:xfrm", NS); rot = int(xf.get("rot", "0")) / 60000 if xf is not None else 0
    fh = xf is not None and xf.get("flipH") == "1"; fv = xf is not None and xf.get("flipV") == "1"
    for path in el.findall(".//a:pathLst/a:path", NS):
        w = int(path.get("w", "0") or 0) or b[2]; h = int(path.get("h", "0") or 0) or b[3]
        for pt in path.iter(A + "pt"):
            try: px, py = int(pt.get("x")), int(pt.get("y"))
            except (TypeError, ValueError): continue
            u, v = px / max(w, 1), py / max(h, 1)
            if fh: u = 1 - u
            if fv: v = 1 - v
            pts.append((b[0] + u * b[2], b[1] + v * b[3]))
    if not pts:
        pts = [(b[0] + u * b[2], b[1] + v * b[3]) for u in (0, .5, 1) for v in (0, .5, 1) if (u, v) != (.5, .5)]
    if rot:
        cx, cy = b[0] + b[2] / 2, b[1] + b[3] / 2; a = math.radians(rot)
        pts = [(cx + (x - cx) * math.cos(a) - (y - cy) * math.sin(a), cy + (x - cx) * math.sin(a) + (y - cy) * math.cos(a)) for x, y in pts]
    return pts

def _is_arc_segment(el, cx, cy, R, n):
    """True if the shape runs AROUND the centre (ring segment), not out from it (radial arrow, blade)."""
    pts = _points(el)
    if len(pts) < 3: return False
    angs = sorted(math.degrees(math.atan2(y - cy, x - cx)) % 360 for x, y in pts)
    gaps = [b - a for a, b in zip(angs, angs[1:])] + [angs[0] + 360 - angs[-1]]
    ang_span = 360 - max(gaps)
    rads = [math.dist((x, y), (cx, cy)) for x, y in pts]
    # principal axis of the outline must run ALONG the ring (tangential), not toward the centre (radial arrow)
    px = sum(x for x, _ in pts) / len(pts); py = sum(y for _, y in pts) / len(pts)
    sxx = sum((x - px) ** 2 for x, _ in pts); syy = sum((y - py) ** 2 for _, y in pts); sxy = sum((x - px) * (y - py) for x, y in pts)
    axis = 0.5 * math.atan2(2 * sxy, sxx - syy); radial = math.atan2(py - cy, px - cx)
    if abs(math.cos(axis - radial)) > 0.6: return False
    return ang_span >= 0.75 * (360 / n) and (max(rads) - min(rads)) <= 0.72 * R and min(rads) > 0.25 * R

def _gate_linear(bbs, order, horiz, two_ok=False):
    """Regular row/column: aligned on the cross axis, even pitch, no overlaps. v2.192 (B-d): two items given by
    the caller (indices=) are a row too (McKinsey 173's two columns), when aligned and of one size."""
    if len(order) < (2 if two_ok else 3): return False
    c = [((b[0] + b[2] / 2), (b[1] + b[3] / 2)) for b in (bbs[i] for i in order)]
    cross = [p[1] if horiz else p[0] for p in c]; size_cross = max((bbs[i][3] if horiz else bbs[i][2]) for i in order)
    if max(cross) - min(cross) > 0.2 * size_cross: return False                     # not aligned (diagonal, scattered)
    along = [p[0] if horiz else p[1] for p in c]
    pitches = [b - a for a, b in zip(along, along[1:])]
    if min(pitches) <= 0: return False
    for a_, b_ in zip(order, order[1:]):                                             # items must not overlap
        A_, B_ = bbs[a_], bbs[b_]
        ov = max(0, min(A_[0] + A_[2], B_[0] + B_[2]) - max(A_[0], B_[0])) * max(0, min(A_[1] + A_[3], B_[1] + B_[3]) - max(A_[1], B_[1]))
        if ov > 0.12 * min(A_[2] * A_[3], B_[2] * B_[3]): return False
    m = sum(pitches) / len(pitches)
    if len(pitches) >= 2 and (max(pitches) - min(pitches)) / m > 0.2: return False   # uneven spacing
    sizes = [bbs[i][2] if horiz else bbs[i][3] for i in order]
    cross_sizes = [bbs[i][3] if horiz else bbs[i][2] for i in order]
    return (max(sizes) / max(min(sizes), 1) < 1.35 and                               # same size along the flow
            max(cross_sizes) / max(min(cross_sizes), 1) < 1.35)                      # ...and across it (not a pyramid/steps)

def _is_ring_geom(el):
    g = _geom(el)
    if g in ("donut", "blockArc", "circularArrow", "arc"): return True
    if g == "custom":
        paths = el.findall(".//a:pathLst/a:path", NS)
        return len(paths) >= 2 or len(el.findall(".//a:pathLst//a:arcTo", NS)) >= 2
    return False

def extend(obj, n, indices=None, strict=True, columns=False):
    """Change the count in place when the layout is regular; otherwise raise NeedsGenerator(pattern).
    A territory map (pattern "map", v2.135) can lose items: see _extend_map.
    columns=True (v2.192): each repeat takes every small part standing in its column with it (a timeline's
    milestone: dot, pointer, icon, number and label move as one unit, Deloitte 199)."""
    if obj.get("pattern") == "map": return _extend_map(obj, n, indices)
    if indices and len(indices) >= 2:          # v2.148 (G5): one arc of a cycle, drawn as segments on an ellipse
        r = _extend_arc(obj, n, indices)
        if r is not None: return r
    try:
        return _extend(obj, n, indices, strict, columns)
    except NeedsGenerator:
        raise
    except ValueError as e:
        raise NeedsGenerator(_route(obj, str(e)))

def _poly_pts(el):
    """The outline points (EMU, slide coordinates) of a custom shape drawn as one polyline path, else None."""
    cg = el.find("p:spPr/a:custGeom", NS); bb = _xfrm(el)
    if cg is None or not bb: return None
    pl = cg.find("a:pathLst", NS)
    if pl is None or len(pl) != 1: return None
    path = pl[0]; w, h = int(path.get("w") or bb[2] or 1), int(path.get("h") or bb[3] or 1); pts = []
    for c in path:
        if etree.QName(c).localname not in ("moveTo", "lnTo"): continue
        pt = c.find("a:pt", NS); pts.append((bb[0] + int(pt.get("x")) * bb[2] / max(w, 1), bb[1] + int(pt.get("y")) * bb[3] / max(h, 1)))
    return pts if len(pts) >= 8 else None

def _fit_ellipse(pts):
    """Ellipse A x^2 + B xy + C y^2 + D x + E y = 1 by least squares -> (x0, y0, a, b, theta) or None (tilt allowed)."""
    if len(pts) < 10: return None
    mx = sum(p[0] for p in pts) / len(pts); my = sum(p[1] for p in pts) / len(pts); sc = 914400.0
    M = [[0.0] * 6 for _ in range(5)]
    for x, y in pts:
        x, y = (x - mx) / sc, (y - my) / sc; v = (x * x, x * y, y * y, x, y)
        for i in range(5):
            for j in range(5): M[i][j] += v[i] * v[j]
            M[i][5] += v[i]
    for c in range(5):
        piv = max(range(c, 5), key=lambda r: abs(M[r][c]))
        if abs(M[piv][c]) < 1e-12: return None
        M[c], M[piv] = M[piv], M[c]
        for r in range(5):
            if r != c:
                k = M[r][c] / M[c][c]; M[r] = [M[r][i] - k * M[c][i] for i in range(6)]
    A_, B_, C_, D_, E_ = (M[i][5] / M[i][i] for i in range(5))
    det = 4 * A_ * C_ - B_ * B_
    if det <= 0: return None
    x0 = (B_ * E_ - 2 * C_ * D_) / det; y0 = (B_ * D_ - 2 * A_ * E_) / det
    Fc = A_ * x0 * x0 + B_ * x0 * y0 + C_ * y0 * y0 + D_ * x0 + E_ * y0 - 1
    th = 0.5 * math.atan2(B_, A_ - C_); c, s_ = math.cos(th), math.sin(th)
    l1 = A_ * c * c + B_ * c * s_ + C_ * s_ * s_; l2 = A_ * s_ * s_ - B_ * c * s_ + C_ * c * c
    if Fc >= 0 or l1 <= 0 or l2 <= 0: return None
    return (mx + x0 * sc, my + y0 * sc, math.sqrt(-Fc / l1) * sc, math.sqrt(-Fc / l2) * sc, th)

def _extend_arc(obj, n, indices):
    """v2.148 (G5): segments drawn one after another along part of an ellipse (a cycle's arc, BearingPoint 38) get
    one more or fewer: the arc keeps its span, band, the gaps between segments and its arrowhead; the first
    segment's colour stays first, the arrowed one stays last, the middle ones repeat. None when the parts are not
    such an arc (extend then goes on as before)."""
    obj = ungroup(obj); f = _frag(obj); kids = list(f)
    if any(not 0 <= i < len(kids) for i in indices): return None
    segs = [kids[i] for i in indices]; pts = [_poly_pts(e) for e in segs]
    if any(p is None for p in pts): return None
    # v2.164 (G11): a box, a badge or an icon is not an arc segment: most of its outline lies on its own bounding
    # box (a rectangle traced as a polyline); a segment of a ring bends away from it
    def boxy(p, el):
        bb = _xfrm(el); tol = 0.04 * max(bb[2], bb[3], 1)
        on = sum(1 for x, y in p if min(abs(x - bb[0]), abs(x - bb[0] - bb[2]), abs(y - bb[1]), abs(y - bb[1] - bb[3])) <= tol)
        return on / len(p) > 0.8
    if any(boxy(p, e) for p, e in zip(pts, segs)): return None
    if len(segs) >= 3:                                         # parts in a straight row or column are a list, not an arc
        cs = [(lambda b: (b[0] + b[2] / 2, b[1] + b[3] / 2))(_xfrm(e)) for e in segs]
        mx = sum(c[0] for c in cs) / len(cs); my = sum(c[1] for c in cs) / len(cs)
        sxx = sum((c[0] - mx) ** 2 for c in cs); syy = sum((c[1] - my) ** 2 for c in cs); sxy = sum((c[0] - mx) * (c[1] - my) for c in cs)
        t_ = 0.5 * math.atan2(2 * sxy, sxx - syy); ux, uy = math.cos(t_), math.sin(t_)
        off = max(abs(-(c[0] - mx) * uy + (c[1] - my) * ux) for c in cs); span = 2 * max(abs((c[0] - mx) * ux + (c[1] - my) * uy) for c in cs)
        if span and off / span < 0.03: return None
    def band(fit_, ps):
        if not fit_: return None
        x0_, y0_, a_, b_, t_ = fit_; c_, s2 = math.cos(t_), math.sin(t_)
        r = sorted(math.hypot(((q[0] - x0_) * c_ + (q[1] - y0_) * s2) / a_, (-(q[0] - x0_) * s2 + (q[1] - y0_) * c_) / b_) for q in ps)
        return r[len(r) // 10], r[-len(r) // 10 - 1]
    own = [q for p in pts for q in p]; extra = []
    fit = _fit_ellipse(own); bd = band(fit, own)
    others = [_poly_pts(e) for j, e in enumerate(kids) if j not in indices]
    others = [p for p in others if p]
    while (not bd or bd[0] < 0.6) and others:      # one arc alone hardly fixes its ellipse: the cycle's other segments do
        best = None
        for p in others:
            ft = _fit_ellipse(own + extra + p); b2 = band(ft, own + extra + p)
            if b2 and (best is None or b2[0] > best[0][0]): best = (b2, p, ft)
        if not best or (bd and best[0][0] <= bd[0]): break
        bd, fit = best[0], best[2]; extra += best[1]; others.remove(best[1])
    if not fit: return None
    x0, y0, ea, eb, th = fit; ct, st_ = math.cos(th), math.sin(th)
    def uv(q): dx, dy = q[0] - x0, q[1] - y0; return (dx * ct + dy * st_) / ea, (-dx * st_ + dy * ct) / eb
    rn = lambda q: math.hypot(*uv(q))
    allr = sorted(rn(q) for q in own + extra); h_ = len(allr) // 2
    inner, outer = allr[h_ // 2], allr[h_ + h_ // 2]            # the band's two edges: medians of each half
    if inner < 0.5 or outer > 1.5 or outer - inner > 0.45: return None
    inband = lambda p: sum(1 for q in p if inner * 0.85 <= rn(q) <= outer * 1.15) / len(p)
    if any(inband(p) < 0.85 for p in pts): return None       # every segment lies along the band (v2.164)
    mids = []
    for p in pts:
        us = [uv(q) for q in p]; mids.append(math.atan2(sum(v for u, v in us), sum(u for u, v in us)))
    base = mids[0]; unwrap = lambda t: base + ((t - base + math.pi) % (2 * math.pi)) - math.pi
    ang = lambda q: unwrap(math.atan2(uv(q)[1], uv(q)[0]))
    order = sorted(range(len(segs)), key=lambda i: unwrap(mids[i]))
    lohi = {i: (min(ang(q) for q in pts[i]), max(ang(q) for q in pts[i])) for i in order}
    if any(lohi[order[k + 1]][0] < lohi[order[k]][0] for k in range(len(order) - 1)): return None
    if lohi[order[-1]][1] - lohi[order[0]][0] > 1.9 * math.pi: return None
    sticks = lambda q: rn(q) > outer * 1.08 or rn(q) < inner * 0.92
    head = {i: any(sticks(q) for q in pts[i]) for i in order}   # an arrowhead's flare leaves the band
    d = -1 if head[order[0]] and not head[order[-1]] else 1   # the flow runs towards the arrowed end
    if d < 0: order.reverse()
    start = lohi[order[0]][0] if d > 0 else lohi[order[0]][1]
    end = lohi[order[-1]][1] if d > 0 else lohi[order[-1]][0]
    S = abs(end - start); m = len(order)
    gaps = [((lohi[order[k + 1]][0] - lohi[order[k]][1]) if d > 0 else (lohi[order[k]][0] - lohi[order[k + 1]][1])) for k in range(m - 1)]
    gap = max(0.0, sorted(gaps)[len(gaps) // 2]) if gaps else 0.0
    arrow_last = head[order[-1]]
    hp = [q for q in pts[order[-1]] if rn(q) > outer * 1.02 or rn(q) < inner * 0.98] if arrow_last else []
    L_last = (lohi[order[-1]][1] - lohi[order[-1]][0]) if arrow_last else None
    hl = 0.0; fo = fi = 0.0
    if hp:
        hl = (end - min(ang(q) for q in hp)) if d > 0 else (max(ang(q) for q in hp) - end)
        hl = max(0.0, min(hl, L_last * 0.8)); fo = max(rn(q) for q in pts[order[-1]]) - outer; fi = inner - min(rn(q) for q in pts[order[-1]])
    if n == m: return obj
    if n < 1: raise NeedsGenerator(_route(obj, "an arc needs at least one segment"))
    k_ = (n - 1) if arrow_last else n
    each = ((S - (n - 1) * gap - (L_last or 0)) / k_) if k_ else 0
    if k_ and each <= 0.25 * (S / m): raise NeedsGenerator(_route(obj, "too many segments for this arc"))
    def ring_pt(t, r):
        u, v = r * ea * math.cos(t), r * eb * math.sin(t)
        return (x0 + u * ct - v * st_, y0 + u * st_ + v * ct)
    def sector(a_, L, arrow):
        e_ = a_ + d * (L - hl) if arrow else a_ + d * L; K = 36
        o_ = [ring_pt(a_ + (e_ - a_) * k / K, outer) for k in range(K + 1)]
        i_ = [ring_pt(a_ + (e_ - a_) * k / K, inner) for k in range(K + 1)]
        tip = [ring_pt(e_, outer + max(fo, 0)), ring_pt(a_ + d * L, (outer + inner) / 2), ring_pt(e_, inner - max(fi, 0))] if arrow else []
        return o_ + tip + i_[::-1]
    mid_src = order[1:-1] or [order[0]]
    srcs = [order[0]] + [mid_src[j % len(mid_src)] for j in range(n - 2)] + ([order[-1]] if n >= 2 else [])
    if n == 1: srcs = [order[-1]]
    news, t = [], start
    for j, si in enumerate(srcs):
        arrow = j == len(srcs) - 1 and arrow_last
        L = L_last if arrow else each
        poly = sector(t, L, arrow); t += d * (L + gap)
        e = copy.deepcopy(segs[indices.index(indices[si])] if False else kids[indices[si]])
        xs = [q[0] for q in poly]; ys = [q[1] for q in poly]; X0, Y0 = min(xs), min(ys); W_, H_ = max(xs) - X0, max(ys) - Y0
        _set_xfrm(e, X0, Y0, W_, H_)
        path = e.find("p:spPr/a:custGeom/a:pathLst", NS)[0]; path.set("w", str(int(W_))); path.set("h", str(int(H_)))
        for c in list(path): path.remove(c)
        for k, q in enumerate(poly):
            c = etree.SubElement(path, A + ("moveTo" if k == 0 else "lnTo")); etree.SubElement(c, A + "pt", x=str(int(q[0] - X0)), y=str(int(q[1] - Y0)))
        etree.SubElement(path, A + "close")
        news.append(e)
    at = min(list(f).index(e) for e in segs)
    for e in segs: f.remove(e)
    used = {int(c.get("id")) for c in f.iter(P + "cNvPr") if (c.get("id") or "").isdigit()}
    nxt = max(used | {0}) + 1
    for k, e in enumerate(news):
        for c in e.iter(P + "cNvPr"): c.set("id", str(nxt)); nxt += 1
        f.insert(at + k, e)
    obj["id"] += f".arc{n}"; obj["extend_mode"] = "arc"
    return _store(obj, f)

def _extend_map(obj, n, indices=None):
    """v2.135: a territory map with n items instead of its labelled territories: the territories dropped are merged
    into their neighbour (the neighbour's fill, so the area reads as one), and their label and city dot are removed.
    indices: the label elements in play, in the order to keep (the last ones are dropped); default: all labels in
    reading order. A map cannot gain a territory: more items raise NeedsGenerator."""
    obj = copy.deepcopy(obj); f = _frag(obj); kids = list(f)
    E = 914400
    labels = indices or sorted([i for i, e in enumerate(kids) if _text(e) and not _filled(e) and _xfrm(e)],
                               key=lambda i: (round(_xfrm(kids[i])[1] / 200000), _xfrm(kids[i])[0]))
    if n >= len(labels):
        if n == len(labels): return obj
        raise NeedsGenerator(_route(obj, "a map cannot gain a territory"))
    cen = lambda b: (b[0] + b[2] / 2, b[1] + b[3] / 2)
    small = [i for i, e in enumerate(kids) if _xfrm(e) and _filled(e) and max(_xfrm(e)[2], _xfrm(e)[3]) <= 0.16 * E]
    terr = [i for i, e in enumerate(kids) if _xfrm(e) and _filled(e) and _geom(e) == "custom" and min(_xfrm(e)[2], _xfrm(e)[3]) > 0.3 * E]
    inside = lambda pt, b: b[0] <= pt[0] <= b[0] + b[2] and b[1] <= pt[1] <= b[1] + b[3]
    area = lambda b: b[2] * b[3]
    gone = set()
    for li in labels[n:]:
        lc = cen(_xfrm(kids[li]))
        dots = sorted(small, key=lambda i: math.dist(lc, cen(_xfrm(kids[i]))))
        dot = dots[0] if dots and math.dist(lc, cen(_xfrm(kids[dots[0]]))) < 0.6 * E else None
        pt = cen(_xfrm(kids[dot])) if dot is not None else lc
        own = sorted([i for i in terr if inside(pt, _xfrm(kids[i]))], key=lambda i: area(_xfrm(kids[i])))
        if not own: raise NeedsGenerator(_route(obj, f"no territory found under label {li}"))
        t = own[0]; tb = _xfrm(kids[t])
        def ov(i):
            b = _xfrm(kids[i]); w = min(b[0] + b[2], tb[0] + tb[2]) - max(b[0], tb[0]); h = min(b[1] + b[3], tb[1] + tb[3]) - max(b[1], tb[1])
            return max(w, 0) * max(h, 0)
        nbrs = [i for i in terr if i != t and i not in gone and ov(i) > 0 and not (inside((tb[0], tb[1]), _xfrm(kids[i])) and
                inside((tb[0] + tb[2], tb[1] + tb[3]), _xfrm(kids[i])) and area(_xfrm(kids[i])) > 3 * area(tb))]
        if nbrs:
            nb = max(nbrs, key=ov)
            src = next((c for c in kids[nb].find("p:spPr", NS) if etree.QName(c).localname in ("solidFill", "gradFill", "pattFill")), None)
            sp = kids[t].find("p:spPr", NS)
            for c in [c for c in sp if etree.QName(c).localname in ("solidFill", "gradFill", "pattFill", "noFill")]: sp.remove(c)
            if src is not None:
                ln = sp.find("a:ln", NS)
                (ln.addprevious(copy.deepcopy(src)) if ln is not None else sp.append(copy.deepcopy(src)))
        gone.add(t)
        for i in [li] + ([d for d in small if dot is not None and math.dist(cen(_xfrm(kids[d])), pt) < 0.1 * E]):
            if kids[i].getparent() is f: f.remove(kids[i])
    obj["id"] += f".x{n}"; obj["extend_mode"] = "map-merged"
    return _store(obj, f)

def _extend(obj, n, indices=None, strict=True, columns=False):
    """Change how many times the object's repeated element appears (e.g. 4 arrows -> 5).
    Each repeat moves together with its label. LINE layouts are re-spaced over the same span
    (elements shrink if they would overlap); CIRCLE layouts are re-spaced at 360/n with each copy
    rotated to its new angle."""
    obj = ungroup(obj); f = _frag(obj)
    idx = indices or _repeated(f)
    while not idx and indices is None and _expand_groups(f): idx = _repeated(f)
    mode = "shapes"
    if not idx and indices is None:
        idx, extra = _label_sets(f)
        if idx:
            mode = "labels"
            ring = _ring_shape(f, idx)
            if ring is not None:
                return _rebuild_ring(obj, f, ring, idx, n)
            kids_ = list(f)
            hosts = [e for e in kids_ if _filled(e) and _xfrm(e) and _geom(e) in ("rightArrow", "homePlate", "chevron", "custom", "notchedRightArrow", "stripedRightArrow")
                     and all(_xfrm(e)[0] <= _xfrm(kids_[i])[0] + _xfrm(kids_[i])[2] / 2 <= _xfrm(e)[0] + _xfrm(e)[2] and
                             _xfrm(e)[1] <= _xfrm(kids_[i])[1] + _xfrm(kids_[i])[3] / 2 <= _xfrm(e)[1] + _xfrm(e)[3] for i in idx)]
            if not hosts or sum(1 for e in kids_ if _filled(e)) > 2:
                raise NeedsGenerator(_route(obj, "only the labels repeat"))
    kids = list(f)
    if not idx and indices is None and any(g.find(".//a:tbl", NS) is not None for g in f.iter(P + "graphicFrame")):
        rows = len(next(g for g in f.iter(P + "graphicFrame") if g.find(".//a:tbl", NS) is not None).findall(".//a:tr", NS))
        r = table_size(obj, rows=n + 1); r["extend_mode"] = "table-rows"; return r   # n body rows + header
    if not idx:
        raise ValueError("NOT REPEATABLE: this object has no repeated part (a single drawing). "
                         "Use a generator for the pattern, or pass indices=[...] (see elements())")
    unit = _units(f, idx, columns) if mode == "shapes" else _label_units(f, idx, extra)
    if not circular_hint(f, idx): unit = _lane_units(f, idx, unit)
    # v2.113: a connector that ends on a repeat (an org-chart line into a box) belongs to that repeat: it is copied,
    # moved and removed with it, its end re-tied to the copy
    taken = set(idx) | {t for v in unit.values() for t in v}
    rid = {}
    for i in idx:
        for e in [kids[i]] + [kids[t] for t in unit[i]]:
            for c in e.iter(P + "cNvPr"): rid[c.get("id")] = i
    for j, el in enumerate(kids):
        if j in taken or el.tag != P + "cxnSp": continue
        ends = [c.get("id") for c in el.iter(A + "stCxn", A + "endCxn")]
        hit = {rid[x] for x in ends if x in rid}
        if len(hit) == 1: unit[hit.pop()].append(j)
    bbs = {i: _xfrm(kids[i]) for i in idx}
    cs = {i: (b[0] + b[2] / 2, b[1] + b[3] / 2) for i, b in bbs.items()}
    mx = sum(c[0] for c in cs.values()) / len(cs); my = sum(c[1] for c in cs.values()) / len(cs)
    rs = [math.dist(c, (mx, my)) for c in cs.values()]; rbar = sum(rs) / len(rs)
    xs = [c[0] for c in cs.values()]; ys = [c[1] for c in cs.values()]
    spread_x, spread_y = max(xs) - min(xs), max(ys) - min(ys)
    circular = len(cs) >= 3 and rbar > 0 and (max(rs) - min(rs)) / rbar < 0.3 and min(spread_x, spread_y) > 0.45 * max(spread_x, spread_y)
    if circular and strict:
        angs = sorted(math.degrees(math.atan2(c[1] - my, c[0] - mx)) % 360 for c in cs.values())
        gaps = [b - a for a, b in zip(angs, angs[1:])] + [angs[0] + 360 - angs[-1]]
        even = (max(gaps) - min(gaps)) / (360 / len(gaps)) < 0.35
        arcs = all(_geom(kids[i]) not in ("ellipse", "rect", "roundRect", "hexagon", "pentagon", "diamond", "triangle") for i in idx)
        def gap_to_centre(b):
            dx = max(b[0] - mx, 0, mx - (b[0] + b[2])); dy = max(b[1] - my, 0, my - (b[1] + b[3]))
            return math.hypot(dx, dy)
        Rout = max(math.dist((mx, my), (b[0] + b[2] / 2, b[1] + b[3] / 2)) + max(b[2], b[3]) / 2 for b in bbs.values())
        hole = min(gap_to_centre(b) for b in bbs.values()) >= 0.12 * Rout or all(
            math.dist((mx, my), (b[0] + b[2] / 2, b[1] + b[3] / 2)) > 0.45 * Rout for b in bbs.values())
        tangential = all(abs(math.dist((mx, my), (b[0] + b[2] / 2, b[1] + b[3] / 2)) - rbar) < 0.35 * rbar for b in bbs.values())
        pointy = sum(1 for i in idx if _geom(kids[i]) in ("rightArrow", "leftArrow", "upArrow", "downArrow")) == len(idx)
        Rr = max(math.dist((mx, my), p) for i in idx for p in _points(kids[i]))
        arcs = arcs and all(_is_arc_segment(kids[i], mx, my, Rr, len(idx)) for i in idx)
        if not (even and arcs and hole and tangential and not pointy):
            raise NeedsGenerator(_route(obj, "items are not ring segments", "use generator 'hubSpoke'"))
    if circular: order = sorted(idx, key=lambda i: math.atan2(cs[i][1] - my, cs[i][0] - mx))
    else:
        horiz = spread_x >= spread_y
        order = sorted(idx, key=lambda i: cs[i][0] if horiz else cs[i][1])
    insert_at = min(kids.index(kids[i]) for i in idx)
    members = {i: [kids[i]] + [kids[t] for t in unit[i]] for i in idx}
    for i in idx:
        for e in members[i]: f.remove(e)
    def clone(i): return [copy.deepcopy(e) for e in members[i]]
    def move(group, dx, dy, k=1.0, anchor=None):
        for e in group:
            b = _xfrm(e)
            if k != 1.0 and anchor:
                ncx = anchor[0] + (b[0] + b[2] / 2 - anchor[0]) * k; ncy = anchor[1] + (b[1] + b[3] / 2 - anchor[1]) * k
                _set_xfrm(e, ncx - b[2] * k / 2 + dx, ncy - b[3] * k / 2 + dy, b[2] * k, b[3] * k)
            else: _set_xfrm(e, b[0] + dx, b[1] + dy, b[2], b[3])
    new = []
    if circular:
        # Arcs can't be stretched by scaling, so the ring is rebuilt as true circular-arrow segments
        # (any n, gap between segments), reusing each original segment's fill in turn; labels follow.
        allb = [bbs[i] for i in idx]
        ux0 = min(b[0] for b in allb); uy0 = min(b[1] for b in allb)
        ux1 = max(b[0] + b[2] for b in allb); uy1 = max(b[1] + b[3] for b in allb)
        ccx, ccy = (ux0 + ux1) / 2, (uy0 + uy1) / 2; R = min(ux1 - ux0, uy1 - uy0) / 2
        thick = 0.24 * R; step = 360.0 / n; gapd = min(8.0, step * 0.12)
        a0 = math.degrees(math.atan2(cs[order[0]][1] - ccy, cs[order[0]][0] - ccx))
        fills = []
        for i in order:
            spPr = kids[i].find("p:spPr", NS)
            fl = None if spPr is None else next((c for c in spPr if etree.QName(c).localname in ("solidFill", "gradFill", "pattFill")), None)
            has_ln = spPr is not None and spPr.find("a:ln", NS) is not None
            fills.append(copy.deepcopy(fl) if fl is not None else etree.fromstring(('<a:noFill xmlns:a="%s"/>' if has_ln else '<a:solidFill xmlns:a="%s"><a:schemeClr val="accent1"/></a:solidFill>') % NS["a"]))
        labs = [[kids[t] for t in unit[i]] for i in order]
        lab_r = [math.dist(((_xfrm(l)[0] + _xfrm(l)[2] / 2), (_xfrm(l)[1] + _xfrm(l)[3] / 2)), (ccx, ccy)) for ls in labs for l in ls]
        lr = sum(lab_r) / len(lab_r) if lab_r else R * 0.7
        for j in range(n):
            mid = a0 + step * j; st = (mid - step / 2 + gapd / 2) % 360; en = (mid + step / 2 - gapd / 2) % 360
            sp = etree.fromstring(('<p:sp xmlns:p="%s" xmlns:a="%s"><p:nvSpPr><p:cNvPr id="0" name="Segment %d"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
                '<p:spPr><a:xfrm><a:off x="%d" y="%d"/><a:ext cx="%d" cy="%d"/></a:xfrm><a:prstGeom prst="circularArrow"><a:avLst>'
                '<a:gd name="adj1" fmla="val %d"/><a:gd name="adj2" fmla="val 1142319"/><a:gd name="adj3" fmla="val %d"/>'
                '<a:gd name="adj4" fmla="val %d"/><a:gd name="adj5" fmla="val %d"/></a:avLst></a:prstGeom></p:spPr></p:sp>') %
                (NS["p"], NS["a"], j + 1, ccx - R, ccy - R, 2 * R, 2 * R, thick / (2 * R) * 100000, en * 60000, st * 60000, thick / (2 * R) * 110000))
            spp = sp.find("p:spPr", NS); spp.append(copy.deepcopy(fills[j % len(fills)]))
            src_ln = kids[order[j % len(order)]].find("p:spPr/a:ln", NS)
            if src_ln is not None: spp.append(copy.deepcopy(src_ln))
            new.append(sp)
            outside = n > len(order)          # more segments than the original: labels go outside the ring
            for lab in (labs[j % len(labs)] if labs else []):
                l = copy.deepcopy(lab); b = _xfrm(l); ra = math.radians(mid)
                if outside:
                    k = max(0.6, (len(order) / n) ** 0.5)
                    for rpr in list(l.iter(A + "rPr")) + list(l.iter(A + "endParaRPr")):
                        if rpr.get("sz"): rpr.set("sz", str(max(800, int(int(rpr.get("sz")) * k / 100) * 100)))
                        sf = rpr.find("a:solidFill", NS)
                        if sf is not None: rpr.remove(sf)
                        etree.SubElement(rpr, A + "solidFill").append(etree.fromstring('<a:schemeClr xmlns:a="%s" val="tx1"/>' % NS["a"]))
                        rpr.insert(0, rpr[-1])
                    px, py = ccx + (R + thick * 0.4) * math.cos(ra), ccy + (R + thick * 0.4) * math.sin(ra)
                    c = math.cos(ra); w2 = b[2]
                    x0 = px if c > 0.25 else (px - w2 if c < -0.25 else px - w2 / 2)
                    y0 = py - b[3] / 2 if abs(c) > 0.25 else (py - b[3] if math.sin(ra) < 0 else py)
                    _set_xfrm(l, x0, y0, w2, b[3])
                    for pp in l.iter(A + "pPr"): pp.set("algn", "l" if c > 0.25 else ("r" if c < -0.25 else "ctr"))
                else:
                    _set_xfrm(l, ccx + lr * math.cos(ra) - b[2] / 2, ccy + lr * math.sin(ra) - b[3] / 2, b[2], b[3])
                new.append(l)
    else:
        if strict and not _gate_linear(bbs, order, horiz, two_ok=bool(indices) and len(indices) == 2):
            raise NeedsGenerator(_route(obj, "layout not a regular row/column"))
        key = (lambda b: b[0]) if horiz else (lambda b: b[1])
        size_of = (lambda b: b[2]) if horiz else (lambda b: b[3])
        first, last = bbs[order[0]], bbs[order[-1]]
        start, end = key(first), key(last) + size_of(last)
        size = sum(size_of(bbs[i]) for i in order) / len(order)
        gap = ((end - start) - len(order) * size) / max(1, len(order) - 1); gap0 = gap
        new_size = min(size, ((end - start) - (n - 1) * gap) / n)
        pictured = any(e.tag == P + "pic" or e.find(".//a:blip", NS) is not None for i in order for e in members[i])
        # v2.147 (G4): a row of drawn parts (a chevron beside its box, mono 27) is one repeat: each item carries a second
        # outlined or filled shape about its size along the flow. Such rows keep their size; the gaps widen
        def _drawn(e):
            sp = e.find("p:spPr", NS)
            if sp is None or e.tag != P + "sp": return False
            if _filled(e): return True
            ln = sp.find("a:ln", NS)
            if ln is not None: return ln.find("a:noFill", NS) is None
            lr = e.find("p:style/a:lnRef", NS); return lr is not None and lr.get("idx", "0") != "0"
        rowlike = all(any(m_ and _drawn(e) and _xfrm(e) and 0.6 <= size_of(_xfrm(e)) / max(size, 1) <= 1.6
                          for m_, e in enumerate(members[i])) for i in order)
        # v2.192 (B-c): round markers (a timeline's dots) keep their size too: a circle must not turn into an ellipse
        round_ = all(_geom(kids[i]) in ("ellipse", "donut", "flowChartConnector") for i in order)
        if n < len(order) and n >= 2:   # v2.105: fewer items spread over the same span instead of keeping the old pitch
            if pictured or rowlike or round_: gap = ((end - start) - n * size) / (n - 1)    # pictures (rows: v2.147) keep their size; the gaps widen
            else: new_size = ((end - start) - (n - 1) * gap) / n                    # shapes grow along the flow; the gaps stay
        elif n > len(order) and n >= 2 and ((end - start) - n * size) / (n - 1) >= 0.25 * size:
            new_size = size; gap = ((end - start) - n * size) / (n - 1)            # small items with wide gaps: the gaps give way
        if n > len(order):   # v2.113: more items that still fit inside the drawing at their own pitch keep size and pitch
            ext = max((key(_xfrm(e)) + size_of(_xfrm(e)) for e in kids if _xfrm(e)), default=end)
            # v2.192 (B-c): ... unless the added items would land on another filled part of the drawing (Deloitte 199's
            # 8th milestone under the right callout): then they are spaced over the items' own span
            mem = {id(e) for i in order for e in members[i]}
            lo_ = start + len(order) * (size + gap0) - gap0; hi_ = start + n * size + (n - 1) * gap0
            ac0 = min((bbs[i][1] if horiz else bbs[i][0]) for i in order); ac1 = max(((bbs[i][1] + bbs[i][3]) if horiz else (bbs[i][0] + bbs[i][2])) for i in order)
            def _blocks(e):
                b = _xfrm(e)
                if not b or id(e) in mem or not _filled(e): return False
                a0, a1 = (b[1], b[1] + b[3]) if horiz else (b[0], b[0] + b[2])
                return key(b) < hi_ and key(b) >= lo_ - 0.5 * size and a0 < ac1 and a1 > ac0   # beyond the list, not a panel behind it
            if start + n * size + (n - 1) * gap0 <= ext + 0.02 * size and not any(_blocks(e) for e in f):
                new_size = size; gap = gap0
        if new_size < size * 0.35:
            new_size = size * 0.35; gap = ((end - start) - n * new_size) / max(1, n - 1)
        k = new_size / size
        for j in range(n):
            src = order[min(j, len(order) - 1)] if j < len(order) else order[len(order) // 2]
            g = clone(src); b = bbs[src]; c = cs[src]
            # scale the unit along the flow axis only for the shape; labels keep height, get the new width
            shape_start = start + j * (new_size + gap)
            pic0 = g[0].tag == P + "pic" or g[0].find(".//a:blip", NS) is not None
            for m_, e in enumerate(g):
                eb = _xfrm(e)
                same_box = m_ and all(abs(eb[t] - b[t]) <= 0.1 * max(b[2], b[3]) for t in range(4))   # v2.113: its outline
                if m_ == 0 or same_box:                                # the repeated shape (and a frame on it): shrinks along the flow
                    if pic0 and k < 1:                                 # v2.113: a picture keeps its aspect (and its frame with it)
                        off_ = ((eb[0] - b[0]) * k, (eb[1] - b[1]) * k)
                        if horiz: _set_xfrm(e, shape_start + off_[0], b[1] + off_[1], eb[2] * k, eb[3] * k)
                        else: _set_xfrm(e, b[0] + off_[0], shape_start + off_[1], eb[2] * k, eb[3] * k)
                    elif horiz: _set_xfrm(e, shape_start + (eb[0] - b[0]) * k, eb[1], eb[2] * k, eb[3])
                    else: _set_xfrm(e, eb[0], shape_start + (eb[1] - b[1]) * k, eb[2], eb[3] * k)
                elif k != 1 and key(eb) >= key(b) - 0.15 * size and key(eb) + size_of(eb) <= key(b) + 1.15 * size and (
                        e.tag == P + "cxnSp" or size_of(eb) >= 0.5 * size):
                    # v2.178 (B3): a part lying along the item's own span (the bracket under and beside a column, its
                    # detail box) narrows with it instead of keeping its width as a label does (RB 8, variation 4)
                    nk = shape_start + (key(eb) - key(b)) * k
                    if horiz: _set_xfrm(e, nk, eb[1], eb[2] * k, eb[3])
                    else: _set_xfrm(e, eb[0], nk, eb[2], eb[3] * k)
                elif e.tag == P + "cxnSp": move([e], (shape_start - key(b)) if horiz else 0, 0 if horiz else (shape_start - key(b)))
                else:                                                  # its labels: keep their size unless wider than a slot
                    off = key(eb) + size_of(eb) / 2 - key(b)                  # label centre relative to its shape
                    if 0 <= off <= size: ncen = shape_start + off / size * new_size  # on the shape: keeps its relative place
                    elif off < 0: ncen = shape_start + off                         # before or after it: keeps its distance (v2.105)
                    else: ncen = shape_start + new_size + (off - size)
                    ew = min(size_of(eb), new_size + gap * 0.9) if size_of(eb) > new_size + gap else size_of(eb)
                    if horiz: _set_xfrm(e, ncen - ew / 2, eb[1], ew, eb[3])
                    else: _set_xfrm(e, eb[0], ncen - ew / 2, eb[2], ew)
            if j >= len(order) or src != order[j]: _fresh_ids(f, new, g)
            new += g
    for j, e in enumerate(new): f.insert(insert_at + j, e)
    obj["id"] += f".x{n}"; obj["extend_mode"] = "ring-rebuilt" if circular else mode
    return _store(obj, f)

def set_cell_style(obj, cells, like, which=0):
    """v2.133: give table cells the look of another cell of the same table: its fill and its text colour, weight and
    size (a highlighted day moving to another date, a status cell turning green). cells: [(row, col), ...];
    like: (row, col) of the cell whose look they take, as the table is before this call; which: the table's index in
    the object. Text stays as it is. Row and column count from 0, the header row included."""
    obj = copy.deepcopy(obj); f = _frag(obj)
    gfs = [g for g in f.iter(P + "graphicFrame") if g.find(".//a:tbl", NS) is not None]
    if not gfs: raise ValueError("object has no table")
    rows = gfs[which].find(".//a:tbl", NS).findall("a:tr", NS)
    cell = lambda r, c: rows[r].findall("a:tc", NS)[c]
    src = copy.deepcopy(cell(*like))
    fill_tags = ("noFill", "solidFill", "gradFill", "blipFill", "pattFill", "grpFill")
    s_fill = next((e for e in (src.find("a:tcPr", NS) if src.find("a:tcPr", NS) is not None else []) if etree.QName(e).localname in fill_tags), None)
    s_rpr = src.find(".//a:r/a:rPr", NS) if src.find(".//a:r/a:rPr", NS) is not None else src.find(".//a:endParaRPr", NS)
    for r, c in cells:
        tc = cell(r, c); pr = tc.find("a:tcPr", NS)
        if pr is None: pr = etree.SubElement(tc, A + "tcPr")
        for e in [e for e in pr if etree.QName(e).localname in fill_tags]: pr.remove(e)
        if s_fill is not None:   # the fill goes after the borders (lnL ... lnBlToTr), before the rest
            after = [e for e in pr if etree.QName(e).localname.startswith("ln")]
            (after[-1].addnext(copy.deepcopy(s_fill)) if after else pr.insert(0, copy.deepcopy(s_fill)))
        if s_rpr is not None:
            for rp in list(tc.iter(A + "rPr")) + list(tc.iter(A + "endParaRPr")):
                for k in ("b", "sz", "i"):
                    if s_rpr.get(k) is not None: rp.set(k, s_rpr.get(k))
                    elif k in rp.attrib: del rp.attrib[k]
                for e in [e for e in rp if etree.QName(e).localname in ("solidFill", "noFill")]: rp.remove(e)
                sf = s_rpr.find("a:solidFill", NS)
                if sf is not None:
                    ln = rp.find("a:ln", NS)
                    (ln.addnext(copy.deepcopy(sf)) if ln is not None else rp.insert(0, copy.deepcopy(sf)))
    return _store(obj, f)

def table_size(obj, rows=None, cols=None, which=0, keep_height=None):
    """Resize a stored table: add rows/columns (copies of the last body row/column, emptied) or remove them.
    The table keeps its total width (columns re-divided) and grows in height by row height. v2.200 (held7 B gap, H02):
    with rows removed it keeps its height (keep_height=True): the remaining rows grow in proportion, and the parts lying
    on them (photos, icons, outline boxes) follow their rows (a picture or a text box keeps its size and moves with its
    row's centre; a shape without text stretches with the rows), so no blank band is left where the row was;
    keep_height=False shrinks the table instead. Default (None): keep the height unless the object holds other tables
    (calendar months side by side, held2 H02: their rows keep one height).
    v2.183: a merge that reaches the last row or column grows with an added one and shrinks with a removed one."""
    obj = copy.deepcopy(obj); f = _frag(obj)
    gfs = [g for g in f.iter(P + "graphicFrame") if g.find(".//a:tbl", NS) is not None]
    if not gfs: raise ValueError("object has no table")
    gf = gfs[which]; tbl = gf.find(".//a:tbl", NS); grid = tbl.find("a:tblGrid", NS)
    trs = tbl.findall("a:tr", NS)
    def empty(el):
        for t in el.iter(A + "t"): t.text = ""
        return el
    def fills(tr):   # each cell's fill colour (the store's private attributes aside)
        return tuple(tuple((etree.QName(c).localname, c.get("val")) for c in f_.iter()) if f_ is not None else ()
                     for f_ in (tc.find("a:tcPr/a:solidFill", NS) for tc in tr.findall("a:tc", NS)))
    # v2.183 (B5): merged cells. Each row has one a:tc per grid column (merge continuations included), so cell j of
    # every row is grid column j. A row or column added inside a merge's reach joins the merge (its origin's
    # rowSpan or gridSpan grows); one removed from it leaves the merge (the span shrinks)
    def _span(origin, att, d):
        v = int(origin.get(att, "1")) + d
        if v > 1: origin.set(att, str(v))
        else: origin.attrib.pop(att, None)
    def _v_origin(r_i, j):          # the cell starting the vertical merge that cell (r_i, j) continues
        for k in range(r_i - 1, -1, -1):
            c = trs[k].findall("a:tc", NS)[j]
            if c.get("vMerge") != "1": return c if int(c.get("rowSpan", "1")) > 1 else None
        return None
    def _h_origin(tr, j):
        cs_ = tr.findall("a:tc", NS)
        for k in range(j - 1, -1, -1):
            if cs_[k].get("hMerge") != "1": return cs_[k] if int(cs_[k].get("gridSpan", "1")) > 1 else None
        return None
    if rows is not None:
        # banded rows (fills alternate): a new row copies the row two above, so the bands go on alternating
        banded = len(trs) >= 3 and fills(trs[-1]) != fills(trs[-2]) and fills(trs[-1]) == fills(trs[-3])
        while len(trs) < rows:
            src = trs[-2] if banded else trs[-1]
            nr = empty(copy.deepcopy(src))
            if banded:   # the copied row's own top rule belongs to its place; take the last row's top edge instead
                for tc_new, tc_last in zip(nr.findall("a:tc", NS), trs[-1].findall("a:tc", NS)):
                    pn, pl = tc_new.find("a:tcPr", NS), tc_last.find("a:tcPr", NS)
                    if pn is None or pl is None: continue
                    old = pn.find("a:lnT", NS); new = pl.find("a:lnT", NS)
                    if old is not None: pn.remove(old)
                    if new is not None: pn.insert(0, copy.deepcopy(new))
            last = trs[-1].findall("a:tc", NS)
            for j, tc in enumerate(nr.findall("a:tc", NS)):
                tc.attrib.pop("rowSpan", None)
                in_merge = j < len(last) and (last[j].get("vMerge") == "1" or int(last[j].get("rowSpan", "1")) > 1)
                if in_merge and (src is trs[-1] or tc.get("vMerge") == "1"):   # the merge above reaches the new row
                    o_ = last[j] if last[j].get("vMerge") != "1" else _v_origin(len(trs) - 1, j)
                    if o_ is not None: _span(o_, "rowSpan", 1); tc.set("vMerge", "1"); continue
                tc.attrib.pop("vMerge", None)
            tbl.insert(list(tbl).index(trs[-1]) + 1, nr); trs.append(nr)
        hs0 = [int(tr.get("h", "370840")) for tr in trs]
        while len(trs) > max(1, rows):
            for j, tc in enumerate(trs[-1].findall("a:tc", NS)):
                if tc.get("vMerge") == "1":
                    o_ = _v_origin(len(trs) - 1, j)
                    if o_ is not None: _span(o_, "rowSpan", -1)
            tbl.remove(trs.pop())
        if keep_height is None: keep_height = len(gfs) == 1
        if keep_height and len(trs) < len(hs0) and sum(hs0[:len(trs)]):
            kept = sum(hs0[:len(trs)]); k = sum(hs0) / kept; gb = _xfrm(gf); ty = gb[1]; tol = 0.02 * kept
            for tr, h_ in zip(trs, hs0): tr.set("h", str(int(round(h_ * k))))
            for e in list(f):
                b = _xfrm(e)
                if e is gf or not b or b[1] < ty - tol or b[1] + b[3] > ty + kept + tol: continue
                if b[2] > 0.9 * gb[2] and b[3] > 0.9 * kept: continue                   # a panel behind the table
                if e.tag == P + "pic" or e.tag == P + "grpSp" or _text(e).strip():
                    _set_xfrm(e, b[0], ty + (b[1] + b[3] / 2 - ty) * k - b[3] / 2, b[2], b[3])
                else:
                    _set_xfrm(e, b[0], ty + (b[1] - ty) * k, b[2], b[3] * k)
    if cols is not None:
        gcs = grid.findall("a:gridCol", NS); total = sum(int(g.get("w")) for g in gcs)
        while len(gcs) < cols:
            ng = copy.deepcopy(gcs[-1]); grid.append(ng); gcs.append(ng)
            for tr in tbl.findall("a:tr", NS):
                lt = tr.findall("a:tc", NS)[-1]; nc = empty(copy.deepcopy(lt)); nc.attrib.pop("gridSpan", None)
                if lt.get("hMerge") == "1" or int(lt.get("gridSpan", "1")) > 1:      # a merge reaching the last column grows
                    o_ = lt if lt.get("hMerge") != "1" else _h_origin(tr, len(tr.findall("a:tc", NS)) - 1)
                    if o_ is not None:
                        _span(o_, "gridSpan", 1); nc.set("hMerge", "1")
                tr.append(nc)
        while len(gcs) > max(1, cols):
            grid.remove(gcs.pop())
            for tr in tbl.findall("a:tr", NS):
                lt = tr.findall("a:tc", NS)[-1]
                if lt.get("hMerge") == "1":
                    o_ = _h_origin(tr, len(tr.findall("a:tc", NS)) - 1)
                    if o_ is not None: _span(o_, "gridSpan", -1)
                tr.remove(lt)
        first = int(gcs[0].get("w")) if len(gcs) > 2 else None
        rest = (total - (first or 0)) / (len(gcs) - (1 if first else 0))
        for i, g in enumerate(gcs): g.set("w", str(int(first if (first and i == 0) else rest)))
        # The data columns now share one width, so their paragraph indents must match too: a source that placed its
        # numbers with a right indent on some columns only (C03) would otherwise space them unevenly. Each data
        # column's indents are set to the smallest found among them (per side), so the text keeps its alignment.
        # v2.198 (held7 B gap, H02): row by row and paragraph by paragraph (k-th paragraph of each cell), so a row
        # whose text is indented (bullets with a hanging indent, a PDF-made table centred with marL) keeps its own
        # indent; before, every row took the smallest of the whole table (0) and went flush left.
        data = range(1 if first else 0, len(gcs))
        for tr in tbl.findall("a:tr", NS):
            tcs = tr.findall("a:tc", NS)
            cells = [[p_ for p_ in tcs[j].iter(A + "p")] for j in data if j < len(tcs)]
            for k in range(max((len(c) for c in cells), default=0)):
                ps = [c[k] for c in cells if k < len(c)]
                txt = [p_ for p_ in ps if p_.find(".//a:t", NS) is not None and _para_text(p_).strip()] or ps
                for side in ("marR", "marL"):
                    seen = [int(p_.find("a:pPr", NS).get(side, 0)) if p_.find("a:pPr", NS) is not None else 0 for p_ in txt]
                    low = min(seen) if seen else 0
                    for p_ in ps:
                        pp = p_.find("a:pPr", NS)
                        if pp is None:
                            if not low: continue
                            pp = etree.Element(A + "pPr"); p_.insert(0, pp)
                        if low: pp.set(side, str(low))
                        else: pp.attrib.pop(side, None)
    h = sum(int(tr.get("h", "370840")) for tr in tbl.findall("a:tr", NS))
    xf = gf.find("p:xfrm", NS); xf.find("a:ext", NS).set("cy", str(h))
    obj["id"] += ".t" + (f"r{rows}" if rows is not None else "") + (f"c{cols}" if cols is not None else "")
    return _store(obj, f)

def circular_hint(f, idx):
    kids = list(f); cs = [((_xfrm(kids[i])[0] + _xfrm(kids[i])[2] / 2), (_xfrm(kids[i])[1] + _xfrm(kids[i])[3] / 2)) for i in idx]
    mx = sum(c[0] for c in cs) / len(cs); my = sum(c[1] for c in cs) / len(cs)
    rs = [math.dist(c, (mx, my)) for c in cs]; rbar = sum(rs) / len(rs)
    sx = max(c[0] for c in cs) - min(c[0] for c in cs); sy = max(c[1] for c in cs) - min(c[1] for c in cs)
    return len(cs) >= 3 and rbar > 0 and (max(rs) - min(rs)) / rbar < 0.3 and min(sx, sy) > 0.45 * max(sx, sy)

def _label_sets(f):
    """When no shape repeats: the repeated element is the LABELS (text-only boxes of the same size).
    Returns (main set, other sets of the same count to move along with it)."""
    kids = list(f); cl = {}
    for i, el in enumerate(kids):
        bb = _xfrm(el)
        if not bb or _filled(el) or etree.QName(el).localname != "sp": continue
        cl.setdefault((round(bb[2] / 120000), round(bb[3] / 60000)), []).append(i)
    sets = sorted([v for v in cl.values() if len(v) >= 3], key=len, reverse=True)
    if not sets: return None, []
    main = sets[0]; extra = [v for v in sets[1:] if len(v) == len(main)]
    return main, extra

def _label_units(f, idx, extra):
    kids = list(f); unit = {i: [] for i in idx}
    cen = lambda i: ((_xfrm(kids[i])[0] + _xfrm(kids[i])[2] / 2), (_xfrm(kids[i])[1] + _xfrm(kids[i])[3] / 2))
    for st in extra:
        free = set(st)
        for i in idx:
            j = min(free, key=lambda j: math.dist(cen(i), cen(j))); unit[i].append(j); free.discard(j)
    return unit

def _ring_shape(f, labels):
    """A single big filled shape that the labels sit around/inside in a circle = a ring drawn as one shape."""
    kids = list(f)
    big = [(i, _xfrm(e)) for i, e in enumerate(kids) if _filled(e) and _xfrm(e)]
    if not big: return None
    i, b = max(big, key=lambda x: x[1][2] * x[1][3])
    if not (0.75 < b[2] / max(b[3], 1) < 1.33) or len(labels) < 3 or not _is_ring_geom(kids[i]): return None
    cx, cy = b[0] + b[2] / 2, b[1] + b[3] / 2
    ds = [math.dist((cx, cy), ((_xfrm(kids[j])[0] + _xfrm(kids[j])[2] / 2), (_xfrm(kids[j])[1] + _xfrm(kids[j])[3] / 2))) for j in labels]
    m = sum(ds) / len(ds)
    return i if m > 0.2 * b[2] and (max(ds) - min(ds)) / m < 0.45 else None

def _rebuild_ring(obj, f, ring_i, labels, n):
    """Ring drawn as one shape: replace it with n circular-arrow segments in its colour; labels re-spaced around."""
    kids = list(f); ring = kids[ring_i]; b = _xfrm(ring)
    cx, cy, R = b[0] + b[2] / 2, b[1] + b[3] / 2, min(b[2], b[3]) / 2
    spPr = ring.find("p:spPr", NS)
    fl = None if spPr is None else next((c for c in spPr if etree.QName(c).localname in ("solidFill", "gradFill", "pattFill")), None)
    ln = None if spPr is None else spPr.find("a:ln", NS)
    if fl is None and ln is None: fl = etree.fromstring('<a:solidFill xmlns:a="%s"><a:schemeClr val="accent1"/></a:solidFill>' % NS["a"])
    labs = sorted(labels, key=lambda j: math.atan2((_xfrm(kids[j])[1] + _xfrm(kids[j])[3] / 2) - cy, (_xfrm(kids[j])[0] + _xfrm(kids[j])[2] / 2) - cx))
    lc = lambda j: ((_xfrm(kids[j])[0] + _xfrm(kids[j])[2] / 2), (_xfrm(kids[j])[1] + _xfrm(kids[j])[3] / 2))
    lr = sum(math.dist(lc(j), (cx, cy)) for j in labs) / len(labs)
    a0 = math.degrees(math.atan2(lc(labs[0])[1] - cy, lc(labs[0])[0] - cx))
    pos = kids.index(ring)
    templ = [copy.deepcopy(kids[j]) for j in labs]
    for j in sorted(labs + [ring_i], reverse=True): f.remove(kids[j])
    thick = 0.22 * R; step = 360.0 / n; gapd = min(8.0, step * 0.12); new = []
    for j in range(n):
        mid = a0 + step * j; st = (mid - step / 2 + gapd / 2) % 360; en = (mid + step / 2 - gapd / 2) % 360
        sp = etree.fromstring(('<p:sp xmlns:p="%s" xmlns:a="%s"><p:nvSpPr><p:cNvPr id="0" name="Segment %d"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            '<p:spPr><a:xfrm><a:off x="%d" y="%d"/><a:ext cx="%d" cy="%d"/></a:xfrm><a:prstGeom prst="circularArrow"><a:avLst>'
            '<a:gd name="adj1" fmla="val %d"/><a:gd name="adj2" fmla="val 1142319"/><a:gd name="adj3" fmla="val %d"/>'
            '<a:gd name="adj4" fmla="val %d"/><a:gd name="adj5" fmla="val %d"/></a:avLst></a:prstGeom></p:spPr></p:sp>') %
            (NS["p"], NS["a"], j + 1, cx - R, cy - R, 2 * R, 2 * R, thick / (2 * R) * 100000, en * 60000, st * 60000, thick / (2 * R) * 110000))
        spp = sp.find("p:spPr", NS)
        spp.append(copy.deepcopy(fl) if fl is not None else etree.fromstring('<a:noFill xmlns:a="%s"/>' % NS["a"]))
        if ln is not None: spp.append(copy.deepcopy(ln))
        new.append(sp)
        l = copy.deepcopy(templ[j % len(templ)]); lb = _xfrm(l); ra = math.radians(mid)
        _set_xfrm(l, cx + lr * math.cos(ra) - lb[2] / 2, cy + lr * math.sin(ra) - lb[3] / 2, lb[2], lb[3]); new.append(l)
    for k, e in enumerate(new): f.insert(pos + k, e)
    obj["id"] += f".x{n}"; obj["extend_mode"] = "ring-rebuilt"
    return _store(obj, f)

def recolour_elements(obj, indices, role):
    """Give chosen parts one role (e.g. highlight one province of a map, one arrow of a cycle)."""
    obj = ungroup(obj); f = _frag(obj); kids = list(f)
    for i in indices:
        el = kids[i]
        for sf in el.iter(A + "solidFill"):
            if sf.getparent().tag in (P + "spPr", P + "grpSpPr") or etree.QName(sf.getparent()).localname == "spPr":
                for c in list(sf): sf.remove(c)
                etree.SubElement(sf, A + "schemeClr", val=role)
    return _store(obj, f)

def slots(obj):
    """Fillable text slots in reading order: [(index, hint)] (same order set_texts fills; table cells last, hint "cell r,c")."""
    marker = "\u2063"; o = set_texts(obj, [marker + str(i) for i in range(500)])
    f = _frag(o); found = []
    for tb in f.iter(P + "txBody", A + "txBody"):
        t = "".join(x.text or "" for x in tb.iter(A + "t"))
        if t.startswith(marker):
            if tb.tag == A + "txBody":   # a table cell: "cell <row>,<column>"
                tc = tb.getparent(); tr = tc.getparent()
                hint = f"cell {list(tr.getparent().findall('a:tr', NS)).index(tr)},{list(tr.findall('a:tc', NS)).index(tc)}"
            else:
                c = tb.getparent().find("p:nvSpPr/p:cNvPr", NS); hint = c.get("name", "")[6:] if c is not None else ""
            found.append((int(t[1:]), hint))
    return sorted(found)

def _cell_bodies(f):
    """Table cells' text bodies (a:tc/a:txBody), table by table in document order, each table row by row."""
    out = []
    for tbl in f.iter(A + "tbl"):
        for tr in tbl.findall("a:tr", NS):
            for tc in tr.findall("a:tc", NS):
                if tc.get("hMerge") == "1" or tc.get("vMerge") == "1": continue   # covered by a merged cell
                tb = tc.find("a:txBody", NS)
                if tb is None: tb = etree.SubElement(tc, A + "txBody"); etree.SubElement(tb, A + "bodyPr"); etree.SubElement(tb, A + "lstStyle")
                out.append(tb)
    return out

def _para_text(p_): return "".join(t.text or "" for t in p_.iter(A + "t"))

def _run_groups(rs):
    """Template runs grouped by format: consecutive runs whose rPr differ only in spacing/bookkeeping (PDF imports cut
    text into one run per word) count as one run. Returns one representative rPr per group."""
    def key(r):
        rp = r.find("a:rPr", NS)
        if rp is None: return ""
        rp = copy.deepcopy(rp)
        for a in ("spc", "dirty", "err", "lang", "noProof", "kern"): rp.attrib.pop(a, None)
        return etree.tostring(rp)
    groups = []
    for r in rs:
        k = key(r)
        if not groups or groups[-1][0] != k: groups.append((k, r.find("a:rPr", NS)))
    return [g[1] for g in groups]

def _fill_para(tmpl, line, keep_marR=True):
    """One paragraph from its template: the template's own pPr, and run k in the format of template run k
    (runs of one format count as one; the last for any further run). `line` is a string (one run) or a list of
    strings (runs). keep_marR=False drops the paragraph's right margin (a PDF import's line-break margin)."""
    runs = line if isinstance(line, (list, tuple)) else [line]
    np_ = copy.deepcopy(tmpl)
    rprs = _run_groups([r for r in np_ if r.tag in (A + "r", A + "fld")])
    for r in list(np_):
        if r.tag in (A + "r", A + "fld", A + "br"): np_.remove(r)
    if not keep_marR and np_.find("a:pPr", NS) is not None: np_.find("a:pPr", NS).attrib.pop("marR", None)
    end = np_.find("a:endParaRPr", NS)
    for k, text in enumerate(runs):
        r = etree.Element(A + "r")
        src = rprs[min(k, len(rprs) - 1)] if rprs else None
        if src is None and end is not None: src = end
        if src is not None:
            rp = copy.deepcopy(src); rp.tag = A + "rPr"
            if "spc" in rp.attrib: del rp.attrib["spc"]   # letter spacing fitted to the old words (PDF imports)
            r.append(rp)
        for j, piece in enumerate(text.split("\v")):   # v2.111: "\v" is a line break inside the paragraph (a:br)
            if j:
                br = etree.Element(A + "br")
                if r.find("a:rPr", NS) is not None: br.append(copy.deepcopy(r.find("a:rPr", NS)))
                if end is not None: end.addprevious(br)
                else: np_.append(br)
                r = copy.deepcopy(r); r.remove(r.find("a:t", NS))
            if not j: etree.SubElement(r, A + "t").text = piece
            else: etree.SubElement(r, A + "t").text = piece
            if end is not None: end.addprevious(r)
            else: np_.append(r)
    return np_

def _norm_text(tb):
    return re.sub(r"[ \t]+", " ", "\n".join(_para_text(p_) for p_ in tb.findall("a:p", NS)).strip())

def _fixed_bodies(f, skip, pos, empty=False):
    """Text bodies the slots do not cover: boxes with text in reading order, then table cells."""
    boxes = [tb for tb in f.iter(P + "txBody") if id(tb) not in skip and "".join(t.text or "" for t in tb.iter(A + "t")).strip()]
    boxes.sort(key=pos)
    cells = [tb for tb in _cell_bodies(f) if id(tb) not in skip and "".join(t.text or "" for t in tb.iter(A + "t")).strip()]
    if not empty: return boxes + cells
    # v2.206 (held8 B gap, H03): then, when asked (fixed_texts(obj, empty=True)), the shapes whose text body is empty
    # (BearingPoint 48's circles), in reading order, so a copy can put labels in them; listed last, so the indices of
    # the boxes and cells above do not move
    empty = [tb for tb in f.iter(P + "txBody") if id(tb) not in skip and tb.getparent().tag == P + "sp"
             and not "".join(t.text or "" for t in tb.iter(A + "t")).strip()
             and tb.getparent().find("p:spPr/a:prstGeom", NS) is not None and tb.getparent().find("p:spPr/a:prstGeom", NS).get("prst") not in ("line", "straightConnector1")
             and (_xfrm(tb.getparent()) or [0, 0, 0, 0])[2] > 0 and (_xfrm(tb.getparent()) or [0, 0, 0, 0])[3] > 0]
    empty.sort(key=pos)
    return boxes + cells + empty

def _reading_pos(tb):
    """(row, x) of a text body on the slide, through any groups: the reading order set_texts uses."""
    el = tb.getparent()
    if el.tag == A + "tc": return (0, 0)
    bb = _xfrm(el) or [0, 0, 0, 0]; par = el.getparent()
    while par is not None and etree.QName(par).localname == "grpSp":
        xf = par.find("p:grpSpPr/a:xfrm", NS)
        if xf is None: break
        o, e_, co, ce = (xf.find("a:" + t, NS) for t in ("off", "ext", "chOff", "chExt"))
        sx = int(e_.get("cx")) / max(1, int(ce.get("cx"))); sy = int(e_.get("cy")) / max(1, int(ce.get("cy")))
        bb = [int(o.get("x")) + (bb[0] - int(co.get("x"))) * sx, int(o.get("y")) + (bb[1] - int(co.get("y"))) * sy, bb[2] * sx, bb[3] * sy]
        par = par.getparent()
    return (round(bb[1] / 200000), bb[0])

def slot_boxes(obj):
    """v2.147: [(i, (x, y, w, h) in inches)] of the slots in the order set_texts fills them, so a build can hand
    each text to the right box (rows whose parts share a top edge read left to right, others top to bottom)."""
    marks = [f"\u2063{i}\u2063" for i in range(400)]
    f = _frag(set_texts(obj, marks)); out = []
    for tb in f.iter(P + "txBody"):
        t = "".join(x.text or "" for x in tb.iter(A + "t"))
        m = re.search("\u2063(\\d+)\u2063", t)
        if not m: continue
        el = tb.getparent(); bb = _xfrm(el) or [0, 0, 0, 0]; par = el.getparent()
        while par is not None and etree.QName(par).localname == "grpSp":
            xf = par.find("p:grpSpPr/a:xfrm", NS)
            if xf is None: break
            o_, e_, co, ce = (xf.find("a:" + k, NS) for k in ("off", "ext", "chOff", "chExt"))
            sx = int(e_.get("cx")) / max(1, int(ce.get("cx"))); sy = int(e_.get("cy")) / max(1, int(ce.get("cy")))
            bb = [int(o_.get("x")) + (bb[0] - int(co.get("x"))) * sx, int(o_.get("y")) + (bb[1] - int(co.get("y"))) * sy, bb[2] * sx, bb[3] * sy]
            par = par.getparent()
        out.append((int(m.group(1)), tuple(round(v / EMU, 3) for v in bb)))
    return sorted(out)

def fixed_texts(obj, empty=False):
    """[(index, text)] of the text set_texts(fixed=...) can reach beyond the slots (v2.102). empty=True (v2.206) also
    lists, after them, the shapes whose text body is empty (text ""), which set_texts(fixed={index: ...}) can fill."""
    f = _frag(obj); slot = [tb for tb in f.iter(P + "txBody") if (tb.getparent().find("p:nvSpPr/p:cNvPr", NS) is not None and tb.getparent().find("p:nvSpPr/p:cNvPr", NS).get("descr") == "slot")]
    return [(k, _norm_text(tb)) for k, tb in enumerate(_fixed_bodies(f, set(map(id, slot)), _reading_pos, empty))]

def set_texts(obj, texts, fixed=None):
    """Fill text in reading order (top-to-bottom, left-to-right), keeping each paragraph's and each run's own format.
    Uses the object's SLOTS (former filler text) when it has them; otherwise all text boxes with text, then every
    table cell (table by table, row by row), so a table is filled by passing one item per cell after the boxes.
    An item is a string, or a list with one entry per paragraph. Paragraph i takes the format (level, bullet, spacing,
    alignment) of the box's own paragraph i; further paragraphs repeat the last, or the last at level n when the entry is
    a dict {"lvl": n, "runs": ...} (taken from another box of the object when this box has none at that level). A
    paragraph entry is a string (one run) or a list of strings (runs): run k keeps the format of the original's k-th
    run of a new format (bold lead, red "Mitigation:", superscript; runs of one format count as one). A paragraph whose
    text is unchanged keeps its original runs exactly. Empty spacer paragraphs before, between (v2.197) and after the text
    stay. On new
    text, letter spacing (spc) is dropped, and in text boxes (not table cells) the paragraph's right margin (marR, a
    PDF import's line-break margin) too.
    An item None leaves that box as it is.
    fixed (v2.102): text the slots do not cover (headers, day letters, calendar cells, labels of an object that has
    slots): a dict {key: item}, where key is an index into fixed_texts(obj) or a string; a string replaces every
    non-slot box or cell whose whole text equals it (spaces collapsed, paragraphs joined by "\n"). Items as above.
    A key that matches nothing raises KeyError."""
    obj = copy.deepcopy(obj); f = _frag(obj)
    bodies = []
    for tb in f.iter(P + "txBody"):
        c = tb.getparent().find("p:nvSpPr/p:cNvPr", NS)
        if c is not None and c.get("descr") == "slot": bodies.append(tb)
    def abs_bb(tb):   # position on the slide, also for shapes nested in groups
        el = tb.getparent(); bb = _xfrm(el) or [0, 0, 0, 0]; par = el.getparent()
        while par is not None and etree.QName(par).localname == "grpSp":
            xf = par.find("p:grpSpPr/a:xfrm", NS)
            if xf is None: break
            o, e_, co, ce = (xf.find("a:" + t, NS) for t in ("off", "ext", "chOff", "chExt"))
            sx = int(e_.get("cx")) / max(1, int(ce.get("cx"))); sy = int(e_.get("cy")) / max(1, int(ce.get("cy")))
            bb = [int(o.get("x")) + (bb[0] - int(co.get("x"))) * sx, int(o.get("y")) + (bb[1] - int(co.get("y"))) * sy, bb[2] * sx, bb[3] * sy]
            par = par.getparent()
        return bb
    slotted = bool(bodies)
    if not bodies:
        bodies = [tb for tb in f.iter(P + "txBody") if "".join(t.text or "" for t in tb.iter(A + "t")).strip()]
    def pos(tb):
        bb = abs_bb(tb)
        return (round(bb[1] / 200000), bb[0])
    bodies.sort(key=pos)
    if not slotted: bodies += _cell_bodies(f)   # after the boxes: earlier indices do not move
    lvl = lambda p_: int((p_.find("a:pPr", NS).get("lvl") if p_.find("a:pPr", NS) is not None else None) or 0)
    has_t = lambda p_: p_.find(".//a:t", NS) is not None and _para_text(p_) != ""
    all_paras = [p_ for p_ in f.iter(A + "p") if has_t(p_)]
    pairs = list(zip(bodies, texts))
    if fixed:
        others = _fixed_bodies(f, set(map(id, bodies)) if slotted else set(), _reading_pos, empty=True)
        for key, item in fixed.items():
            if isinstance(key, int):
                if not 0 <= key < len(others): raise KeyError(f"fixed text index {key}: object has {len(others)} (see fixed_texts)")
                pairs.append((others[key], item))
            else:
                hit = [tb for tb in others if _norm_text(tb) == re.sub(r"[ \t]+", " ", key.strip())]
                if not hit: raise KeyError(f"fixed text {key!r} not found (see fixed_texts)")
                pairs += [(tb, item) for tb in hit]
    for tb, s_ in pairs:
        if s_ is None: continue
        paras = tb.findall("a:p", NS); lines = s_ if isinstance(s_, list) else [s_]
        if not paras: paras = [etree.SubElement(tb, A + "p")]
        runs_in = lambda p_: any(r.tag in (A + "r", A + "fld") for r in p_)
        tmpls = [p_ for p_ in paras if has_t(p_)] or [p_ for p_ in paras if runs_in(p_)] or paras[:1]
        ti = [i for i, p_ in enumerate(paras) if runs_in(p_)]   # spacers: paragraphs with no run at all
        lead = paras[:ti[0]] if ti else []                    # empty spacer paragraphs before the text stay
        trail = paras[ti[-1] + 1:] if ti else []              # and after it
        cell = tb.tag == A + "txBody"
        old_txt = _norm_text(tb)
        # v2.197 (held7 B gap, H07): empty spacer paragraphs BETWEEN the text paragraphs stay too, when the new text has
        # as many paragraphs as the old: new paragraph i is followed by the spacers that followed text paragraph i, so
        # section labels set apart by blank lines keep their rows
        txi = [i for i, p_ in enumerate(paras) if has_t(p_)]
        gaps = [paras[a + 1:b] for a, b in zip(txi, txi[1:])]
        if not any(gaps) or len(lines) != len(txi): gaps = []
        for p_ in paras: tb.remove(p_)
        for p_ in lead: tb.append(p_)
        for i, line in enumerate(lines):
            want = line.get("lvl") if isinstance(line, dict) else None
            runs = line.get("runs", line.get("text", "")) if isinstance(line, dict) else line
            if want is not None:
                same = [t for t in tmpls if lvl(t) == want]
                if i < len(tmpls) and lvl(tmpls[i]) == want: tmpl = tmpls[i]
                elif same: tmpl = same[-1]
                else:   # no paragraph at that level in this box: take one from another box of the object
                    other = [t for t in all_paras if lvl(t) == want]
                    if cell and other:   # v2.169 (G19): a table cell takes the level from a cell of its own kind:
                        def _rc(p_):     # same table, not the header row (unless it is in it), same column first
                            tc = next((a_ for a_ in p_.iterancestors() if a_.tag == A + "tc"), None)
                            if tc is None: return None
                            tr = tc.getparent(); tbl = tr.getparent()
                            return tbl, list(tbl.findall(A + "tr")).index(tr), list(tr.findall(A + "tc")).index(tc)
                        me = _rc(tb)
                        if me:
                            mine = [(t, _rc(t)) for t in other]
                            mine = [(t, r) for t, r in mine if r and r[0] is me[0] and (r[1] > 0) == (me[1] > 0)]
                            if mine: other = [t for t, r in sorted(mine, key=lambda x: (x[1][2] != me[2], abs(x[1][1] - me[1])))]
                    tmpl = other[0] if other else tmpls[min(i, len(tmpls) - 1)]
            else:
                tmpl = tmpls[min(i, len(tmpls) - 1)]
            text = "".join(runs) if isinstance(runs, (list, tuple)) else runs
            if re.sub(" +", " ", text.strip()) == re.sub(" +", " ", _para_text(tmpl).strip()): np_ = copy.deepcopy(tmpl)   # unchanged text keeps its runs (repeated spaces aside; a tab is not a space)
            else: np_ = _fill_para(tmpl, runs, keep_marR=cell)       # a text box's right margin was fitted to the old words
            if want is not None and lvl(np_) != want:
                pp = np_.find("a:pPr", NS)
                if pp is None: pp = etree.Element(A + "pPr"); np_.insert(0, pp)
                pp.set("lvl", str(want))
            tb.append(np_)
            if gaps and i < len(lines) - 1:
                for p_ in gaps[i]: tb.append(copy.deepcopy(p_))
        for p_ in trail: tb.append(p_)
        _c = tb.getparent().find("p:nvSpPr/p:cNvPr", NS)
        if not cell and not old_txt.strip() and _norm_text(tb).strip() and not (_c is not None and _c.get("descr") == "slot"):
            # v2.206 (held8 B gap, H03): a body that was empty (not a slot: a slot's filler set its format) shows nothing of its own format in the source, only an
            # import's leftovers (BearingPoint 48's circles: a hanging indent, a bullet, Times New Roman named on the
            # end mark), so new text in it gets no bullet or indent, the theme font, and sits in the shape's middle
            for p_ in tb.findall("a:p", NS):
                pp = p_.find("a:pPr", NS)
                if pp is not None:
                    for k in ("marL", "indent"): pp.attrib.pop(k, None)
                    for e in [e for e in pp if etree.QName(e).localname.startswith("bu")]: pp.remove(e)
                    tl = pp.find("a:tabLst", NS)
                    bn = etree.Element(A + "buNone"); (tl.addprevious(bn) if tl is not None else pp.append(bn))
                for e in p_.iter(A + "latin", A + "ea", A + "cs"): e.attrib.pop(DS + "f", None)
            bp = tb.find("a:bodyPr", NS)
            if bp is not None: bp.set("anchor", "ctr")
        if not cell: _keep_one_line(tb, old_txt, f)
    return _store(obj, f)

def _text_width(text, sz):
    """Rough drawn width of one line in EMU (Arial-like advance widths), for deciding whether new text still fits."""
    em = sz / 100 * 12700
    w = sum(0.556 if ch.isdigit() else 0.28 if ch in ".,:;!'|i l" else 0.67 if ch.isupper() else 1.0 if ord(ch) > 0x2e80 else 0.52
            for ch in text)
    return w * em

def _keep_one_line(tb, old, f):
    """v2.134: a one-line label or number refilled with longer text (a PDF import's box sized to its old words) must not
    wrap into the next row: it stays on one line, a number keeps its column's right edge, and when the wider box would
    run into its neighbour the text steps down to the smallest size the object already uses."""
    el = tb.getparent(); bb = _xfrm(el); new = _norm_text(tb)
    numfrag = lambda t: all(re.fullmatch(r"[-+(•]?[\d.,%\s•]+\)?", x.strip() or "0") for x in t.split("\n"))
    joined = False
    if "\n" in new and numfrag(new) and numfrag(old):   # a number the PDF import broke over two lines: one number again
        paras = [p_ for p_ in tb.findall("a:p", NS) if _para_text(p_).strip()]
        last = paras[0].findall("a:r", NS)[-1].find("a:t", NS)
        for p_ in paras[1:]:
            last.text = (last.text or "") + "".join(t.text or "" for t in p_.iter(A + "t")).replace("•", "").strip(); tb.remove(p_)
        new = _norm_text(tb); joined = True
    if not bb or not new or new == old or "\n" in new or ("\n" in old and not joined): return
    bp = tb.find("a:bodyPr", NS)
    ins = lambda a, d: int(bp.get(a, d)) if bp is not None else d
    szs = [int(r.get("sz")) for r in tb.iter(A + "rPr") if r.get("sz")] or [1800]
    sz = max(szs); line = sz / 100 * 12700 * 1.2
    if not joined and bb[3] - ins("tIns", 45720) - ins("bIns", 45720) > line * 1.6: return      # a box sized for several lines may wrap
    inner = bb[2] - ins("lIns", 91440) - ins("rIns", 91440)
    need = _text_width(new, sz)
    if need <= inner * 1.02: return
    numeric = re.fullmatch(r"[-+(]?[\d.,%\s]+\)?", new) is not None
    pp = [p_.find("a:pPr", NS) for p_ in tb.findall("a:p", NS)]
    algn = next((x.get("algn") for x in pp if x is not None and x.get("algn")), "l")
    def grown(w):
        grow = w - inner
        if algn == "r" or numeric: return [bb[0] - grow, bb[1], bb[2] + grow, bb[3]]
        if algn == "ctr": return [bb[0] - grow / 2, bb[1], bb[2] + grow, bb[3]]
        return [bb[0], bb[1], bb[2] + grow, bb[3]]
    def hits(b):
        for o_ in el.getparent():
            if o_ is el or etree.QName(o_).localname != "sp" or not _text(o_): continue
            ob = _xfrm(o_)
            if not ob: continue
            if min(b[1] + b[3], ob[1] + ob[3]) - max(b[1], ob[1]) > 0.5 * min(b[3], ob[3]) and min(b[0] + b[2], ob[0] + ob[2]) - max(b[0], ob[0]) > 0:
                return True
        return False
    nb = grown(need * 1.04)
    if hits(nb):                                     # no room: the object's own smaller size, if that fits better
        small = min([int(r.get("sz")) for r in f.iter(A + "rPr") if r.get("sz")] or [sz])
        if small < sz:
            for r in list(tb.iter(A + "rPr")) + list(tb.iter(A + "endParaRPr")): r.set("sz", str(small))
            need = _text_width(new, small); nb = grown(max(need * 1.04, inner)) if need > inner else bb
    if bp is not None:
        bp.set("wrap", "none")
        for af in bp.findall("a:spAutoFit", NS): bp.replace(af, etree.Element(A + "noAutofit"))
    if numeric and algn != "r":
        for x in pp:
            if x is not None: x.set("algn", "r")
        if not any(x is not None for x in pp):
            for p_ in tb.findall("a:p", NS): p_.insert(0, etree.Element(A + "pPr", algn="r"))
    _set_xfrm(el, *nb)

def _xl_col(i):
    """0 -> A, 25 -> Z, 26 -> AA"""
    s_ = ""
    i += 1
    while i: i, r = divmod(i - 1, 26); s_ = chr(65 + r) + s_
    return s_

def set_chart_data(obj, categories, series, chart=None, axis_titles=None):
    """Replace a stored chart's data. series = [(name, [values...]), ...]. Updates the chart's cached values
    (what PowerPoint shows) AND its embedded workbook (what 'Edit Data' opens), so they never disagree.
    v2.171: axis_titles={"x": "Year", "y": "EUR m"} sets the axes' title text ("" removes a title); a series added
    beyond the stored ones takes the next accent colour.
    v2.176: a scatter or bubble chart takes points: series = [(name, [(x, y), ...])] or [(name, [(x, y, size), ...])];
    categories are ignored for it (pass [])."""
    import base64, io
    obj = copy.deepcopy(obj); C_ = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
    # v2.145 (G8): a chart kept only as drawn shapes (a vectorised chart, "...cN" from a picture or an embedded
    # chart) has no chart part: say so, instead of StopIteration / KeyError
    if not obj.get("charts"):
        raise NeedsGenerator(f"{obj.get('id')}: no native chart in this object (drawn shapes only); its numbers cannot "
                             "be changed: build the chart with chartIn, or keep the drawing as it is")
    if chart and chart not in obj["charts"]:
        raise ValueError(f"{obj.get('id')}: no chart {chart!r}; charts here: {', '.join(obj['charts'])}")
    key = chart or next(iter(obj["charts"]))
    part = obj["charts"][key]; ct = etree.fromstring(part["xml"].encode("utf-8"))
    sers = list(ct.iter(C_ + "ser"))
    if not sers: raise ValueError("chart has no series")
    parent = sers[0].getparent()
    n0 = len(sers)
    while len(sers) < len(series):
        nw = copy.deepcopy(sers[-1]); parent.insert(list(parent).index(sers[-1]) + 1, nw); sers.append(nw)
        # v2.171 (G16): an added series gets the next accent colour of its own, not a copy of the last one's
        used = {c.get("val") for s_ in sers[:-1] for c in s_.iter(A + "schemeClr")}
        acc = next((f"accent{k}" for k in range(1, 7) if f"accent{k}" not in used), "accent%d" % ((len(sers) - 1) % 6 + 1))
        for sp in nw.findall(C_ + "spPr") + nw.findall(C_ + "marker/" + C_ + "spPr"):
            for c in list(sp.iter(A + "schemeClr")) + list(sp.iter(A + "srgbClr")):
                if c.getparent().tag == A + "solidFill":
                    sc = etree.Element(A + "schemeClr", val=acc); c.getparent().replace(c, sc)
    for extra in sers[len(series):]: parent.remove(extra)
    sers = sers[:len(series)]
    col = lambda i: chr(ord("B") + i)
    n = len(categories)
    def fill_cache(el, vals, numeric, ref):
        for child in list(el): el.remove(child)
        ref_tag = "numRef" if numeric else "strRef"; cache_tag = "numCache" if numeric else "strCache"
        r = etree.SubElement(el, C_ + ref_tag); etree.SubElement(r, C_ + "f").text = ref
        c = etree.SubElement(r, C_ + cache_tag)
        if numeric: etree.SubElement(c, C_ + "formatCode").text = "General"
        etree.SubElement(c, C_ + "ptCount", val=str(len(vals)))
        for i, v in enumerate(vals):
            p_ = etree.SubElement(c, C_ + "pt", idx=str(i)); etree.SubElement(p_, C_ + "v").text = str(v)
    # v2.176 (B1): scatter and bubble series hold points, not values against categories: each value is an (x, y) or
    # (x, y, size) tuple, written to the series' xVal, yVal and bubbleSize; categories are not used for them
    xy = sers[0].find(C_ + "yVal") is not None
    bub = xy and any(s_.find(C_ + "bubbleSize") is not None for s_ in sers)
    per = 3 if bub else 2
    xcol = lambda i, k: _xl_col(per * i + k)            # k: 0 x, 1 y, 2 size; column A is 0
    if xy:
        for i, (ser, (name, pts)) in enumerate(zip(sers, series)):
            pts = [tuple(p_) for p_ in pts]
            if any(len(p_) < (3 if bub else 2) for p_ in pts):
                raise ValueError(f"{obj.get('id')}: a {'bubble' if bub else 'scatter'} series takes "
                                 f"{'(x, y, size)' if bub else '(x, y)'} points; got {pts[:2]}")
            for t_, v in ((C_ + "idx", i), (C_ + "order", i)):
                if ser.find(t_) is not None: ser.find(t_).set("val", str(v))
            tx = ser.find(C_ + "tx")
            if tx is not None: fill_cache(tx, [name], False, f"Sheet1!${xcol(i, 1)}$1")
            m = len(pts)
            for k, tag in enumerate(("xVal", "yVal", "bubbleSize")[:per]):
                el = ser.find(C_ + tag)
                if el is None:
                    el = etree.Element(C_ + tag); y_ = ser.find(C_ + "yVal")
                    (y_.addprevious(el) if tag == "xVal" else y_.addnext(el))
                fill_cache(el, [p_[k] for p_ in pts], True, f"Sheet1!${xcol(i, k)}$2:${xcol(i, k)}${m + 1}")
            for tag in ("dPt", "dLbls/" + C_ + "dLbl"):
                for dp in ser.findall(C_ + tag):
                    if int(dp.find(C_ + "idx").get("val")) >= m: dp.getparent().remove(dp)
    # v2.192 (B-a): per-point labels written as static text (c:dLbl/c:tx/c:rich, "72%" on TrueNorth 4's market chart)
    # would keep the old numbers: each is rewritten from the new data in the form it had, a share of its column
    # ("72%" = 72% of the column's total) or the value itself (its decimals and suffix kept); text that is neither
    # stays as written
    def _num(t_):
        m_ = re.fullmatch(r"\s*([~≈]?)(-?[\d,]*\.?\d+)\s*(%?)\s*", t_ or "")
        return (m_.group(1), float(m_.group(2).replace(",", "")), m_.group(3), len(m_.group(2).split(".")[1]) if "." in m_.group(2) else 0) if m_ else None
    def _cache(ser, tag):
        out = {}
        for pt in ser.iter(C_ + "pt"):
            if pt.getparent().getparent().getparent().tag != C_ + tag: continue
            try: out[int(pt.get("idx"))] = float(pt.findtext(C_ + "v"))
            except (TypeError, ValueError): pass
        return out
    old_vals = [_cache(s_, "val") for s_ in sers]
    old_tot = {}
    for ov in old_vals:
        for k_, v_ in ov.items(): old_tot[k_] = old_tot.get(k_, 0) + v_
    new_tot = {}
    if not xy:
        for _, vals_ in series:
            for k_, v_ in enumerate(vals_):
                if isinstance(v_, (int, float)): new_tot[k_] = new_tot.get(k_, 0) + v_
    for i, (ser, (name, vals)) in enumerate(zip(sers, series)):
        if xy: break
        for dl in ser.findall(C_ + "dLbls/" + C_ + "dLbl"):
            k_ = int(dl.find(C_ + "idx").get("val")); ts = list(dl.iter(A + "t"))
            if not ts or k_ >= len(vals) or not isinstance(vals[k_], (int, float)): continue
            f_ = _num("".join(t.text or "" for t in ts))
            if not f_: continue
            pre, shown, pct, dec = f_; ov = old_vals[i].get(k_)
            if ov is None: continue
            share = 100 * ov / old_tot[k_] if old_tot.get(k_) else None
            if pct and share is not None and abs(share - shown) <= max(1.0, 0.05 * abs(shown)) and new_tot.get(k_):
                nv = 100 * vals[k_] / new_tot[k_]
            elif abs(ov - shown) <= max(0.5 * 10 ** -dec, 0.01 * abs(ov)) or (pct and abs(100 * ov - shown) <= 1):
                nv = vals[k_] * (100 if pct and abs(100 * ov - shown) <= 1 and abs(ov - shown) > 1 else 1)
            else: continue
            ts[0].text = f"{pre}{nv:,.{dec}f}{pct}"
            for t in ts[1:]: t.text = ""
        idx = ser.find(C_ + "idx"); order = ser.find(C_ + "order")
        if idx is not None: idx.set("val", str(i))
        if order is not None: order.set("val", str(i))
        tx = ser.find(C_ + "tx")
        if tx is not None: fill_cache(tx, [name], False, f"Sheet1!${col(i)}$1")
        for tag, vals_, numeric, ref in (("cat", categories, False, f"Sheet1!$A$2:$A${n + 1}"), ("val", vals, True, f"Sheet1!${col(i)}$2:${col(i)}${n + 1}")):
            el = ser.find(C_ + tag)
            if el is None: el = etree.SubElement(ser, C_ + tag)
            fill_cache(el, vals_, numeric, ref)
        for tag in ("dPt", "dLbls/" + C_ + "dLbl"):            # v2.176: data labels of dropped points go too
            for dp in ser.findall(C_ + tag):
                if int(dp.find(C_ + "idx").get("val")) >= n: dp.getparent().remove(dp)
    for key_, tags in (("x", ("catAx", "dateAx")), ("y", ("valAx",))):   # v2.171 (G16): axis titles
        want = (axis_titles or {}).get(key_)
        if want is None: continue
        axes = [ax for t_ in tags for ax in ct.iter(C_ + t_)]
        if key_ == "x" and not axes: axes = list(ct.iter(C_ + "valAx"))[:1]       # scatter: the first value axis
        if key_ == "y" and len(list(ct.iter(C_ + "valAx"))) > 1 and not list(ct.iter(C_ + "catAx")): axes = list(ct.iter(C_ + "valAx"))[1:2]
        for ax in axes:
            t = ax.find(C_ + "title")
            if t is None: continue
            if want == "": ax.remove(t); continue
            ts = list(t.iter(A + "t"))
            if ts:
                ts[0].text = want
                for x_ in ts[1:]: x_.text = ""
            else:                                    # a title with no text of its own shows "Axis Title": give it one
                tx = etree.Element(C_ + "tx"); rich = etree.SubElement(tx, C_ + "rich")
                etree.SubElement(rich, A + "bodyPr"); etree.SubElement(rich, A + "lstStyle")
                p_ = etree.SubElement(rich, A + "p"); r_ = etree.SubElement(p_, A + "r"); etree.SubElement(r_, A + "t").text = want
                t.insert(0, tx)
    part["xml"] = etree.tostring(ct, encoding="unicode")
    try:
        import openpyxl
        wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Sheet1"; ws["A1"] = ""
        if xy:                                          # v2.176: x, y (, size) columns per series
            for i, (name, pts) in enumerate(series):
                ws.cell(row=1, column=per * i + 2, value=name)
                for r, p_ in enumerate(pts):
                    for k in range(per): ws.cell(row=r + 2, column=per * i + k + 1, value=p_[k])
            categories = []
        else:
            for i, (name, vals) in enumerate(series): ws.cell(row=1, column=i + 2, value=name)
        for r, cat in enumerate(categories):
            ws.cell(row=r + 2, column=1, value=cat)
            for i, (_, vals) in enumerate(series): ws.cell(row=r + 2, column=i + 2, value=vals[r] if r < len(vals) else None)
        buf = io.BytesIO(); wb.save(buf)
        for r in part["rels"]:
            if r["type"].endswith("/package"): r["data"] = base64.b64encode(buf.getvalue()).decode(); r["ext"] = ".xlsx"
    except ImportError:
        pass
    return obj

def combine(objs, layout="row", gap=0.3 * EMU):
    """Combine several objects into ONE object, laid out in a row or column (each keeps its proportions)."""
    f = etree.Element(P + "spTree", nsmap={"a": NS["a"], "p": NS["p"], "r": NS["r"]})
    cur = 0; H = max(o["bbox"][3] for o in objs); Wm = max(o["bbox"][2] for o in objs)
    for o in objs:
        X, Y, W, Hh = o["bbox"]
        g = _group(_frag(o), X, Y, W, Hh, (cur, (H - Hh) / 2) if layout == "row" else ((Wm - W) / 2, cur), (W, Hh))
        f.append(g); cur += (W if layout == "row" else Hh) + gap
    out = dict(id="+".join(o["id"] for o in objs), deck="combined", slide=0, pattern="combined", title="", note="",
               media=sorted(set(sum((o["media"] for o in objs), []))), complete=True, n_shapes=sum(o["n_shapes"] for o in objs), text="")
    return _store(out, f)

def _group(frag, X, Y, W, H, at, size):
    g = etree.Element(P + "grpSp")
    nv = etree.SubElement(g, P + "nvGrpSpPr"); etree.SubElement(nv, P + "cNvPr", id="0", name="Object"); etree.SubElement(nv, P + "cNvGrpSpPr"); etree.SubElement(nv, P + "nvPr")
    gp = etree.SubElement(g, P + "grpSpPr"); xf = etree.SubElement(gp, A + "xfrm")
    etree.SubElement(xf, A + "off", x=str(int(at[0])), y=str(int(at[1]))); etree.SubElement(xf, A + "ext", cx=str(int(size[0])), cy=str(int(size[1])))
    etree.SubElement(xf, A + "chOff", x=str(int(X)), y=str(int(Y))); etree.SubElement(xf, A + "chExt", cx=str(int(W)), cy=str(int(H)))
    for el in list(frag): g.append(el)
    return g

# ------------------------------------------------------------------ PLACE into a deck
def _autofit(frag, kx, ky, min_pt=8):
    """After scaling, shrink each text body until its text fits its (scaled) box; never below min_pt.
    Width estimate: Arial ≈ 0.52 em per Latin char, 1.0 em per CJK char; line height 1.2 em."""
    warn = []
    for tb in frag.iter(P + "txBody"):
        sp = tb.getparent(); bb = _xfrm(sp)
        if not bb: continue
        bp = tb.find("a:bodyPr", NS)
        ins = lambda a, d: int(bp.get(a, d)) if bp is not None else d
        w = (bb[2] - ins("lIns", 91440) - ins("rIns", 91440)) * kx / 12700; h = (bb[3] - ins("tIns", 45720) - ins("bIns", 45720)) * ky / 12700
        if w <= 4: continue
        if not _filled(sp) and sp.getparent() is not None:      # a label sits on a shape: it must fit THAT shape
            lc = (bb[0] + bb[2] / 2, bb[1] + bb[3] / 2)
            hosts = [e for e in sp.getparent() if e is not sp and e.tag in SHAPE_TAGS and _filled(e) and _xfrm(e)
                     and _xfrm(e)[0] <= lc[0] <= _xfrm(e)[0] + _xfrm(e)[2] and _xfrm(e)[1] <= lc[1] <= _xfrm(e)[1] + _xfrm(e)[3]]
            if hosts:
                hb = _xfrm(min(hosts, key=lambda e: _xfrm(e)[2] * _xfrm(e)[3]))
                w = min(w, hb[2] * 0.62 * kx / 12700)
        paras = ["".join(t.text or "" for t in p_.iter(A + "t")) for p_ in tb.findall("a:p", NS)]
        if not "".join(paras).strip(): continue
        szs = [int(r.get("sz")) / 100 for r in tb.iter(A + "rPr") if r.get("sz")] or [18]
        size = max(szs); nowrap = bp is not None and bp.get("wrap") == "none"
        def need(sz):
            lines = 0; widest = 0
            for ptxt in paras:
                units = sum(1.0 if ord(c) > 0x2E80 else 0.52 for c in ptxt) * sz
                widest = max(widest, units)
                if nowrap: lines += 1; continue
                words = ptxt.split(" "); cur = 0; n = 1
                for wd in words:
                    u = sum(1.0 if ord(c) > 0x2E80 else 0.52 for c in wd + " ") * sz
                    if u > w: return False                      # a single word wider than the box: would break mid-word
                    if cur + u > w: n += 1; cur = u
                    else: cur += u
                lines += n
            if nowrap and widest > max(w, 1) * 1.05: return False
            return lines * sz * 1.2 <= max(h, sz * 1.25) * 1.15
        fit = size
        while fit > min_pt and not need(fit): fit -= 0.5
        if fit < size:
            r_ = fit / size
            for r in list(tb.iter(A + "rPr")) + list(tb.iter(A + "endParaRPr")) + list(tb.iter(A + "defRPr")):
                if r.get("sz"): r.set("sz", str(max(int(min_pt * 100), int(int(r.get("sz")) * r_ / 50) * 50)))
        if not need(fit): warn.append(("text does not fit even at %.0f pt" % min_pt, "".join(paras)[:30]))
    return warn

def _move_labels_out(frag, bbox, k, warnings):
    """Labels too long for their shape at this size: move them just outside the object (radially from its centre),
    in body-text colour, never overlapping the drawing. Returns the warnings that remain."""
    X, Y, W, H = bbox; cx, cy = X + W / 2, Y + H / 2; bad = {w[1] for w in warnings}; left = []
    for el in list(frag):
        if etree.QName(el).localname != "sp" or _filled(el): continue
        t = _text(el)
        if t[:30] not in bad: continue
        b = _xfrm(el); ex, ey = b[0] + b[2] / 2, b[1] + b[3] / 2
        a = math.atan2(ey - cy, ex - cx); rx, ry = W / 2 + 0.08 * W, H / 2 + 0.08 * H
        nx, ny = cx + rx * math.cos(a), cy + ry * math.sin(a)
        w = max(b[2], len(t) * 0.55 * 12700 * 9 / max(k, 0.05)); h = b[3]
        c = math.cos(a); x0 = nx if c > 0.3 else (nx - w if c < -0.3 else nx - w / 2)
        _set_xfrm(el, x0, ny - h / 2, w, h)
        bp = el.find("p:txBody/a:bodyPr", NS)
        if bp is not None: bp.set("wrap", "none")
        for pp in el.iter(A + "pPr"): pp.set("algn", "l" if c > 0.3 else ("r" if c < -0.3 else "ctr"))
        for rpr in el.iter(A + "rPr"):
            for sf in rpr.findall("a:solidFill", NS): rpr.remove(sf)
            sf = etree.Element(A + "solidFill"); etree.SubElement(sf, A + "schemeClr", val="tx1"); rpr.insert(0, sf)
    return left

def _one_line(el):
    """A label stored as ONE line (one paragraph with text, box no taller than one line of its largest size): its text
    must stay on one line wherever it is drawn, as in its source (v2.88; C04 'China fine jewelry annual market size and
    growth' wrapped under LibreOffice, which spaces PDF-imported runs a little wider)."""
    tb = el.find("p:txBody", NS); bb = _xfrm(el)
    if tb is None or not bb: return False
    paras = [p_ for p_ in tb.findall("a:p", NS) if _para_text(p_).strip()]
    if len(paras) != 1: return False
    szs = [int(r.get("sz")) for r in tb.iter(A + "rPr") if r.get("sz")] or [1800]
    bp = tb.find("a:bodyPr", NS); ins = lambda a, d: int(bp.get(a, d)) if bp is not None else d
    inner = bb[3] - ins("tIns", 45720) - ins("bIns", 45720)
    return inner <= max(szs) / 100 * 1.2 * 1.45 * 12700

def _strip_ds(tree):
    """Take the store's private attributes off before XML goes into a deck."""
    for e in tree.iter():
        for a in [a for a in e.attrib if a.startswith(DS)]: del e.attrib[a]
    etree.cleanup_namespaces(tree)
    return tree

TITLE_PH = ("title", "ctrTitle", "subTitle")

def _layer_index(tree, kids, layer, box):
    """Position in spTree for a newly placed object (see place(layer=...)); None = append on top."""
    if layer == "top" or not kids: return None
    if layer == "back": return list(tree).index(kids[0])
    if isinstance(layer, int): return None if layer >= len(kids) else list(tree).index(kids[max(layer, 0)])
    bx, by, bw, bh = box
    for c in kids:
        ph = c.find(".//p:nvPr/p:ph", NS)
        is_title = ph is not None and ph.get("type") in TITLE_PH
        if not (is_title or c.tag == P + "pic"): continue
        xf = c.find("p:spPr/a:xfrm", NS) if c.tag != P + "grpSp" else c.find("p:grpSpPr/a:xfrm", NS)
        if xf is None or xf.find("a:off", NS) is None:
            if is_title: return list(tree).index(c)        # inherited position: a title sits over the slide's top
            continue
        o, e = xf.find("a:off", NS), xf.find("a:ext", NS)
        x, y, w, h = int(o.get("x")), int(o.get("y")), int(e.get("cx")), int(e.get("cy"))
        if min(x + w, bx + bw) - max(x, bx) > 0 and min(y + h, by + bh) - max(y, by) > 0: return list(tree).index(c)
    return None

def _drawn_lines(el):
    """v2.187 (C12): a box whose source drew its short text on two or more lines: its height holds at least two
    lines of its largest text (1.2 em each, insets off), or its text is at least 1.3 times its width, while the
    text has more than one word, so the wrap was the source's own ("Industry / average" under a bar), not a font
    fitting a one-line label. The short-label no-wrap rule leaves such a box wrapping."""
    bb = _xfrm(el); bp = el.find("p:txBody/a:bodyPr", NS)
    if not bb or bp is None or len(_text(el).split()) < 2: return False
    if bp.get("vert") not in (None, "horz"): return False
    paras = [p_ for p_ in el.findall("p:txBody/a:p", NS) if _para_text(p_).strip()]
    if len(paras) != 1: return False                   # several paragraphs: their own lines, not a wrap
    szs = [int(r.get("sz")) for r in el.iter(A + "rPr", A + "endParaRPr") if r.get("sz")]
    if not szs:
        d = el.find("p:txBody/a:lstStyle/a:lvl1pPr/a:defRPr", NS)
        szs = [int(d.get("sz"))] if d is not None and d.get("sz") else [1800]
    line = max(szs) / 100 * 12700 * 1.2
    h = bb[3] - int(bp.get("tIns", 45720)) - int(bp.get("bIns", 45720))
    if h >= 1.75 * line: return True
    # or far too narrow for it on one line (Arial about 0.52 em a character): the source wrapped it too
    w = bb[2] - int(bp.get("lIns", 91440)) - int(bp.get("rIns", 91440))
    return bp.get("wrap") != "none" and w > 0 and len(_text(el).strip()) * 0.52 * max(szs) / 100 * 12700 >= 1.3 * w

def place(pptx_path, slide_no, obj, box_in, store_dir, keep_aspect=True, align="center", scale_text=True, out_path=None, texts=None, move_labels=True, colours="theme", layer="auto", fonts="theme"):
    """Insert obj into slide `slide_no` (1-based) of a .pptx, fitted into box_in=(x,y,w,h) inches.
    Vector scaling via a group; text sizes scaled with it (min 8 pt); media copied and linked.
    At scale 1 (the object's own size) text is not scaled and not fitted: sizes stay as stored.
    fonts (v2.111): "theme" (default) sets text in the deck's theme fonts; "original" gives back the fonts the source
    deck named on its runs (Tahoma, Calibri ...), for a copy of a slide. Symbol fonts are always kept.
    layer (v2.98): "auto" puts the object behind the slide's title placeholders and pictures it would cover (the
    first of them in the shape order), else on top; "top" always on top (the old behaviour); "back" behind every
    shape; an int puts it at that position among the slide's shapes (0 = back)."""
    X, Y, W, H = obj["bbox"]
    bx, by, bw, bh = [v * EMU for v in box_in]
    # v2.140 (G1): a straight line has width or height 0; scale it by its other side, and keep the zero side zero
    _r = lambda a, b: (a / b) if b else None
    rx, ry = _r(bw, W), _r(bh, H)
    if rx is None and ry is None: rx = ry = 1.0
    elif rx is None: rx = ry
    elif ry is None: ry = rx
    W1, H1 = (W or 1), (H or 1)                           # divisors only; a zero side stays zero below
    s = min(rx, ry) if keep_aspect else None
    tw, th = (W * s, H * s) if keep_aspect else ((bw if W else 0), (bh if H else 0))
    ax = bx + (bw - tw) / 2 if align == "center" else bx
    ay = by + (bh - th) / 2
    if texts is not None: obj = set_texts(obj, texts)
    if colours == "original": obj = original_colours(obj, _src_theme(obj, store_dir))   # v2.144: + source tx1
    if colours == "original" or fonts == "original": obj = _original_line_widths(obj, _src_theme(obj, store_dir))   # v2.162
    if fonts == "original": obj = original_fonts(obj, _src_theme(obj, store_dir))    # v2.111; v2.144: + theme font
    if fonts == "original" and _src_theme(obj, store_dir).get("deftxt"):            # v2.175 (C8): + default text style
        f_ = _frag(obj); _default_text(f_, _src_theme(obj, store_dir)["deftxt"]); obj = _store(obj, f_)
    frag = _strip_ds(_frag(obj))
    k = s if keep_aspect else min(rx, ry)
    warnings = []
    unit = abs((tw / W if W else rx) - 1) < 0.005 and abs((th / H if H else ry) - 1) < 0.005   # placed at its own size: text is left exactly as stored
    if scale_text and not unit:
        for tb in frag.iter(P + "txBody"):                 # make inherited sizes explicit so they can scale/fit
            d = tb.find("a:lstStyle/a:lvl1pPr/a:defRPr", NS)
            base = d.get("sz") if d is not None and d.get("sz") else "1800"
            for r in tb.iter(A + "r"):
                rp = r.find("a:rPr", NS)
                if rp is None: rp = etree.Element(A + "rPr"); r.insert(0, rp)
                if not rp.get("sz"): rp.set("sz", base)
        for rpr in list(frag.iter(A + "rPr")) + list(frag.iter(A + "defRPr")) + list(frag.iter(A + "endParaRPr")):
            if rpr.get("sz"): rpr.set(DS + "sz0", rpr.get("sz")); rpr.set("sz", str(max(800, int(int(rpr.get("sz")) * k / 100) * 100)))
        warnings = _autofit(frag, rx if not keep_aspect else k, ry if not keep_aspect else k)
        # v2.170 (G20): one size per original size: where autofit had to shrink one box, its siblings follow, so
        # the panels of a timeline do not end up at 14, 13.5 and 13 pt
        low = {}
        for rpr in frag.iter(A + "rPr", A + "defRPr", A + "endParaRPr"):
            if rpr.get(DS + "sz0") and rpr.get("sz"): low[rpr.get(DS + "sz0")] = min(low.get(rpr.get(DS + "sz0"), 10 ** 6), int(rpr.get("sz")))
        for rpr in frag.iter(A + "rPr", A + "defRPr", A + "endParaRPr"):
            z0 = rpr.attrib.pop(DS + "sz0", None)
            if z0 and rpr.get("sz"): rpr.set("sz", str(low[z0]))
        if warnings and move_labels: warnings = _move_labels_out(frag, obj["bbox"], k, warnings)
    for el in frag.iter(P + "sp"):            # short labels: never wrap mid-word when resized (also at scale 1: a
                                              # stored box sized to its font can wrap under another font, see v2.80)
        if obj.get("pattern") == "frame": break   # v2.112: a deck's frame is copied as drawn, wrapping included
        # v2.173 (C6): CJK text has no spaces between words: each CJK character counts as a word, so a paragraph of
        # Chinese is not taken for a short label (RB 400's pillar texts ran on one line into the next pillar)
        t_ = _text(el); n_cjk = len(re.findall(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af\uff00-\uffef]", t_))
        words = len(re.sub(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af\uff00-\uffef]", " ", t_).split()) + n_cjk
        if not _filled(el) and ((words <= 3 if n_cjk else len(t_.split()) <= 3) or _one_line(el)) and not _drawn_lines(el):
            bp = el.find("p:txBody/a:bodyPr", NS)
            if bp is not None: bp.set("wrap", "none")
    # v2.223 (held8 H02 B): a line laid out with tab stops whose last segment ends past the box's own width (Neptune
    # 7's category axis "tier-1 .. tier-4": its last stop sits beyond the box) wraps, and its last label lands on the
    # one before: a box holding such a row of short labels (three or more, none over three words) does not wrap, so
    # each label stays at its stop
    for el in frag.iter(P + "sp"):
        _tb = _xfrm(el); _bp = el.find("p:txBody/a:bodyPr", NS)
        if not _tb or _bp is None or _bp.get("wrap") == "none": continue
        _tw = _tb[2] - int(_bp.get("lIns", 91440)) - int(_bp.get("rIns", 91440))
        for p_ in el.iter(A + "p"):
            _stops = [int(t.get("pos", 0)) for t in p_.iter(A + "tab")]
            _segs = _para_text(p_).split("\t")
            if not _stops or len([x for x in _segs if x.strip()]) < 3 or any(len(x.split()) > 3 for x in _segs): continue   # a row of short labels
            _szs = [int(r.get("sz")) for r in p_.iter(A + "rPr") if r.get("sz")] or [1800]
            if max(_stops) + _text_width(_segs[-1].strip(), max(_szs)) > _tw:
                _bp.set("wrap", "none"); break
    for bp in frag.iter(A + "bodyPr"):        # a box that must not wrap must not resize either: LibreOffice 26 wraps a
        if bp.get("wrap") == "none":          # wrap="none" box that carries spAutoFit (C08 "Top priority", v2.88)
            for af in bp.findall("a:spAutoFit", NS): bp.replace(af, etree.Element(A + "noAutofit"))
    tables = []
    # v2.132: a native table keeps its place in the object's stacking: the shapes before it and after it go into
    # separate groups around it (before: one group, the tables on top, covering bars drawn over a table)
    segs, cur = [], []
    for e in list(frag):
        if etree.QName(e).localname == "graphicFrame" and e.find(".//a:tbl", NS) is not None:
            segs.append(cur); cur = []; segs.append(e)
        else: cur.append(e)
    segs.append(cur)
    for gf in [e for e in frag if etree.QName(e).localname == "graphicFrame" and e.find(".//a:tbl", NS) is not None]:
        frag.remove(gf); kx = tw / W1 if W else rx; ky = th / H1 if H else ry
        b = _xfrm(gf); _set_xfrm(gf, ax + (b[0] - X) * kx, ay + (b[1] - Y) * ky, b[2] * kx, b[3] * ky)
        for gc in gf.iter(A + "gridCol"): gc.set("w", str(int(int(gc.get("w")) * kx)))
        for tr in gf.iter(A + "tr"): tr.set("h", str(int(int(tr.get("h", "370840")) * ky)))
        tables.append(gf)
    roots = []
    for sg in segs:
        if isinstance(sg, list):
            if not sg: continue
            sub = etree.Element(P + "spTree")
            for e in sg: sub.append(e)
            if not keep_aspect and any(e.tag == P + "cxnSp" for e in sub.iter(P + "cxnSp")):
                # v2.166 (G15): stretched unevenly, connectors drawn through a scaling group are re-routed by
                # LibreOffice through the boxes they join; the stretch is written into each part instead, so every
                # connector's ends sit on its shapes at their new size
                kx_, ky_ = (tw / W if W else 1), (th / H if H else 1)
                for e in sub:
                    b_ = _xfrm(e)
                    if b_: _set_xfrm(e, ax + (b_[0] - X) * kx_, ay + (b_[1] - Y) * ky_, b_[2] * kx_, b_[3] * ky_)
                roots.append(_group(sub, ax, ay, tw, th, (ax, ay), (tw, th)))
            else:
                roots.append(_group(sub, X, Y, W, H, (ax, ay), (tw, th)))
        else: roots.append(sg)
    g = roots[0] if roots and roots[0].tag == P + "grpSp" else None
    z = zipfile.ZipFile(pptx_path); files = {n: z.read(n) for n in z.namelist()}; z.close()
    pres = etree.fromstring(files["ppt/presentation.xml"])
    prels = {r.get("Id"): r.get("Target") for r in etree.fromstring(files["ppt/_rels/presentation.xml.rels"])}
    sname = "ppt/" + prels[pres.find("p:sldIdLst", NS)[slide_no - 1].get(RNS + "id")]
    rpath = os.path.dirname(sname) + "/_rels/" + os.path.basename(sname) + ".rels"
    rels = etree.fromstring(files[rpath])
    used = {r.get("Id") for r in rels}
    media_rid = {}
    for m in _used_media(copy.deepcopy(obj)).get("media", []):   # only pictures the placed shapes use
        target = f"ppt/media/obj_{m}"
        mp = os.path.join(store_dir, "media", m)
        src = (obj.get("media_src") or {}).get(m)   # v2.112: a frame object reads its pictures from its source deck
        files[target] = (zipfile.ZipFile(src[0]).read(src[1]) if src else
                         open(mp, "rb").read() if os.path.exists(mp) else zipfile.ZipFile(os.path.join(store_dir, "media.zip")).read(m))
        rid = next(f"rIdO{i}" for i in range(1, 9999) if f"rIdO{i}" not in used); used.add(rid)
        etree.SubElement(rels, "{http://schemas.openxmlformats.org/package/2006/relationships}Relationship",
                         Id=rid, Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image", Target=f"../media/obj_{m}")
        media_rid[m] = rid
        ext = os.path.splitext(m)[1][1:].lower()
        ct = files["[Content_Types].xml"].decode()
        if f'Extension="{ext}"' not in ct:
            mime = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg", "gif": "image/gif", "emf": "image/x-emf", "wmf": "image/x-wmf", "bmp": "image/bmp", "tif": "image/tiff", "tiff": "image/tiff", "svg": "image/svg+xml"}.get(ext, "application/octet-stream")
            files["[Content_Types].xml"] = ct.replace("<Default ", f'<Default Extension="{ext}" ContentType="{mime}"/><Default ', 1).encode()
    import base64
    ctypes = files["[Content_Types].xml"].decode()
    def add_ct(partname, ctype):
        nonlocal ctypes
        if f'PartName="/{partname}"' not in ctypes: ctypes = ctypes.replace("</Types>", f'<Override PartName="/{partname}" ContentType="{ctype}"/></Types>')
    def add_default(ext, ctype):
        nonlocal ctypes
        if f'Extension="{ext}"' not in ctypes: ctypes = ctypes.replace("<Default ", f'<Default Extension="{ext}" ContentType="{ctype}"/><Default ', 1)
    chart_rid = {}
    for key, part in (obj.get("charts") or {}).items():
        n = 1
        while f"ppt/charts/chartObj{n}.xml" in files: n += 1
        cname = f"ppt/charts/chartObj{n}.xml"; crels = etree.Element("{http://schemas.openxmlformats.org/package/2006/relationships}Relationships")
        for r in part["rels"]:
            t = r["type"].split("/")[-1]; data = base64.b64decode(r["data"])
            if t == "package": tgt = f"ppt/embeddings/chartObj{n}_data{r['ext']}"; add_default(r["ext"][1:], "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" if r["ext"] == ".xlsx" else "application/octet-stream")
            elif t == "chartStyle": tgt = f"ppt/charts/styleObj{n}.xml"; add_ct(tgt, "application/vnd.ms-office.chartstyle+xml")
            elif t == "chartColorStyle": tgt = f"ppt/charts/colorsObj{n}.xml"; add_ct(tgt, "application/vnd.ms-office.chartcolorstyle+xml")
            elif t == "themeOverride": tgt = f"ppt/theme/themeOverrideObj{n}.xml"; add_ct(tgt, "application/vnd.openxmlformats-officedocument.themeOverride+xml")
            elif t == "image": tgt = f"ppt/media/chartObj{n}_img{r['ext']}"
            else: continue
            files[tgt] = data
            etree.SubElement(crels, "{http://schemas.openxmlformats.org/package/2006/relationships}Relationship", Id=r["id"], Type=r["type"], Target="../" + tgt.split("ppt/", 1)[1])
        files[cname] = etree.tostring(_strip_ds(etree.fromstring(part["xml"].encode("utf-8"))), xml_declaration=True, encoding="UTF-8", standalone=True)
        files[os.path.dirname(cname) + "/_rels/" + os.path.basename(cname) + ".rels"] = etree.tostring(crels, xml_declaration=True, encoding="UTF-8", standalone=True)
        add_ct(cname, "application/vnd.openxmlformats-officedocument.drawingml.chart+xml")
        rid = next(f"rIdC{i}" for i in range(1, 9999) if f"rIdC{i}" not in used); used.add(rid)
        etree.SubElement(rels, "{http://schemas.openxmlformats.org/package/2006/relationships}Relationship",
                         Id=rid, Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/chart", Target=f"../charts/chartObj{n}.xml")
        chart_rid[key] = rid
    files["[Content_Types].xml"] = ctypes.encode()
    for root_ in roots:
        for e in root_.iter():
            for att, v in list(e.attrib.items()):
                if v.startswith("MEDIA:"): e.set(att, media_rid[v[6:]])
                elif v.startswith("CHART:"): e.set(att, chart_rid[v[6:]])
    sl = etree.fromstring(files[sname]); tree = sl.find(".//p:cSld/p:spTree", NS)
    nid = max([int(c.get("id")) for c in sl.iter(P + "cNvPr") if c.get("id", "").isdigit()] + [1]) + 1
    kids = [c for c in tree if c.tag in (P + "sp", P + "grpSp", P + "graphicFrame", P + "cxnSp", P + "pic", P + "contentPart")]
    at = _layer_index(tree, kids, layer, (ax, ay, tw, th))
    remap = {}
    for root_ in roots:                                   # ids first over all the parts, so a connector in one part
        for c in root_.iter(P + "cNvPr"):                 # finds a shape in another
            if c.get("id"): remap.setdefault(c.get("id"), str(nid))
            c.set("id", str(nid)); nid += 1
    for root_ in roots:
        for cx in list(root_.iter(A + "stCxn", A + "endCxn")):   # v2.101: connector ends follow their shapes' new ids
            if cx.get("id") in remap: cx.set("id", remap[cx.get("id")])
            else: cx.getparent().remove(cx)                       # end on a shape not placed with it: leave it free
        if at is None: tree.append(root_)
        else: tree.insert(at, root_); at += 1
    files[sname] = etree.tostring(sl, xml_declaration=True, encoding="UTF-8", standalone=True)
    files[rpath] = etree.tostring(rels, xml_declaration=True, encoding="UTF-8", standalone=True)
    out = out_path or pptx_path
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zo:
        for n, d in files.items(): zo.writestr(n, d)
    return dict(box=(ax / EMU, ay / EMU, tw / EMU, th / EMU), warnings=warnings)

# ------------------------------------------------------------------ CLI
if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "extract":
        objs = extract(sys.argv[2], sys.argv[3], sys.argv[4]); print(len(objs), "objects")
    elif cmd == "find":
        for o in find(sys.argv[2], sys.argv[3:]): print(o["id"], "|", o["pattern"], "|", o["title"][:40], "|", o["n_shapes"], "shapes")
