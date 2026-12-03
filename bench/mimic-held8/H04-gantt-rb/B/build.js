// H04-gantt-rb, build B: same design, new content; the title from the harness, frame and timetable by build.py
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Roland-Berger-modules", title: "Project plan, January to April 2027", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
