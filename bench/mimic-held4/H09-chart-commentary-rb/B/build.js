// H09 build B: an empty slide at the reference's own size (Roland Berger modules: 10.835 x 7.5 in).
// Everything on it is placed from the store by build.py (frame, rb-414, rb-414c1..c3).
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const pptxgen = require(require.resolve("pptxgenjs", { paths: [path.resolve(__dirname, "../../../lib")] }));
(async () => {
  const pres = L.HOUSE.newDeck(pptxgen, "H09 chart commentary B (RB 414)");
  pres.defineLayout({ name: "RB", width: 10.835, height: 7.5 });
  pres.layout = "RB";
  pres.addSlide();
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
