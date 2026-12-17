"""Fastest CSV Dedupe Sprint in Node.

The judged entry is the Node program main.mjs (also in this repo,
runnable as-is). Per the house entry format, this entrypoint writes
that program's text to entry.txt in the output directory.
"""

import os

PROGRAM = '''import { readFileSync, writeFileSync, readdirSync } from "node:fs";

// Header once unchanged; exact duplicate rows dropped, first
// occurrence and order kept; rows compared as whole lines.
function dedupe(text) {
  const seen = new Set();
  const kept = [];
  let start = 0;
  let header = true;
  // Ends at the final newline: one trailing empty line is ignored.
  while (start < text.length) {
    let end = text.indexOf("\\n", start);
    if (end === -1) end = text.length;
    const line = text.slice(start, end);
    if (header) {
      kept.push(line);
      header = false;
    } else if (!seen.has(line)) {
      seen.add(line);
      kept.push(line);
    }
    start = end + 1;
  }
  return kept.length ? kept.join("\\n") + "\\n" : "";
}

for (const name of readdirSync("/input")) {
  if (!name.endsWith(".in")) continue;
  const text = readFileSync(`/input/${name}`, "utf8");
  writeFileSync(`/output/${name.slice(0, -3)}.out`, dedupe(text));
}
'''


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PROGRAM)


if __name__ == "__main__":
    main()
