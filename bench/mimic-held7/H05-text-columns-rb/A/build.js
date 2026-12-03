// Build A: copy of Roland-Berger-modules slide 215 (title + deck frame; the columns come from the store in build.py)
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Roland-Berger-modules", title: "Project", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
