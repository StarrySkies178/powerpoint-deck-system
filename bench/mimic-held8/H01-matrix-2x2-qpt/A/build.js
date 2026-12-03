// H01 build A: a copy of QPT slide 118 "Portfolio in two dimensions".
// The slide carries only the title from the framework; the deck frame and the stored object are placed by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Quick-Presentation-Toolkit", title: "Portfolio in two dimensions", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
