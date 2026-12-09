// Dashboard priority (FR-04.2, PM decision Q5): overdue open tasks first, then open tasks by the
// nearest deadline, then undated open tasks, then completed tasks.
export const GROUPS = ["overdue", "upcoming", "undated", "completed"];

export function classify(a, now) {
  if (a.status === "completed") return "completed";
  if (!a.deadline) return "undated";
  return a.deadline < now ? "overdue" : "upcoming";
}

const cmp = (x, y) => (x < y ? -1 : x > y ? 1 : 0);

export function compareAssignments(a, b, now) {
  const ga = GROUPS.indexOf(classify(a, now));
  const gb = GROUPS.indexOf(classify(b, now));
  if (ga !== gb) return ga - gb;
  const group = GROUPS[ga];
  if (group === "overdue" || group === "upcoming") {
    return cmp(a.deadline, b.deadline) || cmp(a.title.toLowerCase(), b.title.toLowerCase()) || a.id - b.id;
  }
  if (group === "undated") return cmp(a.created_at, b.created_at) || a.id - b.id;
  return cmp(b.completed_at || "", a.completed_at || "") || a.id - b.id; // most recently completed first
}

/** Sorted list plus groups; `top` is the most urgent open assignment (highlighted on the dashboard). */
export function prioritize(assignments, now) {
  const sorted = [...assignments].sort((a, b) => compareAssignments(a, b, now));
  const groups = Object.fromEntries(GROUPS.map((g) => [g, []]));
  for (const a of sorted) groups[classify(a, now)].push(a);
  const top = sorted.find((a) => a.status === "open") || null;
  return { sorted, groups, top };
}
