// H06-temple-rb, build B: the empty slide at the reference deck's own size (no RB style profile exists, so a
// case-local one from original.json: 9907588 x 6858000 EMU, Arial / 黑体); build.py then places the deck frame and rb-400 (5 units, new content).
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const PROFILE = {
  source: "Roland-Berger-modules.pptx", size: [9907588 / 914400, 7.5],
  fonts: { latin: "Arial", ea: "黑体" },
  title: { x: 0.713, y: 0.3, w: 8.5, h: 0.6, pt: 18, bold: true, colour: "000000", align_to: "top", band: null, rule: null },
  body: { pt: 14, label_pt: 13, text: "000000" },
  margins: { left: 0.713, right: 0.856, body_top: 1.2 },
  roles: { main: "246C6C", secondary: "3C6C84", accent: "6C849C", text: "000000", grey1: "656565", grey2: "808080", grey3: "B4B4B4", grey4: "DDDDDD" },
};
L.P.useStyle(PROFILE);                               // no ref: start() keeps this style
const { pres } = L.start({ title: "", deckFrame: true });
L.save(pres, path.join(__dirname, "base.pptx"));
