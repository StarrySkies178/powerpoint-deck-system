// Build B (changed content): an empty slide from the harness; build.py places the deck's own frame and mono-062.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Concept-graphics-mono", title: "", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
