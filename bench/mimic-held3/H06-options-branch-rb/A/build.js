// H06 build A: an empty slide at the source deck's size (A4 landscape, 10.835 x 7.5 in).
// The frame and the stored object are placed by build.py (run after this, with A/ as working directory).
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const pptxgen = require("pptxgenjs");
(async () => {
  const pres = new pptxgen();
  pres.defineLayout({ name: "RB", width: 9907588 / 914400, height: 7.5 });
  pres.layout = "RB";
  pres.theme = { headFontFace: "Arial", bodyFontFace: "Arial" };
  pres.title = "Module und Variations_E 116";
  pres.addSlide();
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
