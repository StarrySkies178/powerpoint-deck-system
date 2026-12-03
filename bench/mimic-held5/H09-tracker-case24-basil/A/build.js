// H09 build A: start an empty slide (the title "AGENDA" comes from the stored object, at its own place);
// build.py then places the deck frame and the slide's stored object.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Case-2024-BASIL-Taikang-rebuilt", title: "", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
