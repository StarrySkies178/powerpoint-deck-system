// H02 build B (changed content): the deck's 4:3 page with the slide's title (style measured from the original picture,
// original.json); everything else is placed by build.py from the store (atk-102, atk-102c1, atk-102c2) and the
// deck's own frame (objstore.frame_object).
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const prof = {   // measured from original.json / original.png (title top nudged 0.04 in up to match the render) (AT Kearney charts, slide 102); no stored profile exists
  source: "AT-Kearney-charts.ppt", size: [10.0, 7.5],
  fonts: { latin: "Arial", body: "Arial", ea: null },
  title: { text_top: 0.84, text_bottom: 1.203, align_to: "top", x: 0.267, y: 0.84, w: 9.45, h: 0.363, pt: 24.0, lines: 1,
           bold: false, colour: "000000", anchor: "t", band: null, rule: null },
  body: { pt: 12.0, label_pt: 12.0, text: "000000" },
  margins: { left: 0.267, right: 0.274, body_top: 1.6 },
  source_line: null, page: null, footer: null,
  roles: { main: "9B1717", secondary: "778242", accent: "364086", text: "000000",
           grey1: "545454", grey2: "848484", grey3: "B4B4B4", grey4: "E4E4E4" },
};
L.P.useStyle(prof);
(async () => {
  const { pres } = L.start({ title: "Regional sales and margin comparison" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
