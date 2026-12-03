// H05 build A: same content. Title through the harness (measured RB profile); frame and text blocks in build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Roland-Berger-modules", title: "Text blocks (5)", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
