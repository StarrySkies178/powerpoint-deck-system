// Build A: an empty slide at the source deck's size (10.835 x 7.5 in); build.py places the stored objects.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const pptxgen = require("pptxgenjs");
(async () => {
  const pres = L.HOUSE.newDeck(pptxgen, "China map (RB 433)");
  pres.defineLayout({ name: "RB", width: 9907588 / 914400, height: 7.5 });
  pres.layout = "RB";
  pres.addSlide();                                   // blank: no house frame, the RB frame comes from the store
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
