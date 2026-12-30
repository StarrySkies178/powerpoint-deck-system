// H10 A: copy of BCG "Writing clear slides" slide 22 (market projection methodology).
// Title (two runs: 22 pt headline + 18 pt "Projection Methodology") goes into the frame's title placeholder;
// everything else comes from the stored object bcg-022 and the deck frame (build.py).
process.env.CONV = process.env.CONV || "/tmp/conv";
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const HEAD = "MARKET PROJECTION PRIMARILY BASED ON COUNTRY STATISTICS AND CONSUMER RESEARCH";
const title = [{ text: HEAD, options: { breakLine: true, align: "center" } }, { text: "Projection Methodology", options: { fontSize: 18, align: "center" } }];
const { pres } = L.start({ ref: "BCG-writing-clear-slides", title, deckFrame: true });
pres.title = HEAD;
L.save(pres, path.join(__dirname, "candidate.pptx")).then(() => console.log("wrote candidate.pptx"));
