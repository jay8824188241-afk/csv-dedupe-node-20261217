"""Emit the Node CSV-dedupe entry, checking the 1-1000 character gate."""
import os
import sys

ENTRY = r'''// main.mjs — single pass, one Set, zero dependencies.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
let [src, dst] = process.argv.slice(2);
if (!src) { // default route: /input/<id>.in -> /output/<id>.out
  const file = readdirSync('/input').find((f) => f.endsWith('.in'));
  src = `/input/${file}`;
  dst = `/output/${file.slice(0, -3)}.out`;
}
const lines = readFileSync(src, 'utf8').split('\n');
if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line
const seen = new Set(); // data rows only; the header never enters it
const kept = lines.length ? [lines[0]] : []; // header once, unchanged
for (let i = 1; i < lines.length; i++) {
  const size = seen.size;
  seen.add(lines[i]); // whole-line key; growth means first occurrence
  if (seen.size !== size) kept.push(lines[i]);
}
writeFileSync(dst, kept.length ? kept.join('\n') + '\n' : '');
'''


def check_gate(text):
    checks = {
        "non-empty": bool(text.strip()),
        "within-1000": 1 <= len(text) <= 1000,
        "utf8-roundtrip": text.encode("utf-8").decode("utf-8") == text,
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise SystemExit(f"gate check failed: {', '.join(failed)} ({len(text)} chars)")
    return len(text)


def main():
    dest = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    count = check_gate(ENTRY)
    parent = os.path.dirname(os.path.abspath(dest))
    os.makedirs(parent, exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(f"wrote {dest}: {count} characters")


if __name__ == "__main__":
    main()
