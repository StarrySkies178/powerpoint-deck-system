// Build B: a blank slide at the source deck's own size (10706100 x 7570788 EMU); build.py places the deck's frame
// and the slide's stored object mono-027.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const pptxgen = require("pptxgenjs");
(async () => {
  const pres = new pptxgen();
  pres.defineLayout({ name: "MONO", width: 10706100 / 914400, height: 7570788 / 914400 });
  pres.layout = "MONO";
  pres.theme = { headFontFace: "Arial", bodyFontFace: "Arial" };
  pres.title = "H08 labelled rows B";
  pres.addSlide();
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
