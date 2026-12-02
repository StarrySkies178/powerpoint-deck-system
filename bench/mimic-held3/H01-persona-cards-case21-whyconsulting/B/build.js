// Build B: same design as slide 7 with new content (a bakery chain), from the same stored objects.
// The JS part makes the slide and its title (profile measured from the reference deck into ../prof/); build.py
// then places the deck's frame and the refilled, re-counted slide object.
const path = require("path");
process.env.PROFILES = path.resolve(__dirname, "../prof");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({
    ref: "Case-2021-WhyConsulting-Pagoda-rebuilt",
    title: "Three demand shifts, carried by 4 types of Maple Bakery customers, make\nfreshness, speed, variety and value for money the KPCs",
  });
  await L.save(pres, path.resolve(__dirname, "candidate.pptx"));
})();
