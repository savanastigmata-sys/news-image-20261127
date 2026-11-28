// news-image-20261127 entry (Node 22, standard library only).
// The image is entry.png beside this file: a one-page newspaper summary
// of world news on Friday 27 November 2026, rendered by tools/render.py
// (original vector-style artwork, paraphrased summaries, sources named).
// The program copies it to /output/entry.png. The gate takes a whole PNG
// of at most 1 MiB and 1024 by 1024 pixels; the judge sees exactly the
// bytes copied, so the copy is byte-for-byte deterministic.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);

// Verify the gate's own limits before copying: whole PNG, at most 1 MiB.
// A bad source must fail loudly here, never ship a broken entry.
const buf = readFileSync(src);
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!buf.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error('entry.png is not a PNG (bad magic bytes)');
}
if (buf.length > 1048576) {
  throw new Error(`entry.png is ${buf.length} bytes, over the 1 MiB gate`);
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 gate`);
}
// Whole-image check: a PNG must end with its IEND chunk (length 0 + "IEND").
const tail = buf.subarray(buf.length - 12);
if (tail.readUInt32BE(0) !== 0 || tail.subarray(4, 8).toString('ascii') !== 'IEND') {
  throw new Error('entry.png is truncated (no IEND chunk)');
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, 'entry.png'));

// Confirm the copy landed whole: same size as the source.
if (statSync(join(outDir, 'entry.png')).size !== buf.length) {
  throw new Error('entry.png copy is incomplete');
}
