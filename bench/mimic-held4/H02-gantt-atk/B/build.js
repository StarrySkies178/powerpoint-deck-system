// H02-gantt-atk, build B: the same design with new content. build.js makes the 10 x 7.5 in slide with its title placeholder;
// build.py places the deck's frame and the slide's stored object (atk-012).
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
// No style profile exists for AT-Kearney-charts: the measured title, size and margins of the original (original.json).
const PROFILE = {
  source: "AT-Kearney-charts (measured from the original slide)",
  size: [10.0, 7.5],
  roles: { main: "9B1717", secondary: "858274", accent: "9B1717", text: "000000",
           grey1: "545454", grey2: "858274", grey3: "ADABA1", grey4: "EFEEEC", panel: "EFEEEC" },
  fonts: { latin: "Arial" },
  margins: { left: 0.267, right: 0.278 },
  title: { x: 0.267, y: 0.838, w: 9.45, h: 0.363, pt: 24, bold: false, colour: "000000" },
  body: { pt: 14, label_pt: 14 },
};
L.P.useStyle(PROFILE);
const { pres } = L.start({ title: "Launch plan – national roll-out in June after a two-store pilot" });
L.save(pres, path.join(__dirname, "candidate.pptx")).then(() => console.log("wrote candidate.pptx"));
