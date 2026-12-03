// H04-gantt-rb, build A: the slide's title from the harness; frame and timetable placed by build.py
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Roland-Berger-modules", title: "Timetable", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
