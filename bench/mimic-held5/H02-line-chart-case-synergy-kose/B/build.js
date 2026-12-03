// H02 build B: same design, new content; the title on the reference deck's 4:3 page, the rest placed by build.py.
const path = require("path");
process.env.PROFILES = path.resolve(__dirname, "../profile");   // profile measured with scripts/make_style_profile.py
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({
    ref: "Case-2016-Synergy-KOSE-expansion",
    title: "Forecast on Brand Market Share and Revenue of AURA China Based on the Expansion Plan",
    deckFrame: true,
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
