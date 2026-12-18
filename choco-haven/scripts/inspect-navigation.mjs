import { chromium, expect } from "@playwright/test";
import { readFile, writeFile } from "node:fs/promises";

const menu = JSON.parse(await readFile(new URL("../src/data/menu.json", import.meta.url), "utf8"));

const base = process.env.BASE_URL || "http://127.0.0.1:3000";
const browser = await chromium.launch({ headless: true, args: ["--no-sandbox", "--disable-dev-shm-usage", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"] });
const context = await browser.newContext({ viewport: { width: 1440, height: 1000 }, reducedMotion: "reduce" });
const page = await context.newPage();
page.setDefaultTimeout(90000);
const report = { checks: [], consoleErrors: [], pageErrors: [] };
const check = (name, pass) => {
  report.checks.push({ name, pass: Boolean(pass) });
  if (!pass) throw new Error(`Failed: ${name}`);
};
page.on("console", message => { if (message.type() === "error") report.consoleErrors.push(message.text()); });
page.on("pageerror", error => report.pageErrors.push(String(error)));

async function openHome() {
  await page.goto(base, { waitUntil: "domcontentloaded", timeout: 90000 });
  await expect(page.locator(".product-card").first()).toBeVisible();
  await page.waitForTimeout(500);
}

async function testReturn(name, prepare, activate) {
  await openHome();
  await prepare();
  const before = await page.evaluate(() => window.scrollY);
  await activate();
  await page.waitForURL(/\/3d-menu/);
  await page.getByRole("button", { name: "Back to menu" }).click();
  await page.waitForURL(url => url.origin === new URL(base).origin && url.pathname === "/");
  await expect(page.locator(".product-card").first()).toBeVisible();
  await page.waitForTimeout(500);
  const result = await page.evaluate(() => ({
    scrollY: window.scrollY,
    saved: sessionStorage.getItem("choco-haven-return-scroll"),
    calls: window.__scrollCalls || [],
  }));
  check(`${name} restores exact scroll`, Math.abs(result.scrollY - before) <= 2);
  check(`${name} clears saved scroll`, result.saved === null);
  check(`${name} uses non-smooth native scrolling`, result.calls.some(call => typeof call[0] === "object" && Math.abs(call[0].top - before) <= 2 && call[0].behavior === "auto"));
}

try {
  await page.addInitScript(() => {
    const original = window.scrollTo;
    window.__scrollCalls = [];
    window.scrollTo = function (...args) {
      window.__scrollCalls.push(args);
      return original.apply(this, args);
    };
  });

  await testReturn("hero", async () => {
    await page.evaluate(() => window.scrollTo({ top: 100, behavior: "auto" }));
  }, () => page.locator(".hero-actions a[href^='/3d-menu']").click());

  await testReturn("header", async () => {
    await page.evaluate(() => window.scrollTo({ top: 1200, behavior: "auto" }));
  }, () => page.locator(".nav-3d").click());

  await testReturn("product card", async () => {
    await page.locator("#item-cake-lotus-cake").scrollIntoViewIfNeeded();
  }, () => page.getByRole("link", { name: "View Lotus Cake in 3D" }).click());

  await testReturn("product dialog", async () => {
    await page.locator("#item-cake-lotus-cake").scrollIntoViewIfNeeded();
    await page.locator("#item-cake-lotus-cake").getByRole("button", { name: "Details", exact: true }).click();
    await expect(page.locator("dialog[open]")).toBeVisible();
  }, () => page.locator("dialog[open]").getByRole("link", { name: /View this item in 3D/ }).click());

  await page.goto(`${base}/3d-menu?item=cake-lotus-cake`, { waitUntil: "domcontentloaded", timeout: 90000 });
  await page.waitForFunction(() => getComputedStyle(document.querySelector(".three-canvas")).opacity === "1", null, { timeout: 90000 });
  const sequence = ["cake-chocolate-heaven", "cake-oreo-cake", "brownie-cadbury", "cookie-lotus-filled", "cake-lotus-cake"];
  for (const id of sequence) {
    const item = menu.items.find(item => item.id === id);
    const category = menu.categories.find(category => category.id === item.category);
    await page.locator(".three-category-tabs button").filter({ hasText: new RegExp(`^${category.name}`) }).click();
    await page.locator(`.three-item-list [data-item-id="${id}"]`).click();
    await page.waitForTimeout(120);
  }
  await page.waitForFunction(() => document.querySelector(".three-details-panel h1")?.textContent === "Lotus Cake" && getComputedStyle(document.querySelector(".three-canvas")).opacity === "1", null, { timeout: 90000 });
  await page.waitForTimeout(500);
  check("rapid model switching leaves one live canvas", await page.locator(".three-viewer canvas").count() === 1);
  check("rapid model switching has no page errors", report.pageErrors.length === 0);
  check("rapid model switching has no console errors", report.consoleErrors.length === 0);
} catch (error) {
  report.fatal = String(error);
  console.error(error);
} finally {
  await writeFile(".inspection/navigation-report.json", JSON.stringify(report, null, 2) + "\n");
  console.log(JSON.stringify(report, null, 2));
  await browser.close();
  if (report.fatal || report.checks.some(check => !check.pass)) process.exitCode = 1;
}
