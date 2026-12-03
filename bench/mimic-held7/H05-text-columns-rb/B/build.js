// Build B: same design as Roland-Berger-modules slide 215, new content, four phases (columns come from the store in build.py)
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Roland-Berger-modules", title: "Procurement savings programme", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
