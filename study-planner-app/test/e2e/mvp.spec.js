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
  await page.getByLabel("I accept the Privacy Policy").check();
  await page.getByRole("button", { name: "Create simulated account" }).click();
  await expect(page.getByRole("heading", { name: "Dashboard" })).toBeVisible();
}

// Choose a file on the import page, check the preview dialog, then confirm the import.
async function importViaPreview(page, file = SAMPLE, { check } = {}) {
  await page.goto("/import");
  await page.getByLabel("Choose a JSON file").setInputFiles(file);
  const dialog = page.getByRole("dialog", { name: "Review your import" });
  await expect(dialog).toBeVisible();
  if (check) await check(dialog);
  await dialog.getByRole("button", { name: "Import", exact: true }).click();
  await expect(page.getByTestId("import-summary")).toBeVisible();
}

async function axe(page) {
  const results = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21aa"]).analyze();
  const serious = results.violations.filter((v) => ["serious", "critical"].includes(v.impact));
  expect(serious.map((v) => `${v.id}: ${v.nodes.map((x) => x.target.join(" ")).join(", ")}`)).toEqual([]);
}

test("demo flow: simulated registration, JSON import, dashboard priority, completion, manual course, sign-out", async ({ page }) => {
  await page.goto("/");
  await expect(page).toHaveURL(/\/signin/);
  await expect(page.locator(".signin-card")).toContainText("Sign-in is simulated");
  await expect(page.locator(".demo-banner")).toHaveCount(0);
  await expect(page.locator('input[type="password"], input[type="email"]')).toHaveCount(0);

  await register(page, uniqueName("E2E Student"));
  await expect(page.getByTestId("empty-dashboard")).toBeVisible();

  // import with the file picker (progressive enhancement) and check the summary
  await page.getByRole("navigation").getByRole("link", { name: "Import" }).click();
  await page.getByLabel("Choose a JSON file").setInputFiles(SAMPLE);
  const preview = page.getByRole("dialog", { name: "Review your import" });
  await expect(preview).toContainText("2 courses · 3 sections · 5 assignments");
  await preview.getByRole("button", { name: "Import", exact: true }).click();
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

test("AT-18 the Privacy Policy opens in a dialog; sign-up is refused until the policy is accepted", async ({ page }) => {
  await page.goto("/register");
  const submit = page.getByRole("button", { name: "Create simulated account" });
  const hint = page.locator("#register_ready_hint");
  // the button stays disabled until the name is valid and the policy is accepted
  await expect(submit).toBeDisabled();
  await expect(hint).toBeVisible();
  await page.getByLabel("Display name").fill("someone@example.com");
  await page.getByLabel("I accept the Privacy Policy").check();
  await expect(submit).toBeDisabled(); // e-mail-like name
  await page.getByLabel("I accept the Privacy Policy").uncheck();
  await page.getByLabel("Display name").fill(uniqueName("Policy Student"));
  await expect(submit).toBeDisabled(); // policy not accepted
  // the link opens the policy text in a modal dialog, not a new page
  await page.getByRole("link", { name: "Privacy Policy" }).first().click();
  const dialog = page.getByRole("dialog", { name: "Privacy Policy" });
  await expect(dialog).toBeVisible();
  await expect(dialog).toContainText("never contain your course names, assignment titles");
  await expect(page).toHaveURL(/\/register/);
  await axe(page);
  await dialog.getByRole("button", { name: "Accept and close" }).click();
  await expect(dialog).toBeHidden();
  await expect(page.getByLabel("I accept the Privacy Policy")).toBeChecked();
  await expect(submit).toBeEnabled();
  await expect(hint).toBeHidden();
  await submit.click();
  await expect(page.getByRole("heading", { name: "Dashboard" })).toBeVisible();
});

test("without JavaScript the button stays enabled and the server still refuses an unaccepted policy", async ({ browser }) => {
  const context = await browser.newContext({ javaScriptEnabled: false });
  const page = await context.newPage();
  await page.goto("/register");
  const submit = page.getByRole("button", { name: "Create simulated account" });
  await expect(submit).toBeEnabled();
  await page.getByLabel("Display name").fill(uniqueName("NoJS Student"));
  await submit.click();
  await expect(page.getByRole("alert")).toContainText("Accept the Privacy Policy");
  await context.close();
});

test("without JavaScript the import still works: paste the JSON, review the preview in the page, import", async ({ browser }) => {
  const context = await browser.newContext({ javaScriptEnabled: false });
  const page = await context.newPage();
  await page.goto("/register");
  await page.getByLabel("Display name").fill(uniqueName("NoJS Import"));
  await page.getByLabel("I accept the Privacy Policy").check();
  await page.getByRole("button", { name: "Create simulated account" }).click();
  await page.goto("/import");
  await expect(page.getByLabel("Choose a JSON file")).toBeHidden(); // the drop zone needs JavaScript
  await page.getByLabel("File content").fill(require_sample());
  await page.getByRole("button", { name: "Preview import" }).click();
  await expect(page.locator("#import-preview")).toContainText("Review your import");
  await page.locator("#import-preview").getByRole("button", { name: "Import", exact: true }).click();
  await expect(page.getByTestId("import-summary")).toContainText("Assignments: 5 added");
  await context.close();
});

test("AT-09 import preview: collapsible courses with sections and assignments; Cancel imports nothing", async ({ page }) => {
  await register(page, uniqueName("Preview Student"));
  await page.goto("/import");
  await page.getByLabel("Choose a JSON file").setInputFiles(SAMPLE);
  const dialog = page.getByRole("dialog", { name: "Review your import" });
  await expect(dialog).toBeVisible();
  await expect(page).toHaveURL(/\/import$/);
  const courses = dialog.locator(".preview-course details");
  await expect(courses).toHaveCount(2);
  // the first course is expanded; the second opens on click and shows its section and assignments
  await expect(courses.nth(0)).toHaveAttribute("open", "");
  await expect(courses.nth(0)).toContainText("Week 1");
  await expect(courses.nth(1)).not.toHaveAttribute("open", "");
  await expect(courses.nth(1).locator(".pc-item-title", { hasText: "Lab 1: linked lists" })).toBeHidden();
  await courses.nth(1).locator("summary").click();
  await expect(courses.nth(1).locator(".pc-item-title", { hasText: "Lab 1: linked lists" })).toBeVisible();
  await expect(courses.nth(1)).toContainText("Labs");
  await expect(courses.nth(0).locator("summary .st-created")).toHaveText("New");
  // Cancel closes the dialog and nothing is imported
  await dialog.getByRole("link", { name: "Cancel" }).click();
  await expect(dialog).toBeHidden();
  await expect(page.locator(".dz-status")).toContainText("Nothing was changed");
  await page.goto("/dashboard");
  await expect(page.getByTestId("empty-dashboard")).toBeVisible();
  // a broken file shows the error right away, with no preview
  await page.goto("/import");
  await page.getByLabel("Choose a JSON file").setInputFiles(path.resolve("fixtures/invalid-wrong-version.json"));
  await expect(page.getByRole("alert")).toContainText("Unsupported schemaVersion 2");
  await expect(page.getByRole("dialog")).toHaveCount(0);
});

// Simulates dragging a file from the desktop: dragenter/dragover/drop with a DataTransfer that holds a File.
async function dropFile(page, selector, file) {
  const content = fs.readFileSync(file, "utf8");
  return page.evaluate(({ selector, content, name }) => {
    const dt = new DataTransfer();
    dt.items.add(new File([content], name, { type: "application/json" }));
    const el = document.querySelector(selector);
    let prevented = true; // dragover and drop must be cancelled, or the browser opens the file itself
    for (const type of ["dragenter", "dragover", "drop"]) {
      const ev = new DragEvent(type, { bubbles: true, cancelable: true, dataTransfer: dt });
      el.dispatchEvent(ev);
      if (type !== "dragenter") prevented = prevented && ev.defaultPrevented;
    }
    return prevented;
  }, { selector, content, name: path.basename(file) });
}

test("AT-09 drag and drop: a file dropped anywhere in the drop zone opens the preview; outside it nothing happens", async ({ page }) => {
  await register(page, uniqueName("Drop Student"));
  await page.goto("/import");
  // outside the zone: the browser default (opening the file) is prevented and nothing is submitted
  expect(await dropFile(page, ".import-intro h1", SAMPLE)).toBe(true);
  await expect(page.getByRole("dialog")).toHaveCount(0);
  // on an inner element of the zone (the icon) and on the zone's padding: both open the preview
  for (const selector of [".dz-icon", ".dropzone"]) {
    await page.goto("/import");
    expect(await dropFile(page, selector, SAMPLE)).toBe(true);
    const dialog = page.getByRole("dialog", { name: "Review your import" });
    await expect(dialog).toBeVisible();
    await expect(dialog).toContainText("2 courses · 3 sections · 5 assignments");
  }
});

test("AT-09 exclude in the preview: excluded items turn red, are left out, and excluding everything disables Import", async ({ page }) => {
  await register(page, uniqueName("Filter Student"));
  await page.goto("/import");
  await page.getByLabel("Choose a JSON file").setInputFiles(SAMPLE);
  const dialog = page.getByRole("dialog", { name: "Review your import" });
  const pill = (name) => dialog.locator("label.ex-toggle").filter({ hasText: name });
  const RED = "rgb(180, 35, 44)";

  // exclude the "Homework" section (with its assignment) and one assignment of the second course
  await pill("Exclude section Homework").click();
  await expect(dialog.getByRole("checkbox", { name: "Exclude section Homework" })).toBeChecked();
  const homework = dialog.locator("section.pc-section", { hasText: "Homework 1" });
  await expect(homework.locator("h4")).toHaveCSS("border-left-color", RED);
  await expect(pill("Exclude section Homework")).toContainText("Include");
  await dialog.locator("details").nth(1).locator("summary").click();
  await pill("Exclude assignment Quiz 1 preparation").click();
  const quiz = dialog.locator(".pc-items li", { hasText: "Quiz 1 preparation" });
  await expect(quiz).toHaveCSS("border-left-color", RED);
  await expect(quiz.locator(".st-excluded")).toBeVisible();
  await expect(dialog.locator(".ex-count")).toHaveText("2 excluded");
  await axe(page);

  // excluding both courses disables Import; including one again enables it
  await pill("Exclude course Product Delivery and Management").click();
  await pill("Exclude course Data Structures").click();
  const importButton = dialog.getByRole("button", { name: "Import", exact: true });
  await expect(importButton).toBeDisabled();
  await expect(dialog.locator(".ex-count")).toHaveText("Everything is excluded");
  await expect(dialog.locator(".preview-course").first()).toHaveCSS("--bar", /b4232c|180, 35, 44/);
  await pill("Exclude course Product Delivery and Management").click();
  await pill("Exclude course Data Structures").click();
  await expect(importButton).toBeEnabled();

  await importButton.click();
  await expect(page.getByTestId("import-summary")).toContainText("Sections: 2 added");
  await expect(page.getByTestId("import-summary")).toContainText("Assignments: 3 added");
  await page.goto("/dashboard");
  await expect(page.locator(".task .task-title")).toHaveText(["Read chapter 2: product discovery", "Lab 1: linked lists", "Prepare questions for the guest lecture"]);
});

test("hidden Reset demo: the footer text leads to a confirmation page (not submitted: other tests share the database)", async ({ page }) => {
  await page.goto("/signin");
  const link = page.locator(".site-footer").getByRole("link", { name: "Synthetic data only" });
  await expect(link).toHaveCSS("text-decoration-line", "none");
  await link.click();
  await expect(page.getByRole("heading", { level: 1, name: "Reset demo" })).toBeVisible();
  await expect(page.getByRole("button", { name: "Reset demo" })).toBeVisible();
  await axe(page);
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
  await axe(page); // drop zone
  await importViaPreview(page, SAMPLE, { check: () => axe(page) }); // preview dialog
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
  await importViaPreview(page);
  for (const url of ["/dashboard", "/courses"]) {
    await page.goto(url);
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    expect(overflow).toBeLessThanOrEqual(0);
  }
});

import fs from "node:fs";
function require_sample() { return fs.readFileSync(SAMPLE, "utf8"); }
