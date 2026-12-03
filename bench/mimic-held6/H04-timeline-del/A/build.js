// H04-timeline-del, build A (same content): title slide from the harness; build.py places the deck frame and del-199.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Deloitte-timesaver", title: "History", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
