// H04 build A: base deck at the reference's 4:3 size with its title; build.py then places the deck's frame and atk-011.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
// No style profile exists for AT-Kearney-charts: these values are read from the original slide (original.json; title top
// nudged 0.047 in up to match the picture).
const PROF = {
  source: "AT-Kearney-charts.ppt", size: [10, 7.5], fonts: { latin: "Arial", body: "Arial", ea: null },
  title: { x: 0.267, y: 0.833, w: 9.45, h: 0.363, text_top: 0.833, align_to: "top", pt: 24, bold: false, colour: "000000", band: null, rule: null, sub: null },
  body: { pt: 18, label_pt: 18, text: "000000" },
  margins: { left: 0.267, right: 0.281, body_top: 1.6 },
  source_line: null, page: null, footer: null,
  roles: { main: "9B1717", secondary: "858274", accent: "9B1717", text: "000000", grey1: "000000", grey2: "858274", grey3: "ADABA1", grey4: "EFEEEC", panel: "EFEEEC" },
};
L.P.useStyle(PROF);
(async () => {
  const { pres } = L.start({ title: "PPT table tool – Gantt chart variation" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
