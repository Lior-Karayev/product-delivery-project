// Build study-planner-lesson-5.pptx (16:9, 5 slides, 6-minute talk) with pptxgenjs.
// Numbers come from ../_planning_generation/planning_summary.json (baseline v3, generated).
// Values come from the current Lesson5 planning files (baseline v3); speaker notes are
// parsed from Study_Planner_Presentation_Script.md so slides and script stay in sync.
// The Gantt Chart is intentionally NOT shown (Roadmap + Dependency Map only).
//
// Usage (from this folder):  npm install   then   node build_deck.js
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");
const { applyTheme } = require("./apply_theme.js");

const HERE = __dirname;
const ROOT = path.dirname(HERE);
const ASSET = (f) => path.join(HERE, "assets", f);
const SUM = JSON.parse(fs.readFileSync(path.join(ROOT, "_planning_generation", "planning_summary.json"), "utf8"));
const CNT = SUM.counts;
const OUT = path.join(ROOT, "study-planner-lesson-5.pptx");

// ---------- theme (palette sampled from the existing Gantt Chart / Dependency Map) ----------
const THEME = {
  name: "Study Planner Baseline",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1F2A3C", lt1: "FFFFFF", dk2: "1F3864", lt2: "F4F6FA",
    accent1: "4E8AC8", // planning & design (blue)
    accent2: "5FA052", // MVP development (green)
    accent3: "E08A3C", // testing & validation (orange)
    accent4: "8C74C0", // post-MVP (purple)
    accent5: "2E9C9C", // documentation & closure (teal)
    accent6: "C00000", // critical path / deadlines (red)
    hlink: "4E8AC8", folHlink: "8C74C0",
  },
};
const MUTED = "5B6473";   // secondary text
const ICE = "CADCFC";     // light text on navy
const GOLD = "F5C342";    // milestone diamonds
const GREY = "9AA3B2";    // deferred items

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5 in
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Study Planner — Project Planning";
pres.subject = "PRD-based FRD & Acceptance Matrix, Detailed Backlog, Constraints & Resources, Product Roadmap, Dependency Map";
pres.author = "Presenters 1–4";
const C = pres.SchemeColor;

// ---------- speaker notes from the script ----------
// "#### Slide N" starts a slide; ">" lines are speech; "**Transition:**" lines are appended.
function loadNotes() {
  const md = fs.readFileSync(path.join(ROOT, "Study_Planner_Presentation_Script.md"), "utf8");
  const notes = {};
  let cur = null;
  for (const line of md.split("\n")) {
    const m = line.match(/^#### Slide (\d+)/);
    if (m) { cur = +m[1]; notes[cur] = []; continue; }
    if (/^#{1,3} /.test(line)) { cur = null; continue; }
    if (!cur) continue;
    if (line.startsWith(">")) notes[cur].push(line.replace(/^>\s?/, ""));
    else if (line.startsWith("**Transition:**")) notes[cur].push("", "TRANSITION: " + line.replace("**Transition:**", "").trim());
  }
  const out = {};
  for (const k of Object.keys(notes)) {
    out[k] = notes[k].join("\n").replace(/\*\*/g, "").replace(/\n{2,}/g, "\n\n").trim();
  }
  return out;
}
const NOTES = loadNotes();
const PRESENTER = { 1: 1, 2: 1, 3: 2, 4: 3, 5: 4 };
const TIME = { 1: "0:10", 2: "1:20", 3: "1:30", 4: "1:30", 5: "1:30" };

function pngSize(file) {
  const b = fs.readFileSync(file);
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
}

// ---------- layouts ----------
const FOOTER = `Study Planner · Project Planning · baseline ${SUM.baseline} · ${SUM.course}`;
pres.defineSlideMaster({
  title: "CONTENT",
  background: { color: C.background1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.62, w: 10.0, h: 0.72,
        fontFace: THEME.headFontFace, fontSize: 32, bold: true, color: C.text2, align: "left", valign: "middle", margin: 0 },
        text: "" } },
    { text: { text: FOOTER, options: { x: 0.6, y: 7.02, w: 9, h: 0.3, fontSize: 10, color: MUTED, margin: 0 } } },
  ],
  slideNumber: { x: 12.13, y: 7.02, w: 0.6, h: 0.3, fontSize: 10, color: MUTED, align: "right", margin: 0 },
});
pres.defineSlideMaster({
  title: "DARK",
  background: { color: C.text2 },
  objects: [],
});

// ---------- drawing helpers ----------
let N = 0;
const nm = (s) => `${s}-${++N}`;

function txt(slide, text, o) {
  slide.addText(text, Object.assign({ isTextBox: true, margin: 0, fontSize: 16, color: C.text1,
    objectName: nm("text") }, o));
}
function card(slide, x, y, w, h, fill = C.background2, extra = {}) {
  slide.addShape(pres.ShapeType.roundRect, Object.assign({ x, y, w, h, rectRadius: 0.08,
    fill: { color: fill }, line: { type: "none" }, objectName: nm("card") }, extra));
}
function chip(slide, text, x, y, w, h, fill, fontSize = 14, color = C.background1) {
  slide.addText(text, { x, y, w, h, shape: pres.ShapeType.roundRect, rectRadius: h / 2,
    fill: { color: fill }, line: { type: "none" }, color, bold: true, fontSize, align: "center",
    valign: "middle", margin: 0, isTextBox: true, objectName: nm("chip") });
}
function arrow(slide, x1, y1, x2, y2, color = C.text2, width = 2.25) {
  const o = { x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1) || 0.001,
    h: Math.abs(y2 - y1) || 0.001, line: { color, width, endArrowType: "triangle" }, objectName: nm("arrow") };
  if (x2 < x1) o.flipH = true;
  if (y2 < y1) o.flipV = true;
  slide.addShape(pres.ShapeType.line, o);
}
function header(slide, n, kicker, title) {
  slide.addText(title, { placeholder: "title" });
  txt(slide, kicker.toUpperCase(), { x: 0.6, y: 0.3, w: 9, h: 0.3, fontSize: 13, bold: true,
    color: C.accent1, charSpacing: 1.5 });
  chip(slide, `PRESENTER ${PRESENTER[n]}  ·  ${TIME[n]}`, 10.43, 0.3, 2.3, 0.38, C.text2, 12);
  if (NOTES[n]) slide.addNotes(NOTES[n]);
}
const newSlide = (section, master = "CONTENT") => pres.addSlide({ masterName: master, sectionTitle: section });

// ================= SLIDE 1 — Opening (Presenter 1) =================
pres.addSection({ title: "Presenter 1 · Opening, FRD & Acceptance" });
{
  const s = newSlide("Presenter 1 · Opening, FRD & Acceptance", "DARK");
  s.addShape(pres.ShapeType.diamond, { x: 0.8, y: 1.95, w: 0.55, h: 0.55, fill: { color: GOLD },
    line: { color: C.accent6, width: 2.5 }, objectName: "motif-diamond" });
  txt(s, "Study Planner", { x: 0.8, y: 2.6, w: 11, h: 1.2, fontFace: THEME.headFontFace, fontSize: 66,
    bold: true, color: C.background1 });
  txt(s, "Project Planning", { x: 0.8, y: 3.85, w: 11, h: 0.7, fontFace: THEME.headFontFace,
    fontSize: 34, color: GOLD });
  txt(s, SUM.course, { x: 0.8, y: 4.7, w: 11, h: 0.45, fontSize: 20, color: ICE });
  txt(s, "Presenter 1  ·  Presenter 2  ·  Presenter 3  ·  Presenter 4", { x: 0.8, y: 6.2, w: 11, h: 0.45,
    fontSize: 18, bold: true, color: C.background1 });
  s.addNotes(NOTES[1]);
}

// ================= SLIDE 2 — FRD & Acceptance Matrix (Presenter 1) =================
{
  const s = newSlide("Presenter 1 · Opening, FRD & Acceptance");
  header(s, 2, "FRD & Acceptance Matrix", "From requirements to measurable tests");
  const lx = 0.6, lw = 4.6;
  // FRD card
  card(s, lx, 1.65, lw, 2.35);
  txt(s, String(CNT.fr_total), { x: lx + 0.3, y: 1.8, w: 1.5, h: 0.95, fontSize: 60, bold: true, color: C.text2, fontFace: THEME.headFontFace });
  txt(s, [{ text: "functional", options: { breakLine: true } }, { text: "requirements" }],
    { x: lx + 1.75, y: 1.95, w: 2.6, h: 0.7, fontSize: 20, bold: true, valign: "middle" });
  txt(s, `MoSCoW · ${CNT.fr_must_mvp} Must form the MVP`, { x: lx + 0.3, y: 2.85, w: 4.1, h: 0.3, fontSize: 14, color: MUTED });
  [[`${CNT.fr_must_mvp + CNT.fr_must_final} Must`, C.accent2], [`${CNT.fr_should} Should`, C.accent4], [`${CNT.fr_future} Won't`, GREY]].forEach(([t, col], i) =>
    chip(s, t, lx + 0.3 + i * 1.37, 3.25, 1.27, 0.48, col, 16));
  // Acceptance card
  card(s, lx, 4.3, lw, 2.35);
  txt(s, String(CNT.at_total), { x: lx + 0.3, y: 4.45, w: 1.5, h: 0.95, fontSize: 60, bold: true, color: C.accent3, fontFace: THEME.headFontFace });
  txt(s, [{ text: "acceptance", options: { breakLine: true } }, { text: "tests" }],
    { x: lx + 1.75, y: 4.6, w: 2.6, h: 0.7, fontSize: 20, bold: true, valign: "middle" });
  chip(s, `${CNT.at_mvp} mandatory MVP tests`, lx + 0.3, 5.6, 4.0, 0.5, C.accent3, 17);

  // Example FR-02.3 -> AT-09 / AT-10
  const rx = 5.7, rw = 7.03;
  txt(s, "EXAMPLE", { x: rx, y: 1.65, w: 3, h: 0.3, fontSize: 13, bold: true, color: MUTED, charSpacing: 2 });
  card(s, rx, 2.05, rw, 1.25, C.text2);
  chip(s, "FR-02.3", rx + 0.3, 2.43, 1.45, 0.5, C.accent2, 17);
  txt(s, [{ text: "JSON course import", options: { bold: true, fontSize: 22, breakLine: true } },
    { text: "Import courses from a JSON file, with no duplicates", options: { fontSize: 16, color: ICE } }],
    { x: rx + 1.95, y: 2.15, w: rw - 2.2, h: 1.05, color: C.background1, valign: "middle" });
  const tw = (rw - 0.4) / 2;
  arrow(s, rx + tw / 2, 3.38, rx + tw / 2, 3.78, C.text2, 2.5);
  arrow(s, rx + tw + 0.4 + tw / 2, 3.38, rx + tw + 0.4 + tw / 2, 3.78, C.text2, 2.5);
  [["AT-09", "Valid import", "Import the same file twice", "Each item appears once"],
   ["AT-10", "Invalid import", "Import a broken file", "Clear error, data unchanged"]].forEach((t, i) => {
    const x = rx + i * (tw + 0.4), y = 3.85;
    card(s, x, y, tw, 2.25, C.background1, { line: { color: C.accent3, width: 2 } });
    chip(s, t[0], x + 0.25, y + 0.25, 1.15, 0.44, C.accent3, 16);
    txt(s, t[1], { x: x + 1.55, y: y + 0.25, w: tw - 1.7, h: 0.44, fontSize: 18, bold: true, color: C.text2, valign: "middle" });
    txt(s, t[2], { x: x + 0.25, y: y + 0.9, w: tw - 0.5, h: 0.45, fontSize: 17, valign: "top" });
    txt(s, [{ text: "✓  ", options: { color: C.accent2 } }, { text: t[3] }],
      { x: x + 0.25, y: y + 1.45, w: tw - 0.5, h: 0.5, fontSize: 17, bold: true, color: C.accent2, valign: "top" });
  });
  txt(s, "Each requirement becomes a test with a clear pass / fail result",
    { x: rx, y: 6.3, w: rw, h: 0.35, fontSize: 15, italic: true, color: MUTED });
}

// ================= SLIDE 3 — Backlog, Constraints & Resources (Presenter 2) =================
pres.addSection({ title: "Presenter 2 · Backlog, Constraints & Resources" });
{
  const s = newSlide("Presenter 2 · Backlog, Constraints & Resources");
  header(s, 3, "Detailed Backlog · Constraints & Resources", "From work packages to a realistic plan");
  // stats row
  const sw = (12.13 - 0.6) / 3;
  [[String(CNT.wp_total), `work packages (${SUM.stretch.length} stretch)`, C.accent2], [String(CNT.tasks_total), "detailed tasks", C.accent2],
   [String(CNT.sp_total), "story points (total)", C.text2]]
    .forEach(([n, lab, col], i) => {
      const x = 0.6 + i * (sw + 0.3);
      card(s, x, 1.55, sw, 1.1);
      txt(s, n, { x: x + 0.3, y: 1.6, w: 1.6, h: 1.0, fontSize: 44, bold: true, color: col, fontFace: THEME.headFontFace, valign: "middle" });
      txt(s, lab, { x: x + 1.95, y: 1.6, w: sw - 2.1, h: 1.0, fontSize: 19, bold: true, valign: "middle" });
    });
  // decomposition example B-06
  const dy = 2.95, dh = 1.65;
  card(s, 0.6, dy, 2.9, dh, C.text2);
  chip(s, SUM.import_wp.id, 0.85, dy + 0.22, 1.0, 0.42, C.accent2, 15);
  txt(s, [{ text: "JSON Import", options: { bold: true, fontSize: 19, breakLine: true } }, { text: `${SUM.import_wp.sp} SP · ${SUM.import_wp.n} tasks`, options: { fontSize: 15, color: ICE } }],
    { x: 0.85, y: dy + 0.75, w: 2.5, h: 0.75, color: C.background1, valign: "top" });
  arrow(s, 3.55, dy + dh / 2, 3.95, dy + dh / 2, C.text2, 2.5);
  const parts = [["Backend", "read, check and save safely", C.accent1], ["Frontend", "import screen", C.accent5],
    ["Integration", "connect the flow", C.accent4], ["QA", "test good and broken files", C.accent3]];
  const pw = (12.73 - 4.0 - 3 * 0.2) / 4;
  parts.forEach(([d, what, col], i) => {
    const x = 4.0 + i * (pw + 0.2);
    s.addShape(pres.ShapeType.roundRect, { x, y: dy, w: pw, h: dh, rectRadius: 0.08, fill: { color: C.background1 },
      line: { color: col, width: 2.25 }, objectName: nm("part") });
    s.addText(d, { x, y: dy, w: pw, h: 0.5, fill: { color: col }, color: C.background1, bold: true, fontSize: 17,
      align: "center", valign: "middle", margin: 0, isTextBox: true, objectName: nm("parthdr") });
    txt(s, what, { x: x + 0.15, y: dy + 0.62, w: pw - 0.3, h: 0.9, fontSize: 16, align: "center", valign: "middle" });
  });
  // constraints & resources
  const cy = 4.85, ch = 1.55, cw = (12.13 - 0.3) / 2;
  [["CONSTRAINTS", C.accent6, [["Time", "8 weeks · MVP at end of Week 5"], ["Budget", "limited · free tools"], ["Team availability", "4 students with other courses"]]],
   ["RESOURCES", C.accent5, [["Team", "4 team members"], ["Tools", "development tools"], ["Infrastructure", "cloud (free tier)"]]]]
    .forEach(([head, col, items], i) => {
      const x = 0.6 + i * (cw + 0.3);
      card(s, x, cy, cw, ch);
      txt(s, head, { x: x + 0.3, y: cy + 0.15, w: 3, h: 0.3, fontSize: 14, bold: true, color: col, charSpacing: 2 });
      txt(s, items.flatMap(([b, r], k) => [{ text: `${b}: `, options: { bold: true, color: C.text2 } },
        { text: r, options: { breakLine: k < items.length - 1 } }]),
        { x: x + 0.3, y: cy + 0.5, w: cw - 0.6, h: 0.95, fontSize: 16, valign: "top", paraSpaceAfter: 2 });
    });
  txt(s, `Effort estimates (about ${SUM.hours_per_sp} h per story point) and team availability are planning assumptions, not measured results.`,
    { x: 0.6, y: 6.55, w: 12.13, h: 0.32, fontSize: 14, italic: true, color: MUTED });
}

// ================= SLIDE 4 — Product Roadmap (Presenter 3) =================
pres.addSection({ title: "Presenter 3 · Product Roadmap" });
{
  const s = newSlide("Presenter 3 · Product Roadmap");
  header(s, 4, "Product Roadmap", "Eight weeks: MVP first, then the final product");
  const f = ASSET("roadmap_slide.png"), sz = pngSize(f);
  const w = 12.53, h = w * sz.h / sz.w;
  s.addImage({ path: f, x: (13.333 - w) / 2, y: 1.75, w, h,
    altText: `Study Planner Product Roadmap: one 8-week timeline. Design (Week 1), Build MVP features (to Week 4), MVP acceptance, MVP released in week ${SUM.key_dates.M4.toFixed(1)} before the end-of-Week-5 deadline, Pilot & Improvements (Weeks 5–7), Final tests, final product ready in week ${SUM.key_dates.M7.toFixed(1)} before the end-of-Week-8 deadline.`,
    objectName: "roadmap-image" });
}

// ================= SLIDE 5 — Dependency Map & Conclusion (Presenter 4) =================
pres.addSection({ title: "Presenter 4 · Dependency Map & Conclusion" });
{
  const s = newSlide("Presenter 4 · Dependency Map & Conclusion");
  header(s, 5, `Dependency Map · baseline ${SUM.baseline}`, "What can run together, what must wait");
  const f = ASSET("depmap_full.png"), sz = pngSize(f);
  const w = 12.83, h = w * sz.h / sz.w;
  s.addImage({ path: f, x: (13.333 - w) / 2, y: 1.5, w, h,
    altText: `Study Planner Dependency Map baseline ${SUM.baseline}: time-scaled network of the ${CNT.wp_committed} committed work packages over 8 weeks; red arrows form the critical chain; hatched areas are buffers before the Week 5 and Week 8 deadlines; Should features marked optional; reminders shown as a stretch package.`,
    objectName: "depmap-image" });
  const zf = ASSET("depmap_zoom_mvp.png"), zs = pngSize(zf);
  const zy = 1.5 + h + 0.3, zw = 6.1, zh = zw * zs.h / zs.w;
  s.addShape(pres.ShapeType.rect, { x: 0.55, y: zy - 0.05, w: zw + 0.1, h: zh + 0.1, fill: { color: C.background1 },
    line: { color: C.accent6, width: 1.75 }, objectName: "zoom-frame" });
  s.addImage({ path: zf, x: 0.6, y: zy, w: zw, h: zh,
    altText: "Example of the critical chain: feature QA done, integrate MVP (B-09.02), acceptance tests AT-01 to AT-18 (B-09.03), approve release (B-09.04), M4 MVP release, MVP buffer, end of Week 5", objectName: "depmap-zoom" });
  txt(s, "Example: MVP acceptance → MVP release → MVP buffer", { x: 0.6, y: zy + zh + 0.12, w: zw, h: 0.32,
    fontSize: 15, bold: true, color: C.accent6 });
  const tiles = [["Parallel", "Design, setup and import format start in Week 1", C.accent2],
    ["Critical path", "Red chain: no free time; buffers protect deadlines", C.accent6],
    ["Optional", "Should features can be dropped if we are late", C.accent4]];
  const tx0 = 7.0, tg = 0.2, tw = (12.73 - tx0 - 2 * tg) / 3, th = 6.92 - zy;
  tiles.forEach(([head, body, col], i) => {
    const x = tx0 + i * (tw + tg);
    card(s, x, zy - 0.05, tw, th);
    txt(s, head, { x: x + 0.15, y: zy + 0.08, w: tw - 0.3, h: 0.36, fontSize: 16, bold: true, color: col });
    txt(s, body, { x: x + 0.15, y: zy + 0.4, w: tw - 0.3, h: th - 0.48, fontSize: 13, valign: "top" });
  });
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("wrote", OUT);
})();
