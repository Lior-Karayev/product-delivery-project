// Deadlines are stored as local wall time 'YYYY-MM-DDTHH:MM' in the app time zone.
// A date without a time means the end of that day (23:59). Comparing two such strings
// lexicographically compares them in time, so ordering needs no Date arithmetic.
const LOCAL_RE = /^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})$/;
const DATE_RE = /^(\d{4})-(\d{2})-(\d{2})$/;
const TIME_RE = /^([01]\d|2[0-3]):([0-5]\d)$/;
const ISO_RE = /^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})(?::(\d{2})(?:\.\d{1,3})?)?(Z|[+-]\d{2}:\d{2})?$/;

const pad = (n) => String(n).padStart(2, "0");

export function isValidDate(y, m, d) {
  if (y < 1900 || y > 2200 || m < 1 || m > 12 || d < 1) return false;
  return d <= new Date(Date.UTC(y, m, 0)).getUTCDate();
}

/** Current local wall time in the given zone, as 'YYYY-MM-DDTHH:MM'. */
export function localNow(timeZone, date = new Date()) {
  const parts = Object.fromEntries(
    new Intl.DateTimeFormat("en-CA", {
      timeZone, year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", hourCycle: "h23",
    }).formatToParts(date).map((p) => [p.type, p.value]),
  );
  return `${parts.year}-${parts.month}-${parts.day}T${parts.hour}:${parts.minute}`;
}

/** Form input (date 'YYYY-MM-DD', optional time 'HH:MM') -> local deadline, null, or { error }. */
export function deadlineFromForm(date, time) {
  date = (date || "").trim();
  time = (time || "").trim();
  if (!date && !time) return null;
  if (!date) return { error: "Enter a date for the deadline, or clear the time." };
  const m = DATE_RE.exec(date);
  if (!m || !isValidDate(+m[1], +m[2], +m[3])) return { error: "Enter a valid deadline date." };
  if (time && !TIME_RE.test(time)) return { error: "Enter the time as HH:MM (24-hour)." };
  return `${date}T${time || "23:59"}`;
}

/** Import value (null, 'YYYY-MM-DD', local 'YYYY-MM-DDTHH:MM[:SS]', or ISO with Z/offset) -> local deadline, null, or { error }. */
export function deadlineFromImport(value, timeZone) {
  if (value === null || value === undefined || value === "") return null;
  if (typeof value !== "string") return { error: "must be a string or null" };
  let m = DATE_RE.exec(value);
  if (m) return isValidDate(+m[1], +m[2], +m[3]) ? `${value}T23:59` : { error: "is not a valid date" };
  m = ISO_RE.exec(value);
  if (!m || !isValidDate(+m[1], +m[2], +m[3]) || +m[4] > 23 || +m[5] > 59 || (m[6] && +m[6] > 59)) {
    return { error: "must be YYYY-MM-DD or an ISO 8601 date-time" };
  }
  if (!m[7]) return `${m[1]}-${m[2]}-${m[3]}T${m[4]}:${m[5]}`;
  const instant = new Date(value);
  if (Number.isNaN(instant.getTime())) return { error: "is not a valid date-time" };
  return localNow(timeZone, instant);
}

export function splitDeadline(local) {
  if (!local) return { date: "", time: "" };
  return { date: local.slice(0, 10), time: local.slice(11, 16) };
}

const DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

/** 'YYYY-MM-DDTHH:MM' -> 'Wed 10 Mar 2027, 23:59' */
export function formatDeadline(local) {
  const m = LOCAL_RE.exec(local || "");
  if (!m) return "";
  const d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
  return `${DAYS[d.getUTCDay()]} ${+m[3]} ${MONTHS[+m[2] - 1]} ${m[1]}, ${m[4]}:${m[5]}`;
}

function dayNumber(local) {
  return Date.UTC(+local.slice(0, 4), +local.slice(5, 7) - 1, +local.slice(8, 10)) / 86400000;
}

/** Whole calendar days from `now` to `deadline` (negative when the day has passed). */
export function daysUntil(deadline, now) {
  return dayNumber(deadline) - dayNumber(now);
}

/** Short relative label for an open deadline, e.g. 'Overdue by 2 days', 'Due today', 'Due in 3 days'. */
export function relativeLabel(deadline, now) {
  if (!deadline) return "No deadline";
  const days = dayNumber(deadline) - dayNumber(now);
  if (deadline < now) {
    const late = -days;
    return late <= 0 ? "Overdue (today)" : `Overdue by ${late} day${late === 1 ? "" : "s"}`;
  }
  if (days === 0) return "Due today";
  if (days === 1) return "Due tomorrow";
  return `Due in ${days} days`;
}

export const nowIso = (date = new Date()) => date.toISOString();
export { pad };
