// H07 build A: same content. The slide's frame (title band, logo, rules, source) comes from the source deck;
// the source line is part of the frame. The Gantt is the stored object case19-bainology-027 placed with its original colours and fonts (build.py).
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({
    ref: "Case-2019-Bainology",
    title: "Appendix 6: 2019-2023 Implementation Plan and Key Performance Milestones in Strategy Execution",
    deckFrame: true,
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
