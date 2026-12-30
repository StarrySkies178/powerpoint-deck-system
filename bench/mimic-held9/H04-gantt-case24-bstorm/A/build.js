// H04 A: copy of Case-2024-BSTORM-DAJIA slide 15. build.js writes the frame (title from the measured profile);
// build.py places the deck frame and the slide's stored objects.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({
    ref: "Case-2024-BSTORM-DAJIA-rebuilt",
    // the source bolds only "Implementation:"; the frame's title takes one style (all bold here): see report
    title: "Implementation: The POP strategy should be properly implemented, with actions taken to mitigate potential risks",
    deckFrame: true,
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
