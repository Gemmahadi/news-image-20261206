// news-image-20261206 — entry program.
//
// What it does: it takes the finished picture (entry.png, sitting beside
// this file in the repository) and places it in the grader's output
// directory as entry.png.
//
// Why a copy and not a draw: the picture was composed offline from the
// morning's verified news (see RESEARCH.md) and drawn with a Pillow
// script, so the program needs no network, no fonts and no extra files.
// Two grading runs can only ever produce the same bytes.
//
// Checks before writing:
//   - the source must start with the PNG signature bytes
//   - the file must stay inside the 1 MiB gate limit
// Nothing is read from the environment except the output directory.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1048576;

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const target = join(outDir, "entry.png");

const bytes = readFileSync(source);
if (bytes.length < PNG_MAGIC.length || !bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  console.error("entry.png is not a PNG file");
  process.exit(1);
}
if (bytes.length > MAX_BYTES) {
  console.error(`entry.png is ${bytes.length} bytes, over the 1 MiB limit`);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

const written = statSync(target).size;
if (written !== bytes.length) {
  console.error("copied file size does not match the source");
  process.exit(1);
}
console.log(`wrote ${target} (${written} bytes)`);
