// H06 Build B: same design (Shanghai district map), invented content: store count per district as a three-tier
// shaded map. Frame set from the original picture (no style profile exists for Maps-world-US-China).
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const PROFILE = {
  source: "Maps-world-US-China.pptx (read from the slide picture)",
  size: [10.0, 7.5],
  fonts: { latin: "Microsoft YaHei", ea: "Microsoft YaHei" },
  title: { x: 0.565, y: 0.319, w: 6.0, h: 0.54, text_top: 0.319, align_to: "top", pt: 28, bold: false, colour: "000000", band: null, rule: null },
  body: { pt: 16, label_pt: 16, text: "000000" },
  margins: { left: 0.565, right: 0.396, body_top: 1.0 },
  source_line: null, page: null, footer: null,
  // deck greys: accent1 = top tier, accent2 = middle tier (the map's base fill stays bg1 at 75% = BFBFBF)
  roles: { main: "848484", secondary: "9C9C9C", accent: "B4B4CC", text: "000000",
           grey1: "6C6C6C", grey2: "848484", grey3: "9C9C9C", grey4: "E4E4E4", panel: "E4E4E4" },
};
(async () => {
  L.P.useStyle(PROFILE);
  const { pres, slide, P } = L.start({ title: "上海门店分布" });
  // legend for the shading (built with the framework's text helper; the map itself is the stored object)
  const x = 0.565, y0 = 5.55, rows = [["848484", "≥40家"], ["9C9C9C", "20–39家"], ["BFBFBF", "<20家"]];
  P.txt(slide, "门店数", x, y0 - 0.45, 1.4, 0.36, { fontSize: 16, keepSize: true, color: "000000" });
  rows.forEach(([c, t], i) => {
    slide.addShape("rect", { x, y: y0 + i * 0.4 + 0.06, w: 0.32, h: 0.22, fill: { color: c }, line: { type: "none" } });
    P.txt(slide, t, x + 0.42, y0 + i * 0.4, 1.2, 0.34, { fontSize: 16, keepSize: true, color: "000000" });
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
