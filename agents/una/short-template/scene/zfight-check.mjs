#!/usr/bin/env node
/**
 * Z-fighting / flicker check for the Short 023 3D scene.
 * 1) Depth-table check: every flat layer keeps a safe gap (>= 0.01 air, so no two faces are coplanar).
 *    (This scene has no polygon-offset decals: the plane, the tiles and the balls are separate layers with a gap.)
 * 2) Static camera test: the same frozen time rendered twice must be pixel-identical (deterministic).
 * 3) Jitter test: nudge the camera by a tiny amount. Coplanar faces would flip and flash across large
 *    areas. A clean scene only changes along object edges.
 * Exit code 0 = pass, 1 = fail.
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { execFileSync } from "node:child_process";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, "../../..");
const ENGINE = path.join(ROOT, "tools/explainer-video");
const PY = path.join(ROOT, "tools/venv/bin/python");
const { resolveTargetUrl, launchHeadlessBrowser } = await import(`${ENGINE}/core/render/browser.mjs`);
const { startStaticServer, REPO_ROOT } = await import(`${ENGINE}/core/render/server.mjs`);

// Times come from the real voice timeline: wide clip 1, shape counting, Zoom 1, circle settle, A's bubbles,
// the red X, the clip switch, clip 2 wide, B's bubble, Zoom 2, angles, tiling glow, packed balls, Zoom 3,
// the atom zoom, the six-around check, the shared picture, end hold.
const tl = JSON.parse(fs.readFileSync(path.join(HERE, "timeline.json"), "utf8"));
const at = (id, edge = "start") => tl.lines.find((l) => l.id === id)[edge];
const TIMES = [0.95, at("n02") + 1.0, at("n03") + 0.5, at("n03") + 1.9, at("n04") + 0.5, at("a01") + 0.8, at("a02") + 0.6,
  at("n05") + 1.3, (at("n05", "end") + at("n06")) / 2, at("n06") + 1.0, at("b01") + 1.9, at("b02") + 0.7, at("b03") + 0.8,
  at("n07") + 0.8, at("b04") + 1.0, at("b05") + 0.2, at("b05") + 1.35, at("a03") + 0.7, at("n08") + 0.7, at("n09") + 0.9, 44.2]
  .map((t) => Number(t.toFixed(2)));
const JITTER = 0.002;
const MAX_DIFF_PCT = 1.5;   // fail if more than 1.5% of pixels change strongly on a tiny camera nudge
const STRONG = 24;          // brightness change that counts as a strong change (0-255)

const outDir = path.resolve(HERE, "../out/zfight");
fs.mkdirSync(outDir, { recursive: true });
const report = { times: TIMES, passed: true, depthTable: {}, staticTest: {}, jitterTest: {}, issues: [] };

const html = fs.readFileSync(path.join(HERE, "index.html"), "utf8");
const resolved = resolveTargetUrl(path.join(HERE, "index.html"), "", REPO_ROOT);
const srv = await startStaticServer({ rootDir: REPO_ROOT, extraMount: resolved.extraMount });
const browser = await launchHeadlessBrowser();
try {
  const ctx = await browser.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await page.goto(`${srv.baseUrl}${resolved.urlPath}?aspect=9:16&capture=1&zfight=1`, { waitUntil: "networkidle" });
  await page.waitForFunction(() => window.READY === true && window.__DEPTH_TABLE__ && window.__ZFIGHT__, null, { timeout: 20000 });

  // 1) Depth-table checks
  const D = await page.evaluate(() => window.__DEPTH_TABLE__);
  const gaps = {
    "plane above plate top": D.planeBottomY - D.plateTopY,
    "tiles and balls above plane top": D.tilesBottomY - D.planeTopY,
  };
  report.depthTable = {
    gaps,
    layers: { floorTopY: D.floorTopY, plateBottomY: D.plateBottomY, plateTopY: D.plateTopY, planeBottomY: D.planeBottomY, planeTopY: D.planeTopY, tilesBottomY: D.tilesBottomY, tileH: D.tileH, ballBottomY: D.ballBottomY },
    cameraNearFar: [D.camNear, D.camFar],
    minGap: Math.round(Math.min(...Object.values(gaps)) * 1000) / 1000,
    polygonOffsetDefines: (html.match(/polygonOffset:\s*true/g) || []).length,
  };
  for (const [k, v] of Object.entries(gaps)) if (!(v >= 0.01 - 1e-9)) report.issues.push(`Depth gap too small: ${k} = ${v}`);
  if (D.camFar / D.camNear > 100) report.issues.push(`Camera range too wide: ${D.camNear}..${D.camFar}`);

  // Compare helper (PIL + numpy in the project venv)
  const diffPct = (a, b) => {
    const py = "import sys,json\nfrom PIL import Image\nimport numpy as np\na=np.asarray(Image.open(sys.argv[1]).convert('RGB'),dtype=np.int16)\nb=np.asarray(Image.open(sys.argv[2]).convert('RGB'),dtype=np.int16)\nd=np.abs(a-b).max(axis=2)\nprint(json.dumps({'strongPct':round(float((d>24).mean()*100),4),'meanAbs':round(float(d.mean()),4),'max':int(d.max())}))";
    return JSON.parse(execFileSync(PY, ["-c", py, a, b], { encoding: "utf8" }).trim());
  };
  const shot = (name) => page.screenshot({ path: name, clip: { x: 0, y: 0, width: 1080, height: 1920 } });

  for (const t of TIMES) {
    await page.evaluate((tt) => window.__ZFIGHT__.freeze(tt), t);
    const a = path.join(outDir, `t${t}_a.png`);
    const b = path.join(outDir, `t${t}_b_jitter.png`);
    const c = path.join(outDir, `t${t}_c_again.png`);
    await shot(a);
    await page.evaluate((dx) => window.__ZFIGHT__.setJitter(dx), JITTER);
    await shot(b);
    await page.evaluate((dx) => window.__ZFIGHT__.setJitter(dx), 0);
    await shot(c);
    const same = diffPct(a, c);
    const jit = diffPct(a, b);
    report.staticTest[`t=${t}`] = same;
    report.jitterTest[`t=${t}`] = jit;
    if (same.strongPct > 0.01) { report.issues.push(`Static frames differ at t=${t}: ${same.strongPct}% pixels`); }
    if (jit.strongPct > MAX_DIFF_PCT) { report.issues.push(`Flicker risk at t=${t}: ${jit.strongPct}% pixels changed on tiny camera move (max ${MAX_DIFF_PCT}%)`); }
  }
  if (errors.length) report.issues.push(...errors.map((e) => `Page error: ${e}`));
  report.thresholds = { jitterWorldUnits: JITTER, strongDiff: STRONG, maxStrongPct: MAX_DIFF_PCT };
  report.passed = report.issues.length === 0;
} finally {
  await browser.close();
  await srv.close();
}
fs.writeFileSync(path.join(outDir, "report.json"), JSON.stringify(report, null, 2));
console.log(JSON.stringify(report, null, 2));
process.exit(report.passed ? 0 : 1);
