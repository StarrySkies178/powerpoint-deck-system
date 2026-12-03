// Build B: changed content from the same objects. The slide and its title come from the harness with the Deloitte profile;
// build.py then places the deck frame and the slide's own stored object (del-153).
const path = require("path");
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "Deloitte-timesaver", title: "Five forces in UK grocery delivery", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
