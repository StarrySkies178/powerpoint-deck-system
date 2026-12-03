// Build B (H07): same design, new content; build.py places the deck frame and the stored objects.
const path = require("path");
process.env.PROFILES = path.resolve(__dirname, "..");          // this case's own measured profile (no deck profile exists)
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Roland-Berger-modules", title: "Growth plan – four views of the same levers", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
