// Entry point for the news-image-20261127 bounty.
//
// Runs the Python renderer (scripts/render.py) to draw the newspaper
// image into assets/entry.png, then copies that file to /output/entry.png
// where the harness expects the deliverable.

import { execFileSync } from "node:child_process";
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = dirname(fileURLToPath(import.meta.url));
const RENDER_SCRIPT = join(ROOT, "scripts", "render.py");
const SOURCE_PNG = join(ROOT, "assets", "entry.png");
const OUT_DIR = "/output";
const OUT_PNG = join(OUT_DIR, "entry.png");

function sha256(path: string): string {
  return createHash("sha256").update(readFileSync(path)).digest("hex");
}

// Step 1: draw the image with the Python renderer.
execFileSync("python3", [RENDER_SCRIPT], { stdio: "inherit" });

// Step 2: place the finished image where the harness looks for it.
mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SOURCE_PNG, OUT_PNG);

// Step 3: verify the copy is byte-identical to the rendered file and
// within the 1 MiB size cap; fail loudly instead of shipping a bad copy.
import { statSync } from "node:fs";
const sourceHash = sha256(SOURCE_PNG);
const outHash = sha256(OUT_PNG);
if (sourceHash !== outHash) {
  throw new Error(`copy mismatch: ${sourceHash} != ${outHash}`);
}
const bytes = statSync(OUT_PNG).size;
if (bytes > 1024 * 1024) {
  throw new Error(`entry.png is ${bytes} bytes, over the 1 MiB cap`);
}

console.log(`entry: ${OUT_PNG} (${bytes} bytes)`);
console.log(`sha256: ${outHash}`);
