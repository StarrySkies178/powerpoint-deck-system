// H08 build A: the slide's frame and title from the harness, the exhibit is the stored object bain-077 (build.py).
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "Bain-concept-diagrams", title: "Filters with shrinking arrow", deckFrame: true });
  await L.save(pres, __dirname + "/candidate.pptx");
})();
