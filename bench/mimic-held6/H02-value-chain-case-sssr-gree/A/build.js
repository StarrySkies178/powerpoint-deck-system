// H02 build A (same content): slide frame from the harness; objects placed by build.py
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const title = "Gree should leverage its established strong offline presence to help its development in online channel";
const { pres } = L.start({ ref: "Case-2017-SSSR-GREE-online", title, deckFrame: true });
L.save(pres, path.join(__dirname, "candidate.pptx")).then(() => console.log("saved"));
