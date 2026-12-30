# clone11 build B (eleventh held-out set, clone route)

Your case is one slide of a real reference deck. `bench/clone11/ppt/clone11-<H>-A.pptx` is its clone (build A; do not
change it). `bench/clone11/ppt/slides.json` gives its reference deck and page. Build B: the same slide with NEW content,
changed in place on a fresh copy of the A file.

**Do:** write `bench/clone11/work/<H>/build.py` that copies `clone11-<H>-A.pptx` to `bench/clone11/ppt/clone11-<H>-B.pptx`,
opens it with python-pptx and changes the content in place, using ONLY the helpers of `Generators/slideclone.py` (read
its docstring first; the code is frozen, do not change it): replace_text, set_paragraphs, fill_para, set_title,
set_chart, set_cell, add_row, remove_row, add_column, remove_column, set_span, reroute, remove_item, repeat_shape,
remove_shape (remove_shape only for a stray piece that is not an item). Invent different content throughout (new topic, title, numbers and labels; a chart's numbers via
set_chart; bars that are drawn shapes via set_span) and **one item more or one item fewer** where the form allows (a
row, bar, box, step, column: repeat_shape or remove_item; a native chart category or series; a table row is not a
helper, so use another item). Keep the slide's look: same fonts, colours, sizes and positions.

**Rules:**
- Never narrow a text box, never move or resize the title (set_title raises TitleOverflow when a title is too long:
  shorten it). Never leave a hole: remove_item raises HoleError; then use close_gap="up"/"left" or keep the count.
- No redrawing, no new shapes from scratch, no pictures pasted or edited. Text baked into a picture, a drawing of
  several bars in one freeform, an OLE object or anything else no helper reaches: leave it and list it under Tool gaps.
- Replace every piece of template filler ('Axis Title', 'Text', 'Chart title goes here', '...'): check_b fails on it.
  A chart axis or chart title with no text of its own shows PowerPoint's default words: give it text (python-pptx
  chart.value_axis.axis_title.text_frame) or turn it off (has_title = False).
- At the end build.py must print `check_clean: []` and `check_b: []` (slideclone.check_clean(B) and
  slideclone.check_b(A, B)). Both must be empty, with one exception: a "picture ... still shows words of the old
  content" entry. You may not replace or crop pictures; leave it, and list it under **Pictures to replace** in your
  report (which picture, what it shows), so the planner can ask Mike for a new picture or a plain crop.
- You may render with LibreOffice in your own /tmp folder to catch your own mistakes, but LibreOffice is not the
  judge and differs from PowerPoint (tab stops counted from the indent, wrap="none" autofit boxes re-centred, Arial MT
  falling back to a wider font): do not change geometry to suit LibreOffice. Prefer shorter text when in doubt.
- Write only build.py in your work folder, the B file, and your own /tmp folder. No git, no framework file.

**Be economical:** few renders, short scripts. **Report:** your final reply (at most 20 lines; no report file): first line `B: built` or `B: blocked`; what changed and
with which helpers; the one item more or fewer; **Tool gaps** (what no helper reached and what it blocked); the
check_clean and check_b lines.
