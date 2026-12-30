"""Tests for Generators/slideclone.py (v2.243, v2.254). Run from the folder root: python3 scripts/test_slideclone.py
Fixtures are real files of the clone9 tuning run: bench/clone9/prompt-cases/ keeps the three files PowerPoint could
not open as they were (H02-B, H07-A, H10-A) and three it opened; bench/clone9/<case>/A and B are the other builds.
A test never loosens: each case states what PowerPoint did with the file (bench/ppt-render/look.md, v2.241)."""
import os, sys, glob, tempfile, traceback
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import slideclone as C
from pptx import Presentation

PC = "bench/clone9/prompt-cases"
case = lambda h: glob.glob(f"bench/clone9/{h}-*")[0]
T = tempfile.mkdtemp()


def A_of(h):
    """The A clone a B was built on. RB 216 and RB 399 B were built on clones of the LibreOffice .ppt conversion, kept
    as prompt-cases/H05-A-lo.pptx and H06-A-lo.pptx (their A copies are now cloned from PowerPoint's conversion)."""
    lo = f"{PC}/{h}-A-lo.pptx"
    return lo if os.path.exists(lo) else f"{case(h)}/A/candidate.pptx"
results = []


def test(name):
    def deco(f):
        try: f(); results.append((name, "ok", ""))
        except Exception as e: results.append((name, "FAIL", f"{type(e).__name__}: {e}"))
        return f
    return deco


# ---- check_clean: files PowerPoint could not open must not pass ----
@test("check_clean flags H07-A (McKinsey 282, LibreOffice conversion): PowerPoint opened it only as [Repaired]")
def _():
    p = C.check_clean(f"{PC}/H07-A.pptx"); assert p, "passed"
    assert any("preview picture" in x for x in p), p


@test("check_clean flags H10-A (BCG 22, LibreOffice conversion): PowerPoint did not open it")
def _():
    p = C.check_clean(f"{PC}/H10-A.pptx"); assert p, "passed"
    assert any("preview picture" in x for x in p), p


@test("check_clean passes clone9 H02-B (Bainology 5 B): PowerPoint opened it twice on a retest (v2.253)")
def _():
    assert C.check_clean(f"{PC}/H02-B.pptx") == [], C.check_clean(f"{PC}/H02-B.pptx")


@test("check_clean passes files PowerPoint opened (H03-A, H09-A, H08-B, H02-A)")
def _():
    for f in (f"{PC}/H03-A-ok.pptx", f"{PC}/H09-A-ok.pptx", f"{PC}/H08-B-ok.pptx", f"{case('H02')}/A/candidate.pptx"):
        assert C.check_clean(f) == [], (f, C.check_clean(f))


@test("check_clean flags a slide part kept in the package outside the slide list")
def _():
    import zipfile, shutil
    src = f"{PC}/H03-A-ok.pptx"; out = f"{T}/extra.pptx"
    zi = zipfile.ZipFile(src); zo = zipfile.ZipFile(out, "w")
    for n in zi.namelist():
        d = zi.read(n)
        if n == "[Content_Types].xml":
            d = d.replace(b"</Types>", b'<Override PartName="/ppt/slides/slide999.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/></Types>')
        zo.writestr(n, d)
    sl = [n for n in zi.namelist() if n.startswith("ppt/slides/slide")][0]
    zo.writestr("ppt/slides/slide999.xml", zi.read(sl)); zo.close()
    assert any("not in the presentation's slide list" in x for x in C.check_clean(out)), C.check_clean(out)


# ---- clone route: .ppt decks come from PowerPoint's own conversion ----
@test("source_for sends .ppt decks to bench/ppt-render/conv and .pptx decks to Templates")
def _():
    assert C.source_for("McKinsey-frequently-used.ppt").endswith("bench/ppt-render/conv/McKinsey-frequently-used.pptx")
    assert C.source_for("Deloitte-timesaver.pptx").endswith("Templates/Deloitte-timesaver.pptx")


@test("clones of McKinsey 282, BCG 22, RB 216, RB 399 from the PowerPoint conversions are clean, one slide each")
def _():
    for t, n in (("McKinsey-frequently-used.ppt", 282), ("BCG-writing-clear-slides.ppt", 22),
                 ("Roland-Berger-modules.ppt", 216), ("Roland-Berger-modules.ppt", 399)):
        out = f"{T}/{n}.pptx"; C.clone_slide(C.source_for(t), n, out)
        assert C.check_clean(out) == [], (t, n, C.check_clean(out))
        import zipfile
        assert len([x for x in zipfile.ZipFile(out).namelist() if x.startswith("ppt/slides/slide") and x.endswith(".xml")]) == 1


# ---- check_b: the B faults PowerPoint showed in clone9 ----
@test("check_b flags H08-B: the title moved out of its band")
def _():
    p = C.check_b(f"{case('H08')}/A/candidate.pptx", f"{case('H08')}/B/candidate.pptx")
    assert any("title" in x for x in p), p


@test("check_b flags H06-B: the removed fourth puzzle piece leaves a hole")
def _():
    p = C.check_b(A_of("H06"), f"{case('H06')}/B/candidate.pptx")
    assert any("hole" in x for x in p), p


@test("check_b flags H03-B: header boxes narrowed to their text")
def _():
    p = C.check_b(f"{case('H03')}/A/candidate.pptx", f"{case('H03')}/B/candidate.pptx")
    assert any("narrower" in x for x in p), p


@test("check_b flags H02-B: emptied runs left behind")
def _():
    p = C.check_b(f"{case('H02')}/A/candidate.pptx", f"{PC}/H02-B.pptx")
    assert any("empty runs" in x for x in p), p


@test("check_b passes H05-B and H09-B (PowerPoint drew both OK)")
def _():
    for h in ("H05", "H09"):
        p = C.check_b(A_of(h), f"{case(h)}/B/candidate.pptx"); assert p == [], (h, p)


# ---- B helpers ----
@test("replace_text across runs leaves no empty run (Bainology breadcrumb)")
def _():
    prs = Presentation(f"{case('H02')}/A/candidate.pptx"); s = prs.slides[0]
    C.replace_text(s, "Strategy and Implementation Plan", "Growth Strategy")
    for sh in C._iter_shapes(s.shapes):
        if sh.has_text_frame:
            for p in sh.text_frame.paragraphs: assert all(r.text for r in p.runs) or len(p.runs) < 2, sh.name


@test("fill_para refills a PDF-derived paragraph from its own runs: one run per segment, weights kept, no break runs")
def _():
    prs = Presentation(f"{case('H08')}/A/candidate.pptx"); s = prs.slides[0]
    sh = next(x for x in C._iter_shapes(s.shapes) if x.has_text_frame and "Recommended" in x.text_frame.text)
    p = next(p for p in sh.text_frame.paragraphs if len(p.runs) > 3)
    C.fill_para(p, [("Put launches behind ", False), ("premium hair care", True)])
    rs = p.runs; assert [r.text for r in rs] == ["Put launches behind ", "premium hair care"], [r.text for r in rs]
    assert rs[1].font.bold and not rs[0].font.bold
    assert all(abs(int(r._r.find("{%s}rPr" % C.A_NS).get("spc", "0"))) < 300 for r in rs)


@test("set_span sets a bar's left and width; reroute joins a connector to the two boxes' sides")
def _():
    prs = Presentation(f"{case('H03')}/A/candidate.pptx"); s = prs.slides[0]
    sh = next(x for x in s.shapes if x.has_text_frame and x.text_frame.text == "Text" and x.width > 914400)
    C.set_span(sh, left_in=3.0, width_in=1.5); assert (sh.left, sh.width) == (3 * 914400, int(1.5 * 914400))
    cx = next(x for x in C._iter_shapes(s.shapes) if x._element.tag.endswith("cxnSp"))
    boxes = [x for x in s.shapes if x.has_text_frame and x.text_frame.text == "Text" and x.width > 914400]
    root = min(boxes, key=lambda b: b.left); leaf = max(boxes, key=lambda b: b.top)
    C.reroute(cx, root, leaf)
    assert cx.begin_x == root.left + root.width and abs(cx.begin_y - (root.top + root.height // 2)) <= 1, (cx.begin_x, cx.begin_y)
    assert cx.end_x == leaf.left and abs(cx.end_y - (leaf.top + leaf.height // 2)) <= 1, (cx.end_x, cx.end_y)
    nv = cx._element.find(".//{%s}cNvCxnSpPr" % C.P_NS)
    assert nv.find("{%s}endCxn" % C.A_NS).get("id") == str(leaf.shape_id)


@test("set_title keeps the title box and refuses a title that needs more lines (LittleBoat 5 title)")
def _():
    prs = Presentation(f"{case('H09')}/A/candidate.pptx"); s = prs.slides[0]
    t = C._title_of(s); box = (t.left, t.top, t.width, t.height)
    C.set_title(t, "Smart-home buyers spend more and choose on features")
    assert (t.left, t.top, t.width, t.height) == box
    try:
        C.set_title(t, "word " * 60); raise AssertionError("no TitleOverflow")
    except C.TitleOverflow: pass


@test("remove_item refuses to leave a hole (RB 399's fourth piece) and closes a gap when asked")
def _():
    prs = Presentation(A_of("H06")); s = prs.slides[0]
    piece = next(x for x in C._iter_shapes(s.shapes) if x.shape_id == 9382)
    try:
        C.remove_item(s, [piece]); raise AssertionError("no HoleError")
    except C.HoleError: pass
    prs = Presentation(A_of("H05")); s = prs.slides[0]
    S = {x.shape_id: x for x in C._iter_shapes(s.shapes)}
    row4 = [S[i] for i in (6023, 6024, 6025, 6027, 6039)]
    try:
        C.remove_item(s, row4); raise AssertionError("no HoleError for RB 216 row 4")
    except C.HoleError: pass
    bars = [x for x in s.shapes if x.has_text_frame and "weeks" in x.text_frame.text]
    top0 = bars[0].top; top4 = min(x.top for x in row4)
    C.remove_item(s, row4, close_gap="up")
    assert bars[0].top < top0 and abs(bars[0].top - top4) < 0.05 * 914400 + (top0 - max(x.top + x.height for x in row4)), (bars[0].top, top4)


# ---- v2.254 ----
C10 = "bench/clone10/ppt"


@test("clone_slide keeps one footer: EY 226 and 244 cloned again have no slide footer on top of the master's")
def _():
    for n in (226, 244):
        old = Presentation(f"{C10}/clone10-H0{2 if n == 226 else 5}-A.pptx").slides[0]
        assert C.stacked_furniture(old), f"the v2.243 clone of EY {n} should show the stacked pair"
        out = f"{T}/ey{n}.pptx"; C.clone_slide(C.source_for("EY-graphics.pptx"), n, out)
        s = Presentation(out).slides[0]
        assert C.stacked_furniture(s) == [], (n, [(a.name, b.name) for a, b in C.stacked_furniture(s)])
        assert C.check_clean(out) == [], C.check_clean(out)


@test("check_b flags template text left in: clone10 H01-B's two 'Axis Title' axes")
def _():
    p = C.check_b(f"{C10}/clone10-H01-A.pptx", f"{C10}/clone10-H01-B.pptx")
    assert sum("axis title" in x for x in p) == 2, p


@test("check_b flags pictures that still show the old content's words: clone10 H05-B's report covers")
def _():
    p = C.check_b(f"{C10}/clone10-H05-A.pptx", f"{C10}/clone10-H05-B.pptx")
    assert any("still shows words" in x for x in p), p


@test("check_b flags text at a drawn edge: clone10 H08-B 'engine fed by'")
def _():
    p = C.check_b(f"{C10}/clone10-H08-A.pptx", f"{C10}/clone10-H08-B.pptx")
    assert any("engine fed by" in x for x in p), p


@test("check_b flags the stacked EY footers in clone10 H02-B and H05-B")
def _():
    for h in ("H02", "H05"):
        p = C.check_b(f"{C10}/clone10-{h}-A.pptx", f"{C10}/clone10-{h}-B.pptx")
        assert any("stacked footer" in x for x in p), (h, p)


@test("check_b passes clone10 H04-B and H06-B (PowerPoint drew both OK)")
def _():
    for h in ("H04", "H06"):
        p = C.check_b(f"{C10}/clone10-{h}-A.pptx", f"{C10}/clone10-{h}-B.pptx"); assert p == [], (h, p)


@test("set_title measures an inherited size (EY 226: 30 pt from the master) and writes into the dominant run")
def _():
    s = Presentation(f"{C10}/clone10-H02-A.pptx").slides[0]; t = C._title_of(s)
    p = t.text_frame.paragraphs[0]; assert C.run_style(t, p, C._dominant(p))[0] == 30.0
    spc = C._dominant(p)._r.find("{%s}rPr" % C.A_NS).get("spc")
    try:
        C.set_title(t, "We modernize the systems, platforms and controls that drive digital growth across every market")
        raise AssertionError("no TitleOverflow")
    except C.TitleOverflow: pass
    C.set_title(t, "We modernize systems that drive digital growth")
    rs = t.text_frame.paragraphs[0].runs
    assert len(rs) == 1 and rs[0]._r.find("{%s}rPr" % C.A_NS).get("spc") == spc, [(r.text, r._r.find("{%s}rPr" % C.A_NS).get("spc")) for r in rs]


@test("set_title keeps a section-letter marker run (Harvester 16) and _title_of finds the real title (SSSR 5)")
def _():
    s = Presentation(f"{case('H08')}/A/candidate.pptx").slides[0]; t = C._title_of(s)
    C.set_title(t, "Premium hair care and mid-tier body care lines should lead growth")
    assert [r.text for r in t.text_frame.paragraphs[0].runs][0] == "A"
    s = Presentation(f"{C10}/clone10-H09-A.pptx").slides[0]
    assert C._title_of(s).text_frame.text.startswith("Gree still has"), C._title_of(s).name


@test("table helpers: add_row / remove_row change the rows and the frame height; add_column / remove_column keep the width")
def _():
    prs = Presentation(f"{C10}/clone10-H03-A.pptx"); s = prs.slides[0]
    fr = next(x for x in s.shapes if x.has_table); t = fr.table
    n, h, nc = len(t.rows), fr.height, len(t.columns); w = sum(c.width for c in t.columns)
    i = C.add_row(t, after=2, texts=["X"] * nc, frame=fr); assert len(t.rows) == n + 1 and fr.height > h
    C.remove_row(t, i, frame=fr); assert len(t.rows) == n and fr.height == h
    free = [j for j in range(nc) if not any(r._tr.findall("{%s}tc" % C.A_NS)[j].get(a) for r in t.rows for a in ("gridSpan", "hMerge"))]
    k = C.add_column(t, after=free[-1], texts=["Y"] * len(t.rows))
    assert len(t.columns) == nc + 1 and abs(sum(c.width for c in t.columns) - w) <= nc + 2
    C.remove_column(t, k); assert len(t.columns) == nc and abs(sum(c.width for c in t.columns) - w) <= nc + 4
    out = f"{T}/tbl.pptx"; prs.save(out); assert C.check_clean(out) == []


if __name__ == "__main__":
    w = max(len(n) for n, _, _ in results)
    for n, r, m in results: print(f"{r:4}  {n}" + (f"\n      {m}" if m else ""))
    bad = [n for n, r, _ in results if r != "ok"]
    print(f"\n{len(results) - len(bad)}/{len(results)} pass")
    sys.exit(1 if bad else 0)
