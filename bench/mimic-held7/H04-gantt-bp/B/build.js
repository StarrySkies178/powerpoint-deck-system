// H04-gantt-bp, build B (changed content): title from the measured profile, the rest from build.py
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "BearingPoint-diagrams", title: "Pilot Rollout", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
