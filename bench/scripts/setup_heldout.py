"""setup_heldout.py: prepare the held-out open-book run (v2.92) from bench/mimic-held/selection.json (pick_heldout.py).

  bash scripts/setup_render_fonts.sh            first (the originals are LibreOffice renders: no PowerPoint PDF exists
                                                for most of these decks, so the real or metric-compatible fonts must be in)
  python3 bench/scripts/setup_heldout.py [H01 ...]

For each chosen slide it writes bench/mimic-held/<case>/:
  original-1920.png, original.png   the slide as LibreOffice draws it with the real fonts (deck PDF cached in /tmp/heldout)
  case.json, original.json          as bench_setup.py makes them for the benchmark cases (floor from 8 other slides)
  prompt.md                         the slide's text and numbers, read from the slide (not hand-written: nobody looked first)
  brief.md                          the bench/mimic brief, pointed at this folder, plus the no-work-around rule of this run
A deck that is a .ppt is converted to .pptx by LibreOffice first, the same conversion the store's objects came from.
Refuses to run when Verdana, Tahoma or Arial would fall back to a substitute (the picture would break lines differently)."""
import json, os, random, re, statistics as st, subprocess, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT = os.path.dirname(B); sys.path.insert(0, os.path.join(B, "scripts"))
from bench_score import measure, render_pdf_page, dominant_colours, layout_raw, visual_raw
from pptx import Presentation
H = os.path.join(B, sys.argv[sys.argv.index("--dir") + 1] if "--dir" in sys.argv else "mimic-held"); T = "/tmp/heldout"; os.makedirs(T, exist_ok=True)

def fonts_ok():
    bad = []
    for fam, want in (("Verdana", "Verdana"), ("Tahoma", "Tahoma"), ("Arial", "Arial")):
        got = subprocess.run(["fc-match", "-f", "%{family}", fam], capture_output=True, text=True).stdout
        if want.lower() not in got.lower(): bad.append(f"{fam} -> {got}")
    return bad

def deck_files(template):
    src = os.path.join(ROOT, "Templates", template); stem = os.path.splitext(template)[0]
    pptx = src
    if template.lower().endswith(".ppt") and PPTX_DIR and os.path.exists(os.path.join(PPTX_DIR, stem + ".pptx")):
        pptx = os.path.join(PPTX_DIR, stem + ".pptx")   # the conversion the store was built from (see reextract_store.py --pptx-dir)
    elif template.lower().endswith(".ppt"):
        pptx = os.path.join(T, stem + ".pptx")
        if not os.path.exists(pptx):
            subprocess.run(["soffice", f"-env:UserInstallation=file://{T}/lo", "--headless", "--convert-to", "pptx", "--outdir", T, src], check=True, capture_output=True)
    pdf = os.path.join(T, stem + ".pdf")
    if not os.path.exists(pdf):
        subprocess.run(["soffice", f"-env:UserInstallation=file://{T}/lo", "--headless", "--convert-to", "pdf", "--outdir", T, pptx], check=True, capture_output=True)
    if template.lower().endswith(".ppt"):
        # v2.142: the picture of a .ppt slide comes from the .ppt itself. A .pptx conversion can lose the deck's
        # embedded charts: LibreOffice 24.2 gives every AT Kearney slide the same four chart parts, so slide 102
        # drew the pie of 151 and the waterfall of 156. The conversion still gives the measurements and the store.
        d2 = os.path.join(T, "fromppt"); os.makedirs(d2, exist_ok=True); ppdf = os.path.join(d2, stem + ".pdf")
        if not os.path.exists(ppdf):
            subprocess.run(["soffice", f"-env:UserInstallation=file://{T}/lo", "--headless", "--convert-to", "pdf", "--outdir", d2, src], check=True, capture_output=True)
        pages = lambda f: int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", f], capture_output=True, text=True).stdout).group(1))
        if pages(ppdf) == len(Presentation(pptx).slides): pdf = ppdf
        else: print(f"  {template}: the .ppt draws {pages(ppdf)} pages, the conversion has {len(Presentation(pptx).slides)} slides; picture from the conversion")
    return pptx, pdf

def slide_text(pptx, n):
    s = Presentation(pptx).slides[n - 1]; items = []
    def walk(shapes, dx=0, dy=0):
        for sh in shapes:
            top, left = (sh.top or 0) / 914400, (sh.left or 0) / 914400
            if sh.shape_type == 6: walk(sh.shapes); continue
            if getattr(sh, "has_chart", False) and sh.has_chart:
                ch = sh.chart; lines = []
                try:
                    lines.append(f"a chart ({ch.chart_type}); categories: {', '.join(str(c) for c in ch.plots[0].categories)}")
                    for pl in ch.plots:
                        for se in pl.series: lines.append(f"  series '{se.name}': {', '.join('' if v is None else f'{v:g}' for v in se.values)}")
                except Exception as e: lines.append(f"a chart (its data could not be read: {e})")
                items.append((top, left, "\n".join(lines))); continue
            if getattr(sh, "has_table", False) and sh.has_table:
                rows = [" | ".join(c.text.replace("\n", " / ").replace("\v", " ") for c in r.cells) for r in sh.table.rows]
                items.append((top, left, "a table:\n" + "\n".join("  " + r for r in rows))); continue
            if getattr(sh, "has_text_frame", False) and sh.has_text_frame and sh.text_frame.text.strip():
                items.append((top, left, '"' + sh.text_frame.text.replace("\n", " / ").replace("\v", " ").strip() + '"'))
    walk(s.shapes)
    items.sort(key=lambda t: (round(t[0] * 2) / 2, t[1]))
    return "\n".join(t[2] for t in items)

BRIEF = open(os.path.join(B, "mimic", "C08-risk-matrix-mindcraft", "brief.md"), encoding="utf-8").read()

def brief(cid, ref, sid, case):
    hd = os.path.basename(H)
    s = BRIEF.replace("C08-risk-matrix-mindcraft", cid).replace("bench/mimic/" + cid, f"bench/{hd}/" + cid)
    s = s.replace("# Open-book mimic brief:", "# Held-out open-book mimic brief:")
    s = s.replace("do not open `bench/cases/` except `bench/cases/" + cid + "/prompt.md`, and do not open other folders of `bench/` except this case's mimic folder",
                  "do not open `bench/cases/` or any other folder of `bench/` except this case's folder")
    s = s.replace("lo_mimic_C08", "lo_mimic_" + cid[:3])
    if not case.get("ppt_pdf"):
        s = s.replace("(1920 px wide, from PowerPoint's PDF)", "(1920 px wide; no PowerPoint render of this deck exists, so it is LibreOffice's, drawn with the deck's real or metric-compatible fonts)")
        s = s.replace("The original slide as PowerPoint draws it", "The original slide")
    s = s.replace("`bench/cases/" + cid + "/prompt.md`", f"`bench/{hd}/" + cid + "/prompt.md` (read from the slide itself)")
    prof = os.path.join("Style", "refs", ref["name"] + ".profile.json")
    if os.path.exists(os.path.join(ROOT, prof)):
        s = s.replace("`Style/refs/Case-2019-Mindcraft.profile.json` (`L.start({ ref: \"Case-2019-Mindcraft\" })` in the harness applies it)",
                      f"`{prof}` (`L.start({{ ref: \"{ref['name']}\" }})` in the harness applies it)")
        s = s.replace("--profile Style/refs/Case-2019-Mindcraft.profile.json", f"--profile {prof}")
    else:
        s = s.replace("The reference deck's style profile: `Style/refs/Case-2019-Mindcraft.profile.json` (`L.start({ ref: \"Case-2019-Mindcraft\" })` in the harness applies it).",
                      f"The reference deck `Templates/{ref['template']}` has no style profile: take the look from the original picture and the stored objects (Style/refs/template-libraries.md has the study notes on the template libraries).")
        s = s.replace(" --profile Style/refs/Case-2019-Mindcraft.profile.json", "")
    s = s.replace("`Objects/store/case19-mindcraft.jsonl.gz`: ids starting with `case19-mindcraft-015` (`case19-mindcraft-015`)",
                  f"`Objects/store/{ref['key']}.jsonl.gz`: ids starting with `{sid}`")
    s = s.replace("(for example a ninth risk on the map and a fifth row in the table)", "(for example one more row, bar, step or box)")
    s = s.replace("If placing a stored object fails for a real reason (a bug in objstore, a broken object), work around it and describe the failure exactly in report.md.",
                  "**No work-arounds in this run (held-out run, v2.92).** If a stored object or a store tool (find, place, set_texts, set_chart_data, extend, recolour, table_size, ...) "
                  "cannot do what the slide needs, do NOT patch the XML yourself, redraw that part by hand to get round it, or edit the object: stop there. "
                  "Deliver what the tools can do and leave the rest out, or deliver no build if nothing sensible is left, and write the gap in report.md under "
                  "**Tool gaps**: the tool and the call, what it did, what the slide needed, and which build it blocked (A, B or both). Start report.md with one line: "
                  "`A: built` or `A: blocked`, and the same for B. Using the framework's generators for a part of the slide is allowed as before; "
                  "using them only because a store tool failed is a work-around: report the gap instead.")
    tpl = ref["template"]; tp = f"Templates/{tpl}" if not tpl.lower().endswith(".ppt") else f"/tmp/conv/{os.path.splitext(tpl)[0]}.pptx (the store's conversion of Templates/{tpl})"
    s += (f"\n\n## Store tools for a copy (v2.114)\n\nFor build A (a copy of the slide): place the stored objects with `colours=\"original\", fonts=\"original\"`; "
          f"place the deck's own frame (logo, rules, footer and page texts) with `objstore.frame_object(\"{tp.split(' ')[0]}\", {case['slide']}, \"{case['deck']}\")` "
          "at (0, 0, slide width, slide height) with `layer=\"back\"` instead of drawing a footer or logo from a profile; `set_texts(..., fixed=...)` "
          "reaches text that is not a slot (see `objstore.fixed_texts`); `place(layer=...)` sets the stacking; `objstore.drop(obj, indices)` takes parts out "
          "of an object (with `respace=True` the rest of that list closes up, v2.165) and `objstore.swap(obj, i, other)` puts an object (e.g. a picture's vectorised version) in place of part i (v2.146). "
          "With a deck frame, start the slide with `L.start({ref, title, deckFrame: true})` so the profile's footer and page number are not drawn as well (v2.168). "
          "Read each function's docstring in Generators/objstore.py.\n")
    return s

def main(only):
    bad = fonts_ok()
    if bad: raise SystemExit("fonts not installed (run scripts/setup_render_fonts.sh): " + "; ".join(bad))
    sel = json.load(open(os.path.join(H, "selection.json"), encoding="utf-8"))
    refs = {r["key"]: r for r in json.load(open(os.path.join(ROOT, "Style", "refs", "references.json"), encoding="utf-8"))["references"]}
    cases = []
    for i, o in enumerate(sel["slides"], 1):
        hid = f"H{i:02d}"; cid = f"{hid}-{o['pattern']}-{o['deck']}"; cases.append(dict(id=cid, deck=o["deck_name"], key=o["deck"], slide=o["slide"], object=o["id"], why=o["why"],
            original_from="PowerPoint PDF export" if os.path.exists(os.path.join(B, "originals-powerpoint", refs[o["deck"]]["name"] + "-ppt.pdf")) else "LibreOffice render, real fonts"))
        if only and hid not in only: continue
        d = os.path.join(H, cid); os.makedirs(d, exist_ok=True); ref = refs[o["deck"]]
        pptx, pdf = deck_files(ref["template"])
        ppt_pdf = os.path.join(B, "originals-powerpoint", ref["name"] + "-ppt.pdf")
        if os.path.exists(ppt_pdf): pdf = ppt_pdf; o = dict(o, ppt_pdf=True)    # PowerPoint's own PDF when there is one
        subprocess.run(["pdftoppm", "-png", "-singlefile", "-r", "300", "-f", str(o["slide"]), "-l", str(o["slide"]), "-scale-to-x", "1920", "-scale-to-y", "-1",
                        pdf, os.path.join(d, "original-1920")], check=True)
        opng = render_pdf_page(pdf, o["slide"], os.path.join(d, "original.png"))
        m = measure(pptx, o["slide"]); m["render_colours"] = dominant_colours(opng)
        n = len(Presentation(pptx).slides); random.seed(o["slide"])
        others = random.sample([k for k in range(2, n + 1) if abs(k - o["slide"]) > 1], min(8, n - 4))
        L, V = [], []
        for k in others:
            p = render_pdf_page(pdf, k, f"{T}/_floor_{k}.png"); L.append(layout_raw(opng, p)); V.append(visual_raw(opng, p))
        deck_cols = sorted(set(c for k in others for c in dominant_colours(f"{T}/_floor_{k}.png")))
        m["render_colours"] = sorted(set(m["render_colours"]) | set(deck_cols))
        json.dump(m, open(os.path.join(d, "original.json"), "w"), indent=1, ensure_ascii=False)
        json.dump(dict(id=cid, deck=o["deck_name"], slide=o["slide"], kind=o["pattern"], suite="held-out", palette="deck",
                       floor=dict(layout=round(st.median(L), 3), visual=round(st.median(V), 3), others=others, deck_colours=deck_cols), skip_checks=[]),
                  open(os.path.join(d, "case.json"), "w"), indent=1)
        open(os.path.join(d, "prompt.md"), "w", encoding="utf-8").write(
            f"Reference: `Templates/{ref['template']}`. Make this slide in the same style as that deck.\n\n"
            f"The slide's text and numbers, read from the slide (top to bottom, left to right; ' / ' is a line break):\n\n" + slide_text(pptx, o["slide"]) + "\n")
        open(os.path.join(d, "brief.md"), "w", encoding="utf-8").write(brief(cid, ref, o["id"], o))
        print(cid, "floor", round(st.median(L), 3), "| original from", os.path.basename(pdf))
    json.dump(cases, open(os.path.join(H, "cases.json"), "w"), indent=1, ensure_ascii=False)

PPTX_DIR = ""
if __name__ == "__main__":
    a = sys.argv[1:]
    if "--pptx-dir" in a: i = a.index("--pptx-dir"); PPTX_DIR = a[i + 1]; del a[i:i + 2]
    if "--dir" in a: i = a.index("--dir"); del a[i:i + 2]
    main(a)
