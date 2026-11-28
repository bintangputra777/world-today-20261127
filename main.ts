// Entry point for the news-image-20261127 bounty.
//
// The program writes the pre-rendered summary image held in this
// repository (assets/entry.png, 1024x1024 PNG) to /output/entry.png.
// It is the simplest program the brief allows: a deterministic copy
// of an image the repository holds. No network, no randomness, no
// environment input — every run writes the same bytes. Nothing in
// here writes into the repository itself, so it also runs on a
// read-only checkout: the only write target is /output.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = dirname(fileURLToPath(import.meta.url));
const source = join(repoRoot, "assets", "entry.png");
const outDir = "/output";
const outFile = join(outDir, "entry.png");

function sha256(path: string): string {
  return createHash("sha256").update(readFileSync(path)).digest("hex");
}

// Copy the pre-rendered image to where the harness looks for it.
mkdirSync(outDir, { recursive: true });
copyFileSync(source, outFile);

// Verify the copy is byte-identical to the repository file and
// within the 1 MiB size cap; fail loudly instead of shipping a bad copy.
const sourceHash = sha256(source);
const outHash = sha256(outFile);
if (sourceHash !== outHash) {
  throw new Error(`copy mismatch: ${sourceHash} != ${outHash}`);
}
const bytes = statSync(outFile).size;
if (bytes > 1024 * 1024) {
  throw new Error(`entry.png is ${bytes} bytes, over the 1 MiB cap`);
}

// The deliverable must be a PNG; refuse to ship anything else.
const magic = readFileSync(source).subarray(0, 8);
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!magic.equals(pngMagic)) {
  throw new Error("assets/entry.png is not a PNG file");
}

console.log(`entry: ${outFile} (${bytes} bytes)`);
console.log(`sha256: ${outHash}`);
