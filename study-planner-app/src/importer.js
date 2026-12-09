// JSON course import, schema v1 (FR-02.3, PM decision Q1). See docs/IMPORT_SCHEMA.md.
// validateImport() checks the whole file before anything is written; applyImport() then merges it
// inside one transaction. Re-import rules (no duplicates, user edits kept):
//   new item                     -> created
//   item deleted by the user     -> not restored
//   item edited by the user      -> kept as the user left it
//   unchanged item               -> unchanged
//   changed item, not edited     -> updated from the file
// Completion status is never changed by an import.
import { deadlineFromImport } from "./time.js";
import { transaction } from "./db.js";

export const LIMITS = { bytes: 1_000_000, courses: 200, sectionsPerCourse: 50, assignmentsPerCourse: 500, assignments: 2000, errors: 20 };
const ID_RE = /^[A-Za-z0-9._:-]{1,100}$/;

function text(obj, key, path, errors, { required = false, max }) {
  const v = obj[key];
  if (v === undefined || v === null || v === "") {
    if (required) errors.push(`${path}.${key} is required`);
    return null;
  }
  if (typeof v !== "string") { errors.push(`${path}.${key} must be a string`); return null; }
  const t = v.trim();
  if (required && !t) { errors.push(`${path}.${key} must not be empty`); return null; }
  if (t.length > max) { errors.push(`${path}.${key} is longer than ${max} characters`); return null; }
  return t || null;
}

function externalId(obj, path, errors) {
  const v = obj.externalId;
  if (typeof v !== "string" || !ID_RE.test(v)) {
    errors.push(`${path}.externalId is required (1-100 characters: letters, digits, . _ : -)`);
    return null;
  }
  return v;
}

const isObject = (v) => v !== null && typeof v === "object" && !Array.isArray(v);

export function validateImport(source, { timeZone }) {
  const errors = [];
  const fail = (msg) => ({ ok: false, errors: [msg] });
  if (typeof source !== "string" || !source.trim()) return fail("The file is empty. Choose a JSON export from the Study Planner browser extension.");
  if (Buffer.byteLength(source, "utf8") > LIMITS.bytes) return fail(`The file is larger than ${LIMITS.bytes / 1_000_000} MB.`);
  let doc;
  try {
    doc = JSON.parse(source);
  } catch {
    return fail("The file is not valid JSON. Export it again from the browser extension and retry.");
  }
  if (!isObject(doc)) return fail("The file must contain a JSON object with schemaVersion and courses.");
  if (doc.schemaVersion !== 1) {
    return fail(`Unsupported schemaVersion ${JSON.stringify(doc.schemaVersion ?? null)}. This version of Study Planner reads schema version 1.`);
  }
  if (!Array.isArray(doc.courses) || doc.courses.length === 0) return fail("courses must be a non-empty list.");
  if (doc.courses.length > LIMITS.courses) return fail(`The file has more than ${LIMITS.courses} courses.`);

  const courses = [];
  const courseIds = new Set();
  let total = 0;
  doc.courses.forEach((c, ci) => {
    const p = `courses[${ci}]`;
    if (!isObject(c)) { errors.push(`${p} must be an object`); return; }
    const ext = externalId(c, p, errors);
    if (ext && courseIds.has(ext)) errors.push(`${p}.externalId "${ext}" appears more than once`);
    if (ext) courseIds.add(ext);
    const course = { externalId: ext, name: text(c, "name", p, errors, { required: true, max: 120 }), code: text(c, "code", p, errors, { max: 40 }), sections: [], assignments: [] };

    const sections = c.sections ?? [];
    if (!Array.isArray(sections)) errors.push(`${p}.sections must be a list`);
    else if (sections.length > LIMITS.sectionsPerCourse) errors.push(`${p}.sections has more than ${LIMITS.sectionsPerCourse} items`);
    else {
      const ids = new Set();
      sections.forEach((s, si) => {
        const sp = `${p}.sections[${si}]`;
        if (!isObject(s)) { errors.push(`${sp} must be an object`); return; }
        const sid = externalId(s, sp, errors);
        if (sid && ids.has(sid)) errors.push(`${sp}.externalId "${sid}" appears more than once in this course`);
        if (sid) ids.add(sid);
        course.sections.push({ externalId: sid, name: text(s, "name", sp, errors, { required: true, max: 80 }) });
      });
    }
    const sectionIds = new Set(course.sections.map((s) => s.externalId));

    const assignments = c.assignments ?? [];
    if (!Array.isArray(assignments)) errors.push(`${p}.assignments must be a list`);
    else if (assignments.length > LIMITS.assignmentsPerCourse) errors.push(`${p}.assignments has more than ${LIMITS.assignmentsPerCourse} items`);
    else {
      total += assignments.length;
      const ids = new Set();
      assignments.forEach((a, ai) => {
        const ap = `${p}.assignments[${ai}]`;
        if (!isObject(a)) { errors.push(`${ap} must be an object`); return; }
        const aid = externalId(a, ap, errors);
        if (aid && ids.has(aid)) errors.push(`${ap}.externalId "${aid}" appears more than once in this course`);
        if (aid) ids.add(aid);
        const deadline = deadlineFromImport(a.deadline, timeZone);
        if (deadline && deadline.error) errors.push(`${ap}.deadline ${deadline.error}`);
        let section = null;
        if (a.section !== undefined && a.section !== null) {
          if (typeof a.section !== "string" || !sectionIds.has(a.section)) errors.push(`${ap}.section must be the externalId of a section in the same course`);
          else section = a.section;
        }
        course.assignments.push({
          externalId: aid,
          title: text(a, "title", ap, errors, { required: true, max: 200 }),
          notes: text(a, "notes", ap, errors, { max: 2000 }),
          deadline: deadline && deadline.error ? null : deadline,
          section,
        });
      });
    }
    courses.push(course);
  });
  if (total > LIMITS.assignments) errors.push(`The file has more than ${LIMITS.assignments} assignments.`);
  if (errors.length) {
    const shown = errors.slice(0, LIMITS.errors);
    if (errors.length > shown.length) shown.push(`... and ${errors.length - shown.length} more problems`);
    return { ok: false, errors: shown };
  }
  return { ok: true, data: { courses } };
}

/**
 * Removes the items the user excluded in the import preview. Keys refer to positions in the validated
 * file: "c:<course>", "s:<course>:<section>", "a:<course>:<assignment>". Excluding a course drops
 * everything in it; excluding a section also drops the assignments placed in that section.
 * Excluded items are simply left out of this import: existing data is never deleted by it.
 */
export function excludeItems(data, keys) {
  const ex = new Set(keys);
  const courses = [];
  data.courses.forEach((c, ci) => {
    if (ex.has(`c:${ci}`)) return;
    const droppedSections = new Set(c.sections.filter((s, si) => ex.has(`s:${ci}:${si}`)).map((s) => s.externalId));
    courses.push({
      ...c,
      sections: c.sections.filter((s) => !droppedSections.has(s.externalId)),
      assignments: c.assignments.filter((a, ai) => !ex.has(`a:${ci}:${ai}`) && !(a.section && droppedSections.has(a.section))),
    });
  });
  return { courses };
}

/** Exclusion keys from a form field (string or list); anything malformed is ignored. */
export function parseExcludes(value) {
  const list = Array.isArray(value) ? value : value === undefined ? [] : [value];
  return list.filter((k) => typeof k === "string" && /^(c:\d{1,4}|[sa]:\d{1,4}:\d{1,5})$/.test(k));
}

const emptyCounts = () => ({ created: 0, updated: 0, unchanged: 0, kept: 0, notRestored: 0 });

class DryRunRollback extends Error {}

/**
 * Merges the import into the user's data and returns counts per kind, plus `items`: what happened to
 * every course, section and assignment (status = created | updated | unchanged | kept | notRestored).
 * With { dryRun: true } nothing is written: the same merge runs inside a transaction that is rolled
 * back, so the preview always matches what a real import would do.
 */
export function applyImport(db, userId, data, { dryRun = false } = {}) {
  const now = new Date().toISOString();
  const summary = { courses: emptyCounts(), sections: emptyCounts(), assignments: emptyCounts(), items: [] };
  const deleted = (kind, courseExt, ext) =>
    !!db.prepare("SELECT 1 FROM deleted_imports WHERE user_id = ? AND kind = ? AND course_external_id = ? AND external_id = ?")
      .get(userId, kind, courseExt, ext);

  try {
    transaction(db, () => {
      for (const c of data.courses) {
        const item = { name: c.name, code: c.code, status: null, sections: [], assignments: [] };
        summary.items.push(item);
        if (deleted("course", c.externalId, c.externalId)) {
          summary.courses.notRestored++;
          item.status = "notRestored";
          continue;
        }
        let course = db.prepare("SELECT * FROM courses WHERE user_id = ? AND external_id = ?").get(userId, c.externalId);
        if (!course) {
          const r = db.prepare("INSERT INTO courses (user_id, name, code, external_id, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?)")
            .run(userId, c.name, c.code, c.externalId, now, now);
          course = { id: Number(r.lastInsertRowid) };
          item.status = "created";
        } else if (course.user_edited) {
          item.status = "kept";
        } else if (course.name === c.name && (course.code ?? null) === c.code) {
          item.status = "unchanged";
        } else {
          db.prepare("UPDATE courses SET name = ?, code = ?, updated_at = ? WHERE id = ?").run(c.name, c.code, now, course.id);
          item.status = "updated";
        }
        summary.courses[item.status]++;

        const sectionIdByExt = new Map();
        const mark = (kind, list, fields, status) => { summary[kind][status]++; list.push({ ...fields, status }); };
        const sectionNameByExt = new Map(c.sections.map((s) => [s.externalId, s.name]));
        for (const s of c.sections) {
          if (deleted("section", c.externalId, s.externalId)) { mark("sections", item.sections, { name: s.name }, "notRestored"); continue; }
          const row = db.prepare("SELECT * FROM sections WHERE course_id = ? AND external_id = ?").get(course.id, s.externalId);
          if (!row) {
            const r = db.prepare("INSERT INTO sections (user_id, course_id, name, external_id, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?)")
              .run(userId, course.id, s.name, s.externalId, now, now);
            sectionIdByExt.set(s.externalId, Number(r.lastInsertRowid));
            mark("sections", item.sections, { name: s.name }, "created");
            continue;
          }
          sectionIdByExt.set(s.externalId, row.id);
          if (row.user_edited) mark("sections", item.sections, { name: row.name }, "kept");
          else if (row.name === s.name) mark("sections", item.sections, { name: s.name }, "unchanged");
          else {
            db.prepare("UPDATE sections SET name = ?, updated_at = ? WHERE id = ?").run(s.name, now, row.id);
            mark("sections", item.sections, { name: s.name }, "updated");
          }
        }

        for (const a of c.assignments) {
          const fields = { title: a.title, deadline: a.deadline, section: a.section ? sectionNameByExt.get(a.section) ?? null : null };
          if (deleted("assignment", c.externalId, a.externalId)) { mark("assignments", item.assignments, fields, "notRestored"); continue; }
          const sectionId = a.section ? sectionIdByExt.get(a.section) ?? null : null;
          const row = db.prepare("SELECT * FROM assignments WHERE course_id = ? AND external_id = ?").get(course.id, a.externalId);
          if (!row) {
            db.prepare(`INSERT INTO assignments (user_id, course_id, section_id, title, notes, deadline, external_id, created_at, updated_at)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`)
              .run(userId, course.id, sectionId, a.title, a.notes, a.deadline, a.externalId, now, now);
            mark("assignments", item.assignments, fields, "created");
          } else if (row.user_edited) {
            mark("assignments", item.assignments, { ...fields, title: row.title, deadline: row.deadline }, "kept");
          } else if (row.title === a.title && (row.notes ?? null) === a.notes && (row.deadline ?? null) === a.deadline && (row.section_id ?? null) === sectionId) {
            mark("assignments", item.assignments, fields, "unchanged");
          } else {
            db.prepare("UPDATE assignments SET title = ?, notes = ?, deadline = ?, section_id = ?, updated_at = ? WHERE id = ?")
              .run(a.title, a.notes, a.deadline, sectionId, now, row.id);
            mark("assignments", item.assignments, fields, "updated");
          }
        }
      }
      if (dryRun) throw new DryRunRollback();
    });
  } catch (err) {
    if (!(err instanceof DryRunRollback)) throw err;
  }
  return summary;
}
