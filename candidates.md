# Fastest CSV Dedupe Sprint in Node — approach comparison

Spec (RULES task section): main.mjs reads /input/<id>.in, writes
/output/<id>.out; header once unchanged, exact duplicate data rows
removed keeping first occurrence and original order, whole-line
comparison, one trailing empty line ignored, every output line
newline-terminated. House gate: entry.txt 1–1000 chars, so the program
text itself must fit in 1000 chars. Judge: correctness, then speed and
leanness, then clarity.

## Benchmark

Generated file: 200,000 data rows (`id,name,city,score`), 100,000 unique,
each row duplicated once. Node v24.22.1, best of 5 runs, in-memory
dedupe only (file read excluded). All approaches byte-identical output
(100,001 lines incl. header).

| Approach | Time | Notes |
| --- | --- | --- |
| A. split + Set + index loop | 81.8 ms | clearest; split builds a 200k-string array up front |
| B. indexOf scan + Set of slices | 62.6 ms | one pass, no split array; loop bounds need care |
| C. readline stream + Set | 214 ms (single run) | async per-line overhead dominates; most code |
| D. split + filter with Set | 65.4 ms | compact, but filter callback hides the header rule |

A first draft using `[header, ...rows]` destructuring measured 229 ms —
the rest-copy of 200k rows is the single most expensive line; removed.

## Correctness edges checked for the chosen design

- Duplicates non-adjacent and adjacent: first occurrence kept, order kept.
- Header repeated as a data row: kept once as data (header rule is
  positional, index 0 / first line only).
- Trailing newline present: no phantom empty row. Absent: last row kept.
- Blank line mid-file: kept once, its duplicates dropped (whole-line rule).
- Header only, with and without newline: header + newline out.
- Empty file: empty output (no header to print).
- Every output line ends with "\n", including the last.

## Pick

Start with A (split + Set) for clarity, then revise to B (indexOf scan):
~23% faster on 200k rows, still one readable pass, and the loop condition
`start < text.length` makes the trailing-empty-line rule structural
rather than a special case. Final program text: 954 chars, inside the
1000-char gate.

## Revision

Shipped the indexOf scan (approach B) over the split version: same
byte-identical output on all edge cases and the 200k-row file, ~23%
faster, and no 200k-element split array held in memory.
