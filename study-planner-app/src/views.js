// Server-rendered pages. All dynamic values pass through html`` and are escaped.
import { html, raw } from "./html.js";
import { formatDeadline, relativeLabel, splitDeadline, daysUntil } from "./time.js";
import { classify } from "./priority.js";

const FLASH = {
  signin_required: "Please sign in to continue.",
  signed_out: "You are signed out.",
  demo_reset: "The demo was reset. Demo Student A and Demo Student B are back to their starting data, and every other account was deleted.",
  welcome: "Your simulated account is ready. Add a course or import one to get started.",
  recovered: "Access recovered. All other sessions of this demo account were signed out.",
  course_created: "Course created.",
  course_updated: "Course updated.",
  course_deleted: "Course deleted.",
  section_created: "Section added.",
  section_updated: "Section renamed.",
  section_deleted: "Section deleted. Its assignments stay in the course without a section.",
  assignment_created: "Assignment added.",
  assignment_updated: "Assignment updated.",
  assignment_deleted: "Assignment deleted.",
  completed: "Marked as completed.",
  reopened: "Reopened.",
};

const csrfField = (token) => html`<input type="hidden" name="_csrf" value="${token}">`;

// Decorative inline icons (trusted constants; hidden from assistive technology).
const svg = (body, cls = "icon") => raw(`<svg class="${cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${body}</svg>`);
const ICON = {
  logo: raw(`<svg class="logo" viewBox="0 0 32 32" aria-hidden="true" focusable="false"><rect width="32" height="32" rx="8" fill="#3446c4"/><rect x="8" y="9" width="16" height="15" rx="2.5" fill="none" stroke="#fff" stroke-width="2"/><path d="M8 13.5h16M12 7v4M20 7v4" stroke="#fff" stroke-width="2" stroke-linecap="round"/><path d="m12.5 18.5 2.3 2.3 4.7-4.6" fill="none" stroke="#ffd166" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>`),
  calendar: svg(`<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>`),
  list: svg(`<path d="M9 6h11M9 12h11M9 18h11"/><path d="m3.5 6 1 1 2-2M3.5 12l1 1 2-2M3.5 18l1 1 2-2"/>`),
  upload: svg(`<path d="M12 15V4M7 9l5-5 5 5"/><path d="M4 15v4a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-4"/>`),
  layers: svg(`<path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 13 9 5 9-5"/>`),
  shield: svg(`<path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6l-8-3Z"/>`),
  plus: svg(`<path d="M12 5v14M5 12h14"/>`),
  mail: svg(`<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>`),
};

/** Stable colour slot (0-7) for a course, used for its dot and accent bar. */
const courseTone = (id) => `tone-${Number(id) % 8}`;
const initials = (name) => String(name).trim().split(/\s+/).slice(0, 2).map((w) => w[0]).join("").toUpperCase();
const NAV = [["/dashboard", "Dashboard"], ["/courses", "Courses"], ["/import", "Import"]];
const navCurrent = (path, href) => path === href || (href === "/courses" && /^\/(courses|assignments)\//.test(path || ""));

export function layout({ title, user, csrf, body, msg, path = "", assetVersion = "" }) {
  const flash = msg && FLASH[msg];
  return html`<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${title} · Study Planner</title>
<link rel="stylesheet" href="/static/styles.css?v=${assetVersion}">
<script src="/static/app.js?v=${assetVersion}" defer></script>
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
<header class="site-header">
  <div class="wrap header-row">
    <a class="brand" href="${user ? "/dashboard" : "/signin"}">${ICON.logo}<span>Study Planner</span></a>
    ${user ? html`<nav aria-label="Main" class="nav-wrap">
      <ul class="nav">
        ${NAV.map(([href, label]) => html`<li><a href="${href}"${navCurrent(path, href) ? raw(' aria-current="page"') : ""}>${label}</a></li>`)}
      </ul>
    </nav>
    <div class="account">
      <span class="avatar" aria-hidden="true">${initials(user.display_name)}</span>
      <span class="account-name">${user.display_name}</span>
      <span class="badge">simulated</span>
      <form method="post" action="/signout" class="inline">${csrfField(csrf)}<button type="submit" class="link-button">Sign out</button></form>
    </div>` : ""}
  </div>
</header>
<main id="main" class="wrap" tabindex="-1">
${flash ? html`<p class="flash" role="status">${flash}</p>` : ""}
${body}
</main>
<footer class="site-footer"><div class="wrap"><a href="/privacy">Privacy Policy</a> · Academic MVP for the Product Delivery and Management course · <span class="footer-end"><a href="/demo/reset" class="quiet-link">Synthetic data only</a></span></div></footer>
</body>
</html>`;
}

export function errorSummary(errors) {
  if (!errors || !errors.length) return "";
  return html`<div class="error-summary" role="alert" tabindex="-1">
  <h2>There is a problem</h2>
  <ul>${errors.map((e) => html`<li>${e}</li>`)}</ul>
</div>`;
}

export const PRIVACY_TEXT = html`
<p>Study Planner is an academic demo. It stores only what you enter: a synthetic display name, your courses, sections and assignments.</p>
<p>To measure the product goals (registrations, return visits and meaningful actions such as creating a course or completing an assignment), the app records usage events. Events use a pseudonymous ID and never contain your course names, assignment titles, notes or deadlines. Page views are not recorded.</p>
<p>Use synthetic data only. Do not enter real names, e-mail addresses, passwords or other personal information.</p>`;

export function resetDemoPage({ csrf, needsCode, error }) {
  return html`<div class="narrow"><h1>Reset demo</h1>
<p class="lead">Start the demo again from scratch: every account and all their courses, assignments and analytics events are deleted, then Demo Student A and Demo Student B are loaded with their starting data.</p>
${error ? errorSummary([error]) : ""}
<form method="post" action="/demo/reset" class="stack card">
  ${csrfField(csrf)}
  ${needsCode ? html`<div class="field">
    <label for="code">Reset code</label>
    <input id="code" name="code" type="password" autocomplete="off" required>
  </div>` : ""}
  <div class="field checkbox">
    <input id="confirm" name="confirm" type="checkbox" value="yes" required>
    <label for="confirm">I understand that everything will be deleted</label>
  </div>
  <button type="submit" class="button danger">Reset demo</button>
</form>
<p><a href="/signin">Cancel</a></p></div>`;
}

export function privacyPage() {
  return html`<div class="narrow card prose"><h1>Privacy Policy</h1>${PRIVACY_TEXT}<p><a href="/signin">Back to sign-in</a></p></div>`;
}

// ---------------------------------------------------------------- simulated authentication
export function signinPage({ accounts, csrf, error }) {
  return html`<div class="landing">
<section class="hero" aria-labelledby="hero-h">
  <p class="eyebrow">Study Planner · academic MVP</p>
  <h1 id="hero-h">All your courses and deadlines in one place, and always a clear next step.</h1>
  <p class="lead">Import your courses from the browser extension or add them by hand. The dashboard puts the most urgent assignment first.</p>
  <ul class="value-list">
    <li>${ICON.upload}<span><strong>Import in seconds.</strong> Bring courses, sections and assignments from a JSON file. Importing again never creates duplicates.</span></li>
    <li>${ICON.list}<span><strong>Know what is next.</strong> Overdue first, then the nearest deadline, with the top item highlighted.</span></li>
    <li>${ICON.layers}<span><strong>Organise your way.</strong> Group assignments into named sections such as "Week 3" or "Homework".</span></li>
  </ul>
</section>
<section class="card signin-card" aria-labelledby="signin-h">
  <h2 id="signin-h">Sign in to the demo</h2>
  <p class="muted">Choose a demo account. Sign-in is simulated: there is no password.</p>
  ${error ? errorSummary([error]) : ""}
  <ul class="account-list">
  ${accounts.map((a) => html`<li class="account-card">
    <span class="account-who"><span class="avatar" aria-hidden="true">${initials(a.display_name)}</span><strong>${a.display_name}</strong> <span class="badge">${a.kind === "seed" ? "demo" : "simulated"}</span></span>
    <form method="post" action="/signin">${csrfField(csrf)}<input type="hidden" name="account_id" value="${a.id}">
      <button type="submit" class="button small" aria-label="Continue as ${a.display_name}">Continue</button></form>
  </li>`)}
  </ul>
  <p class="signin-more"><a class="button secondary block" href="/register">Create a simulated account</a></p>
  <p class="signin-more"><a href="/recover">Lost access? Simulated recovery</a></p>
</section>
</div>`;
}

export function registerPage({ csrf, values = {}, errors = [] }) {
  return html`<div class="narrow"><h1>Create a simulated account</h1>
<p class="lead">No e-mail address or password is needed. Choose a made-up display name.</p>
${errorSummary(errors)}
<form method="post" action="/register" class="stack card" id="register-form" novalidate>
  ${csrfField(csrf)}
  <div class="field">
    <label for="display_name">Display name</label>
    <p class="hint" id="display_name_hint">2–40 characters, for example "Demo Student 7". Not an e-mail address.</p>
    <input id="display_name" name="display_name" maxlength="40" autocomplete="off" required aria-describedby="display_name_hint" value="${values.display_name ?? ""}">
  </div>
  <div class="field checkbox">
    <input type="checkbox" id="accept_privacy" name="accept_privacy" value="yes" ${values.accept_privacy ? "checked" : ""}>
    <label for="accept_privacy">I accept the <a href="/privacy" class="policy-link" target="_blank" rel="noopener" data-dialog="privacy-dialog">Privacy Policy</a></label>
  </div>
  <div class="submit-row">
    <button type="submit" class="button" aria-describedby="register_ready_hint">Create simulated account</button>
    <p class="hint" id="register_ready_hint" hidden>To continue, enter a display name (2–40 characters, not an e-mail address) and accept the Privacy Policy.</p>
  </div>
</form>
<p><a href="/signin">Back to sign-in</a></p></div>
<dialog id="privacy-dialog" class="policy-dialog" aria-labelledby="privacy-dialog-h">
  <h2 id="privacy-dialog-h">Privacy Policy</h2>
  <div class="prose">${PRIVACY_TEXT}</div>
  <form method="dialog" class="actions">
    <button type="submit" value="accept" class="button">Accept and close</button>
    <button type="submit" value="close" class="button secondary">Close</button>
  </form>
</dialog>`;
}

export function recoverPage({ accounts, csrf, error }) {
  return html`<div class="narrow"><h1>Simulated access recovery</h1>
<p class="lead">In a real product this would send a reset link by e-mail. Here the link is shown in a simulated outbox on the next page. No e-mail is sent.</p>
${error ? errorSummary([error]) : ""}
<form method="post" action="/recover" class="stack card">
  ${csrfField(csrf)}
  <div class="field">
    <label for="account_id">Demo account</label>
    <select id="account_id" name="account_id" required>
      ${accounts.map((a) => html`<option value="${a.id}">${a.display_name}</option>`)}
    </select>
  </div>
  <button type="submit" class="button">Send recovery link (simulated)</button>
</form>
<p><a href="/signin">Back to sign-in</a></p></div>`;
}

export function outboxPage({ account, link, minutes }) {
  return html`<div class="narrow"><h1>Simulated outbox</h1>
<p class="lead">Nothing was e-mailed. This is the message a real product would send.</p>
<article class="card outbox" aria-label="Simulated e-mail">
  <p class="outbox-head">${ICON.mail} Simulated e-mail</p>
  <p><strong>To:</strong> ${account.display_name} (simulated account)</p>
  <p><strong>Subject:</strong> Recover access to Study Planner</p>
  <p>Use this one-time link within ${minutes} minutes. It signs out every other session of this account.</p>
  <p><a class="button" href="${link}" id="recovery-link">Open recovery link</a></p>
</article></div>`;
}

export function recoverConfirmPage({ token, csrf }) {
  return html`<div class="narrow card"><h1>Recover access</h1>
<p>Continue to sign in with this one-time link. Every other session of the account will be signed out.</p>
<form method="post" action="/recover/${token}">${csrfField(csrf)}<button type="submit" class="button">Sign in with this link</button></form></div>`;
}

// ---------------------------------------------------------------- assignments (shared)
function deadlineText(a, now) {
  if (!a.deadline) return html`<span class="deadline">No deadline</span>`;
  const open = a.status === "open";
  const rel = open ? relativeLabel(a.deadline, now) : "";
  const tone = !open ? "" : a.deadline < now ? " late" : daysUntil(a.deadline, now) <= 3 ? " soon" : "";
  return html`<span class="deadline">${ICON.calendar}<time datetime="${a.deadline}">${formatDeadline(a.deadline)}</time>${rel ? html` <span class="sep">·</span> <span class="rel${tone}">${rel}</span>` : ""}</span>`;
}

export function completionForm(a, csrf, returnTo) {
  const done = a.status === "completed";
  return html`<form method="post" action="/assignments/${a.id}/${done ? "reopen" : "complete"}" class="inline">
  ${csrfField(csrf)}<input type="hidden" name="return_to" value="${returnTo}">
  <button type="submit" class="button small ${done ? "secondary" : ""}" aria-label="${done ? "Reopen" : "Mark as completed"}: ${a.title}">${done ? "Reopen" : "Complete"}</button>
</form>`;
}

function assignmentItem(a, { now, csrf, returnTo, top = false, showCourse = true }) {
  const group = classify(a, now);
  return html`<li class="task task-${group}${top ? " is-top" : ""}" data-group="${group}" data-id="${a.id}">
  <div class="task-main">
    ${top ? html`<span class="top-label">Next up</span>` : ""}
    <a class="task-title" href="/assignments/${a.id}/edit">${a.title}</a>
    <div class="task-meta">
      ${showCourse ? html`<a class="course-link" href="/courses/${a.course_id}"><span class="dot ${courseTone(a.course_id)}" aria-hidden="true"></span>${a.course_name}</a>` : ""}
      ${showCourse && a.section_name ? html`<span class="section-name"><span class="sep">·</span> ${a.section_name}</span>` : ""}
      ${showCourse ? html`<span class="sep">·</span> ` : ""}${deadlineText(a, now)}
      ${a.status === "completed" ? html` <span class="badge done">Completed</span>` : ""}
    </div>
  </div>
  ${completionForm(a, csrf, returnTo)}
</li>`;
}

// ---------------------------------------------------------------- dashboard
const GROUP_TITLES = { overdue: "Overdue", upcoming: "Upcoming", undated: "No deadline", completed: "Completed" };

export function dashboardPage({ prioritized, now, courses, csrf }) {
  const { groups, top, sorted } = prioritized;
  const openCount = sorted.filter((a) => a.status === "open").length;
  const courseCount = courses.length;
  let body;
  if (!sorted.length) {
    body = html`<div class="empty card" data-testid="empty-dashboard">
      <div class="empty-art" aria-hidden="true">${ICON.calendar}</div>
      <h2>No assignments yet</h2>
      <p>${courseCount ? "Add an assignment to one of your courses." : "Start by adding a course or importing your courses from the browser extension."}</p>
      <p class="actions center">${courseCount
        ? html`<a class="button" href="/assignments/new">Add an assignment</a> <a class="button secondary" href="/import">Import JSON</a>`
        : html`<a class="button" href="/import">Import JSON</a> <a class="button secondary" href="/courses">Add a course</a>`}</p>
    </div>`;
  } else {
    body = html`${["overdue", "upcoming", "undated", "completed"].filter((g) => groups[g].length).map((g) => html`
      <section class="group" aria-labelledby="g-${g}">
        <h2 id="g-${g}">${GROUP_TITLES[g]} <span class="count">(${groups[g].length})</span></h2>
        <ol class="task-list">
          ${groups[g].map((a) => assignmentItem(a, { now, csrf, returnTo: "/dashboard", top: top && a.id === top.id }))}
        </ol>
      </section>`)}`;
  }
  return html`<div class="page-head page-head-row"><div><h1>Dashboard</h1>
  <p class="summary">${openCount} open · ${groups.overdue.length} overdue · ${groups.completed.length} completed</p></div>
  ${courseCount ? html`<a class="button" href="/assignments/new">${ICON.plus}Add assignment</a>` : ""}</div>
  <div class="dash-grid">
    <div class="dash-main">${body}</div>
    ${courseCount ? html`<aside class="card dash-courses" aria-labelledby="your-courses-h">
      <h2 id="your-courses-h">Your courses</h2>
      <ul class="mini-courses">
        ${courses.map((c) => html`<li><a href="/courses/${c.id}"><span class="dot ${courseTone(c.id)}" aria-hidden="true"></span><span class="mini-name">${c.name}</span></a><span class="mini-count">${c.open_count} open</span></li>`)}
      </ul>
      <p class="aside-links"><a href="/courses">Manage courses</a> · <a href="/import">Import JSON</a></p>
    </aside>` : ""}
  </div>`;
}

// ---------------------------------------------------------------- courses
export function coursesPage({ courses, csrf, values = {}, errors = [] }) {
  return html`<div class="page-head page-head-row"><div><h1>Courses</h1>
  <p class="summary">${courses.length} course${courses.length === 1 ? "" : "s"}</p></div>
  <a class="button secondary" href="/import">${ICON.upload}Import JSON</a></div>
${courses.length ? html`<ul class="course-list">
  ${courses.map((c) => html`<li class="card course-card ${courseTone(c.id)}">
    <a class="course-name" href="/courses/${c.id}">${c.name}</a>
    <span class="course-sub">${c.code ? html`<span class="muted">${c.code}</span>` : ""}${c.external_id ? html` <span class="badge">imported</span>` : ""}</span>
    <span class="course-stats"><strong>${c.open_count}</strong> open <span class="sep">·</span> ${c.total_count} total</span></li>`)}
</ul>` : html`<p class="empty card">No courses yet. Add one below or <a href="/import">import a JSON file</a>.</p>`}
<section class="card form-card" aria-labelledby="new-course-h">
  <h2 id="new-course-h">Add a course</h2>
  ${errorSummary(errors)}
  ${courseFields({ action: "/courses", csrf, values, submit: "Add course" })}
</section>`;
}

function courseFields({ action, csrf, values, submit }) {
  return html`<form method="post" action="${action}" class="stack" novalidate>
  ${csrfField(csrf)}
  <div class="field"><label for="name">Course name</label>
    <input id="name" name="name" maxlength="120" required value="${values.name ?? ""}"></div>
  <div class="field"><label for="code">Course code <span class="optional">(optional)</span></label>
    <input id="code" name="code" maxlength="40" value="${values.code ?? ""}"></div>
  <button type="submit" class="button">${submit}</button>
</form>`;
}

export function courseEditPage({ course, csrf, values, errors = [] }) {
  return html`<div class="narrow"><h1>Edit course</h1>${errorSummary(errors)}
<div class="card">${courseFields({ action: `/courses/${course.id}`, csrf, values: values || course, submit: "Save course" })}</div>
<p><a href="/courses/${course.id}">Cancel</a></p></div>`;
}

export function courseDeleteConfirmPage({ course, count, csrf }) {
  return html`<div class="narrow"><h1>Delete “${course.name}”?</h1>
<div class="warning card" role="alert"><p>This course has <strong>${count} assignment${count === 1 ? "" : "s"}</strong>. Deleting the course also deletes ${count === 1 ? "it" : "them"}. This cannot be undone.</p></div>
<form method="post" action="/courses/${course.id}/delete" class="inline">${csrfField(csrf)}<input type="hidden" name="confirm" value="yes">
  <button type="submit" class="button danger">Delete course and ${count} assignment${count === 1 ? "" : "s"}</button></form>
<a class="button secondary" href="/courses/${course.id}">Cancel</a></div>`;
}

export function coursePage({ course, sections, assignments, now, csrf, errors = [], values = {} }) {
  const returnTo = `/courses/${course.id}`;
  const bySection = new Map(sections.map((s) => [s.id, []]));
  const unsectioned = [];
  for (const a of assignments) (a.section_id && bySection.has(a.section_id) ? bySection.get(a.section_id) : unsectioned).push(a);
  const list = (items) => items.length
    ? html`<ol class="task-list">${items.map((a) => assignmentItem(a, { now, csrf, returnTo, showCourse: false }))}</ol>`
    : html`<p class="muted">No assignments.</p>`;
  return html`<div class="page-head course-head ${courseTone(course.id)}">
  <p class="crumbs"><a href="/courses">Courses</a> <span aria-hidden="true">›</span></p>
  <h1>${course.name}</h1>
  <p class="muted">${course.code || ""}${course.external_id ? html` <span class="badge">imported</span>` : ""}
    <span class="course-stats">${assignments.filter((a) => a.status === "open").length} open · ${assignments.length} total</span></p>
  <div class="actions"><a class="button" href="/assignments/new?course_id=${course.id}">Add assignment</a>
    <a class="button secondary" href="/courses/${course.id}/edit">Edit course</a>
    <form method="post" action="/courses/${course.id}/delete" class="inline">${csrfField(csrf)}<button type="submit" class="button danger secondary">Delete course</button></form></div>
</div>
${errorSummary(errors)}
${sections.map((s) => html`<section class="card section-block" aria-labelledby="sec-${s.id}" data-section-id="${s.id}">
  <div class="section-head">
    <h2 id="sec-${s.id}">${s.name}</h2>
    <details class="section-tools"><summary>Rename or delete<span class="visually-hidden"> section ${s.name}</span></summary>
      <form method="post" action="/sections/${s.id}" class="inline-form">${csrfField(csrf)}
        <label for="rename-${s.id}">New name</label>
        <input id="rename-${s.id}" name="name" maxlength="80" required value="${s.name}">
        <button type="submit" class="button small">Rename</button></form>
      <form method="post" action="/sections/${s.id}/delete" class="inline">${csrfField(csrf)}
        <button type="submit" class="button small danger secondary">Delete section</button></form>
      <p class="hint">Deleting a section keeps its assignments in the course.</p>
    </details>
  </div>
  ${list(bySection.get(s.id))}
</section>`)}
<section class="card section-block" aria-labelledby="sec-none">
  <h2 id="sec-none">${sections.length ? "Not in a section" : "Assignments"}</h2>
  ${list(unsectioned)}
</section>
<section class="card" aria-labelledby="new-section-h">
  <h2 id="new-section-h">Add a section</h2>
  <p class="hint">A section is any named group, for example “Week 3” or “Homework”.</p>
  <form method="post" action="/courses/${course.id}/sections" class="inline-form" novalidate>${csrfField(csrf)}
    <label for="section_name">Section name</label>
    <input id="section_name" name="name" maxlength="80" required value="${values.section_name ?? ""}">
    <button type="submit" class="button">Add section</button>
  </form>
</section>`;
}

// ---------------------------------------------------------------- assignment form
export function assignmentFormPage({ mode, assignment, courses, sections, values, errors = [], csrf }) {
  const v = values;
  const action = mode === "new" ? "/assignments" : `/assignments/${assignment.id}`;
  const sectionsByCourse = courses.map((c) => ({ course: c, sections: sections.filter((s) => s.course_id === c.id) }));
  return html`<div class="narrow"><h1>${mode === "new" ? "Add assignment" : "Edit assignment"}</h1>
${errorSummary(errors)}
<form method="post" action="${action}" class="stack card" novalidate>
  ${csrfField(csrf)}
  <div class="field"><label for="title">Title</label>
    <input id="title" name="title" maxlength="200" required value="${v.title ?? ""}"></div>
  <div class="field"><label for="course_id">Course</label>
    <select id="course_id" name="course_id" required>
      ${courses.map((c) => html`<option value="${c.id}" ${String(c.id) === String(v.course_id) ? "selected" : ""}>${c.name}</option>`)}
    </select></div>
  <div class="field"><label for="section_id">Section <span class="optional">(optional, must belong to the course)</span></label>
    <select id="section_id" name="section_id">
      <option value="">No section</option>
      ${sectionsByCourse.filter((g) => g.sections.length).map((g) => html`<optgroup label="${g.course.name}" data-course-id="${g.course.id}">
        ${g.sections.map((s) => html`<option value="${s.id}" ${String(s.id) === String(v.section_id) ? "selected" : ""}>${s.name}</option>`)}
      </optgroup>`)}
    </select></div>
  <fieldset class="field">
    <legend>Deadline <span class="optional">(optional)</span></legend>
    <p class="hint" id="deadline_hint">Leave the time empty to mean the end of the day (23:59).</p>
    <div class="row">
      <div><label for="deadline_date">Date</label><input type="date" id="deadline_date" name="deadline_date" value="${v.deadline_date ?? ""}" aria-describedby="deadline_hint"></div>
      <div><label for="deadline_time">Time</label><input type="time" id="deadline_time" name="deadline_time" value="${v.deadline_time ?? ""}"></div>
    </div>
  </fieldset>
  <div class="field"><label for="notes">Notes <span class="optional">(optional)</span></label>
    <textarea id="notes" name="notes" maxlength="2000" rows="3">${v.notes ?? ""}</textarea></div>
  <button type="submit" class="button">${mode === "new" ? "Add assignment" : "Save assignment"}</button>
</form>
${mode === "edit" ? html`<div class="card status-card">
  <p>Status: <strong>${assignment.status === "completed" ? "Completed" : "Open"}</strong>. Completion is not the same as submission.</p>
  <div class="actions">${completionForm(assignment, csrf, `/assignments/${assignment.id}/edit`)}
  <form method="post" action="/assignments/${assignment.id}/delete" class="inline">${csrfField(csrf)}
    <button type="submit" class="button danger secondary">Delete assignment</button></form></div>
</div>` : ""}
<p><a href="${v.course_id ? `/courses/${v.course_id}` : "/dashboard"}">Cancel</a></p></div>`;
}

export function assignmentFormValues(a) {
  const d = splitDeadline(a.deadline);
  return { title: a.title, course_id: a.course_id, section_id: a.section_id ?? "", deadline_date: d.date, deadline_time: d.time, notes: a.notes ?? "" };
}

// ---------------------------------------------------------------- import
const LABELS = { created: "added", updated: "updated from the file", unchanged: "already up to date", kept: "kept with your edits", notRestored: "not restored (you deleted them)" };

const PREVIEW_STATUS = {
  created: "New", updated: "Will be updated", unchanged: "Up to date",
  kept: "Keeps your edits", notRestored: "Skipped: you deleted it",
};
const statusBadge = (status) => html`<span class="st st-${status}">${PREVIEW_STATUS[status]}</span>`;
const plural = (n, word) => `${n} ${word}${n === 1 ? "" : "s"}`;
const CHEVRON = svg(`<path d="m9 6 6 6-6 6"/>`, "icon chev");

// Exclude toggle: a checkbox in the Import form (works without JavaScript); CSS restyles the item when checked.
const excludeToggle = (key, what) => html`<label class="ex-toggle">
  <input type="checkbox" name="exclude" value="${key}" class="visually-hidden">
  <span class="ex-when-in" aria-hidden="true">Exclude</span><span class="ex-when-out" aria-hidden="true">Include</span>
  <span class="visually-hidden">Exclude ${what}</span></label>`;
const excludedBadge = html`<span class="st st-excluded">Excluded</span>`;

function previewCourse(c, ci, open) {
  const groups = [...c.sections.map((s, si) => ({ name: s.name, status: s.status, si, items: [] })), { name: null, items: [] }];
  c.assignments.forEach((a, ai) => (groups.find((g) => g.name && g.name === a.section) || groups[groups.length - 1]).items.push({ ...a, ai }));
  const canToggle = (status) => status !== "notRestored";
  return html`<div class="preview-course pc-${c.status}">
  <details${open ? raw(" open") : ""}>
  <summary>
    ${CHEVRON}<span class="pc-title"><span class="pc-name">${c.name}</span>
      <span class="pc-sub">${c.code ? html`${c.code} · ` : ""}${plural(c.sections.length, "section")} · ${plural(c.assignments.length, "assignment")}</span></span>
    ${statusBadge(c.status)}${excludedBadge}
  </summary>
  ${c.status === "notRestored" ? html`<p class="pc-note">You deleted this course after an earlier import, so it is not imported again.</p>` : html`
  <div class="pc-body">${groups.filter((g) => g.name || g.items.length).map((g) => html`
    <section class="pc-section${g.status ? html` ps-${g.status}` : ""}" aria-label="${g.name ?? "Not in a section"}">
      <h4><span class="ps-name">${g.name ?? (c.sections.length ? "Not in a section" : "Assignments")}</span>
        ${g.status ? html`<span class="ps-tools">${statusBadge(g.status)}${excludedBadge}${canToggle(g.status) ? excludeToggle(`s:${ci}:${g.si}`, `section ${g.name}`) : ""}</span>` : ""}</h4>
      ${g.items.length ? html`<ul class="pc-items">${g.items.map((a) => html`<li class="pa-${a.status}">
        <span class="pc-item-title">${a.title}</span>
        <span class="pc-item-meta"><span class="pc-date">${ICON.calendar}${a.deadline ? html`<time datetime="${a.deadline}">${formatDeadline(a.deadline)}</time>` : "No deadline"}</span>${statusBadge(a.status)}${excludedBadge}${canToggle(a.status) ? excludeToggle(`a:${ci}:${a.ai}`, `assignment ${a.title}`) : ""}</span>
      </li>`)}</ul>` : html`<p class="pc-empty">No assignments in this section.</p>`}
    </section>`)}</div>`}
  </details>
  ${canToggle(c.status) ? excludeToggle(`c:${ci}`, `course ${c.name}`) : ""}
</div>`;
}

function previewDialog({ preview, source, csrf }) {
  const total = (k) => Object.values(preview[k]).reduce((x, y) => x + y, 0);
  const all = ["courses", "sections", "assignments"];
  const sum = (status) => all.reduce((n, k) => n + preview[k][status], 0);
  const changes = ["created", "updated", "kept", "unchanged", "notRestored"].filter((st) => sum(st) > 0);
  const nothingNew = sum("created") + sum("updated") === 0;
  return html`<dialog id="import-preview" class="preview-dialog" aria-labelledby="preview-h" aria-describedby="preview-desc" open>
<form method="post" action="/import" class="preview-form">
  ${csrfField(csrf)}<input type="hidden" name="json" value="${source}">
  <header class="preview-head">
    <span class="ph-icon" aria-hidden="true">${ICON.list}</span>
    <div class="ph-text">
      <h2 id="preview-h" tabindex="-1" autofocus>Review your import</h2>
      <p id="preview-desc" class="ph-totals">${plural(total("courses"), "course")} · ${plural(total("sections"), "section")} · ${plural(total("assignments"), "assignment")}. Nothing is saved until you choose <strong>Import</strong>.</p>
      <p class="preview-legend">${changes.map((st) => html`<span class="st st-${st}">${sum(st)} ${PREVIEW_STATUS[st].toLowerCase()}</span>`)}</p>
      <p class="ph-hint">Use <strong>Exclude</strong> to leave something out. Excluding a course or section also excludes everything in it.</p>
    </div>
  </header>
  ${nothingNew ? html`<p class="preview-notice">This file adds nothing new: your courses are already up to date.</p>` : ""}
  <div class="preview-body">${preview.items.map((c, i) => previewCourse(c, i, i === 0))}</div>
  <div class="preview-actions">
    <p class="ex-count" aria-live="polite"></p>
    <a class="button secondary" href="/import" data-close-dialog>Cancel</a>
    <button type="submit" class="button">Import</button>
  </div>
</form>
</dialog>`;
}

export function importPage({ csrf, errors = [], summary = null, preview = null, source = "" }) {
  return html`<div class="import-page">
<div class="import-intro"><h1>Import courses (JSON)</h1>
<p class="lead">Import the JSON file exported by the Study Planner browser extension (schema version 1). Importing the same file again does not create duplicates and keeps your edits.</p></div>
<ol class="steps" aria-label="How import works">
  <li><span class="step-n" aria-hidden="true">1</span><span>Export from the browser extension</span></li>
  <li><span class="step-n" aria-hidden="true">2</span><span>Drop or choose the file and review it</span></li>
  <li><span class="step-n" aria-hidden="true">3</span><span>Select Import</span></li>
</ol>
${errors.length ? html`<div class="error-summary" role="alert" tabindex="-1"><h2>The file was not imported</h2><p>Nothing in your account was changed.</p><ul>${errors.map((e) => html`<li>${e}</li>`)}</ul></div>` : ""}
${summary ? html`<div class="card success" role="status" data-testid="import-summary"><h2>Import finished</h2>
  <ul>${["courses", "sections", "assignments"].map((k) => html`<li><strong>${k[0].toUpperCase() + k.slice(1)}:</strong> ${Object.entries(summary[k]).filter(([, n]) => n > 0).map(([key, n], i) => html`${i ? ", " : ""}<span data-count="${k}-${key}">${n}</span> ${LABELS[key]}`)}${Object.values(summary[k]).every((n) => n === 0) ? "none in the file" : ""}</li>`)}</ul>
  <p><a class="button" href="/dashboard">Go to the dashboard</a></p></div>` : ""}
<form method="post" action="/import/preview" class="card import-card" id="import-form" novalidate>
  ${csrfField(csrf)}
  <div class="dropzone js-only" data-dropzone hidden>
    <input type="file" id="import_file" class="visually-hidden" accept="application/json,.json" data-target="import_json" data-autosubmit>
    <label for="import_file" class="dz-target">
      <span class="dz-icon" aria-hidden="true">${ICON.upload}</span>
      <span class="dz-title">Drop your JSON file here</span>
      <span class="dz-or" aria-hidden="true">or</span>
      <span class="button secondary dz-button">Choose a JSON file</span>
    </label>
    <p class="dz-status" aria-live="polite">You will see a preview before anything is imported.</p>
  </div>
  <details class="paste-json" data-paste${preview ? "" : raw(" open")}>
    <summary>Paste the JSON instead</summary>
    <div class="field"><label for="import_json">File content</label>
      <p class="hint" id="import_hint">Paste the content of the exported file.</p>
      <textarea id="import_json" name="json" rows="10" spellcheck="false" aria-describedby="import_hint">${source}</textarea></div>
    <button type="submit" class="button">Preview import</button>
  </details>
  <p class="hint sample-link">No export yet? <a href="/import/sample.json" download>Download a sample file</a>.</p>
</form>
${preview ? previewDialog({ preview, source, csrf }) : ""}
</div>`;
}

export function errorPage(status, message) {
  return html`<div class="narrow card"><h1>${status === 404 ? "Not found" : status === 403 ? "Not allowed" : status === 413 ? "Too large" : "Something went wrong"}</h1>
<p>${message}</p><p><a href="/">Go to the start page</a></p></div>`;
}
