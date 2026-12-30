# Clone route, build B (tuning run, 2026-12-29)

A second copy route is being tried beside the object store: the whole source slide is CLONED from its own file
(`Generators/slideclone.py`: clone_slide), nothing extracted or re-placed. Build A is already done: `A/candidate.pptx`
is the clone. Your job is build B, on a fresh clone, with the content changed IN PLACE.

**Given:** your case folder `bench/clone9/<case>/` with `original.png` (the source slide, LibreOffice render),
`prompt.md` (its text), `case.json` (deck, slide), `A/candidate.pptx` (the clone). Read `Generators/slideclone.py`
(its docstring lists the helpers: replace_text, set_paragraphs, set_chart, set_cell, remove_shape, repeat_shape,
check_clean). You may also use python-pptx objects of the cloned slide directly (its shapes, text frames, runs,
native charts' chart.replace_data, native tables' cells).

**Build B:** write `B/build.py` that (1) clones the slide afresh into `B/candidate.pptx` (same call as A: the source is
`Templates/<template>` for a .pptx deck, or `/tmp/conv/<deck>.pptx` for a .ppt deck: see case.json / the A file),
then (2) changes the content in place: invent different content (other numbers and labels throughout, a new title)
and **one item more or one item fewer** where the form allows (one more or fewer row, bar, column, box, step:
repeat or remove a native shape or group, change a native chart's series/categories, a table's rows). Keep the
slide's look: same fonts, colours, sizes, positions. Run `check_clean` on the result (it must return []).
Render B (LibreOffice with your own profile and your own /tmp folder) and compare with A; iterate until it is clean
(no overlaps, no text running out of its box, no leftover old text).

**Rules:** change only native content (text by run, chart data, table cells, removing or repeating native shapes and
groups, moving them to close a gap or make room). Do NOT redraw anything with generators, do not draw new shapes from
scratch, do not paste pictures, do not edit pictures. Where content cannot change because it is a picture (text baked
into an image), a freeform drawing (several bars or segments in one shape), an OLE object, or anything else no
native edit reaches, leave it as it is and list it under **Tool gaps**: what, why, and what it blocked. Write only in
your case's `B/` folder and your own /tmp folder; change no framework file; no git.

**Report:** your final reply (at most 30 lines; do not write a report file): first line `B: built` or `B: blocked`,
then what you changed and how (which helpers), what broke and how you fixed it, a **Tool gaps** section, and the
check_clean result.
