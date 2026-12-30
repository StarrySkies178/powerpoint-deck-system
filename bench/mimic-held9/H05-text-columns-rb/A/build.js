// H05 build A: slide frame and title from the measured RB profile; content placed by build.py
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Roland-Berger-modules", title: "Project", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
