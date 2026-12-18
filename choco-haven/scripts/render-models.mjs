import http from "node:http";
import { readFile, mkdir, writeFile } from "node:fs/promises";
import { existsSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { chromium } from "@playwright/test";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const menu = JSON.parse(await readFile(path.join(root, "src/data/menu.json"), "utf8"));
const outDir = path.join(root, "public/assets/renders");
await mkdir(outDir, { recursive: true });
const types = { ".html":"text/html", ".js":"text/javascript", ".mjs":"text/javascript", ".json":"application/json", ".glb":"model/gltf-binary", ".jpg":"image/jpeg", ".png":"image/png" };
const server = http.createServer(async (req, res) => {
  try {
    const url = new URL(req.url, "http://local");
    let relative = decodeURIComponent(url.pathname).replace(/^\/+/, "");
    if (relative.startsWith("models/") || relative.startsWith("assets/")) relative = `public/${relative}`;
    const file = path.resolve(root, relative);
    if (!file.startsWith(root) || !existsSync(file)) { res.writeHead(404); res.end("Not found"); return; }
    const data = await readFile(file);
    res.writeHead(200, { "Content-Type": types[path.extname(file)] || "application/octet-stream", "Cache-Control":"no-store" });
    res.end(data);
  } catch (error) { res.writeHead(500); res.end(String(error)); }
});
await new Promise(resolve => server.listen(8765, "127.0.0.1", resolve));
const browser = await chromium.launch({ headless: true, args:["--no-sandbox","--disable-dev-shm-usage","--use-angle=swiftshader","--enable-unsafe-swiftshader"] });
const page = await browser.newPage({ viewport:{width:1024,height:1024}, deviceScaleFactor:1 });
const errors = [];
page.on("pageerror", error => errors.push(String(error)));
page.on("console", message => { if(message.type()==="error") errors.push(message.text()); });
const stats = [];
const only = process.env.RENDER_ONLY ? new Set(process.env.RENDER_ONLY.split(",")) : null;
const items = only ? menu.items.filter(item => only.has(item.id)) : menu.items;
try {
  await page.goto("http://127.0.0.1:8765/.inspection/render.html", {waitUntil:"networkidle"});
  await page.waitForFunction(() => window.renderReady === true, {timeout:60000});
  for (let index=0; index<items.length; index++) {
    const item = items[index];
    const result = await page.evaluate(async modelPath => await window.renderModel(modelPath), item.model);
    await page.screenshot({path:path.join(outDir, `${item.id}.jpg`), type:"jpeg", quality:91});
    stats.push({id:item.id, ...result});
    console.log(`[${index+1}/${items.length}] rendered ${item.id} (${result.meshes} meshes)`);
  }
  if (!only) await writeFile(path.join(root,"docs/render-inventory.json"), JSON.stringify(stats,null,2)+"\n");
  if(errors.length) throw new Error(`Browser errors:\n${errors.join("\n")}`);
} finally {
  await browser.close();
  await new Promise(resolve => server.close(resolve));
}
