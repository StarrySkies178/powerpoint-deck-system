// H03 build A: the slide frame (title placeholder) from the framework, 4:3 like the source deck.
// The case-local profile (../Quick-Presentation-Toolkit.profile.json) holds the deck's measured size and title look.
const path = require("path");
process.env.PROFILES = path.resolve(__dirname, "..");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Quick-Presentation-Toolkit", title: "Combined pie charts (labeled)", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
