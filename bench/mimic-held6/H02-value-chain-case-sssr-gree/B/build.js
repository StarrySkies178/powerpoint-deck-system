// H02 build B (changed content): slide frame from the harness; objects placed and refilled by build.py
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const title = "Haier should leverage its dense service network to grow its online channel";
const { pres } = L.start({ ref: "Case-2017-SSSR-GREE-online", title, deckFrame: true });
L.save(pres, path.join(__dirname, "candidate.pptx")).then(() => console.log("saved"));
