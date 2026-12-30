// H04 B: same design as Case-2024-BSTORM-DAJIA slide 15, new content (see build.py).
// build.py places the deck frame and the slide's stored objects.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({
    ref: "Case-2024-BSTORM-DAJIA-rebuilt",

    title: "Implementation: The FLEX plan should roll out in three waves, with clear actions to contain its key risks",
    deckFrame: true,
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
