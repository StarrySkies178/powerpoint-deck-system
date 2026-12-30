// H06-puzzle-rb A: the slide has no title placeholder, so the title is left empty; frame from the deck (build.py)
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "Roland-Berger-modules", title: "", deckFrame: true });
  await L.save(pres, "candidate.pptx");
})();
