// Build A: an empty 13.333 x 7.5 in slide; build.py places the deck's frame and the slide's stored object.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const pptxgen = require("pptxgenjs");
(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE";
  pres.title = "Financial Projection & Implementation";
  pres.addSlide();
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
