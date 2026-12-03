import { test } from "node:test";
import assert from "node:assert/strict";
import { deadlineFromForm, deadlineFromImport, localNow, formatDeadline, relativeLabel } from "../../src/time.js";

test("form deadlines: optional, date-only means end of day, invalid input rejected", () => {
  assert.equal(deadlineFromForm("", ""), null);
  assert.equal(deadlineFromForm("2027-03-10", ""), "2027-03-10T23:59");
  assert.equal(deadlineFromForm("2027-03-10", "09:30"), "2027-03-10T09:30");
  assert.ok(deadlineFromForm("2027-02-30", "").error);
  assert.ok(deadlineFromForm("", "10:00").error);
  assert.ok(deadlineFromForm("2027-03-10", "25:00").error);
});

test("import deadlines: date, local date-time, offsets converted to the app time zone", () => {
  const tz = "Asia/Jerusalem";
  assert.equal(deadlineFromImport(null, tz), null);
  assert.equal(deadlineFromImport("2027-03-08", tz), "2027-03-08T23:59");
  assert.equal(deadlineFromImport("2027-03-10T12:00", tz), "2027-03-10T12:00");
  assert.equal(deadlineFromImport("2027-03-14T23:59:00+02:00", tz), "2027-03-14T23:59");
  assert.equal(deadlineFromImport("2027-03-14T21:59:00Z", tz), "2027-03-14T23:59");
  assert.equal(deadlineFromImport("2027-07-01T09:00:00Z", tz), "2027-07-01T12:00"); // summer time +03:00
  for (const bad of ["tomorrow", "2027-13-01", "2027-02-29", 20270301, "2027-03-01T24:00"]) assert.ok(deadlineFromImport(bad, tz).error, String(bad));
});

test("localNow, formatting and relative labels", () => {
  assert.equal(localNow("Asia/Jerusalem", new Date("2027-03-09T08:00:00Z")), "2027-03-09T10:00");
  assert.equal(formatDeadline("2027-03-10T23:59"), "Wed 10 Mar 2027, 23:59");
  const now = "2027-03-09T10:00";
  assert.equal(relativeLabel("2027-03-07T23:59", now), "Overdue by 2 days");
  assert.equal(relativeLabel("2027-03-09T08:00", now), "Overdue (today)");
  assert.equal(relativeLabel("2027-03-09T23:59", now), "Due today");
  assert.equal(relativeLabel("2027-03-10T09:00", now), "Due tomorrow");
  assert.equal(relativeLabel("2027-03-14T23:59", now), "Due in 5 days");
});
