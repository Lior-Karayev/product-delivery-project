import { test } from "node:test";
import assert from "node:assert/strict";
import { prioritize, classify } from "../../src/priority.js";

const now = "2027-03-09T10:00";
let id = 0;
const a = (title, deadline, status = "open", extra = {}) => ({ id: ++id, title, deadline, status, created_at: `2027-03-01T00:00:0${id}Z`, completed_at: null, ...extra });

test("order: overdue, upcoming by nearest deadline, undated, completed; top = first open (FR-04.2)", () => {
  const items = [
    a("done late", "2027-03-01T10:00", "completed", { completed_at: "2027-03-02T00:00:00Z" }),
    a("undated 1", null),
    a("upcoming far", "2027-04-01T23:59"),
    a("overdue recent", "2027-03-09T09:59"),
    a("upcoming soon", "2027-03-09T10:00"),
    a("overdue old", "2027-03-01T23:59"),
    a("done recent", null, "completed", { completed_at: "2027-03-08T00:00:00Z" }),
    a("undated 2", null),
  ];
  const { sorted, top, groups } = prioritize(items, now);
  assert.deepEqual(sorted.map((x) => x.title), [
    "overdue old", "overdue recent", "upcoming soon", "upcoming far", "undated 1", "undated 2", "done recent", "done late",
  ]);
  assert.equal(top.title, "overdue old");
  assert.equal(groups.overdue.length, 2);
  assert.equal(groups.completed.length, 2);
});

test("a deadline exactly now is upcoming, one minute earlier is overdue; completed never overdue", () => {
  assert.equal(classify(a("x", "2027-03-09T10:00"), now), "upcoming");
  assert.equal(classify(a("x", "2027-03-09T09:59"), now), "overdue");
  assert.equal(classify(a("x", "2027-03-01T00:00", "completed"), now), "completed");
});

test("ties on deadline are broken by title, then id; no open items -> no top", () => {
  const { sorted } = prioritize([a("b", "2027-03-10T10:00"), a("A", "2027-03-10T10:00")], now);
  assert.deepEqual(sorted.map((x) => x.title), ["A", "b"]);
  assert.equal(prioritize([a("done", null, "completed")], now).top, null);
  assert.equal(prioritize([], now).top, null);
});
