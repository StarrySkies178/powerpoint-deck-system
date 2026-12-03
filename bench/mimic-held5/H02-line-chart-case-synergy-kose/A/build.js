// H02 build A: the slide's title on the reference deck's 4:3 page; the frame and exhibits are placed by build.py.
const path = require("path");
// style profile of the reference deck, measured with scripts/make_style_profile.py into this case's folder
// (title band / rule / crumb taken out: mis-measured, the deck's frame object brings the real rule)
process.env.PROFILES = path.resolve(__dirname, "../profile");
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({
    ref: "Case-2016-Synergy-KOSE-expansion",
    title: "Forecast on Penetration Rate and Revenue Based on Expansion Strategy and Market Analysis",
    deckFrame: true,
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
