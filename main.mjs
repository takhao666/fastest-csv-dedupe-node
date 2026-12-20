import { readFileSync, writeFileSync, readdirSync } from 'node:fs';

// Fast CSV dedupe: one pass, a Set of whole lines, first occurrence wins.
const id = readdirSync('/input').find((f) => f.endsWith('.in')).slice(0, -3);
const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\n');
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
writeFileSync(`/output/${id}.out`, out.join('\n') + '\n');
