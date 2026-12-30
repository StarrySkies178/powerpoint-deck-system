// H10 B: same design as BCG "Writing clear slides" slide 22, new content (India infant-formula forecast).
// Title (two runs: 22 pt headline + 18 pt "Forecast Approach") goes into the frame's title placeholder;
// everything else comes from the stored object bcg-022 and the deck frame (build.py).
process.env.CONV = process.env.CONV || "/tmp/conv";
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const HEAD = "INDIA DEMAND FORECAST BASED ON BIRTH REGISTERS AND RETAIL AUDITS";
const title = [{ text: "INDIA DEMAND FORECAST BASED ON BIRTH", options: { breakLine: true, align: "center" } },
  { text: "REGISTERS AND RETAIL AUDITS", options: { breakLine: true, align: "center" } }, { text: "Forecast Approach", options: { fontSize: 18, align: "center" } }];
const { pres } = L.start({ ref: "BCG-writing-clear-slides", title, deckFrame: true });
pres.title = HEAD;
L.save(pres, path.join(__dirname, "candidate.pptx")).then(() => console.log("wrote candidate.pptx"));
