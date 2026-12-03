// H09 build B: changed content. The slide is started from the harness; the objects are placed by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "McKinsey-frequently-used", title: "", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
