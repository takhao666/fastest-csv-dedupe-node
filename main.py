#!/usr/bin/env python3
"""Fastest CSV Dedupe Sprint in Node.

The judged entry is the Node program below (main.mjs, <=1000
characters): one pass over the input, a Set of whole lines, header
printed once unchanged, first occurrence kept in original order.
This program writes that code to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). The same code is in main.mjs.
"""

import os

CODE = """import { readFileSync, writeFileSync, readdirSync } from 'node:fs';

// Fast CSV dedupe: one pass, a Set of whole lines, first occurrence wins.
const id = readdirSync('/input').find((f) => f.endsWith('.in')).slice(0, -3);
const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore a single trailing empty line
const seen = new Set();
const out = [lines[0]]; // header, printed once unchanged
for (let i = 1; i < lines.length; i++) {
  const row = lines[i];
  if (!seen.has(row)) {
    seen.add(row);
    out.push(row);
  }
}
writeFileSync(`/output/${id}.out`, out.join('\\n') + '\\n');"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CODE + "\n")
    os.chmod(path, 0o644)
    print(CODE)
    print(f"[{len(CODE)} characters]")


if __name__ == "__main__":
    main()
