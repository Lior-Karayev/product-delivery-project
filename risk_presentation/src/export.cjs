// Export the PDF backup and the preview screenshots from index.html.
// Usage: node src/export.cjs   (needs Google Chrome, pdfunite, and Playwright from ../study-planner-app)
const path = require("path"), fs = require("fs"), os = require("os"), { execFileSync } = require("child_process");
const root = path.resolve(__dirname, "..");
const { chromium } = require(path.join(root, "../study-planner-app/node_modules/playwright"));
const states = ["1.0", "2.0", "2.1", "2.2", "3.0", "3.1", "3.2", "4.0", "4.1", "4.2", "5.0", "5.1", "5.2", "6.0", "7.0"];
const shots = {
  "1.0": "01-opening", "2.0": "02a-R-03-problem", "2.1": "02b-R-03-source-check", "2.2": "02c-R-03-response",
  "3.0": "03a-R-05-problem", "3.1": "03b-R-05-consequence", "3.2": "03c-R-05-response",
  "4.0": "04a-R-07-regular-week", "4.1": "04b-R-07-exam-weeks", "4.2": "04c-R-07-response",
  "5.0": "05a-risk-table", "5.1": "05b-matrix-initial", "5.2": "05c-matrix-residual",
  "6.0": "06a-appendix-register", "7.0": "06b-appendix-register",
};
(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "deck-"));
  const browser = await chromium.launch({ channel: "chrome" });
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  await page.emulateMedia({ media: "screen" });
  const pages = [];
  for (const s of states) {
    await page.goto("about:blank");
    await page.goto(`file://${path.join(root, "index.html")}?still#${s}`);
    await page.evaluate(() => document.fonts.ready);
    await page.addStyleTag({ content: ".tools{visibility:hidden}" });
    await page.screenshot({ path: path.join(root, "screenshots", shots[s] + ".png") });
    // For print, drop the fit-to-window scaling so the slide fills the page exactly.
    await page.addStyleTag({ content: "html,body{width:1920px;height:1080px}#stage{left:0!important;top:0!important;transform:none!important;break-inside:avoid}" });
    pages.push(path.join(tmp, s + ".pdf"));
    await page.pdf({ path: pages.at(-1), width: "1920px", height: "1080px", printBackground: true, pageRanges: "1" });
  }
  await browser.close();
  execFileSync("pdfunite", [...pages, path.join(root, "Study_Planner_Risk_Management.pdf")]);
  fs.rmSync(tmp, { recursive: true });
  console.log(`${states.length} screenshots and PDF pages written`);
})();
