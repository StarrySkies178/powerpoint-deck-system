// Build B: changed content, same design. Title and empty slide from the harness; frame and content from the store (build.py).
const path = require("path");
// this deck has no framework profile: a hand-measured one for this case (title look from original.png) is used
process.env.PROFILES = path.resolve(__dirname, "../profile");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({
    ref: "Case-2021-ChillChili-Xianfeng-rebuilt",
    title: "Fruit specialty chain market is led by Orchard with no clear runner-up,\nGL trails the leaders in 3 aspects",
    deckFrame: true,
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
