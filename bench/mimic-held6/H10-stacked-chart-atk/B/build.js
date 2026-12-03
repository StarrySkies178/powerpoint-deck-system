// H10 build B: same design as A, new content and one more column (6 regions instead of 5 tiers).
// Chart: the same native 100% stacked column builder as A (S.chartIn "stacked100"; ../A/build.js chart()), its plot
// area set so the six column centres sit under the six column heads that objstore.extend re-spaces in build.py.
const path = require("path");
const { chart, PLOT, L } = require(path.resolve(__dirname, "../A/build.js"));   // also points PROFILES at A/

const SPEC = {
  tiers: ["North", "South", "East", "West", "Central", "Online"],
  series: [
    ["Retail", [18, 25, 30, 12, 22, 40]],
    ["SME", [24, 30, 21, 28, 19, 33]],
    ["Corporate", [35, 22, 40, 31, 27, 14]],
    ["Public", [12, 18, 9, 20, 15, 6]],
    ["Wholesale", [28, 16, 25, 33, 21, 9]],
    ["Export", [15, 21, 12, 18, 26, 11]],
    ["Licensing", [8, 12, 14, 10, 9, 17]],
    ["Other", [6, 5, 7, 4, 8, 12]],
  ],
  colors: ["9B1613", "778141", "363F87", "858175", "FBA347", "ADA99E", "EFEEEC", "CDD772"],
};
// six heads from extend(): centres 1.725 ... 8.865 in, pitch 1.428 -> plot area x 1.01 ... 9.58
const HEADS = { c1: 1.725, c6: 8.865 }, p = (HEADS.c6 - HEADS.c1) / 5;
const PLOT_B = { ...PLOT, x0: HEADS.c1 - p / 2, x1: HEADS.c6 + p / 2 };

(async () => {
  const { pres, slide, S } = L.start({ ref: "AT-Kearney-charts", title: "Revenue mix by customer group – six regions", deckFrame: true });
  chart(S, pres, slide, SPEC, undefined, PLOT_B);
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
