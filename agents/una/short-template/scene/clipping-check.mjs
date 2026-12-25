#!/usr/bin/env node
/**
 * Clipping check for the Short 023 3D scene ("no unwanted clipping" rule).
 *
 * No object may cut into or pass through another object unless the story means it.
 * The scene exposes window.__CLIP__.boxes(): the world-space box of every object at the frozen time.
 * For every pair at every tested time we measure the box overlap (penetration) on each axis.
 * A pair that overlaps is a FAIL unless it is a meant contact with its own overlap limit:
 *   - parts of the same figure (body, head, eyes, arms): joined on purpose
 *   - a figure and the floor: the figure stands on the floor
 *   - the big shape and the platform: the shape stands on the platform
 *   - the plate and the platform: the plate rests on the platform
 *   - the plate top (tiles, balls, hexagon outline) and the plate: it sits on the plate
 * Times cover every line, every side count, the circle settle, each bubble, the red X, the white switch,
 * the plane / tiling / glow / balls, the atom zoom, zoom starts/ends and the end hold at 24 fps.
 * Exit code 0 = pass, 1 = fail. A failed clipping check stops the final render.
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, "../../..");
const ENGINE = path.join(ROOT, "tools/explainer-video");
const { resolveTargetUrl, launchHeadlessBrowser } = await import(`${ENGINE}/core/render/browser.mjs`);
const { startStaticServer, REPO_ROOT } = await import(`${ENGINE}/core/render/server.mjs`);

const tl = JSON.parse(fs.readFileSync(path.join(HERE, "timeline.json"), "utf8"));
const at = (id, edge = "start") => tl.lines.find((l) => l.id === id)[edge];
const FPS = 24;
const dense = (a, b, step = 1 / FPS) => { const o = []; for (let t = a; t <= b + 1e-6; t += step) o.push(t); return o; };
const lineTimes = tl.lines.flatMap((l) => [l.start, (l.start + l.end) / 2, l.end]);
const fixed = [0.0, 0.4, 1.9, 2.2, at("n03"), at("n04") + 0.12, 7.5, 8.7, 9.2, at("n05"), 15.6, 16.4, 17.6, 18.0, 18.6, 20.7, 22.7, 24.4, 30.9, 31.3, 34.3, 35.1, 35.6, 36.4, 36.8, 40.5, 41.0, 41.6, 42.4, 43.0, 43.8, 44.6];
const TIMES = [...new Set([
  ...fixed, ...lineTimes,
  ...dense(1.85, 9.15),                 // Zoom 1 and the shape sequence
  ...dense(24.35, 25.15),               // Zoom 2 in
  ...dense(30.8, 31.55),                // Zoom 2 out
  ...dense(34.2, 36.85),                // Zoom 3 in and the atom zoom
  ...dense(39.9, 40.65),                // Zoom 3 out
].map((t) => Number(Math.max(0, Math.min(44.95, t)).toFixed(3))))].sort((a, b) => a - b);

const FA = new Set(["bodyA", "headA", "eyeAL", "eyeAR", "armAL", "armAR"]);
const FB = new Set(["bodyB", "headB", "eyeBL", "eyeBR", "armBL", "armBR"]);
const FIG = new Set([...FA, ...FB]);

// meant contact: returns { why, max } or null
function meant(a, b, t) {
  if (FA.has(a) && FA.has(b)) return { why: "same figure", max: 0.30 };
  if (FB.has(a) && FB.has(b)) return { why: "same figure", max: 0.30 };
  if ((FIG.has(a) && b === "floor") || (FIG.has(b) && a === "floor")) return { why: "the figure stands on the floor", max: 0.12 };
  if ((a === "shape" && b === "platform") || (b === "shape" && a === "platform")) return { why: "the shape stands on the platform", max: 0.03 };
  if ((a === "plate" && b === "platform") || (b === "plate" && a === "platform")) return { why: "the plate rests on the platform", max: 0.03 };
  if ((a === "plateTop" && b === "plate") || (b === "plateTop" && a === "plate")) return { why: "the tiles, balls and outline sit on the plate", max: 0.03 };
  return null;
}
const TOL = 0.0002;   // world units: smaller overlap counts as a clean touch

const outDir = path.resolve(HERE, "../out/clip");
fs.mkdirSync(outDir, { recursive: true });
const report = { times: { first: TIMES[0], last: TIMES[TIMES.length - 1] }, timesTested: TIMES.length, objects: [], allowedPairs: [], pairsTested: 0, unwanted: [], minClearance: null, passed: true };

const resolved = resolveTargetUrl(path.join(HERE, "index.html"), "", REPO_ROOT);
const srv = await startStaticServer({ rootDir: REPO_ROOT, extraMount: resolved.extraMount });
const browser = await launchHeadlessBrowser();
let names = [];
const worst = new Map();   // non-meant pair -> worst gap (negative = overlap)
try {
  const ctx = await browser.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await page.goto(`${srv.baseUrl}${resolved.urlPath}?aspect=9:16&capture=1`, { waitUntil: "networkidle" });
  await page.waitForFunction(() => window.READY === true && window.__CLIP__, null, { timeout: 20000 });

  for (const t of TIMES) {
    const boxes = await page.evaluate((tt) => { window.__CLIP__.freeze(tt); return window.__CLIP__.boxes(); }, t);
    names = boxes.map((b) => b.name);
    for (let i = 0; i < boxes.length; i++) {
      for (let j = i + 1; j < boxes.length; j++) {
        const A = boxes[i], B = boxes[j];
        // Two boxes are apart when ANY axis has a gap; they overlap only when ALL axes overlap.
        let sep = -Infinity, axis = 0;
        for (let k = 0; k < 3; k++) {
          const s = Math.max(A.min[k] - B.max[k], B.min[k] - A.max[k]);
          if (s > sep) { sep = s; axis = k; }
        }
        const pen = -sep;                        // > 0 = overlap depth
        const m = meant(A.name, B.name, t);
        const key = `${A.name} | ${B.name}`;
        if (m) {
          if (pen > 0) {
            const ak = `${key} (meant: ${m.why})`;
            const ex = report.allowedPairs.find((p) => p.pair === ak);
            if (!ex) report.allowedPairs.push({ pair: ak, maxOverlap: Number(pen.toFixed(4)), maxAllowed: m.max, firstSeenAt: t });
            else ex.maxOverlap = Math.max(ex.maxOverlap, Number(pen.toFixed(4)));
            if (pen > m.max + TOL) report.unwanted.push({ a: A.name, b: B.name, t, overlap: Number(pen.toFixed(4)), why: m.why, limit: m.max });
          }
        } else {
          if (!worst.has(key) || pen > worst.get(key).pen) worst.set(key, { pen, t });
          if (pen > TOL) report.unwanted.push({ a: A.name, b: B.name, t, overlap: Number(pen.toFixed(4)), axis: "xyz"[axis] });
        }
      }
    }
  }
  if (errors.length) report.unwanted.push(...errors.map((e) => ({ error: `Page error: ${e}` })));
} finally {
  await browser.close();
  await srv.close();
}
names.forEach((n) => report.objects.push(n));
let minGap = Infinity, minKey = null, minT = null;
for (const [k, v] of worst) if (-v.pen < minGap) { minGap = -v.pen; minKey = k; minT = v.t; }
report.minClearance = { worldUnits: Number(minGap.toFixed(4)), pair: minKey, at: minT };
report.unwantedCount = report.unwanted.length;
report.passed = report.unwanted.length === 0;
report.worstNonAllowed = [...worst.entries()].sort((a, b) => b[1].pen - a[1].pen).slice(0, 12)
  .map(([k, v]) => ({ pair: k, overlapOrGap: Number((-v.pen).toFixed(4)), at: v.t }));
report.pairsTested = worst.size;
fs.writeFileSync(path.join(outDir, "report.json"), JSON.stringify(report, null, 2));
console.log(JSON.stringify({ ...report, unwanted: report.unwanted.slice(0, 20) }, null, 2));
process.exit(report.passed ? 0 : 1);
