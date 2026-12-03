// H05 build B: same design as A (BearingPoint 114 storyboard), new content, one box fewer (5 instead of 6).
// Same page and title as build A (no BearingPoint profile exists); boxes and frame are placed from the store in build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const BP = {
  source: "BearingPoint-diagrams.ppt", size: [10.83, 7.5],
  fonts: { latin: "Arial", body: "Arial", ea: null },
  title: { x: 0.369, y: 0.089, w: 7.63, h: 1.028, text_bottom: 1.066, align_to: "bottom", pt: 28, bold: true, colour: "000000", band: null, rule: null },
  body: { pt: 12, label_pt: 12, text: "000000" },
  margins: { left: 0.75, right: 0.75, body_top: 1.4 },
  source_line: { x: 0.75, y: 7.2, pt: 8, colour: "000000" },
  roles: { main: "000000", secondary: "D0A660", accent: "B3B3FF", text: "000000", grey1: "000000", grey2: "6A6A98", grey3: "848484", grey4: "CCCCCC" },
};
L.P.useStyle(BP);
const { pres } = L.start({ title: "Storyboard: locker roll-out", deckFrame: true });
L.save(pres, path.join(__dirname, "candidate.pptx"));
