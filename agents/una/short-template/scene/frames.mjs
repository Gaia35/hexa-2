#!/usr/bin/env node
// Grab still frames from the scene for visual review.
// Usage: node projects/001-first-short/scene/frames.mjs 2 6 10.5 17.9 ...
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ENGINE = path.resolve(HERE, "../../../tools/explainer-video");
const { resolveTargetUrl, launchHeadlessBrowser } = await import(`${ENGINE}/core/render/browser.mjs`);
const { startStaticServer, REPO_ROOT } = await import(`${ENGINE}/core/render/server.mjs`);

const times = process.argv.slice(2).map(Number).filter((n) => !Number.isNaN(n));
const target = path.join(HERE, "index.html");
const outDir = path.resolve(HERE, "../out/frames");
fs.mkdirSync(outDir, { recursive: true });

const resolved = resolveTargetUrl(target, "", REPO_ROOT);
const srv = await startStaticServer({ rootDir: REPO_ROOT, extraMount: resolved.extraMount });
const browser = await launchHeadlessBrowser();
const pageErrors = [];
try {
  const ctx = await browser.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  page.on("pageerror", (e) => pageErrors.push(e.message));
  page.on("console", (m) => { if (m.type() === "error") pageErrors.push(m.text()); });
  const url = `${srv.baseUrl}${resolved.urlPath}?aspect=9:16&capture=1`;
  const t0 = Date.now();
  await page.goto(url, { waitUntil: "networkidle", timeout: 30000 });
  await page.waitForFunction(() => window.READY === true && typeof window.__DEPTH_TABLE__ === "object", null, { timeout: 20000 });
  console.log("load ms:", Date.now() - t0);
  for (const t of times) {
    const s = Date.now();
    await page.evaluate((tt) => window.seekTo(tt), t);
    await page.screenshot({ path: path.join(outDir, `t${t.toFixed(1)}.png`), clip: { x: 0, y: 0, width: 1080, height: 1920 } });
    console.log(`t=${t} frame ms:`, Date.now() - s);
  }
  if (pageErrors.length) console.log("PAGE ERRORS:", pageErrors.slice(0, 5));
} finally {
  await browser.close();
  await srv.close();
}
