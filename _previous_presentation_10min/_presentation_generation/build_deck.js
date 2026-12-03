// Build Study_Planner_Presentation.pptx (16:9, 12 slides) with pptxgenjs.
// Values come from the current Lesson5 planning files; speaker notes are parsed
// from Study_Planner_Presentation_Script.md so slides and script stay in sync.
//
// Usage (from this folder):  npm install   then   node build_deck.js
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");
const { applyTheme } = require("./apply_theme.js");

const HERE = __dirname;
const ROOT = path.dirname(HERE);
const ASSET = (f) => path.join(HERE, "assets", f);
const OUT = path.join(ROOT, "Study_Planner_Presentation.pptx");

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
const MUTED = "5B6473";   // secondary text (hex: neutral grey, not a theme slot)
const ICE = "CADCFC";     // light text on navy
const GOLD = "F5C342";    // milestone diamonds (as in Gantt / Dependency Map)
const GREY = "9AA3B2";    // deferred items

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5 in
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Study Planner — Project Planning Presentation";
pres.subject = "FRD, Acceptance Matrix, Detailed Backlog, Constraints & Resources, Scheduling";
pres.author = "Presenters 1–4";
const C = pres.SchemeColor;

// ---------- speaker notes from the script ----------
function loadNotes() {
  const md = fs.readFileSync(path.join(ROOT, "Study_Planner_Presentation_Script.md"), "utf8");
  const notes = {};
  let cur = null;
  for (const line of md.split("\n")) {
    const m = line.match(/^#### Slide (\d+)/);
    if (m) { cur = +m[1]; notes[cur] = []; continue; }
    if (/^#{1,4} /.test(line) || line.startsWith("**Transition") || line.startsWith("**Closing")) { cur = null; continue; }
    if (cur && line.startsWith(">")) notes[cur].push(line.replace(/^>\s?/, ""));
  }
  const out = {};
  for (const k of Object.keys(notes)) {
    out[k] = notes[k].join("\n").replace(/\*\*/g, "").replace(/\n{2,}/g, "\n\n").trim();
  }
  return out;
}
const NOTES = loadNotes();
const PRESENTER = { 1: 1, 2: 1, 3: 1, 4: 2, 5: 2, 6: 2, 7: 3, 8: 3, 9: 3, 10: 4, 11: 4, 12: 4 };

// ---------- png size helper ----------
function pngSize(file) {
  const b = fs.readFileSync(file);
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
}

// ---------- layouts ----------
const FOOTER = "Study Planner · proposed planning baseline v2 · Product & Project Management";
pres.defineSlideMaster({
  title: "CONTENT",
  background: { color: C.background1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.62, w: 10.2, h: 0.72,
        fontFace: THEME.headFontFace, fontSize: 32, bold: true, color: C.text2, align: "left", valign: "middle", margin: 0 },
        text: "" } },
    { text: { text: FOOTER, options: { x: 0.6, y: 7.02, w: 9, h: 0.3, fontSize: 10, color: MUTED, margin: 0 } } },
  ],
  slideNumber: { x: 12.13, y: 7.02, w: 0.6, h: 0.3, fontSize: 10, color: MUTED, align: "right", margin: 0 },
});
pres.defineSlideMaster({
  title: "DARK",
  background: { color: C.text2 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.62, w: 10.2, h: 0.72,
        fontFace: THEME.headFontFace, fontSize: 32, bold: true, color: C.background1, align: "left", valign: "middle", margin: 0 },
        text: "" } },
  ],
});

// ---------- drawing helpers ----------
let N = 0; // running object counter for objectName
const nm = (s) => `${s}-${++N}`;

function txt(slide, text, o) {
  slide.addText(text, Object.assign({ isTextBox: true, margin: 0, fontSize: 14, color: C.text1,
    objectName: nm("text") }, o));
}
function card(slide, x, y, w, h, fill = C.background2, extra = {}) {
  slide.addShape(pres.ShapeType.roundRect, Object.assign({ x, y, w, h, rectRadius: 0.08,
    fill: { color: fill }, line: { type: "none" }, objectName: nm("card") }, extra));
}
function chip(slide, text, x, y, w, h, fill, fontSize = 13, color = C.background1) {
  slide.addText(text, { x, y, w, h, shape: pres.ShapeType.roundRect, rectRadius: h / 2,
    fill: { color: fill }, line: { type: "none" }, color, bold: true, fontSize, align: "center",
    valign: "middle", margin: 0, isTextBox: true, objectName: nm("chip") });
}
function arrow(slide, x1, y1, x2, y2, color = C.text2, width = 2) {
  const o = { x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1) || 0.001,
    h: Math.abs(y2 - y1) || 0.001, line: { color, width, endArrowType: "triangle" }, objectName: nm("arrow") };
  if (x2 < x1) o.flipH = true;
  if (y2 < y1) o.flipV = true;
  slide.addShape(pres.ShapeType.line, o);
}
function header(slide, n, kicker, title) {
  slide.addText(title, { placeholder: "title" });
  txt(slide, kicker.toUpperCase(), { x: 0.6, y: 0.3, w: 9, h: 0.3, fontSize: 12, bold: true,
    color: C.accent1, charSpacing: 1.5 });
  chip(slide, `PRESENTER ${PRESENTER[n]}`, 11.13, 0.3, 1.6, 0.34, C.text2, 11);
  if (NOTES[n]) slide.addNotes(NOTES[n]);
}
function newSlide(section, master = "CONTENT") {
  return pres.addSlide({ masterName: master, sectionTitle: section });
}

// ================= SLIDE 1 — Title =================
pres.addSection({ title: "Presenter 1 · Overview & FRD" });
{
  const s = newSlide("Presenter 1 · Overview & FRD", "DARK");
  txt(s, "PRODUCT & PROJECT MANAGEMENT · COURSE PRESENTATION", { x: 0.8, y: 0.75, w: 10, h: 0.35,
    fontSize: 14, bold: true, color: ICE, charSpacing: 2 });
  txt(s, "Study Planner", { x: 0.8, y: 1.2, w: 10, h: 1.1, fontFace: THEME.headFontFace, fontSize: 60,
    bold: true, color: C.background1 });
  txt(s, "From requirements to schedule", { x: 0.8, y: 2.3, w: 10, h: 0.6, fontFace: THEME.headFontFace,
    fontSize: 28, color: C.background1 });
  txt(s, "FRD · Acceptance Matrix · Detailed Backlog · Constraints & Resources · Roadmap · Gantt · Dependency Map",
    { x: 0.8, y: 3.0, w: 11.5, h: 0.4, fontSize: 16, color: ICE });
  chip(s, "PROPOSED ACADEMIC BASELINE v2  ·  a planning exercise, not a development commitment",
    0.8, 3.65, 7.6, 0.42, C.accent3, 13);

  // 8-week strip motif
  const x0 = 0.8, y0 = 4.75, cw = 0.92, gap = 0.06;
  for (let i = 0; i < 8; i++) {
    const x = x0 + i * (cw + gap);
    s.addText(`W${i + 1}`, { x, y: y0, w: cw, h: 0.5, fill: { color: i < 5 ? C.accent2 : C.accent4 },
      color: C.background1, bold: true, fontSize: 14, align: "center", valign: "middle", margin: 0,
      isTextBox: true, objectName: nm("week") });
  }
  for (const [wk, lab] of [[5, "MVP · end of Week 5"], [8, "Final · end of Week 8"]]) {
    const cx = x0 + wk * (cw + gap) - gap / 2;
    s.addShape(pres.ShapeType.diamond, { x: cx - 0.2, y: y0 + 0.05, w: 0.4, h: 0.4, fill: { color: GOLD },
      line: { color: C.accent6, width: 2 }, objectName: nm("milestone") });
    txt(s, lab, { x: cx - 1.1, y: y0 + 0.6, w: 2.2, h: 0.3, fontSize: 13, bold: true, color: GOLD, align: "center" });
  }
  txt(s, "Presenter 1  ·  Presenter 2  ·  Presenter 3  ·  Presenter 4", { x: 0.8, y: 6.3, w: 7.5, h: 0.4,
    fontSize: 16, bold: true, color: C.background1 });
  txt(s, "Thursday, December 3, 2026", { x: 8.5, y: 6.3, w: 4.03, h: 0.4, fontSize: 16, color: ICE, align: "right" });
  s.addNotes(NOTES[1]);
}

// ================= SLIDE 2 — Planning chain =================
{
  const s = newSlide("Presenter 1 · Overview & FRD");
  header(s, 2, "How the plan fits together", "Five documents, one planning chain");
  const docs = [
    ["1", "FRD", "What must the product do?", "12", "requirements", "8 Must · 3 Should\n1 Could", "FR", C.text2, "Presenter 1"],
    ["2", "Acceptance Matrix", "How do we prove it works?", "15", "acceptance tests", "MVP gate: AT-01 – AT-11", "AT", C.accent3, "Presenter 2"],
    ["3", "Detailed Backlog", "What work is needed?", "66", "child tasks", "18 work packages\n158 story points", "B", C.accent2, "Presenter 2"],
    ["4", "Constraints & Resources", "What limits us? Who does what?", "8", "constraints", "4 team members\n8 resources", "C · R", C.accent4, "Presenter 3"],
    ["5", "Scheduling", "When, and in what order?", "8", "weeks", "Roadmap · Gantt ·\nDependency Map", "T · M", C.accent5, "Presenters 3–4"],
  ];
  const cw = 2.13, gap = 0.37, y = 1.6, h = 3.75;
  docs.forEach((d, i) => {
    const x = 0.6 + i * (cw + gap);
    card(s, x, y, cw, h);
    s.addShape(pres.ShapeType.ellipse, { x: x + 0.2, y: y + 0.2, w: 0.5, h: 0.5, fill: { color: d[7] },
      line: { type: "none" }, objectName: nm("num") });
    txt(s, d[0], { x: x + 0.2, y: y + 0.2, w: 0.5, h: 0.5, fontSize: 18, bold: true, color: C.background1, align: "center", valign: "middle" });
    chip(s, d[6], x + cw - 0.95, y + 0.27, 0.75, 0.36, d[7], 12);
    txt(s, d[1], { x: x + 0.2, y: y + 0.85, w: cw - 0.4, h: 0.65, fontSize: 17, bold: true, color: C.text2, valign: "top" });
    txt(s, d[2], { x: x + 0.2, y: y + 1.5, w: cw - 0.4, h: 0.55, fontSize: 13, italic: true, color: MUTED, valign: "top" });
    txt(s, d[3], { x: x + 0.2, y: y + 2.05, w: cw - 0.4, h: 0.6, fontSize: 34, bold: true, color: d[7], fontFace: THEME.headFontFace });
    txt(s, d[4], { x: x + 0.2, y: y + 2.65, w: cw - 0.4, h: 0.3, fontSize: 14, bold: true, color: C.text1 });
    txt(s, d[5], { x: x + 0.2, y: y + 2.95, w: cw - 0.4, h: 0.5, fontSize: 12, color: MUTED, valign: "top" });
    txt(s, d[8], { x: x + 0.2, y: y + h - 0.35, w: cw - 0.4, h: 0.25, fontSize: 11, bold: true, color: d[7] });
    if (i < 4) arrow(s, x + cw + 0.06, y + h / 2, x + cw + gap - 0.06, y + h / 2, C.text2, 2.25);
  });
  // traceability thread
  const ty = 5.65;
  txt(s, [{ text: "Traceability thread", options: { bold: true, color: C.text2, breakLine: true } }, { text: "IDs link each document to the next", options: { color: MUTED, fontSize: 13, italic: true } }],
    { x: 0.6, y: ty, w: 3.6, h: 0.65, fontSize: 15, valign: "middle" });
  const thread = [["FR-04", C.text2], ["AT-06 · AT-07", C.accent3], ["B-06", C.accent2], ["T07", C.accent5], ["M4", C.accent5]];
  let tx = 4.6;
  thread.forEach(([t, col], i) => {
    const w = t.length > 6 ? 1.75 : 1.0;
    chip(s, t, tx, ty + 0.1, w, 0.44, col, 14);
    tx += w;
    if (i < thread.length - 1) { arrow(s, tx + 0.08, ty + 0.32, tx + 0.47, ty + 0.32, MUTED, 1.75); tx += 0.55; }
  });
}

// ================= SLIDE 3 — FRD =================
{
  const s = newSlide("Presenter 1 · Overview & FRD");
  header(s, 3, "Topic 1 · Functional Requirements Document", "FRD: what the product must do");
  const frs = ["Account access", "Course management", "Manual assignments", "Academic import", "Assignment editing",
    "Central dashboard", "Urgency sorting", "Completion status", "Progress tracking", "Deadline reminders",
    "Filtering", "Recommendations"];
  const cw = 1.42, ch = 0.66, g = 0.12, x0 = 0.6, y0 = 1.75;
  frs.forEach((f, i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const fill = i < 8 ? C.accent2 : i < 11 ? C.accent4 : GREY;
    const x = x0 + col * (cw + g), y = y0 + row * (ch + g);
    s.addText([
      { text: `FR-${String(i + 1).padStart(2, "0")}`, options: { bold: true, fontSize: 14, breakLine: true } },
      { text: f, options: { fontSize: 11 } },
    ], { x, y, w: cw, h: ch, shape: pres.ShapeType.roundRect, rectRadius: 0.08, fill: { color: fill },
      line: { type: "none" }, color: C.background1, align: "center", valign: "middle", margin: 0,
      isTextBox: true, objectName: nm("fr") });
  });
  const ly = y0 + 4 * (ch + g) + 0.15;
  [["Must → MVP (Weeks 1–5)", "8", C.accent2], ["Should → Post-MVP", "3", C.accent4], ["Could → Deferred", "1", GREY]]
    .forEach(([lab, n, col], i) => {
      const y = ly + i * 0.42;
      s.addShape(pres.ShapeType.roundRect, { x: x0, y: y + 0.07, w: 0.3, h: 0.24, rectRadius: 0.04,
        fill: { color: col }, line: { type: "none" }, objectName: nm("legend") });
      txt(s, [{ text: `${n}  `, options: { bold: true, color: col } }, { text: lab }], { x: x0 + 0.42, y, w: 3.9, h: 0.38, fontSize: 15 });
    });

  // representative requirements
  const rx = 5.55, rw = 7.18;
  txt(s, "Representative requirements (FRD wording)", { x: rx, y: 1.6, w: rw, h: 0.35, fontSize: 16, bold: true, color: C.text2 });
  const reps = [
    ["FR-01", "Account access", "Register and sign in; restrict access to the account owner.", "Must · MVP", C.accent2],
    ["FR-04", "Academic import", "Import courses and assignments from one supported source; prevent duplicate imports and preserve user edits.", "Must · MVP", C.accent2],
    ["FR-07", "Urgency sorting", "Show overdue open assignments first, then upcoming deadlines, then undated items.", "Must · MVP", C.accent2],
    ["FR-10", "Deadline reminders", "Send reminders according to user settings.", "Should · Post-MVP", C.accent4],
  ];
  const rh = 1.02, rg = 0.14;
  reps.forEach((r, i) => {
    const y = 2.05 + i * (rh + rg);
    card(s, rx, y, rw, rh);
    chip(s, r[0], rx + 0.18, y + 0.3, 0.95, 0.42, C.text2, 14);
    txt(s, [{ text: r[1], options: { bold: true, color: C.text2, breakLine: true } }, { text: r[2] }],
      { x: rx + 1.3, y: y + 0.08, w: rw - 3.25, h: rh - 0.16, fontSize: 14, valign: "middle" });
    chip(s, r[3], rx + rw - 1.85, y + 0.32, 1.67, 0.38, r[4], 11);
  });
  txt(s, "Each requirement describes behaviour we can check → each one gets an acceptance test.",
    { x: rx, y: 6.7 - 0.08, w: rw, h: 0.3, fontSize: 13, italic: true, color: MUTED });
}

// ================= SLIDE 4 — Acceptance Matrix =================
pres.addSection({ title: "Presenter 2 · Acceptance & Backlog" });
{
  const s = newSlide("Presenter 2 · Acceptance & Backlog");
  header(s, 4, "Topic 2 · Acceptance Matrix", "Acceptance Matrix: proving each requirement");
  const tests = [
    ["AT-02", "FR-01", "Invalid account", "Sign in with invalid credentials", "Access denied; no personal data shown"],
    ["AT-06", "FR-04", "Valid import", "Import supported sample twice", "Courses and tasks appear once; local edits preserved"],
    ["AT-07", "FR-04", "Invalid import", "Import malformed data", "Clear error; existing data unchanged"],
    ["AT-10", "FR-07", "Urgency order", "Create overdue, upcoming and undated tasks", "Open tasks ordered overdue, upcoming, undated"],
  ];
  const cw = 4.1, ch = 2.35, g = 0.3;
  tests.forEach((t, i) => {
    const x = 0.6 + (i % 2) * (cw + g), y = 1.6 + Math.floor(i / 2) * (ch + g);
    card(s, x, y, cw, ch);
    chip(s, t[0], x + 0.22, y + 0.22, 1.0, 0.38, C.accent3, 13);
    chip(s, t[1], x + 1.32, y + 0.22, 0.9, 0.38, C.text2, 12);
    txt(s, t[2], { x: x + 2.35, y: y + 0.2, w: cw - 2.5, h: 0.42, fontSize: 16, bold: true, color: C.text2, valign: "middle" });
    txt(s, "ACTION", { x: x + 0.22, y: y + 0.8, w: 1.5, h: 0.25, fontSize: 10, bold: true, color: MUTED, charSpacing: 1 });
    txt(s, t[3], { x: x + 0.22, y: y + 1.03, w: cw - 0.44, h: 0.4, fontSize: 14, valign: "top" });
    txt(s, "EXPECTED RESULT", { x: x + 0.22, y: y + 1.48, w: 2, h: 0.25, fontSize: 10, bold: true, color: MUTED, charSpacing: 1 });
    txt(s, t[4], { x: x + 0.22, y: y + 1.71, w: cw - 0.44, h: 0.55, fontSize: 14, bold: true, color: C.accent2, valign: "top" });
  });
  // gate panel
  const px = 9.4, pw = 3.33, py = 1.6, ph = 2 * ch + g;
  card(s, px, py, pw, ph, C.text2);
  txt(s, "MVP GATE", { x: px + 0.3, y: py + 0.3, w: pw - 0.6, h: 0.3, fontSize: 12, bold: true, color: ICE, charSpacing: 2 });
  txt(s, "AT-01 – AT-11", { x: px + 0.3, y: py + 0.62, w: pw - 0.6, h: 0.55, fontSize: 28, bold: true, color: C.background1, fontFace: THEME.headFontFace });
  txt(s, [{ text: "all 11 mandatory tests pass", options: { breakLine: true } }, { text: "+ no critical defects remain" }],
    { x: px + 0.3, y: py + 1.2, w: pw - 0.6, h: 0.65, fontSize: 14, color: C.background1, valign: "top" });
  s.addShape(pres.ShapeType.diamond, { x: px + pw / 2 - 0.22, y: py + 2.0, w: 0.44, h: 0.44, fill: { color: GOLD },
    line: { color: C.accent6, width: 2 }, objectName: nm("gate") });
  txt(s, [{ text: "15", options: { bold: true, fontSize: 22, color: C.background1 } }, { text: "  tests in total", options: { color: ICE } }],
    { x: px + 0.3, y: py + 2.65, w: pw - 0.6, h: 0.42, fontSize: 14 });
  txt(s, "11 mandatory (MVP)\n3 Should · 1 Could", { x: px + 0.3, y: py + 3.1, w: pw - 0.6, h: 0.55, fontSize: 14, color: ICE, valign: "top" });
  txt(s, [{ text: "Status today: ", options: { bold: true, color: GOLD } }, { text: "all Not Tested — a plan, not a result", options: { color: C.background1 } }],
    { x: px + 0.3, y: py + 3.85, w: pw - 0.6, h: 0.75, fontSize: 14, valign: "top" });
}

// ================= SLIDE 5 — Detailed Backlog =================
{
  const s = newSlide("Presenter 2 · Acceptance & Backlog");
  header(s, 5, "Topic 3 · Detailed Product Backlog", "Detailed Backlog: from 18 packages to 66 tasks");
  const stats = [
    ["18", "work packages", "B-01 – B-18, one per feature or activity", C.accent2],
    ["66", "child tasks", "each with owner, definition of done, predecessors", C.accent2],
    ["158 SP", "revised estimate", "94 SP before the breakdown · relative, not hours", C.text2],
  ];
  const sh = 1.55, sg = 0.2;
  stats.forEach((st, i) => {
    const y = 1.6 + i * (sh + sg);
    card(s, 0.6, y, 3.9, sh);
    txt(s, st[0], { x: 0.85, y: y + 0.15, w: 3.4, h: 0.65, fontSize: 36, bold: true, color: st[3], fontFace: THEME.headFontFace });
    txt(s, st[1], { x: 0.85, y: y + 0.78, w: 3.4, h: 0.3, fontSize: 15, bold: true });
    txt(s, st[2], { x: 0.85, y: y + 1.07, w: 3.4, h: 0.38, fontSize: 12, color: MUTED, valign: "top" });
  });
  const labels = ["Backend", "QA", "Frontend", "Product", "Integration", "UX", "Development", "DevOps"];
  const vals = [47, 32, 27, 21, 17, 5, 5, 4];
  s.addChart(pres.ChartType.bar, [{ name: "Story points", labels: labels.slice().reverse(), values: vals.slice().reverse() }], {
    x: 4.85, y: 1.55, w: 7.88, h: 4.7, barDir: "bar", barGapWidthPct: 45,
    chartColors: [THEME.colors.dk2], showLegend: false,
    showTitle: true, title: "Story points by discipline (66 child tasks)", titleFontSize: 15, titleColor: THEME.colors.dk2,
    titleFontFace: "+mn-lt", showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 13,
    dataLabelColor: THEME.colors.dk1, dataLabelFontFace: "+mn-lt",
    catAxisLabelFontSize: 13, catAxisLabelColor: THEME.colors.dk1, catAxisLabelFontFace: "+mn-lt",
    valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" },
    catAxisLineShow: false, valAxisMaxVal: 55, objectName: "chart-sp-by-discipline",
  });
  txt(s, "Every feature has its own QA task · B-13 Recommendations (Could, 12 SP) is deferred and not scheduled",
    { x: 4.85, y: 6.42, w: 7.88, h: 0.3, fontSize: 13, italic: true, color: MUTED });
}

// ================= SLIDE 6 — B-06 decomposition =================
{
  const s = newSlide("Presenter 2 · Acceptance & Backlog");
  header(s, 6, "Topic 3 · Work package decomposition", "Example: work package B-06 Academic Import");
  card(s, 0.6, 1.55, 12.13, 0.8);
  chip(s, "B-06", 0.8, 1.75, 0.95, 0.42, C.accent2, 15);
  txt(s, [{ text: "Academic Import", options: { bold: true, fontSize: 20, color: C.text2 } },
    { text: "    FR-04 · Must · 6 child tasks · 21 SP", options: { fontSize: 15, color: MUTED } }],
    { x: 1.95, y: 1.6, w: 7, h: 0.7, valign: "middle" });
  chip(s, "Scheduled as T07 · W1a–W3b · critical path", 8.95, 1.75, 3.6, 0.42, C.accent5, 13);

  const DISC = { Product: C.text2, Backend: C.accent1, Frontend: C.accent5, Integration: C.accent4, QA: C.accent3 };
  const nw = 2.05, nh = 1.2, colX = (i) => 0.6 + i * (nw + 0.47);
  const yTop = 2.75, yBot = 4.55, yMid = 3.65;
  const nodes = {
    "01": [0, yMid, "Product", "Define supported import format", 2],
    "02": [1, yTop, "Backend", "Parsing and validation", 5],
    "04": [1, yBot, "Frontend", "Import screen and error feedback", 3],
    "03": [2, yTop, "Backend", "Duplicate-safe persistence", 5],
    "05": [3, yMid, "Integration", "Connect import flow", 3],
    "06": [4, yMid, "QA", "Test import and failure cases", 3],
  };
  for (const [id, [c, y, d, name, sp]] of Object.entries(nodes)) {
    const x = colX(c);
    s.addShape(pres.ShapeType.roundRect, { x, y, w: nw, h: nh, rectRadius: 0.06, fill: { color: C.background1 },
      line: { color: DISC[d], width: 2 }, shadow: { type: "outer", color: "1F3864", opacity: 0.12, blur: 4, offset: 1.5, angle: 90 },
      objectName: nm("node") });
    s.addShape(pres.ShapeType.rect, { x, y, w: nw, h: 0.34, fill: { color: DISC[d] }, line: { type: "none" }, objectName: nm("nodehdr") });
    txt(s, [{ text: `B-06.${id}`, options: { bold: true } }, { text: `   ${d.toUpperCase()}`, options: { fontSize: 10 } }],
      { x: x + 0.12, y, w: nw - 0.24, h: 0.34, color: C.background1, fontSize: 12, valign: "middle" });
    txt(s, name, { x: x + 0.12, y: y + 0.4, w: nw - 0.24, h: 0.5, fontSize: 14, bold: true, color: C.text1, valign: "top" });
    txt(s, `${sp} SP`, { x: x + 0.12, y: y + nh - 0.32, w: nw - 0.24, h: 0.25, fontSize: 12, color: MUTED });
  }
  const R = (id) => [colX(nodes[id][0]) + nw, nodes[id][1] + nh / 2];
  const L = (id) => [colX(nodes[id][0]), nodes[id][1] + nh / 2];
  for (const [a, b] of [["01", "02"], ["01", "04"], ["02", "03"], ["03", "05"], ["04", "05"], ["05", "06"]]) {
    const [x1, y1] = R(a), [x2, y2] = L(b);
    arrow(s, x1 + 0.04, y1, x2 - 0.04, y2, C.text2, 1.75);
  }
  const qx = colX(4);
  txt(s, "verifies", { x: qx, y: yMid + nh + 0.12, w: 0.75, h: 0.36, fontSize: 12, italic: true, color: MUTED, valign: "middle" });
  chip(s, "AT-06", qx + 0.68, yMid + nh + 0.12, 0.66, 0.36, C.accent3, 11);
  chip(s, "AT-07", qx + 1.39, yMid + nh + 0.12, 0.66, 0.36, C.accent3, 11);
  txt(s, [{ text: "Definition of done — B-06.03: ", options: { bold: true, color: C.text2 } },
    { text: "“Repeat import does not duplicate records.”", options: { italic: true, breakLine: true } },
    { text: "Cross-package inputs: data model B-02.02 · assignment API B-05.01 · course integration B-04.03", options: { color: MUTED } }],
    { x: 0.6, y: 6.15, w: 12.13, h: 0.6, fontSize: 13, valign: "top" });
}

// ================= SLIDE 7 — Constraints =================
pres.addSection({ title: "Presenter 3 · Constraints, Resources & Roadmap" });
{
  const s = newSlide("Presenter 3 · Constraints, Resources & Roadmap");
  header(s, 7, "Topic 4 · Constraints", "Constraints: eight limits that shape the plan");
  const cons = [
    ["C-01", "Time", "8 weeks; MVP by end of Week 5", "Do Must work first; defer B-13"],
    ["C-02", "People", "Four students; actual availability unconfirmed", "Confirm weekly capacity before commitment"],
    ["C-03", "Budget", "Limited; exact budget unconfirmed", "Use free tools; review quotas"],
    ["C-04", "External systems", "One supported academic import source", "Validate sample early (B-06.01 in Week 1)"],
    ["C-05", "Privacy", "Personal academic data", "Account isolation, consent, minimal data"],
    ["C-06", "Pilot", "Participants not yet recruited", "Recruit volunteers before Week 6"],
  ];
  const cw = 3.843, ch = 2.1, g = 0.3;
  cons.forEach((c, i) => {
    const x = 0.6 + (i % 3) * (cw + g), y = 1.6 + Math.floor(i / 3) * (ch + g);
    card(s, x, y, cw, ch);
    chip(s, c[0], x + 0.22, y + 0.22, 0.85, 0.38, C.accent4, 13);
    txt(s, c[1], { x: x + 1.2, y: y + 0.2, w: cw - 1.4, h: 0.42, fontSize: 17, bold: true, color: C.text2, valign: "middle" });
    txt(s, c[2], { x: x + 0.22, y: y + 0.75, w: cw - 0.44, h: 0.55, fontSize: 14, valign: "top" });
    txt(s, "PLAN RESPONSE", { x: x + 0.22, y: y + 1.3, w: 2, h: 0.22, fontSize: 10, bold: true, color: MUTED, charSpacing: 1 });
    txt(s, c[3], { x: x + 0.22, y: y + 1.52, w: cw - 0.44, h: 0.5, fontSize: 14, bold: true, color: C.accent2, valign: "top" });
  });
  txt(s, [{ text: "Also: ", options: { bold: true, color: C.text2 } },
    { text: "C-07 other coursework → buffers and weekly review   ·   C-08 free-tier limits → monitor usage, limit pilot size" }],
    { x: 0.6, y: 6.5, w: 12.13, h: 0.3, fontSize: 13, color: MUTED });
}

// ================= SLIDE 8 — Resources =================
{
  const s = newSlide("Presenter 3 · Constraints, Resources & Roadmap");
  header(s, 8, "Topic 4 · Resources", "Resources: four roles within capacity");
  const mem = [
    ["M1", "Product Owner & Integrator", "Product, pilot, documentation", "55.5 h"],
    ["M2", "UX/UI & Front-end", "UX, dashboard, sorting, filtering", "54 h"],
    ["M3", "Back-end & Data", "Infrastructure, authentication, data", "51 h"],
    ["M4", "Import, QA & DevOps", "Import, QA and fixes, CI", "58.5 h"],
  ];
  const rh = 1.0, rg = 0.17, rw = 5.6;
  mem.forEach((m, i) => {
    const y = 1.6 + i * (rh + rg);
    card(s, 0.6, y, rw, rh);
    s.addShape(pres.ShapeType.ellipse, { x: 0.8, y: y + 0.18, w: 0.64, h: 0.64, fill: { color: C.accent5 }, line: { type: "none" }, objectName: nm("avatar") });
    txt(s, m[0], { x: 0.8, y: y + 0.18, w: 0.64, h: 0.64, fontSize: 15, bold: true, color: C.background1, align: "center", valign: "middle" });
    txt(s, [{ text: `Member ${i + 1} · ${m[1]}`, options: { bold: true, color: C.text2, breakLine: true } }, { text: m[2], options: { color: MUTED, fontSize: 13 } }],
      { x: 1.62, y: y + 0.1, w: 3.45, h: rh - 0.2, fontSize: 15, valign: "middle" });
    txt(s, [{ text: m[3], options: { bold: true, fontSize: 18, color: C.text2, breakLine: true } }, { text: "planned", options: { fontSize: 11, color: MUTED } }],
      { x: rw - 0.7, y: y + 0.1, w: 1.1, h: rh - 0.2, align: "right", valign: "middle" });
  });
  txt(s, "Tools: GitHub, development tools, AI (proposed) · free-tier cloud and database · student pilot volunteers",
    { x: 0.6, y: 6.3, w: rw, h: 0.5, fontSize: 12, color: MUTED, valign: "top" });

  s.addChart(pres.ChartType.bar, [{ name: "Planned team hours", labels: ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8"],
    values: [45, 42, 34.5, 22.5, 3, 27, 37.5, 7.5] }], {
    x: 6.6, y: 1.5, w: 6.13, h: 3.85, barDir: "col", barGapWidthPct: 40, chartColors: [THEME.colors.accent5],
    showLegend: false, showTitle: true, title: "Planned team hours per week (axis top = 60 h capacity)", titleFontSize: 14,
    titleColor: THEME.colors.dk2, titleFontFace: "+mn-lt", showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 12,
    dataLabelColor: THEME.colors.dk1, dataLabelFontFace: "+mn-lt", catAxisLabelFontSize: 13, catAxisLabelColor: THEME.colors.dk1,
    catAxisLabelFontFace: "+mn-lt", dataLabelFormatCode: "General", valAxisMinVal: 0, valAxisMaxVal: 60, valAxisMajorUnit: 15, valAxisLabelFontSize: 11,
    valAxisLabelColor: MUTED, valAxisLabelFontFace: "+mn-lt", valGridLine: { color: "D5DAE3", size: 0.75 },
    catGridLine: { style: "none" }, objectName: "chart-weekly-hours",
  });
  card(s, 6.6, 5.55, 6.13, 1.25, "FBE5D6");
  txt(s, [{ text: "Estimation assumption", options: { bold: true, color: C.text2, breakLine: true } },
    { text: "15 h per member per week · 1 SP ≈ 1.5 h. Planned values, not measured. Check after Weeks 1–2; allocation is proposed and needs team confirmation." }],
    { x: 6.85, y: 5.62, w: 5.7, h: 1.12, fontSize: 13, valign: "middle" });
}

// ================= SLIDE 9 — Roadmap =================
{
  const s = newSlide("Presenter 3 · Constraints, Resources & Roadmap");
  header(s, 9, "Topic 5 · Project scheduling", "Product Roadmap: four phases, two gates");
  const f = ASSET("roadmap_slide.png"), sz = pngSize(f);
  const w = 12.43, h = w * sz.h / sz.w;
  s.addImage({ path: f, x: 0.45, y: 1.5, w, h, altText: "Study Planner Product Roadmap, baseline v2: four phases over eight weeks, MVP delivered end of Week 5, final delivery end of Week 8", objectName: "roadmap-image" });
  chip(s, "PROPOSED BASELINE", 0.6, 6.45, 2.1, 0.36, C.accent3, 12);
  txt(s, "Planning estimate, not a delivery commitment · detail in the Gantt Chart and Dependency Map",
    { x: 2.9, y: 6.45, w: 9.8, h: 0.36, fontSize: 13, color: MUTED, valign: "middle" });
}

// ================= SLIDE 10 — Gantt =================
pres.addSection({ title: "Presenter 4 · Gantt, Dependencies & Traceability" });
{
  const s = newSlide("Presenter 4 · Gantt, Dependencies & Traceability");
  header(s, 10, "Topic 5 · Project scheduling", "Gantt Chart: the detailed schedule");
  const f = ASSET("gantt_crop.png"), sz = pngSize(f);
  const w = 10.0, h = w * sz.h / sz.w;
  s.addShape(pres.ShapeType.rect, { x: 0.55, y: 1.5, w: w + 0.1, h: h + 0.1, fill: { color: C.background1 }, line: { color: "D5DAE3", width: 1 }, objectName: "gantt-frame" });
  s.addImage({ path: f, x: 0.6, y: 1.55, w, h, altText: "Study Planner Gantt Chart baseline v2: 17 work packages and 2 delivery milestones on a half-week grid over 8 weeks", objectName: "gantt-image" });
  const tiles = [["17", "work packages", C.accent2], ["17 / 19", "items on the critical path", C.accent6], ["2.0 wk", "buffer in 3 blocks", C.accent3], ["7", "milestones (M1–M7)", C.text2]];
  const tx = 10.9, tw = 1.83, th = 1.02, tg = 0.13;
  tiles.forEach((t, i) => {
    const y = 1.5 + i * (th + tg);
    card(s, tx, y, tw, th);
    txt(s, t[0], { x: tx + 0.15, y: y + 0.08, w: tw - 0.3, h: 0.5, fontSize: 24, bold: true, color: t[2], fontFace: THEME.headFontFace });
    txt(s, t[1], { x: tx + 0.15, y: y + 0.56, w: tw - 0.3, h: 0.42, fontSize: 12, color: C.text1, valign: "top" });
  });
  txt(s, "Half-week grid (a / b) · red dashed lines = MVP deadline (end W5) and final deadline (end W8) · CP = critical path · light orange = buffer",
    { x: 0.6, y: 1.5 + h + 0.25, w: 12.13, h: 0.3, fontSize: 13, color: MUTED });
}

// ================= SLIDE 11 — Dependency Map =================
{
  const s = newSlide("Presenter 4 · Gantt, Dependencies & Traceability");
  header(s, 11, "Topic 5 · Project scheduling", "Dependency Map: what must come first");
  const f = ASSET("depmap_full.png"), sz = pngSize(f);
  const w = 12.73, h = w * sz.h / sz.w;
  s.addImage({ path: f, x: 0.3, y: 1.5, w, h, altText: "Study Planner Dependency Map baseline v2: activity-on-node network of 17 work packages with finish-to-start, start-to-start and finish-to-finish links; critical chain in red", objectName: "depmap-image" });
  const zf = ASSET("depmap_zoom_mvp.png"), zs = pngSize(zf);
  const zy = 1.5 + h + 0.3, zw = 5.6, zh = zw * zs.h / zs.w;
  s.addShape(pres.ShapeType.rect, { x: 0.55, y: zy - 0.05, w: zw + 0.1, h: zh + 0.1, fill: { color: C.background1 }, line: { color: C.accent6, width: 1.5 }, objectName: "zoom-frame" });
  s.addImage({ path: zf, x: 0.6, y: zy, w: zw, h: zh, altText: "Zoom on the MVP gate: T10 MVP Integration and Acceptance Testing, then BUF2 MVP Buffer, then T11 MVP Delivery", objectName: "depmap-zoom" });
  txt(s, "Zoom — MVP gate: T10 acceptance → MVP buffer → T11 MVP delivery", { x: 0.6, y: zy + zh + 0.12, w: zw, h: 0.3, fontSize: 13, bold: true, color: C.accent6 });
  const tiles = [["46", "links: 18 FS · 16 SS · 12 FF", C.text2], ["Red", "critical chain (zero float)", C.accent6], ["T14–T16", "Should packages, removable without moving final delivery", C.accent4]];
  const tx0 = 6.6, tw = 1.91, tg = 0.2, th = zh + 0.5;
  tiles.forEach((t, i) => {
    const x = tx0 + i * (tw + tg);
    card(s, x, zy - 0.05, tw, th);
    txt(s, t[0], { x: x + 0.15, y: zy + 0.05, w: tw - 0.3, h: 0.5, fontSize: 24, bold: true, color: t[2], fontFace: THEME.headFontFace });
    txt(s, t[1], { x: x + 0.15, y: zy + 0.58, w: tw - 0.3, h: th - 0.7, fontSize: 12, valign: "top" });
  });
}

// ================= SLIDE 12 — Traceability & close =================
{
  const s = newSlide("Presenter 4 · Gantt, Dependencies & Traceability", "DARK");
  s.addText("Traceability: one requirement, end to end", { placeholder: "title" });
  txt(s, "CONNECTING THE FIVE TOPICS", { x: 0.6, y: 0.3, w: 9, h: 0.3, fontSize: 12, bold: true, color: ICE, charSpacing: 1.5 });
  chip(s, "PRESENTER 4", 11.13, 0.3, 1.6, 0.34, C.accent5, 11);
  const chain = [
    ["FRD", "FR-04", "Academic import", "Must · MVP", C.accent1],
    ["ACCEPTANCE", "AT-06 · AT-07", "Valid and invalid import tests", "MVP gate", C.accent3],
    ["BACKLOG", "B-06", "6 child tasks · 21 SP", "FE · BE · INT · QA", C.accent2],
    ["GANTT", "T07", "Academic Import · W1a–W3b", "critical path", C.accent2],
    ["GANTT", "T10", "MVP integration & acceptance · W4", "runs AT-01–AT-11", C.accent3],
    ["ROADMAP", "M4", "MVP delivered", "end of Week 5", GOLD],
  ];
  const nw = 1.87, g = 0.18, y = 1.75, h = 2.45;
  chain.forEach((c, i) => {
    const x = 0.6 + i * (nw + g);
    card(s, x, y, nw, h, C.background1, { fill: { color: C.background1, transparency: 88 } });
    txt(s, c[0], { x: x + 0.12, y: y + 0.15, w: nw - 0.24, h: 0.25, fontSize: 10, bold: true, color: ICE, charSpacing: 1.5, align: "center" });
    chip(s, c[1], x + 0.12, y + 0.5, nw - 0.24, 0.5, c[4], c[1].length > 6 ? 13 : 17, c[4] === GOLD ? THEME.colors.dk2 : C.background1);
    txt(s, c[2], { x: x + 0.12, y: y + 1.12, w: nw - 0.24, h: 0.7, fontSize: 13, color: C.background1, align: "center", valign: "top" });
    txt(s, c[3], { x: x + 0.12, y: y + 1.88, w: nw - 0.24, h: 0.4, fontSize: 12, bold: true, color: GOLD, align: "center", valign: "middle" });
    if (i < chain.length - 1) arrow(s, x + nw + 0.02, y + 0.75, x + nw + g - 0.02, y + 0.75, C.background1, 1.75);
  });
  txt(s, [{ text: "Constraint link: ", options: { bold: true, color: GOLD } },
    { text: "C-04 (one import source) moved the format definition B-06.01 to Week 1.", options: { color: C.background1, breakLine: true } },
    { text: "The same links exist for all 12 requirements (Traceability sheet, Gantt v2).", options: { color: ICE } }],
    { x: 0.6, y: 4.5, w: 12.13, h: 0.6, fontSize: 14, valign: "top" });
  txt(s, "Thank you — questions?", { x: 0.6, y: 5.55, w: 12.13, h: 0.8, fontSize: 40, bold: true, color: C.background1, fontFace: THEME.headFontFace });
  txt(s, "Presenter 1 · Presenter 2 · Presenter 3 · Presenter 4   |   Study Planner · proposed academic baseline v2",
    { x: 0.6, y: 6.5, w: 12.13, h: 0.35, fontSize: 13, color: ICE });
  s.addNotes(NOTES[12]);
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("wrote", OUT);
})();
