// H06-map-map, build B (changed content). The reference deck has no stored style profile, so its profile is measured
// here with scripts/make_style_profile.py (Maps-world-US-China.profile.json beside this file) and applied by L.start.
const path = require("path");
process.env.PROFILES = __dirname;
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  // slide 11 of the deck has no frame (frame_object: "has no frame"), so deckFrame only keeps the profile's
  // page number off, as on the original
  const { pres } = L.start({ ref: "Maps-world-US-China", title: "香港门店分布（家）", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
