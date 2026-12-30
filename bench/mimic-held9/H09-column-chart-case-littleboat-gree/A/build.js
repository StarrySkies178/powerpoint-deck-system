// H09 build A: the slide's title from the build's frame (deck profile measured from slide 5); everything else from the store (build.py)
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "Case-2017-LittleBoat-GREE-digital",
    title: "Potential WG customers have larger purchasing power and less sensitivity  of price", deckFrame: true });
  await L.save(pres, __dirname + "/candidate.pptx");
})();
