"use strict";
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], root = document.documentElement;
const MODES = ["understand", "learn", "practice", "qa", "review"];
const store = { get(k) { try { return localStorage.getItem("sp-" + k); } catch { return null; } }, set(k, v) { try { localStorage.setItem("sp-" + k, v); } catch { /* private mode: settings last for this visit */ } } };

/* settings */
let size = +store.get("size") || 1;
const setSize = v => { size = Math.max(.8, Math.min(1.6, Math.round(v * 10) / 10)); root.style.setProperty("--fs", size); store.set("size", size); };
const setTheme = v => { root.classList.toggle("light", v === "light"); $("meta[name=theme-color]").content = v === "light" ? "#FBF6EA" : "#0E1C35"; store.set("theme", v); };
setSize(size); setTheme(store.get("theme") || "dark");

/* rehearsal: one independent run per part */
const fmt = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, "0")}`;
const runs = new Map($$(".prac").map(el => [el, { el, i: 0, ms: 0, since: 0, secs: +el.dataset.secs, segs: $$(".pseg", el) }]));
const elapsed = r => (r.ms + (r.since ? Date.now() - r.since : 0)) / 1000;
function draw(r) {
  const t = elapsed(r), seg = r.segs[r.i], from = +seg.dataset.from, to = +seg.dataset.to, fin = r.el.classList.contains("fin");
  $("output", r.el).textContent = fmt(t);
  $(".bar i", r.el).style.width = Math.min(100, 100 * t / r.secs) + "%";
  $(".bar u", r.el).style.right = `calc(${100 * to / r.secs}% - 4px)`;
  r.el.classList.toggle("over", t > r.secs + 5);
  const pace = fin ? "סיימתם" : !t ? "לחצו על התחלה" : !r.since ? "בהפסקה" : t > to + 4 ? "קצת לאט" : t < from - 4 ? "קצת מהר" : "בקצב טוב";
  if ($(".pace", r.el).textContent !== pace) $(".pace", r.el).textContent = pace;
  $("[data-act=run]", r.el).textContent = r.since ? "השהיה" : t && !fin ? "המשך" : "התחלה";
}
function show(r) {
  r.segs.forEach((s, n) => s.classList.toggle("on", n === r.i));
  const fin = r.el.classList.contains("fin");
  $("[data-act=prev]", r.el).disabled = !r.i && !fin;
  $("[data-act=next]", r.el).textContent = fin ? "עוד פעם" : r.i === r.segs.length - 1 ? "סיימתי" : "הבא";
  draw(r);
}
let lock;
const pause = r => { if (r.since) { r.ms += Date.now() - r.since; r.since = 0; } lock?.release?.().catch(() => {}); lock = null; draw(r); };
const reset = r => { pause(r); r.ms = 0; r.i = 0; r.el.classList.remove("fin"); show(r); };
const start = r => { if (r.el.classList.contains("fin")) reset(r); r.since = Date.now(); navigator.wakeLock?.request("screen").then(l => { if (r.since) lock = l; else l.release(); }).catch(() => {}); draw(r); };
function finish(r) {
  pause(r); r.el.classList.add("fin");
  const t = Math.floor(elapsed(r)), d = t - r.secs;
  $(".done", r.el).textContent = !t ? "עברתם על כל הקטעים. עכשיו נסו עם הטיימר." : `סיימתם ב-${t} שניות. ` + (Math.abs(d) <= 5 ? "בדיוק בזמן." : d > 0 ? `זה ${d} שניות מעל היעד. נסו לדבר ברצף, בלי למהר.` : `זה ${-d} שניות מתחת ליעד. יש לכם זמן לדבר לאט יותר.`);
  show(r);
}
const next = r => r.el.classList.contains("fin") ? reset(r) : r.i < r.segs.length - 1 ? (r.i++, show(r)) : finish(r);
const prev = r => { if (r.el.classList.contains("fin")) r.el.classList.remove("fin"); else if (r.i) r.i--; show(r); };
setInterval(() => runs.forEach(r => r.since && draw(r)), 200);

/* questions */
const qAt = new Map();
function question(p, i) { const c = $$(".card", p); i = (i + c.length) % c.length; qAt.set(p, i); c.forEach((e, n) => { e.classList.toggle("on", n === i); if (n !== i) flip(e, false); }); }
function flip(card, on) { card.classList.toggle("open", on); const b = $("[data-act=flip]", card); b.setAttribute("aria-expanded", on); b.textContent = on ? "הסתרת התשובה" : "הצגת התשובה"; }

/* routing: #presenter/mode/part */
let here = { n: 0 };
function route() {
  const [n, mode, part] = location.hash.slice(1).split("/"), p = /^[1-4]$/.test(n) ? $("#p" + n) : null;
  runs.forEach(pause); if (focusOn()) focus(false);
  root.classList.toggle("open", !!p);
  $$(".presenter").forEach(e => e.classList.toggle("on", e === p));
  if (!p) { const was = here.n; here = { n: 0 }; scrollTo(0, 0); if (was) $(`.pick[href="#${was}"]`).focus({ preventScroll: true }); return; }
  const parts = [...new Set($$(".part", p).map(e => e.dataset.part))];
  here = { n, mode: MODES.includes(mode) ? mode : "understand", part: parts.includes(part) ? part : here.n === n ? here.part : parts[0], p };
  $$(".mode", p).forEach(e => e.classList.toggle("on", e.dataset.mode === here.mode));
  $$("nav button", p).forEach(e => { const on = e.dataset.mode === here.mode; e.classList.toggle("on", on); on ? e.setAttribute("aria-current", "page") : e.removeAttribute("aria-current"); });
  $$(".part", p).forEach(e => e.classList.toggle("on", e.dataset.part === here.part));
  $$(".switch button", p).forEach(e => { e.classList.toggle("on", e.dataset.go === here.part); e.setAttribute("aria-pressed", e.dataset.go === here.part); });
  p.classList.toggle("hasparts", parts.length > 1); p.classList.toggle("hideswitch", here.mode === "qa" || here.mode === "review");
  const r = run(); if (r) show(r);
  scrollTo(0, 0);
}
const go = (mode = here.mode, part = here.part) => { location.hash = `${here.n}/${mode}/${part}`; };
const run = () => here.mode === "practice" ? runs.get($(".mode.on .part.on .prac", here.p)) : null;

/* focus mode: full screen where the browser allows it, and always without menus */
const focusOn = () => root.classList.contains("focus");
function focus(on) {
  root.classList.toggle("focus", on);
  $$("[data-act=focus]").forEach(b => { b.setAttribute("aria-pressed", on); b.textContent = on ? "יציאה" : "מסך מלא"; });
  if (on) root.requestFullscreen?.().catch(() => {}); else if (document.fullscreenElement) document.exitFullscreen();
  scrollTo(0, 0);
}
addEventListener("fullscreenchange", () => { if (!document.fullscreenElement && focusOn()) focus(false); });

const toggle = (b, cls, label) => { const on = here.p.classList.toggle(cls); $$(`[data-act=${b.dataset.act}]`, here.p).forEach(e => { e.setAttribute("aria-pressed", on); if (label) e.textContent = label[+on]; }); return on; };
const acts = {
  home: () => { location.hash = ""; }, smaller: () => setSize(size - .1), bigger: () => setSize(size + .1), theme: () => setTheme(root.classList.contains("light") ? "dark" : "light"),
  he: b => { const on = toggle(b, "allhe", ["הצגת כל התרגומים", "הסתרת התרגומים"]); $$(".folds details:first-child", here.p).forEach(d => d.open = on); },
  full: b => { toggle(b, "full", ["סקריפט נקי", "סקריפט עם הסבר"]); },
  run: () => { const r = run(); r.since ? pause(r) : start(r); }, reset: () => reset(run()), next: () => next(run()), prev: () => prev(run()),
  peek: b => toggle(b, "peek"), pic: b => toggle(b, "pic"), focus: () => focus(!focusOn()),
  flip: b => { const c = b.closest(".card"); flip(c, !c.classList.contains("open")); }, qnext: () => question(here.p, qAt.get(here.p) + 1), qprev: () => question(here.p, qAt.get(here.p) - 1),
};
const zoom = $("#zoom");
document.addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) { if (e.target === zoom) zoom.close(); return; }
  if (b.dataset.act) acts[b.dataset.act](b);
  else if (b.dataset.mode) go(b.dataset.mode);
  else if (b.dataset.go) go(here.mode, b.dataset.go);
  else if (b.dataset.shot) { $(".big").className = "big " + b.dataset.shot; zoom.showModal(); }
  else if (b.closest("dialog")) zoom.close();
});
addEventListener("keydown", e => {
  const r = here.n && run(); if (!r || zoom.open || e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.key === "ArrowRight" || e.key === "PageDown") { e.preventDefault(); next(r); }
  else if (e.key === "ArrowLeft" || e.key === "PageUp") { e.preventDefault(); prev(r); }
  else if (e.key === " " && !e.target.closest("button,summary")) { e.preventDefault(); acts.run(); }
});
$$(".presenter").forEach(p => question(p, 0)); runs.forEach(show);
addEventListener("hashchange", route); route();
