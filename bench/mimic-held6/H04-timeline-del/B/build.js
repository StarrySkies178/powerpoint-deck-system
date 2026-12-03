// H04-timeline-del, build B (changed content, one milestone fewer): title slide from the harness;
// build.py places the deck frame and del-199 with item 07 dropped and new texts.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Deloitte-timesaver", title: "Fund milestones", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
