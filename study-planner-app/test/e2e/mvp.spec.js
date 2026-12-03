// Browser tests of the main MVP flows (desktop and mobile), plus automated accessibility checks.
import { test, expect } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";
import path from "node:path";

const SAMPLE = path.resolve("fixtures/sample-import.json");
let n = 0;
const uniqueName = (p) => `${p} ${test.info().project.name} ${++n}`;

async function register(page, name) {
  await page.goto("/register");
  await page.getByLabel("Display name").fill(name);
  await page.getByLabel("I have read the privacy notice").check();
  await page.getByRole("button", { name: "Create simulated account" }).click();
  await expect(page.getByRole("heading", { name: "Dashboard" })).toBeVisible();
}

async function axe(page) {
  const results = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21aa"]).analyze();
  const serious = results.violations.filter((v) => ["serious", "critical"].includes(v.impact));
  expect(serious.map((v) => `${v.id}: ${v.nodes.map((x) => x.target.join(" ")).join(", ")}`)).toEqual([]);
}

test("demo flow: simulated registration, JSON import, dashboard priority, completion, manual course, sign-out", async ({ page }) => {
  await page.goto("/");
  await expect(page).toHaveURL(/\/signin/);
  await expect(page.getByRole("note")).toContainText("Sign-in is simulated");
  await expect(page.locator('input[type="password"], input[type="email"]')).toHaveCount(0);

  await register(page, uniqueName("E2E Student"));
  await expect(page.getByTestId("empty-dashboard")).toBeVisible();

  // import with the file picker (progressive enhancement) and check the summary
  await page.getByRole("navigation").getByRole("link", { name: "Import" }).click();
  await page.getByLabel("JSON file").setInputFiles(SAMPLE);
  await expect(page.getByLabel("File content")).toHaveValue(/"schemaVersion": 1/);
  await page.getByRole("button", { name: "Import", exact: true }).click();
  await expect(page.getByTestId("import-summary")).toContainText("Courses: 2 added");
  await expect(page.getByTestId("import-summary")).toContainText("Assignments: 5 added");

  // dashboard: dated items first by nearest deadline, the undated one last, top item highlighted
  await page.getByRole("link", { name: "Go to the dashboard" }).click();
  const titles = page.locator(".task .task-title");
  await expect(titles).toHaveText([
    "Read chapter 2: product discovery", "Lab 1: linked lists", "Quiz 1 preparation",
    "Homework 1: write a PRD outline", "Prepare questions for the guest lecture",
  ]);
  await expect(page.locator(".task.is-top")).toContainText("Next up");
  await expect(page.locator(".task.is-top")).toContainText("Product Delivery and Management");

  // complete the top item: it moves to Completed and the next one becomes the top
  await page.getByRole("button", { name: "Mark as completed: Read chapter 2: product discovery" }).click();
  await expect(page.getByRole("status")).toContainText("Marked as completed");
  await expect(page.locator('.task[data-group="completed"]')).toContainText("Read chapter 2");
  await expect(page.locator(".task.is-top")).toContainText("Lab 1: linked lists");

  // manual course, section and assignment
  await page.getByRole("navigation").getByRole("link", { name: "Courses" }).click();
  await page.getByLabel("Course name").fill("Human-Computer Interaction");
  await page.getByRole("button", { name: "Add course" }).click();
  await page.getByLabel("Section name").fill("Week 3");
  await page.getByRole("button", { name: "Add section" }).click();
  await page.getByRole("link", { name: "Add assignment" }).click();
  await page.getByLabel("Title").fill("Usability test plan");
  await page.getByLabel("Section").selectOption({ label: "Week 3" });
  await page.getByLabel("Date").fill("2027-04-01");
  await page.getByRole("button", { name: "Add assignment" }).click();
  await expect(page.locator('section[data-section-id]').filter({ hasText: "Week 3" })).toContainText("Usability test plan");

  // sign out: protected pages go back to sign-in
  await page.getByRole("button", { name: "Sign out" }).click();
  await expect(page.getByRole("status")).toContainText("You are signed out");
  await page.goto("/dashboard");
  await expect(page).toHaveURL(/\/signin/);
});

test("simulated recovery shows the link in an on-screen outbox and the link works once", async ({ page }) => {
  await page.goto("/recover");
  await page.getByLabel("Demo account").selectOption({ label: "Demo Student B" });
  await page.getByRole("button", { name: /Send recovery link/ }).click();
  await expect(page.getByRole("heading", { name: "Simulated outbox" })).toBeVisible();
  const href = await page.locator("#recovery-link").getAttribute("href");
  await page.locator("#recovery-link").click();
  await page.getByRole("button", { name: "Sign in with this link" }).click();
  await expect(page.getByRole("status")).toContainText("Access recovered");
  await page.goto(href);
  await expect(page.getByText("invalid, expired or already used")).toBeVisible();
});

test("delete course asks for confirmation when it has assignments", async ({ page }) => {
  await register(page, uniqueName("Delete Student"));
  await page.goto("/courses");
  await page.getByLabel("Course name").fill("Temporary course");
  await page.getByRole("button", { name: "Add course" }).click();
  await page.getByRole("link", { name: "Add assignment" }).click();
  await page.getByLabel("Title").fill("Temporary task");
  await page.getByRole("button", { name: "Add assignment" }).click();
  await page.getByRole("button", { name: "Delete course" }).click();
  await expect(page.getByRole("alert")).toContainText("This course has 1 assignment");
  await page.getByRole("button", { name: "Delete course and 1 assignment" }).click();
  await expect(page.getByRole("status")).toContainText("Course deleted");
});

test("accessibility (axe, WCAG 2.1 AA): no serious or critical violations on the main pages", async ({ page }) => {
  for (const url of ["/signin", "/register", "/recover", "/privacy"]) { await page.goto(url); await axe(page); }
  await register(page, uniqueName("A11y Student"));
  await axe(page); // empty dashboard
  await page.goto("/import");
  await page.getByLabel("File content").fill(require_sample());
  await page.getByRole("button", { name: "Import", exact: true }).click();
  await axe(page);
  for (const url of ["/dashboard", "/courses"]) { await page.goto(url); await axe(page); }
  await page.getByRole("link", { name: "Data Structures" }).click();
  await axe(page);
  await page.getByRole("link", { name: "Add assignment" }).click();
  await page.getByRole("button", { name: "Add assignment" }).click(); // shows validation errors
  await expect(page.getByRole("alert")).toContainText("Enter a title");
  await axe(page);
});

test("responsive: no horizontal scrolling on the dashboard and course pages", async ({ page }) => {
  await register(page, uniqueName("Layout Student"));
  await page.goto("/import");
  await page.getByLabel("File content").fill(require_sample());
  await page.getByRole("button", { name: "Import", exact: true }).click();
  for (const url of ["/dashboard", "/courses"]) {
    await page.goto(url);
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    expect(overflow).toBeLessThanOrEqual(0);
  }
});

import fs from "node:fs";
function require_sample() { return fs.readFileSync(SAMPLE, "utf8"); }
