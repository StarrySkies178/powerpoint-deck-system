// H08 build B: same design, new content, one filter fewer. Frame and title from the harness; exhibit in build.py.
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "Bain-concept-diagrams", title: "Three screens cut 420 funds to 12", deckFrame: true });
  await L.save(pres, __dirname + "/candidate.pptx");
})();
