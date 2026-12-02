// H10 build B: same design as slide 38, new content (title, footer, page).
// No style profile exists for this deck, so the slide's own measured look (original.json) is passed to the
// framework's useStyle(): 10.83 x 7.5 in, Arial, title 28 pt bold black. The frame (logo, rule, footer, page)
// and the diagram are placed from the store by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const PROFILE = {
  source: "BearingPoint-diagrams.ppt (slide 38, measured)",
  size: [10.83, 7.5],
  fonts: { latin: "Arial", body: "Arial", ea: null },
  title: { x: 0.34, y: 0.488, w: 8.0, h: 0.667, text_top: 0.634, align_to: "top", pt: 28, bold: true, colour: "000000", band: null, rule: null, sub: null },
  body: { pt: 12, label_pt: 10, text: "000000" },
  margins: { left: 0.389, right: 0.49, body_top: 1.4 },
  footer: null,
  roles: { main: "CFA660", secondary: "009900", accent: "CC3300", text: "000000", grey1: "635E5B", grey2: "A79E99", grey3: "B4B4B4", grey4: "E4E4E4", panel: "F2F2F2", tint: "F2F2F2" },
};
L.P.useStyle(PROFILE);
const { pres } = L.start({ title: "Transformation" });
L.save(pres, path.join(__dirname, "candidate.pptx")).then(() => console.log("wrote candidate.pptx"));
