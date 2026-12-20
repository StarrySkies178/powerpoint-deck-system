// Crybaby 2026 review, v5: seven slides rebuilt with the Powerpoint folder's generators, in the layouts and forms of the
// reference decks (form source named per exhibit), in the user's colours (brown / yellow / pink) and 方正兰亭大黑简体.
// Facts only from the user's own pages (product plan, design note, marketing timeline, exhibition table, highlights, gaps).
// Pictures are the user's screenshots cropped at their native pixels, never resampled.
// Run: DECK_ROOT=<Powerpoint folder> node build_crybaby_v5.js <en|zh> <out.pptx>
const path = require("path");
const ROOT = process.env.DECK_ROOT;
const pptxgen = require("pptxgenjs");
const G = require(path.join(ROOT, "Generators/patterns.js")), P = require(path.join(ROOT, "Generators/patterns_story.js"));
const OUT = path.join(ROOT, "Claude outputs/2026-12-02 Crybaby 2026 review v5");
const LANG = process.argv[2] || "en", FILE = process.argv[3];
const ZH = LANG === "zh";

// ---- style: Polaris 2019's measured layout (title, rule, margins, table rules), the user's colours and font ----
const prof = require(path.join(OUT, "crybaby.profile.json"));
G.useStyle(prof);
const H = G.HOUSE, { C } = G, L = H.LAYOUT, T = G.txt;
const A = (f) => path.join(OUT, "assets", f + ".png");
const DIM = {"img2_baby": [146, 222], "img2_body": [127, 204], "img2_carousel": [318, 187], "img2_heads": [220, 202], "img2_ocean": [344, 197], "img3_beijing": [174, 222], "img3_indigo": [121, 163], "img3_my": [148, 97], "img3_pattaya": [121, 164], "img3_ph": [174, 190], "img3_sg": [140, 102], "img3_skii": [268, 146], "img3_thai_store": [259, 122], "img7_bunny_photo": [220, 293], "img7_bunny_sheet": [416, 288], "img7_grid_a": [252, 206], "img7_grid_b": [252, 160], "img7_teddy_photo": [220, 293], "img7_teddy_sheet": [416, 286], "img8_blocks": [337, 179], "img8_carebear": [132, 177], "img8_carousel": [164, 149], "img8_crybuddy": [585, 390], "img8_newline": [530, 136], "img_aug_deriv": [224, 116], "img_aug_plush": [254, 120], "img_feb_plush": [164, 140], "img_may_deriv": [185, 87], "img_may_large": [170, 97], "img_may_plush": [133, 140], "img_may_pvc": [160, 111], "img_oct_deriv": [170, 94], "img_oct_plushA": [217, 147], "img_oct_plushB": [123, 151], "img_oct_pvc": [214, 152]};
// whole picture inside a box, centred, aspect kept (never stretched)
function fit(sl, f, x, y, w, h, alt, o = {}) {
  const [pw, ph] = DIM[f], k = Math.min(w / pw, h / ph), iw = pw * k, ih = ph * k;
  const X = o.align === "left" ? x : x + (w - iw) / 2, Y = o.valign === "top" ? y : y + (h - ih) / 2;
  sl.addImage({ path: A(f), x: X, y: Y, w: iw, h: ih, altText: alt || f });
  return { x: X, y: Y, w: iw, h: ih };
}
const runs = (s, col = C.navy) => String(s).split(/(\*\*[^*]+\*\*)/).filter(Boolean).map((t) => t.startsWith("**") ? { text: t.slice(2, -2), options: { bold: true, color: col } } : { text: t, options: {} });
const LBL = 11;
const PINK_T = "D5547A";   // the accent as text in runs (txt() maps runs in the exact accent hex to the house green)
const line = (sl, x, y, w, col = C.g3, wt = 0.75) => sl.addShape("line", { x, y, w, h: 0, line: { color: col, width: wt } });

// ---- text, both languages ----
const X = ZH ? require(path.join(OUT, "text_zh.json")) : require(path.join(OUT, "text_en.json"));
const CRUMB = (i) => ({ items: X.crumb, current: i });

const pres = H.newDeck(pptxgen, X.deckTitle);

// =============== 1. Executive summary: lettered conclusions + numbers column (Baincraft 2020 slide 2) ===============
{
  const s = pres.addSlide({ masterName: L.titleOnly });
  G.frame(pres, s, { title: X.s1.title, crumb: { items: X.crumb, current: null }, source: X.s1.source });
  P.letteredSummary(s, { items: X.s1.items, highlight: 5, projection: X.s1.projection });
}

// =============== 2. A: product grid (ruled table, Polaris 2019 s19; pictures in cells, OnTheNeptune s7) + insights (EXI, Little Boat) ===============
function pictureTable(sl, b, spec) {
  // spec.cols: widths (fractions), spec.header: [text or [runs]], spec.rows: [{label, cells:[{imgs:[[f, alt]], cap}|null]}], spec.hiCol
  const cw = spec.cols.map((k) => k * b.w), cx = cw.reduce((a, w, i) => a.concat(a[i] + w), [b.x]);
  const hh = spec.headerH || 0.62;
  spec.header.forEach((h, j) => T(sl, Array.isArray(h) ? h : [{ text: h, options: { bold: true, color: C.navy } }], cx[j] + 0.05, b.y, cw[j] - 0.1, hh,
    { fontSize: LBL, keepSize: true, noScale: true, align: j ? "center" : "left", valign: "bottom", margin: 0 }));
  line(sl, b.x, b.y + hh + 0.04, b.w, C.text, 1.5);
  const y0 = b.y + hh + 0.08, rh = (b.y + b.h - y0) / spec.rows.length;
  spec.rows.forEach((r, i) => {
    const y = y0 + i * rh;
    T(sl, r.label, cx[0] + 0.02, y, cw[0] - 0.08, rh, { fontSize: LBL, keepSize: true, noScale: true, bold: true, color: C.text, valign: "middle", margin: 0 });
    if (r.sub) T(sl, r.sub, cx[0] + 0.02, y + rh / 2 + 0.12, cw[0] - 0.08, rh / 2 - 0.12, { fontSize: 9, keepSize: true, noScale: true, color: C.g5, valign: "top", margin: 0 });
    r.cells.forEach((c, j) => {
      const x = cx[j + 1] + 0.05, w = cw[j + 1] - 0.1;
      if (!c) { T(sl, "–", x, y, w, rh, { fontSize: LBL, keepSize: true, noScale: true, color: C.g3, align: "center", valign: "middle", margin: 0 }); return; }
      const capH = c.cap ? 0.24 : 0, n = c.imgs.length, gw = (w - (n - 1) * 0.06) / n;
      let xx = x;
      c.imgs.forEach(([f, alt], k) => { const wk = c.weights ? (w - (n - 1) * 0.06) * c.weights[k] : gw; fit(sl, f, xx, y + 0.06, wk, rh - 0.12 - capH, alt); xx += wk + 0.06; });
      if (c.cap) T(sl, c.cap, x, y + rh - capH - 0.04, w, capH, { fontSize: 9, keepSize: true, noScale: true, color: C.g5, align: "center", valign: "middle", margin: 0 });
    });
    if (i < spec.rows.length - 1) line(sl, b.x, y + rh, b.w);
  });
  if (spec.hiCol != null) {           // the column that makes the point: outlined in the accent colour (highlight = outline, never a tinted band)
    const j = spec.hiCol + 1;
    sl.addShape("rect", { x: cx[j] + 0.01, y: b.y - 0.02, w: cw[j] - 0.02, h: b.h + 0.04, fill: { type: "none" }, line: { color: C.accent, width: 1.75, dashType: "dash" } });
  }
}
{
  const s = pres.addSlide({ masterName: L.titleOnly }), x = X.s2;
  G.frame(pres, s, { title: x.title, crumb: CRUMB(0), source: x.source });
  const M = x.months;
  const hdr = [""].concat(M.map((m) => [{ text: m[0] + "  ", options: { bold: true, color: PINK_T } }, { text: m[1], options: { bold: true, color: C.navy, breakLine: true } }, { text: m[2], options: { bold: true, color: C.text } }]));
  P.composeSlide(pres, s, { layout: "EXI", panels: [{ headline: x.p1, unit: x.unit, draw: (sl, b) => pictureTable(sl, b, {
      cols: [0.13, 0.17, 0.25, 0.24, 0.21], header: hdr, headerH: 0.62, hiCol: 2,
      rows: [{ label: x.rows[0], cells: [null, { imgs: [["img_may_pvc", "Cry Me An Ocean PVC"]] }, null, { imgs: [["img_oct_pvc", "Crying Carousel PVC"]] }] },
        { label: x.rows[1], sub: x.rowSub, cells: [{ imgs: [["img_feb_plush", "Tears Launch Project plush"]], cap: x.softFace },
          { imgs: [["img_may_plush", "Cry Me An Ocean plush"], ["img_may_large", "Large plush"]], weights: [0.48, 0.52], cap: x.withLarge },
          { imgs: [["img_aug_plush", "Care Bears plush"]] }, { imgs: [["img_oct_plushA", "Crying Carousel plush"], ["img_oct_plushB", "Crying Carousel plush"]], weights: [0.62, 0.38] }] },
        { label: x.rows[2], cells: [null, { imgs: [["img_may_deriv", "Cry Me An Ocean derivatives"]] }, { imgs: [["img_aug_deriv", "Care Bears derivatives"]] }, { imgs: [["img_oct_deriv", "Crying Carousel derivatives"]] }] }] }) }],
    insights: x.insights, insightsLabel: x.insLabel, soWhat: x.soWhat });
}

// =============== 3. B: base body before / after (Polaris 13) + reading box (Baincraft 5) + so-what bar (Polaris 2), T2B1 ===============
{
  const s = pres.addSlide({ masterName: L.titleOnly }), x = X.s3;
  G.frame(pres, s, { title: x.title, crumb: CRUMB(1), source: x.source });
  const tag = (sl, b, t, fill) => { sl.addShape("rect", { x: b.x, y: b.y, w: b.w, h: 0.3, fill: { color: fill }, line: { type: "none" } });
    T(sl, t, b.x + 0.1, b.y, b.w - 0.2, 0.3, { fontSize: 10.5, keepSize: true, noScale: true, bold: true, color: C.white, onDark: true, valign: "middle", margin: 0 }); };
  const B = G.HOUSE.GRID.body, th = 3.3, hw = (B.w - 0.3) / 2;
  const L1 = P.composeSlide(pres, s, { regions: { panels: [{ x: B.x, y: B.y, w: hw, h: th }, { x: B.x + hw + 0.3, y: B.y, w: hw, h: th }, { x: B.x, y: B.y + th + 0.25, w: B.w, h: B.h - th - 0.25 }] }, panels: [
    { headline: x.p1, draw: (sl, b) => { tag(sl, b, x.tagBefore, C.g5);
        const y = b.y + 0.4, h = b.h - 0.75, ws = [0.27, 0.43, 0.3]; let xx = b.x;
        [["img2_body", "classic base body"], ["img2_heads", "classic base body heads"], ["img2_baby", "classic base body"]].forEach(([f, a], i) => { fit(sl, f, xx, y, b.w * ws[i] - 0.08, h, a); xx += b.w * ws[i]; });
        T(sl, x.capBefore, b.x, b.y + b.h - 0.3, b.w, 0.3, { fontSize: 10, keepSize: true, noScale: true, color: C.g5, align: "center", valign: "middle", margin: 0 }); } },
    { headline: x.p2, draw: (sl, b) => { tag(sl, b, x.tagAfter, C.accent);
        const y = b.y + 0.4, h = (b.h - 0.4) / 2;
        [["img2_carousel", x.capCarousel], ["img2_ocean", x.capOcean]].forEach(([f, cap], i) => {
          const yy = y + i * h; T(sl, cap, b.x, yy, 1.25, h, { fontSize: 10.5, keepSize: true, noScale: true, bold: true, color: C.navy, valign: "middle", margin: 0 });
          fit(sl, f, b.x + 1.3, yy + 0.04, b.w - 1.3, h - 0.08, cap); if (!i) line(sl, b.x, yy + h, b.w); }); } },
    { headline: x.p3, draw: (sl, b) => { const rw = b.w * 0.6;
        P.readingBox(sl, x.reading, { x: b.x, y: b.y, w: rw, h: b.h });
        sl.addShape("chevron", { x: b.x + rw + 0.12, y: b.y + b.h / 2 - 0.3, w: 0.28, h: 0.6, fill: { color: C.g3 }, line: { type: "none" } });
        P.soWhat(sl, x.soWhat, { x: b.x + rw + 0.5, y: b.y, w: b.w - rw - 0.5, h: b.h }); } }] });
  const [a, b2] = L1.panels; // chevron between before and after (one follows from the other)
  s.addShape("chevron", { x: a.x + a.w + 0.02, y: a.y + a.h / 2 - 0.1, w: b2.x - a.x - a.w - 0.04, h: 0.5, fill: { color: C.accent }, line: { type: "none" } });
}

// =============== 4. C: marketing Gantt by workstream with milestones (Polaris 16, Vaccine 13), pictures in the label column
//                 (InnoVision s11: icons in the first column), insights column (EXI) ===============
function eventGantt(sl, b, g) {
  const lw = b.w * 0.42, pc = 0.62, gx = b.x + lw, gw = b.w - lw, np = g.periods.length, pw = gw / np;
  g.periods.forEach((p, i) => T(sl, p, gx + i * pw, b.y, pw, 0.28, { fontSize: 11, keepSize: true, noScale: true, bold: true, color: C.navy, align: "center", valign: "middle", margin: 0 }));
  line(sl, b.x, b.y + 0.31, b.w, C.text, 1.5);
  const rows = g.groups.reduce((a, q) => a + q.rows.length, 0), y0 = b.y + 0.36, legend = 0.26;
  const rh = (b.y + b.h - y0 - legend) / (rows + g.groups.length * 0.55);
  for (let i = 1; i < np; i++) sl.addShape("line", { x: gx + i * pw, y: y0, w: 0, h: b.y + b.h - legend - y0, line: { color: C.g3, width: 0.5, dashType: "dash" } });
  let y = y0;
  g.groups.forEach((q, k) => {
    const gh = rh * 0.55;
    T(sl, q.name, b.x, y, lw, gh, { fontSize: 11, keepSize: true, noScale: true, bold: true, color: C.navy, valign: "bottom", margin: 0 });
    y += gh;
    q.rows.forEach((r) => {
      if (r.img) fit(sl, r.img, b.x, y + 0.03, pc, rh - 0.06, r.label);
      T(sl, [{ text: r.date + "  ", options: { bold: true, color: r.hi ? PINK_T : C.navy } }, { text: r.label, options: { color: C.text } }], b.x + pc + 0.08, y, lw - pc - 0.12, rh,
        { fontSize: 11, keepSize: true, noScale: true, valign: "middle", margin: 0 });
      if (r.to != null) sl.addShape("rect", { x: gx + r.from * pw + 0.02, y: y + rh * 0.3, w: Math.max(0.08, (r.to - r.from) * pw - 0.04), h: rh * 0.4, fill: { color: r.hi ? C.navy : C.g3 }, line: { type: "none" } });
      else { const mx = gx + r.from * pw; sl.addShape("diamond", { x: mx - 0.1, y: y + rh / 2 - 0.1, w: 0.2, h: 0.2, fill: { color: r.hi ? C.accent : C.navy }, line: { color: C.white, width: 0.75 } }); }
      line(sl, b.x, y + rh, b.w, C.g2, 0.5);
      y += rh;
    });
  });
  T(sl, g.legend, b.x, b.y + b.h - legend, b.w, legend, { fontSize: 9, keepSize: true, noScale: true, color: C.g5, valign: "bottom", margin: 0 });
}
{
  const s = pres.addSlide({ masterName: L.titleOnly }), x = X.s4;
  G.frame(pres, s, { title: x.title, crumb: CRUMB(2), source: x.source });
  const m = (mo, d) => mo - 5 + (d - 1) / 31;        // months from 1 May
  const r = x.rows;
  P.composeSlide(pres, s, { layout: "EXI", panels: [{ headline: x.p1, draw: (sl, b) => eventGantt(sl, b, {
      periods: x.periods, legend: x.legend,
      groups: [{ name: x.groups[0], rows: [{ date: "5.15", label: r.launch, from: m(5, 15), hi: true }] },
        { name: x.groups[1], rows: [
          { date: "5.11–7.30", label: r.global, from: m(5, 11), to: m(7, 30), hi: true },
          { date: "5.15", label: r.sg, from: m(5, 15), img: "img3_sg" }, { date: "5.16", label: r.my, from: m(5, 16), img: "img3_my" },
          { date: "6.5", label: r.ph, from: m(6, 5), img: "img3_ph" }, { date: "6.12", label: r.indigo, from: m(6, 12), img: "img3_indigo" },
          { date: "6.17", label: r.pattaya, from: m(6, 17), img: "img3_pattaya" },
          { date: "8.1–9.5", label: r.beijing, from: m(8, 1), to: m(9, 5), hi: true, img: "img3_beijing" }] },
        { name: x.groups[2], rows: [{ date: "8.1", label: r.skii, from: m(8, 1), img: "img3_skii" }, { date: "11.7", label: r.thai, from: m(11, 7), img: "img3_thai_store" }] }] }) }],
    insights: x.insights, insightsLabel: x.insLabel, soWhat: x.soWhat });
}

// =============== 5. D: exhibition money: marks table with the result circled (SSSR 19), waterfall revenue → project profit
//                 (SSSR 18, Pola 16), photo slots, insight cell (GRID4I, Neptune / Harvester) ===============
{
  const s = pres.addSlide({ masterName: L.titleOnly }), x = X.s5;
  G.frame(pres, s, { title: x.title, crumb: CRUMB(3), source: x.source });
  const v = x.values;  // [revenue, sales profit, investment, project profit] per stop and total, in the deck's unit
  P.composeSlide(pres, s, { layout: "GRID4I", panels: [
    { headline: x.p1, unit: x.unit1, draw: (sl, b) => G.table(sl, { form: "marks", header: x.head,
        rows: [[x.stops[0], ...v.sh], [x.stops[1], ...v.bj], [x.stops[2], v.tot[0], v.tot[1], v.tot[2], { text: v.tot[3], circle: true }]],
        totalRows: [2], colW: [0.2, 0.22, 0.19, 0.19, 0.2] }, b) },
    { headline: x.p2, unit: x.unit2, draw: (sl, b) => G.waterfall(pres, sl, { steps: x.bridge, chartOptions: { dataLabelFormatCode: x.fmt } }, b) },
    { headline: x.p3, draw: (sl, b) => { const n = 3, gw = 0.12, w = (b.w - (n - 1) * gw) / n;
        x.photos.forEach((t, i) => { const xx = b.x + i * (w + gw);
          sl.addShape("rect", { x: xx, y: b.y, w, h: b.h, fill: { color: C.g1 }, line: { color: C.g3, width: 0.75, dashType: "dash" }, objectName: "Photo placeholder " + (i + 1) });
          T(sl, t, xx, b.y, w, b.h, { fontSize: 10, keepSize: true, noScale: true, color: C.g5, align: "center", valign: "middle", margin: 0 }); }); } }],
    insights: x.insights, insightsLabel: x.insLabel, soWhat: x.soWhat });
}

// =============== 6. E: highlights: design drafts (pictures), costume sheet → real (before/after, Polaris 13), team row-block
//                 table (Sparkle s8), insight cell (GRID4I) ===============
{
  const s = pres.addSlide({ masterName: L.titleOnly }), x = X.s6;
  G.frame(pres, s, { title: x.title, crumb: CRUMB(4), source: x.source });
  P.composeSlide(pres, s, { layout: "GRID4I", panels: [
    { headline: x.p1, unit: x.unit1, draw: (sl, b) => { const w = (b.w - 0.15) / 2;
        fit(sl, "img7_grid_a", b.x, b.y, w, b.h, "design drafts"); fit(sl, "img7_grid_b", b.x + w + 0.15, b.y, w, b.h, "design drafts"); } },
    { headline: x.p2, draw: (sl, b) => { const half = (b.w - 0.2) / 2;
        [["teddy", x.chars[0]], ["bunny", x.chars[1]]].forEach(([k, c], i) => { const bx = b.x + i * (half + 0.2), sw = half * 0.56;
          T(sl, x.sheet, bx, b.y, sw, 0.22, { fontSize: 9, keepSize: true, noScale: true, color: C.g5, margin: 0 });
          T(sl, x.real, bx + sw + 0.3, b.y, half - sw - 0.3, 0.22, { fontSize: 9, keepSize: true, noScale: true, color: C.accent, bold: true, margin: 0, align: "center" });
          fit(sl, `img7_${k}_sheet`, bx, b.y + 0.24, sw, b.h - 0.6, c[0] + " design sheet");
          sl.addShape("chevron", { x: bx + sw + 0.06, y: b.y + 0.24 + (b.h - 0.6) / 2 - 0.18, w: 0.18, h: 0.36, fill: { color: C.accent }, line: { type: "none" } });
          fit(sl, `img7_${k}_photo`, bx + sw + 0.3, b.y + 0.24, half - sw - 0.3, b.h - 0.6, c[0] + " costume");
          T(sl, [{ text: c[0] + "  ", options: { bold: true, color: C.navy } }, { text: c[1], options: { color: C.text } }], bx, b.y + b.h - 0.32, half, 0.3,
            { fontSize: 10, keepSize: true, noScale: true, align: "center", valign: "middle", margin: 0 }); }); } },
    { headline: x.p3, draw: (sl, b) => G.table(sl, { form: "rowblocks", header: x.teamHead, rows: x.team, colW: [0.24, 0.38, 0.38] }, b) }],
    insights: x.insights, insightsLabel: x.insLabel, soWhat: x.soWhat });
}

// =============== 7. F: gaps → 2027 action, ruled table (Polaris 2019 s19; problem table Pola 7, risk → mitigation Old Driver 19)
//                 with pictures in cells (OnTheNeptune s7) and an insight bar (EXB) ===============
{
  const s = pres.addSlide({ masterName: L.titleOnly }), x = X.s7;
  G.frame(pres, s, { title: x.title, crumb: CRUMB(4), source: x.source });
  const B = G.HOUSE.GRID.body, ih = 1.35;
  P.composeSlide(pres, s, { regions: { panels: [{ x: B.x, y: B.y, w: B.w, h: B.h - ih - 0.2 }] }, panels: [{ headline: x.p1, draw: (sl, b) => {
      const cw = [0.04, 0.18, 0.31, 0.21, 0.26].map((k) => k * b.w), cx = cw.reduce((a, w, i) => a.concat(a[i] + w), [b.x]), hh = 0.3;
      x.head.forEach((h, j) => T(sl, h, cx[j] + 0.04, b.y, cw[j] - 0.08, hh, { fontSize: LBL, keepSize: true, noScale: true, bold: true, color: C.navy, valign: "bottom", margin: 0, align: j === 4 ? "center" : "left" }));
      line(sl, b.x, b.y + hh + 0.04, b.w, C.text, 1.5);
      const y0 = b.y + hh + 0.08, rh = (b.y + b.h - y0) / x.rows.length;
      const pics = [["img7_teddy_photo"], ["img8_carebear"], ["img8_carousel"], ["img8_newline", "img8_blocks"], ["img8_crybuddy"]];
      x.rows.forEach((r, i) => { const y = y0 + i * rh;
        T(sl, String(i + 1), cx[0], y, cw[0], rh, { fontSize: 14, keepSize: true, noScale: true, bold: true, color: C.accent, valign: "middle", margin: 0 });
        T(sl, r[0], cx[1] + 0.04, y, cw[1] - 0.1, rh, { fontSize: LBL, keepSize: true, noScale: true, bold: true, color: C.text, valign: "middle", margin: 0 });
        T(sl, runs(r[1]), cx[2] + 0.04, y, cw[2] - 0.1, rh, { fontSize: 10.5, keepSize: true, noScale: true, color: C.text, valign: "middle", margin: 0 });
        T(sl, r[2] ? runs("**→ " + r[2] + "**", PINK_T) : [{ text: "–", options: { color: C.g3 } }], cx[3] + 0.04, y, cw[3] - 0.1, rh, { fontSize: 10.5, keepSize: true, noScale: true, color: C.text, valign: "middle", margin: 0 });
        const ps = pics[i], pw = (cw[4] - 0.1 - (ps.length - 1) * 0.05) / ps.length;
        ps.forEach((f, k) => fit(sl, f, cx[4] + 0.05 + k * (pw + 0.05), y + 0.04, pw, rh - 0.08, r[0]));
        if (i < x.rows.length - 1) line(sl, b.x, y + rh, b.w); });
    } }] });
  // insight bar under the table (EXB form): grey box with the reading, so-what bar on its right
  const I = { x: B.x, y: B.y + B.h - ih, w: B.w, h: ih };
  s.addShape("rect", { ...I, fill: { color: C.g1 }, line: { type: "none" } });
  P.insightBox(s, { bullets: x.insights, label: x.insLabel }, { x: I.x + 0.15, y: I.y + 0.08, w: I.w * 0.6 - 0.3, h: I.h - 0.16 });
  P.soWhat(s, x.soWhat, { x: I.x + I.w * 0.62, y: I.y + 0.15, w: I.w * 0.38 - 0.15, h: I.h - 0.3 });
}

(async () => { await pres.writeFile({ fileName: FILE }); await H.finalize(FILE); console.log("written", FILE); })();
