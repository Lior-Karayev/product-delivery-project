"use strict";
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const P = ["", "Very unlikely", "Unlikely", "Possible", "Likely", "Very likely"];
const I = ["", "Negligible", "Minor", "Moderate", "Major", "Critical"];
const sev = n => n <= 4 ? "Low" : n <= 9 ? "Medium" : n <= 16 ? "High" : "Critical";
const risk = Object.fromEntries(RISKS.map(r => [r.id, r]));
const SHOWN = ["R-03", "R-05", "R-07"];
const still = new URLSearchParams(location.search).has("still") || matchMedia("(prefers-reduced-motion:reduce)").matches;
if (still) document.documentElement.classList.add("still");
const NS = "http://www.w3.org/2000/svg";
const svg = (tag, attrs, text) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (text) e.textContent = text; return e; };

/* ---------- content built from the register ---------- */
const pips = n => `<span class="pips" aria-hidden="true">${[1, 2, 3, 4, 5].map(k => `<i class="${k <= n ? "f" : ""}"></i>`).join("")}</span>`;
const arrow = `<svg viewBox="0 0 34 20" aria-label="after our response"><path d="M2 10h29M23 2l8 8-8 8"/></svg>`;
$$(".record").forEach(el => {
  const r = risk[el.dataset.risk];
  el.innerHTML = `
    <dl><dt>Category</dt><dd>${r.category}</dd></dl>
    <dl><dt>Probability</dt><dd>${r.p} ${P[r.p]}</dd>${pips(r.p)}</dl>
    <dl><dt>Impact</dt><dd>${r.i} ${I[r.i]}</dd>${pips(r.i)}</dl>
    <dl class="${r.severity}"><dt>Risk score<span data-in="2">, then estimated residual</span></dt><dd><span class="num">${r.score}</span><i class="sw"></i>${r.severity}
      <span class="after ${r.rseverity}" data-in="2">${arrow}<span class="num">${r.rscore}</span><i class="sw"></i>${r.rseverity}</span></dd></dl>
    <dl><dt>Responsible</dt><dd>${r.owner}</dd></dl>`;
});

const scoreCell = (p, i, s) => `<div class="cell ${sev(s)}"><b class="num" >${s}</b><span><i class="sw"></i>${sev(s)}</span></div>`;
$("#three").innerHTML = `<colgroup>${[366, 218, 138, 136, 128, 218, 388, 136].map(w => `<col style="width:${w}px">`).join("")}</colgroup>
  <thead><tr>${["Risk ID and description", "Category", "Probability", "Impact", "Initial score", "Responsible party", "Mitigation", "Residual score"].map(h => `<th scope="col">${h}</th>`).join("")}</tr></thead>
  <tbody>${SHOWN.map(id => { const r = risk[id]; return `<tr><td class="d"><b>${id}</b>${r.title}</td><td>${r.category}</td>
    <td><div class="cell"><b class="num">${r.p}</b><span>${P[r.p]}</span></div></td><td><div class="cell"><b class="num">${r.i}</b><span>${I[r.i]}</span></div></td>
    <td>${scoreCell(r.p, r.i, r.score)}</td><td>${r.owner}</td><td>${r.solution}</td><td>${scoreCell(r.rp, r.ri, r.rscore)}</td></tr>`; }).join("")}</tbody>`;

$$(".appendix table").forEach(t => {
  const [a, b] = t.dataset.rows.split(",").map(Number);
  t.innerHTML = `<colgroup>${[84, 340, 244, 126, 92, 92, 250, 446, 102].map(w => `<col style="width:${w}px">`).join("")}</colgroup>
  <thead><tr>${["ID", "Risk", "Category", "Probability", "Impact", "Score", "Responsible role", "Mitigation", "Residual"].map(h => `<th scope="col">${h}</th>`).join("")}</tr></thead>
  <tbody>${RISKS.slice(a, b).map(r => `<tr><td>${r.id}</td><td>${r.title}</td><td>${r.category}</td><td>${r.p}</td><td>${r.i}</td>
    <td><span class="n ${r.severity}"><i class="sw" title="${r.severity}"></i>${r.score}</span></td><td>${r.owner}</td><td>${r.solution}</td><td><span class="n ${r.rseverity}"><i class="sw" title="${r.rseverity}"></i>${r.rscore}</span></td></tr>`).join("")}</tbody>`;
});

$$(".bands").forEach(b => b.innerHTML = [["Low", "1–4"], ["Medium", "5–9"], ["High", "10–16"], ["Critical", "17–25"]].map(([s, n]) => `<span><i class="sw ${s}"></i>${s} ${n}</span>`).join(""));
$("#weeks").innerHTML = [30, 34, 32, 40, 36, 44, 38, 42, 46, 52, 92, 100, 88].map((h, n) => `<i class="${n > 9 ? "exam" : ""}" style="height:${h}%"></i>`).join("");

/* ---------- slide 3: people become anonymous dots ---------- */
const people = $("#people"), dots = $("#dots"), topics = [13, 9, 6, 2], ME = 11;
const spot = [];
for (let n = 0; n < 30; n++) {
  const x = 44 + (n % 6) * 88, y = 34 + Math.floor(n / 6) * 100;
  spot.push([x, y]);
  const g = svg("g", { class: "person" + (n === ME ? " me" : ""), transform: `translate(${x} ${y})` });
  g.append(svg("circle", { r: 19, cy: 0 }), svg("path", { d: "M-31 58C-31 34-18 25 0 25S31 34 31 58z" }));
  people.append(g);
}
const order = [...Array(30).keys()].sort((a, b) => (a * 17 % 31) - (b * 17 % 31));
let k = 0;
topics.forEach((count, row) => { for (let c = 0; c < count; c++) {
  const who = order[k++], d = svg("circle", { r: 17, class: "dot" + (row === 3 ? " held" : "") });
  d.from = spot[who]; d.to = row === 3 ? spot[who] : [881 + c * 44, 156 + row * 98];
  d.style.transitionDelay = still ? "0s" : `${(k % 10) * 25}ms`;
  dots.append(d);
} });
const drawDots = on => $$(".dot").forEach(d => { const [x, y] = on ? d.to : d.from; d.style.transform = `translate(${x}px,${y}px)`; });

/* ---------- slide 4: income and cost against usage (illustrative) ---------- */
const chart = $("#chart"), X0 = 40, W = 1040, Y0 = 536, H = 470;
const fx = u => X0 + u * W, fy = v => Y0 - v * H;
const steps = [.5, .66, .82];
const model = { u: .24, t: 0 };                          // usage, and how far the response is applied
const cost = (u, t) => .09 + u * (.98 - .44 * t);
const income = (u, t) => .5 + t * .115 * steps.filter(s => u >= s).length;
const parts = {};
const add = (name, tag, attrs, text) => chart.append(parts[name] = svg(tag, attrs, text));
add("loss", "path", { fill: "#E4544F", opacity: .3 });
add("axis", "path", { d: `M${X0} ${fy(1.04)}V${Y0}H${X0 + W}`, fill: "none", stroke: "#33476F", "stroke-width": 3 });
add("xl", "text", { x: X0 + W, y: Y0 + 38, "text-anchor": "end" }, "AI usage per student");
add("yl", "text", { x: X0 + 14, y: fy(1.0) }, "Money per student, per month");
add("allow", "path", { d: `M${fx(.5)} ${Y0}V${fy(.0)}`, stroke: "#F2B84B", "stroke-width": 3, "stroke-dasharray": "2 10", "stroke-linecap": "round" });
add("allowl", "text", { x: fx(.5), y: Y0 + 38, "text-anchor": "middle" }, "Included allowance");
add("ghost", "path", { class: "ln", stroke: "#DD7540", "stroke-dasharray": "2 14", opacity: 0 });
add("cost", "path", { class: "ln", stroke: "#DD7540" });
add("inc", "path", { class: "ln", stroke: "#2FB39A" });
add("costl", "text", { class: "lb" }, "AI cost");
add("incl", "text", { class: "lb", x: fx(.0) + 16 }, "Subscription income");
add("packl", "text", { class: "lb", opacity: 0 }, "Usage packages");
add("gap", "path", { "stroke-width": 12, "stroke-linecap": "butt" });
add("d1", "circle", { r: 11, fill: "#2FB39A", stroke: "#0E1C35", "stroke-width": 4 });
add("d2", "circle", { r: 11, fill: "#DD7540", stroke: "#0E1C35", "stroke-width": 4 });
add("where", "text", { class: "big" });
add("what", "text", { class: "lb" });
const sample = (f, a = 0, b = 1) => { let d = ""; for (let n = 0; n <= 200; n++) { const u = a + (b - a) * n / 200; d += `${n ? "L" : "M"}${fx(u).toFixed(1)} ${fy(f(u)).toFixed(1)}`; } return d; };
function drawChart() {
  const { u, t } = model, c = cost(u, t), r = income(u, t), set = (n, a) => { for (const q in a) parts[n].setAttribute(q, a[q]); };
  set("cost", { d: sample(x => cost(x, t)) }); set("ghost", { d: sample(x => cost(x, 0), .42), opacity: .55 * t });
  set("inc", { d: `M${fx(0)} ${fy(.5)}` + steps.map(s => `H${fx(s)}V${fy(income(s, t))}`).join("") + `H${fx(1)}` });
  let top = "", low = "";
  for (let n = 0; n <= 200; n++) { const x = n / 200; top += `${n ? "L" : "M"}${fx(x)} ${fy(Math.max(cost(x, t), income(x, t)))}`; low = `L${fx(x)} ${fy(income(x, t))}` + low; }
  set("loss", { d: top + low + "z" });
  set("allow", { d: `M${fx(.5)} ${Y0}V${fy(.5 * t)}`, opacity: t }); set("allowl", { opacity: t });
  const lu = 1 - .62 * t;
  set("costl", { x: fx(lu) - 14, y: fy(cost(lu, t)) + 84 - 20 * t, "text-anchor": "end" });
  set("incl", { y: fy(.5) - 18 }); set("packl", { x: fx(.5) + 14, y: fy(.5 + .115 * t) + 38, opacity: t });
  const good = r >= c;
  set("gap", { d: `M${fx(u)} ${fy(r)}V${fy(c)}`, stroke: good ? "#6FD6BC" : "#E4544F" });
  set("d1", { cx: fx(u), cy: fy(r) }); set("d2", { cx: fx(u), cy: fy(c) });
  const low2 = Math.max(fy(r), fy(c)), mid = u > .5, tx = fx(Math.min(u, .9)) + (mid ? 0 : 14), ty = low2 + 54, an = mid ? "middle" : "start";
  set("where", { x: tx, y: ty, "text-anchor": an }); set("what", { x: tx, y: ty + 34, "text-anchor": an });
  parts.where.textContent = u < .4 ? "Regular week" : u > .68 ? "Exam weeks" : "Busier week";
  parts.what.textContent = good ? "we keep a margin" : "we lose money";
}
let raf;
function moveChart(u, t) {
  cancelAnimationFrame(raf);
  if (still) { model.u = u; model.t = t; return drawChart(); }
  const a = { ...model }, t0 = performance.now();
  const tick = now => { const q = Math.min(1, (now - t0) / 900), e = 1 - (1 - q) ** 3; model.u = a.u + (u - a.u) * e; model.t = a.t + (t - a.t) * e; drawChart(); if (q < 1) raf = requestAnimationFrame(tick); };
  raf = requestAnimationFrame(tick);
}

/* ---------- slide 5: matrix ---------- */
const M = $("#matrix"), CW = 206, CH = 130, G = 6, MX = 138, MY = 0;
const cellX = i => MX + (i - 1) * (CW + G), cellY = p => MY + (5 - p) * (CH + G);
for (let p = 1; p <= 5; p++) {
  for (let i = 1; i <= 5; i++) M.insertAdjacentHTML("beforeend", `<div class="mc ${sev(p * i)}" style="left:${cellX(i)}px;top:${cellY(p)}px;width:${CW}px;height:${CH}px">${p * i}</div>`);
  M.insertAdjacentHTML("beforeend", `<div class="ax" style="left:0;top:${cellY(p) + 32}px;width:128px"><b>${p}</b>${P[p]}</div><div class="ax" style="left:${cellX(p)}px;top:${cellY(1) + CH + 10}px"><b style="display:inline">${p}</b> ${I[p]}</div>`);
}
M.insertAdjacentHTML("beforeend", `<div class="ax t" style="left:${MX}px;top:${cellY(1) + CH + 46}px">Impact</div><div class="ax t" style="left:0;top:-36px">Probability</div>`);
const place = (pk, ik) => { const seen = {}, out = {}; for (const r of RISKS) { const key = r[pk] + "-" + r[ik], n = seen[key] = (seen[key] ?? -1) + 1; out[r.id] = [cellX(r[ik]) + 6 + (n % 3) * 67, cellY(r[pk]) + 37 + Math.floor(n / 3) * 45]; } return out; };
const before = place("p", "i"), after = place("rp", "ri");
RISKS.forEach(r => M.insertAdjacentHTML("beforeend", `<div class="chip${SHOWN.includes(r.id) ? " hi" : ""}" data-id="${r.id}" title="${r.title}">${r.id}</div>`));
$("#moves").innerHTML = SHOWN.map(id => `<li><b>${id}</b><span>${{ "R-03": "AI content quality", "R-05": "Student trust", "R-07": "AI cost" }[id]}</span><span class="v"></span></li>`).join("");
function drawMatrix(res) {
  $$(".chip").forEach(c => { const [x, y] = (res ? after : before)[c.dataset.id]; c.style.transform = `translate(${x}px,${y}px)`; });
  $("#counts").innerHTML = ["Critical", "High", "Medium", "Low"].map(s => `<div class="${s}"><span class="num">${RISKS.filter(r => (res ? r.rseverity : r.severity) === s).length}</span>${s}</div>`).join("");
  $$("#moves .v").forEach((v, n) => { const r = risk[SHOWN[n]], s = res ? r.rscore : r.score; v.innerHTML = `${res ? `<span style="color:var(--soft)">${r.score}</span>${arrow.replace("<svg", '<svg style="width:26px;stroke:var(--soft);fill:none;stroke-width:3"')}` : ""}<span class="num">${s}</span><i class="sw ${sev(s)}"></i>`; });
}

/* ---------- navigation ---------- */
const slides = $$(".slide"), MAIN = slides.filter(s => !("appendix" in s.dataset)).length;
let cur = 0, step = 0, back = [0, 0];
$("#progress").innerHTML = slides.slice(0, MAIN).map((s, n) => `<button aria-label="Slide ${n + 1}: ${s.getAttribute("aria-label")}"><span><i></i></span></button>`).join("");
const maxStep = n => +slides[n].dataset.steps;
function go(n, s = 0) {
  cur = Math.max(0, Math.min(slides.length - 1, n)); step = Math.max(0, Math.min(maxStep(cur), s));
  slides.forEach((el, i) => {
    el.classList.toggle("now", i === cur); el.classList.toggle("past", i < cur); el.inert = i !== cur;
    const at = i === cur ? step : i < cur ? maxStep(i) : 0;
    if (i !== cur && el.dataset.seen !== "1") return;
    el.dataset.seen = "1";
    if (i !== cur) return;                                  // keep the old picture while a slide fades out
    el.classList.toggle("s1", at >= 1); el.classList.toggle("s2", at >= 2);
    $$("[data-in],[data-out]", el).forEach(e => e.classList.toggle("in", at >= +(e.dataset.in ?? 0) && at < +(e.dataset.out ?? 99)));
  });
  if (cur === 2) drawDots(step >= 2);
  if (cur === 3) moveChart([.24, .86, .86][step], step >= 2 ? 1 : 0);
  if (cur === 4) drawMatrix(step >= 2);
  $$("#progress i").forEach((b, i) => b.style.width = cur >= MAIN ? "0" : i < cur ? "100%" : i > cur ? "0" : `${100 * (step + 1) / (maxStep(i) + 1)}%`);
  history.replaceState(null, "", `${location.search}#${cur + 1}.${step}`);
}
const next = () => step < maxStep(cur) ? go(cur, step + 1) : cur < MAIN - 1 ? go(cur + 1) : cur >= MAIN && cur < slides.length - 1 ? go(cur + 1) : 0;
const prev = () => step > 0 ? go(cur, step - 1) : cur === MAIN ? go(...back) : cur > 0 ? go(cur - 1, maxStep(cur - 1)) : 0;
const appendix = () => { if (cur >= MAIN) go(...back); else { back = [cur, step]; go(MAIN); } };
const full = () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen?.();
addEventListener("keydown", e => {
  if (e.ctrlKey || e.metaKey || e.altKey) return;
  const key = e.key.length === 1 ? e.key.toLowerCase() : e.key;
  if ((key === " " || key === "Enter") && e.target.closest?.("button") && e.target.matches(":focus-visible")) return;
  if (cur === 3 && (key === "ArrowUp" || key === "ArrowDown")) { e.preventDefault(); cancelAnimationFrame(raf); model.t = step >= 2 ? 1 : 0; model.u = Math.max(.04, Math.min(1, model.u + (key === "ArrowUp" ? .04 : -.04))); return drawChart(); }
  const act = { ArrowRight: next, PageDown: next, " ": e.shiftKey ? prev : next, Enter: next, ArrowLeft: prev, PageUp: prev, Backspace: prev, Home: () => go(0), End: () => go(MAIN - 1, maxStep(MAIN - 1)), a: appendix, f: full, Escape: () => cur >= MAIN && appendix() }[key]
    ?? (/^[1-5]$/.test(key) ? () => go(+key - 1) : null);
  if (act) { e.preventDefault(); if (!e.repeat) act(); }
});
$$("#progress button").forEach((b, n) => b.onclick = () => { go(n); b.blur(); });
for (const [id, f] of [["prev", prev], ["next", next], ["app", appendix], ["full", full]]) $("#" + id).onclick = e => { f(); if (e.detail) e.currentTarget.blur(); };
let idle; const wake = () => { document.body.classList.remove("idle"); clearTimeout(idle); idle = setTimeout(() => document.body.classList.add("idle"), 2500); };
addEventListener("pointermove", wake); wake();

function fit() { const s = Math.min(innerWidth / 1920, innerHeight / 1080); $("#stage").style.transform = `scale(${s}) translate(-50%,-50%)`; }
addEventListener("resize", fit); fit();
drawDots(false); drawChart(); drawMatrix(false);
const [h, st] = location.hash.slice(1).split(".").map(Number);
go(h ? h - 1 : 0, st || 0);
