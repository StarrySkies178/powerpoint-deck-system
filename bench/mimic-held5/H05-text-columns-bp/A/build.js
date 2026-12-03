// H05 build A: BearingPoint slide 114 "Storyboard", same content.
// No BearingPoint profile exists, so the deck's measured page and title (from the source slide's title placeholder,
// original.json) are handed to the framework's own P.useStyle; the frame (logo, gold rule, footer, page) and the
// 2x3 titled boxes come from the store in build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const BP = {
  source: "BearingPoint-diagrams.ppt", size: [10.83, 7.5],
  fonts: { latin: "Arial", body: "Arial", ea: null },
  // title placeholder: x 0.271 + 0.098 inset, bottom 1.117 - 0.051 inset, anchored bottom, 28 pt bold black
  title: { x: 0.369, y: 0.089, w: 7.63, h: 1.028, text_bottom: 1.066, align_to: "bottom", pt: 28, bold: true, colour: "000000", band: null, rule: null },
  body: { pt: 12, label_pt: 12, text: "000000" },
  margins: { left: 0.75, right: 0.75, body_top: 1.4 },
  source_line: { x: 0.75, y: 7.2, pt: 8, colour: "000000" },
  roles: { main: "000000", secondary: "D0A660", accent: "B3B3FF", text: "000000", grey1: "000000", grey2: "6A6A98", grey3: "848484", grey4: "CCCCCC" },
};
L.P.useStyle(BP);                       // no ref: start() keeps this style
const { pres } = L.start({ title: "Storyboard", deckFrame: true });
L.save(pres, path.join(__dirname, "candidate.pptx"));
