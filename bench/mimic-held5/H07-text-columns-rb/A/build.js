// Build A (H07): the deck's title on a 10.835 x 7.5 in slide; build.py places the deck frame and the stored object rb-008.
const path = require("path");
process.env.PROFILES = path.resolve(__dirname, "..");          // this case's own measured profile (no deck profile exists)
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Roland-Berger-modules", title: "Lists – horizontal (variations)", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
