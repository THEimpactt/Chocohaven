import { chromium, expect } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";
import { writeFile } from "node:fs/promises";

const base = process.env.BASE_URL || "http://127.0.0.1:3000";
const browser = await chromium.launch({headless:true,args:["--no-sandbox","--disable-dev-shm-usage","--use-angle=swiftshader","--enable-unsafe-swiftshader"]});
const report = {consoleErrors:[],pageErrors:[],failedResponses:[],checks:[],axe:{}};
const watch = (page, label) => {
  page.on("console", message => { if(message.type()==="error") report.consoleErrors.push({page:label,text:message.text()}); });
  page.on("pageerror", error => report.pageErrors.push({page:label,text:String(error)}));
  page.on("response", response => { if(response.status()>=400) report.failedResponses.push({page:label,status:response.status(),url:response.url()}); });
};
const check = (name, value=true) => { report.checks.push({name,pass:Boolean(value)}); if(!value) throw new Error(`Failed: ${name}`); };
const wait3D = async page => {
  await page.waitForFunction(() => {
    const canvas = document.querySelector(".three-canvas");
    const fallback = document.querySelector(".three-fallback");
    return (canvas && getComputedStyle(canvas).opacity === "1") || fallback;
  }, null, {timeout:90000});
  await page.waitForTimeout(700);
};
const axe = async (page, name) => {
  const result = await new AxeBuilder({page}).withTags(["wcag2a","wcag2aa","wcag21aa"]).analyze();
  report.axe[name] = result.violations.map(v => ({id:v.id,impact:v.impact,description:v.description,nodes:v.nodes.map(n=>({target:n.target,summary:n.failureSummary}))}));
};

try {
  const context = await browser.newContext({viewport:{width:1440,height:1000},deviceScaleFactor:1,reducedMotion:"reduce"});
  const page = await context.newPage(); page.setDefaultTimeout(90000); watch(page,"desktop");
  const glbResponses = new Set();
  page.on("response", response => { if (new URL(response.url()).pathname.endsWith(".glb")) glbResponses.add(response.url()); });
  await page.goto(base,{waitUntil:"domcontentloaded",timeout:90000});
  await page.waitForTimeout(1800);
  check("desktop title", (await page.title()).includes("Choco Haven"));
  check("reduced-motion preference is respected", await page.evaluate(() => matchMedia("(prefers-reduced-motion: reduce)").matches && getComputedStyle(document.documentElement).scrollBehavior === "auto"));
  check("all 81 product cards rendered", await page.locator(".product-card").count() === 81);
  check("desktop has no horizontal overflow", await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
  await page.screenshot({caret:"initial",path:".inspection/site-desktop-hero.png"});

  await page.locator(".hero-actions a[href='#menu']").click();
  await page.waitForTimeout(700);
  await page.screenshot({caret:"initial",path:".inspection/site-desktop-menu.png"});
  await page.getByRole("searchbox").fill("Lotus");
  await page.waitForTimeout(400);
  const lotusCount = await page.locator(".product-card").count();
  check("search returns Lotus items", lotusCount > 0 && lotusCount < 81);
  const names = await page.locator(".product-name").allTextContents();
  check("search results all match query", names.every(name => name.toLowerCase().includes("lotus")));
  await page.getByRole("button",{name:"Clear search"}).click();
  await page.locator(".category-tabs button").filter({hasText:"Brownies"}).click();
  await page.waitForTimeout(350);
  check("Brownie category has five items", await page.locator(".product-card").count() === 5);
  await axe(page,"desktop-home");
  await page.locator(".product-card").first().getByRole("button",{name:"Details",exact:true}).click();
  await expect(page.locator("dialog[open]")).toBeVisible();
  check("product dialog shows Cadbury", (await page.locator("#product-dialog-title").textContent()) === "Cadbury");
  await page.screenshot({caret:"initial",path:".inspection/site-desktop-dialog.png"});
  await page.locator("dialog[open]").getByRole("link",{name:/View this item in 3D/}).click();
  await page.waitForURL(/\/3d-menu\?item=brownie-cadbury/);
  await wait3D(page);
  check("3D route opens requested item", (await page.locator(".three-details-panel h1").textContent()) === "Cadbury");
  check("3D fallback not shown on capable browser", await page.locator(".three-fallback").count() === 0);
  await page.screenshot({caret:"initial",path:".inspection/site-desktop-3d.png"});
  await axe(page,"desktop-3d");

  await page.locator(".three-category-tabs button").filter({hasText:/^Cakes/}).click();
  await page.locator(".three-item-list button").filter({hasText:"Lotus Cake"}).click();
  await wait3D(page);
  await page.locator(".three-price-options button").filter({hasText:"2 Pound"}).click();
  const orderHref = await page.locator(".three-details-panel > a").first().getAttribute("href");
  check("size-aware WhatsApp link", decodeURIComponent(orderHref).includes("2 Pound") && decodeURIComponent(orderHref).includes("Rs 2,200"));
  await page.getByRole("button",{name:"Rotate model left"}).click();
  await page.getByRole("button",{name:"Zoom in"}).click();
  await page.getByRole("button",{name:"Reset camera"}).click();
  await page.locator(".three-viewer-footer button").filter({hasText:"Next"}).click();
  await wait3D(page);
  check("next item navigation works", (await page.locator(".three-details-panel h1").textContent()) !== "Lotus Cake");
  check("3D models load on demand rather than all 81 upfront", glbResponses.size > 0 && glbResponses.size < 81);
  await page.locator(".three-viewer").focus();
  await page.keyboard.press("ArrowRight");
  await page.keyboard.press("+");
  await page.keyboard.press("r");
  check("3D viewer accepts keyboard controls", await page.evaluate(() => document.activeElement?.classList.contains("three-viewer")));
  await page.locator(".three-item-list button").filter({hasText:"Lotus Cake"}).click();
  await wait3D(page);
  await page.getByRole("link",{name:"Photo & details"}).click();
  await page.waitForURL(/\/#item-cake-lotus-cake/);
  check("3D links back to normal item card", await page.locator("#item-cake-lotus-cake").count() === 1);
  await context.close();

  const mobile = await browser.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true,reducedMotion:"reduce"});
  const mp = await mobile.newPage(); mp.setDefaultTimeout(90000); watch(mp,"mobile");
  await mp.goto(base,{waitUntil:"domcontentloaded",timeout:90000});
  await mp.waitForTimeout(1200);
  check("mobile has no horizontal overflow", await mp.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
  await mp.screenshot({caret:"initial",path:".inspection/site-mobile-hero.png"});
  await mp.getByRole("button",{name:"Open navigation"}).click();
  check("mobile navigation opens", await mp.locator("#mobile-navigation").isVisible());
  await mp.getByRole("button",{name:"Close navigation"}).click();
  await mp.evaluate(() => document.querySelector("#menu").scrollIntoView());
  await mp.waitForTimeout(600);
  await mp.screenshot({caret:"initial",path:".inspection/site-mobile-menu.png"});
  await axe(mp,"mobile-home");
  await mp.locator(".product-card").first().getByRole("button",{name:"Details",exact:true}).click();
  await expect(mp.locator("dialog[open]")).toBeVisible();
  check("mobile dialog title is not covered by image", await mp.evaluate(() => {
    const image = document.querySelector(".dialog-image").getBoundingClientRect();
    const title = document.querySelector("#product-dialog-title").getBoundingClientRect();
    return image.bottom <= title.top && document.elementFromPoint(title.x + 20, title.y + 15)?.closest("#product-dialog-title");
  }));
  await mp.screenshot({caret:"initial",path:".inspection/site-mobile-dialog.png"});
  await mp.getByRole("button",{name:"Close product details"}).click();
  await mp.goto(`${base}/3d-menu?item=cake-lotus-cake`,{waitUntil:"domcontentloaded",timeout:90000});
  await wait3D(mp);
  await axe(mp,"mobile-3d");
  check("mobile 3D has no horizontal overflow", await mp.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
  await mp.screenshot({caret:"initial",path:".inspection/site-mobile-3d.png"});
  await mp.locator(".three-category-tabs button").filter({hasText:"Brownies"}).click();
  await mp.locator(".three-mobile-select select").selectOption("brownie-special-fudge-brownie");
  await wait3D(mp);
  check("mobile item selector works", (await mp.locator(".three-details-panel h1").textContent()) === "Special Fudge Brownie");
  await mp.getByRole("button",{name:"Rotate model right"}).click();
  await mp.getByRole("button",{name:"Zoom out"}).click();
  await mp.getByRole("button",{name:"Reset camera"}).click();
  await mp.locator(".three-details-panel").scrollIntoViewIfNeeded();
  await mp.screenshot({caret:"initial",path:".inspection/site-mobile-3d-details.png"});
  check("mobile details remain on screen", await mp.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
  await mobile.close();

  const motion = await browser.newContext({viewport:{width:1280,height:800},reducedMotion:"no-preference"});
  const fp = await motion.newPage(); fp.setDefaultTimeout(90000); watch(fp,"normal-motion");
  await fp.goto(base,{waitUntil:"domcontentloaded",timeout:90000});
  await fp.waitForTimeout(1800);
  check("normal-motion preference remains supported", await fp.evaluate(() => !matchMedia("(prefers-reduced-motion: reduce)").matches));
  await fp.getByRole("searchbox").fill("Lotus");
  await fp.waitForTimeout(600);
  check("normal-motion search remains responsive", await fp.locator(".product-card").count() === 8);
  await fp.locator(".product-card").first().getByRole("button",{name:"Details",exact:true}).click();
  await expect(fp.locator("dialog[open]")).toBeVisible();
  check("normal-motion dialog opens correct item", (await fp.locator("#product-dialog-title").textContent()) === "Lotus Cake");
  await fp.keyboard.press("Escape");
  await expect(fp.locator("dialog[open]")).toHaveCount(0);
  check("Escape closes product dialog", await fp.locator("dialog[open]").count() === 0);
  await fp.goto(`${base}/3d-menu?item=cake-lotus-cake`,{waitUntil:"domcontentloaded",timeout:90000});
  await wait3D(fp);
  await fp.getByRole("button",{name:"Rotate model right"}).click();
  await fp.getByRole("button",{name:"Zoom in"}).click();
  await fp.getByRole("button",{name:"Reset camera"}).click();
  check("normal-motion 3D controls work", (await fp.locator(".three-details-panel h1").textContent()) === "Lotus Cake");
  check("normal-motion journey has no console or page errors", report.consoleErrors.every(error => error.page !== "normal-motion") && report.pageErrors.every(error => error.page !== "normal-motion"));
  await motion.close();

  const noGl = await browser.newContext({viewport:{width:1280,height:800},reducedMotion:"reduce"});
  const np = await noGl.newPage(); np.setDefaultTimeout(90000); watch(np,"no-webgl");
  await np.addInitScript(() => {
    const original = HTMLCanvasElement.prototype.getContext;
    HTMLCanvasElement.prototype.getContext = function(type, ...args) {
      if (String(type).includes("webgl")) return null;
      return original.call(this,type,...args);
    };
  });
  await np.goto(`${base}/3d-menu?item=cake-lotus-cake`,{waitUntil:"domcontentloaded",timeout:90000});
  await expect(np.locator(".three-fallback")).toBeVisible();
  check("explicit no-WebGL fallback", (await np.locator(".three-fallback").textContent()).includes("3D is unavailable"));
  await axe(np,"no-webgl");
  await np.goto(base,{waitUntil:"domcontentloaded",timeout:90000});
  check("normal menu works without WebGL", await np.locator(".product-card").count() === 81);
  await np.locator(".product-card").first().getByRole("button",{name:"Details",exact:true}).click();
  await expect(np.locator("dialog[open]")).toBeVisible();
  await noGl.close();
} catch (error) {
  report.fatal = String(error);
  console.error(error);
} finally {
  await writeFile(".inspection/browser-report.json",JSON.stringify(report,null,2)+"\n");
  await browser.close();
  console.log(JSON.stringify({fatal:report.fatal,checks:report.checks.length,consoleErrors:report.consoleErrors,pageErrors:report.pageErrors,failedResponses:report.failedResponses.slice(0,10),axe:Object.fromEntries(Object.entries(report.axe).map(([k,v])=>[k,v.map(x=>({id:x.id,impact:x.impact,nodes:x.nodes.length}))]))},null,2));
  const failed = report.fatal || report.checks.some(check => !check.pass) || report.consoleErrors.length || report.pageErrors.length || report.failedResponses.length || Object.values(report.axe).some(violations => violations.length);
  if(failed) process.exitCode=1;
}
