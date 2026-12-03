// Server-rendered pages. All dynamic values pass through html`` and are escaped.
import { html } from "./html.js";
import { formatDeadline, relativeLabel, splitDeadline } from "./time.js";
import { classify } from "./priority.js";

const FLASH = {
  signin_required: "Please sign in to continue.",
  signed_out: "You are signed out.",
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

export function layout({ title, user, csrf, body, msg }) {
  const flash = msg && FLASH[msg];
  return html`<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${title} · Study Planner</title>
<link rel="stylesheet" href="/static/styles.css">
<script src="/static/app.js" defer></script>
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
<div class="demo-banner" role="note"><strong>Demo app.</strong> Sign-in is simulated and uses synthetic accounts only: do not enter real names, e-mail addresses or passwords. This is not production security.</div>
<header class="site-header">
  <div class="wrap header-row">
    <a class="brand" href="${user ? "/dashboard" : "/signin"}">Study Planner</a>
    ${user ? html`<nav aria-label="Main">
      <ul class="nav">
        <li><a href="/dashboard">Dashboard</a></li>
        <li><a href="/courses">Courses</a></li>
        <li><a href="/import">Import</a></li>
      </ul>
    </nav>
    <div class="account">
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
<footer class="site-footer wrap"><a href="/privacy">Privacy notice</a> · Academic MVP for the Product Delivery and Management course</footer>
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

export function privacyPage() {
  return html`<h1>Privacy notice</h1>${PRIVACY_TEXT}<p><a href="/signin">Back to sign-in</a></p>`;
}

// ---------------------------------------------------------------- simulated authentication
export function signinPage({ accounts, csrf, error }) {
  return html`<h1>Sign in to the demo</h1>
<p class="lead">Choose a demo account. Sign-in is simulated: there is no password.</p>
${error ? errorSummary([error]) : ""}
<ul class="account-list">
${accounts.map((a) => html`<li class="card account-card">
  <span><strong>${a.display_name}</strong> <span class="badge">${a.kind === "seed" ? "demo" : "simulated"}</span></span>
  <form method="post" action="/signin">${csrfField(csrf)}<input type="hidden" name="account_id" value="${a.id}">
    <button type="submit" class="button" aria-label="Continue as ${a.display_name}">Continue</button></form>
</li>`)}
</ul>
<p><a class="button secondary" href="/register">Create a simulated account</a> <a href="/recover">Lost access? Simulated recovery</a></p>`;
}

export function registerPage({ csrf, values = {}, errors = [] }) {
  return html`<h1>Create a simulated account</h1>
<p class="lead">No e-mail address or password is needed. Choose a made-up display name.</p>
${errorSummary(errors)}
<form method="post" action="/register" class="stack" novalidate>
  ${csrfField(csrf)}
  <div class="field">
    <label for="display_name">Display name</label>
    <p class="hint" id="display_name_hint">2–40 characters, for example "Demo Student 7". Not an e-mail address.</p>
    <input id="display_name" name="display_name" maxlength="40" autocomplete="off" required aria-describedby="display_name_hint" value="${values.display_name ?? ""}">
  </div>
  <section class="notice" aria-labelledby="privacy-h">
    <h2 id="privacy-h">Privacy notice</h2>
    ${PRIVACY_TEXT}
  </section>
  <div class="field checkbox">
    <input type="checkbox" id="accept_privacy" name="accept_privacy" value="yes" ${values.accept_privacy ? "checked" : ""}>
    <label for="accept_privacy">I have read the privacy notice</label>
  </div>
  <button type="submit" class="button">Create simulated account</button>
</form>
<p><a href="/signin">Back to sign-in</a></p>`;
}

export function recoverPage({ accounts, csrf, error }) {
  return html`<h1>Simulated access recovery</h1>
<p class="lead">In a real product this would send a reset link by e-mail. Here the link is shown in a simulated outbox on the next page. No e-mail is sent.</p>
${error ? errorSummary([error]) : ""}
<form method="post" action="/recover" class="stack">
  ${csrfField(csrf)}
  <div class="field">
    <label for="account_id">Demo account</label>
    <select id="account_id" name="account_id" required>
      ${accounts.map((a) => html`<option value="${a.id}">${a.display_name}</option>`)}
    </select>
  </div>
  <button type="submit" class="button">Send recovery link (simulated)</button>
</form>
<p><a href="/signin">Back to sign-in</a></p>`;
}

export function outboxPage({ account, link, minutes }) {
  return html`<h1>Simulated outbox</h1>
<p class="lead">Nothing was e-mailed. This is the message a real product would send.</p>
<article class="card outbox" aria-label="Simulated e-mail">
  <p><strong>To:</strong> ${account.display_name} (simulated account)</p>
  <p><strong>Subject:</strong> Recover access to Study Planner</p>
  <p>Use this one-time link within ${minutes} minutes. It signs out every other session of this account.</p>
  <p><a class="button" href="${link}" id="recovery-link">Open recovery link</a></p>
</article>`;
}

export function recoverConfirmPage({ token, csrf }) {
  return html`<h1>Recover access</h1>
<p>Continue to sign in with this one-time link. Every other session of the account will be signed out.</p>
<form method="post" action="/recover/${token}">${csrfField(csrf)}<button type="submit" class="button">Sign in with this link</button></form>`;
}

// ---------------------------------------------------------------- assignments (shared)
function deadlineText(a, now) {
  if (!a.deadline) return html`<span class="deadline">No deadline</span>`;
  const rel = a.status === "open" ? relativeLabel(a.deadline, now) : "";
  return html`<span class="deadline"><time datetime="${a.deadline}">${formatDeadline(a.deadline)}</time>${rel ? html` · <span class="rel">${rel}</span>` : ""}</span>`;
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
      ${showCourse ? html`<a href="/courses/${a.course_id}">${a.course_name}</a>` : ""}
      ${showCourse && a.section_name ? html`<span class="section-name"> · ${a.section_name}</span>` : ""}
      ${showCourse ? html`<span class="sep">·</span> ` : ""}${deadlineText(a, now)}
      ${a.status === "completed" ? html` <span class="badge done">Completed</span>` : ""}
    </div>
  </div>
  ${completionForm(a, csrf, returnTo)}
</li>`;
}

// ---------------------------------------------------------------- dashboard
const GROUP_TITLES = { overdue: "Overdue", upcoming: "Upcoming", undated: "No deadline", completed: "Completed" };

export function dashboardPage({ prioritized, now, courseCount, csrf }) {
  const { groups, top, sorted } = prioritized;
  const openCount = sorted.filter((a) => a.status === "open").length;
  let body;
  if (!sorted.length) {
    body = html`<div class="empty card" data-testid="empty-dashboard">
      <h2>No assignments yet</h2>
      <p>${courseCount ? "Add an assignment to one of your courses." : "Start by adding a course or importing your courses from the browser extension."}</p>
      <p><a class="button" href="/courses">Add a course</a> <a class="button secondary" href="/import">Import JSON</a></p>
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
  return html`<div class="page-head"><h1>Dashboard</h1>
  <p class="summary">${openCount} open · ${groups.overdue.length} overdue · ${groups.completed.length} completed</p></div>
  ${body}`;
}

// ---------------------------------------------------------------- courses
export function coursesPage({ courses, csrf, values = {}, errors = [] }) {
  return html`<div class="page-head"><h1>Courses</h1></div>
${courses.length ? html`<ul class="course-list">
  ${courses.map((c) => html`<li class="card course-card"><a href="/courses/${c.id}"><strong>${c.name}</strong></a>
    ${c.code ? html`<span class="muted">${c.code}</span>` : ""}
    <span class="muted">${c.open_count} open · ${c.total_count} total</span>
    ${c.external_id ? html`<span class="badge">imported</span>` : ""}</li>`)}
</ul>` : html`<p class="empty">No courses yet. Add one below or <a href="/import">import a JSON file</a>.</p>`}
<section class="card" aria-labelledby="new-course-h">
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
  return html`<h1>Edit course</h1>${errorSummary(errors)}
${courseFields({ action: `/courses/${course.id}`, csrf, values: values || course, submit: "Save course" })}
<p><a href="/courses/${course.id}">Cancel</a></p>`;
}

export function courseDeleteConfirmPage({ course, count, csrf }) {
  return html`<h1>Delete “${course.name}”?</h1>
<div class="warning card" role="alert"><p>This course has <strong>${count} assignment${count === 1 ? "" : "s"}</strong>. Deleting the course also deletes ${count === 1 ? "it" : "them"}. This cannot be undone.</p></div>
<form method="post" action="/courses/${course.id}/delete" class="inline">${csrfField(csrf)}<input type="hidden" name="confirm" value="yes">
  <button type="submit" class="button danger">Delete course and ${count} assignment${count === 1 ? "" : "s"}</button></form>
<a class="button secondary" href="/courses/${course.id}">Cancel</a>`;
}

export function coursePage({ course, sections, assignments, now, csrf, errors = [], values = {} }) {
  const returnTo = `/courses/${course.id}`;
  const bySection = new Map(sections.map((s) => [s.id, []]));
  const unsectioned = [];
  for (const a of assignments) (a.section_id && bySection.has(a.section_id) ? bySection.get(a.section_id) : unsectioned).push(a);
  const list = (items) => items.length
    ? html`<ol class="task-list">${items.map((a) => assignmentItem(a, { now, csrf, returnTo, showCourse: false }))}</ol>`
    : html`<p class="muted">No assignments.</p>`;
  return html`<div class="page-head">
  <h1>${course.name}</h1>
  <p class="muted">${course.code || ""}${course.external_id ? html` <span class="badge">imported</span>` : ""}</p>
  <p class="actions"><a class="button" href="/assignments/new?course_id=${course.id}">Add assignment</a>
    <a class="button secondary" href="/courses/${course.id}/edit">Edit course</a>
    <form method="post" action="/courses/${course.id}/delete" class="inline">${csrfField(csrf)}<button type="submit" class="button danger secondary">Delete course</button></form></p>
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
  return html`<h1>${mode === "new" ? "Add assignment" : "Edit assignment"}</h1>
${errorSummary(errors)}
<form method="post" action="${action}" class="stack" novalidate>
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
${mode === "edit" ? html`<div class="card">
  <p>Status: <strong>${assignment.status === "completed" ? "Completed" : "Open"}</strong>. Completion is not the same as submission.</p>
  ${completionForm(assignment, csrf, `/assignments/${assignment.id}/edit`)}
  <form method="post" action="/assignments/${assignment.id}/delete" class="inline">${csrfField(csrf)}
    <button type="submit" class="button danger secondary">Delete assignment</button></form>
</div>` : ""}
<p><a href="${v.course_id ? `/courses/${v.course_id}` : "/dashboard"}">Cancel</a></p>`;
}

export function assignmentFormValues(a) {
  const d = splitDeadline(a.deadline);
  return { title: a.title, course_id: a.course_id, section_id: a.section_id ?? "", deadline_date: d.date, deadline_time: d.time, notes: a.notes ?? "" };
}

// ---------------------------------------------------------------- import
const LABELS = { created: "added", updated: "updated from the file", unchanged: "already up to date", kept: "kept with your edits", notRestored: "not restored (you deleted them)" };

export function importPage({ csrf, errors = [], summary = null, source = "" }) {
  return html`<h1>Import courses (JSON)</h1>
<p class="lead">Import the JSON file exported by the Study Planner browser extension (schema version 1). Importing the same file again does not create duplicates and keeps your edits.</p>
${errors.length ? html`<div class="error-summary" role="alert" tabindex="-1"><h2>The file was not imported</h2><p>Nothing in your account was changed.</p><ul>${errors.map((e) => html`<li>${e}</li>`)}</ul></div>` : ""}
${summary ? html`<div class="card success" role="status" data-testid="import-summary"><h2>Import finished</h2>
  <ul>${["courses", "sections", "assignments"].map((k) => html`<li><strong>${k[0].toUpperCase() + k.slice(1)}:</strong> ${Object.entries(summary[k]).filter(([, n]) => n > 0).map(([key, n], i) => html`${i ? ", " : ""}<span data-count="${k}-${key}">${n}</span> ${LABELS[key]}`)}${Object.values(summary[k]).every((n) => n === 0) ? "none in the file" : ""}</li>`)}</ul>
  <p><a class="button" href="/dashboard">Go to the dashboard</a></p></div>` : ""}
<form method="post" action="/import" class="stack" novalidate>
  ${csrfField(csrf)}
  <div class="field js-only" hidden>
    <label for="import_file">JSON file</label>
    <input type="file" id="import_file" accept="application/json,.json" data-target="import_json">
  </div>
  <div class="field"><label for="import_json">File content</label>
    <p class="hint" id="import_hint">Choose a file above, or paste the JSON here. <a href="/import/sample.json" download>Download a sample file</a>.</p>
    <textarea id="import_json" name="json" rows="10" spellcheck="false" aria-describedby="import_hint">${source}</textarea></div>
  <button type="submit" class="button">Import</button>
</form>`;
}

export function errorPage(status, message) {
  return html`<h1>${status === 404 ? "Not found" : status === 403 ? "Not allowed" : status === 413 ? "Too large" : "Something went wrong"}</h1>
<p>${message}</p><p><a href="/">Go to the start page</a></p>`;
}
