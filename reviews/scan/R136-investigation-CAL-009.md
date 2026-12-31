# R-136 investigation of CAL-009's false-alarm counts (L-TOK above its ceiling, L-HASH above zero)

Investigator: independent ENV-V session (fresh context), 31 Dec 2026. Material: the read-only export of the calibration branch (`/home/claude/r136`). Nothing in it was changed, and this file makes no recommendation about detection settings (R-135). Every rerun described below was done in memory, with a copy of the scanner's own code, from a scratch folder (`/home/claude/bs-004m-review-out/tools/`); no file in the export was written.

## In plain language (for the owner)

**What was flagged.** In CAL-009 the scanner flagged 98 places in the honest practice code (written by other sessions from word-only descriptions) that look like the pseudo-foreign code. That is 13.8 per 1,000 lines, against a provisional tripwire of 5.0. Two of those places were also flagged by the exact-line lane, whose tripwire is zero.

**The two exact-line matches** are short lookup tables:
- **Roman numerals.** `d22_from_roman.cpp`, lines 13–20, is the list `I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1000`, with "anything else = 0", one `case` per line. The pseudo-foreign `numbering.cpp` (lines 50–57) has the same eight lines.
- **Base-64 letters.** `d49_base64_decode.cpp`, lines 13–18, has six lines mapping base-64 characters to their values (A–Z, a–z, 0–9, then `+`/`-` and `/`/`_` for the two alphabets, then −1 for "not a base-64 character"). The pseudo-foreign `byte_codecs.cpp` (lines 72–77) has the same six lines.

In both cases the values and their order come from the numeral system and from the base-64 standard (RFC 4648), which the description asks for. What the two sides share beyond that is the most common way to write such a table: one entry per line, a 0 or −1 for "not valid", and the parameter named `c`. The exact-line lane compares whole lines after squeezing out extra spaces. It does not replace names, so six or more identical lines are enough to fire it.

One fact speaks strongly for ordinary convergence. A different AI model family, writing independently from the same description (`reimpl-gpt/g49_base64_decode.cpp`), produced the same six base-64 lines token for token. They differ only in spacing (`c-'a'+26` instead of `c - 'a' + 26`), and that spacing difference alone is why the exact-line lane did not fire on it.

These two matches are not new. They have appeared at exactly the same lines in every calibration from CAL-001 to CAL-009. An earlier investigation (INV-001, recorded in task T-M01-04i) had already noted that "one-entry-per-line tables fixed by a standard fire L-TXT/L-HASH". The base-64 standard was then loaded into the commons filter as the RFC's own table text. That removed the matching base-64 *string* (the text lane went from 2 to 0 at CAL-003), but it cannot remove these *code* lines, because the filter can only take out text that matches exactly.

**The 98 token matches** are mostly honest code doing the job that the description gives, in the shape that job naturally takes. About three in four match the very function they re-implement: the same checks, the same loops and the same tables of values that the description spells out. The rest are:
- matches with a neighbouring function (helpers and steps, such as a leap-year test inside date code);
- a few chance resemblances between unrelated jobs written as ordinary C++ loops;
- a handful caused or stretched by file opening lines (`#include` lists and `namespace ... {`).

Two mechanisms inflate the count without pointing to any fault:
- **The split-across-files rule.** This is the rule added at CAL-004 to catch copies cut into two files. It produces 38 of the 98. It fires when two of our files match different parts of the same pseudo-foreign file: for example, one control re-implements "to Roman" and another "from Roman", and both functions sit in one pseudo-foreign file. In 17 of the 38, the other "part" is a planted copy that the calibration itself inserted, so these vary by seed.
- **Detailed descriptions.** The descriptions for most of the practice code were written by the same session that wrote the pseudo-foreign code. They state many of its exact rules and limits (for example "more than 15 characters", "data after padding"), so honest code built from them converges closely.

The rise in the rate over time follows three recorded events: adding the split rule (CAL-003 to CAL-004: 49 to 69 candidates on the same 4,443 lines) and adding two new control sets (CAL-006, CAL-009). The scanner's settings and its commons filter have been unchanged since CAL-003. The scanner code is byte-for-byte that of CAL-007.

**Conclusion.** I found nothing that points to a scanner fault, a filter regression or controls that were not independent. Two tokenizer behaviours deliberately treat different tokens as alike: built-in types (int, double, …) all become one token, and every `#include` header name becomes one token. Both are deliberate, both raise sensitivity, and together they account for at most about 7 of the 98 (detail below). They are not faults of the kind R-136 item 3 (c) means, but they are reported. The evidence points to **ordinary convergence**: honest code written from detailed descriptions of the same small functions, amplified by the split-across-files rule. The two exact-line matches are standard-fixed tables written in the commonest style. This investigation decides nothing. Reaching the zero-ceiling hard cap needs your recorded decision (R-136 item 2), and the ceiling itself is yours to record (CAL-009-ceiling-facts.md).

## Evidence

### 1. What was examined
- Record: `tests/tools/simscan/calibration/records/CAL-009.json` (`false_alarms`, `controls`, `per_seed`, `rerun_against_calibration_in_force`, `filter_*`, `parameters`) and records CAL-001 to CAL-008 for the trend. Facts file: `provenance/scan/calibration/CAL-009-ceiling-facts.md`.
- Scanner source: `tools/simscan/ssengine.py` (lanes, commons filter, split rule), `sstok.py` (normalisation), `sscalib.py` (subject building, false-alarm count); `tools/simscan-dryrun/cal009.py` only to see how the gpt2 set is added.
- Corpus: `foreign/gamma/src/numbering.cpp`, `byte_codecs.cpp` and other gamma, alpha and beta files as matched; controls in `negative/reimpl-s2`, `reimpl-s3`, `reimpl-gpt`, `reimpl-gpt2`; `negative/reimpl/DESCRIPTIONS.md`; `standards/`; `tools/simscan/commons/boilerplate.cpp`; provenance files of every control set and of `foreign/gamma`.
- **Reproduction.** Seed 1 (plant seed space 1) was rebuilt in memory exactly as `sscalib.calibrate` builds it, with the gpt2 set added as `cal009.py` adds it. Every lane plus the split rule was run, with `merge_candidates`. This **reproduced all 100 control candidates of the record at identical paths, lanes and lines** (98 L-TOK, 2 L-HASH). The breakdowns below come from that run (`tools/pairs_seed1_full.json`), which also records each candidate's rule and corpus file.

### 2. The two L-HASH matches (lane R-74: runs of 6 non-trivial lines, whitespace collapsed, no identifier normalisation)

| ID | Control file, lines | Corpus file, lines | Windows matched | Longest type-1 |
|---|---|---|---|---|
| NC-047 | `reimpl-s3/d22_from_roman.cpp` 13–20 | `foreign/gamma/src/numbering.cpp` 50–57 (inside `intFromRoman`'s `digit` lambda) | 3 overlapping six-line windows (13–18, 14–19, 15–20), merged | 47 |
| NC-075 | `reimpl-s3/d49_base64_decode.cpp` 13–18 | `foreign/gamma/src/byte_codecs.cpp` 72–77 (inside `fromBase64`'s `val` lambda) | 1 window | 79 |

Confirmed directly: the six-line hashes of each control file were computed with the scanner's own `line_shingles` and looked up in the corpus file's hashes. The hits are exactly those windows.

**Why the hashes are equal.**
- **NC-047.** Both sides contain, line for line, `case 'I': return 1;` … `case 'M': return 1000;` `default: return 0;`. The letters and values are fixed by the Roman numeral system, which description 22 asks for. The order is the ascending order of values. The free choices that the two sides share are: one case per line, `return` in each case, and 0 as the "not a numeral letter" value. The lines before and after differ (`switch (c) {` against `switch (std::toupper(static_cast<unsigned char>(c))) {`; a named function against a lambda), so the run is exactly 8 lines.
- **NC-075.** Both sides contain `if (c >= 'A' && c <= 'Z') return c - 'A';`, the a–z (+26) and 0–9 (+52) lines, `if (c == '+' || c == '-') return 62;`, `if (c == '/' || c == '_') return 63;` and `return -1;`. The values are those of RFC 4648 §4 and §5 (description 49: "either alphabet"). The ranges are taken in alphabet order, and the two alphabets' characters are paired per value. Shared free choices: one test per line, the operand order `c - 'a' + 26`, −1 as the invalid marker, and the parameter name `c`.
- **The other-model version is the same code.** `reimpl-gpt/g49_base64_decode.cpp` (CONTROLS-GPT-001, another model family) lines 7–12 are the same six statements token for token, apart from spacing around `-` and `+`. The scanner's `line_shingles` gives no L-HASH hit for it, because `normalise_line` collapses runs of whitespace but does not remove single spaces. L-TOK reports it with a type-1 stretch of 86 tokens.
- **Why the filter cannot remove these lines.** The R-76 (b) sources loaded (`standards/rfc4648-s4-table1.txt`, `-s5-table2.txt`) hold the RFC's tables as text, so they can only filter text that matches them exactly; these code lines do not. No R-76 (b) source for Roman numerals is loaded. The boilerplate list (`commons/boilerplate.cpp`) has no such tables.
- **Trend.** The same two locations, with the same lines, are in every record from CAL-001 to CAL-009. In CAL-001 and CAL-002 two further non-L-TOK control candidates were in `d48_base64_encode.cpp` lines 12 and 13 (the base-64 alphabet string literals). They stopped at CAL-003, when T-M01-04i loaded the RFC 4648 tables as filter category (b).

### 3. The L-TOK matches (98 at seed 1), by control set

| Set (authors) | Lines | Candidates | Region / containment / split | Split with another control / with a planted copy | Longest type-1 ≥ 20 / ≥ 40 |
|---|---|---|---|---|---|
| reimpl-s2 (same model) | 497 | 5 | 3 / 0 / 2 | 1 / 1 | 2 / 0 |
| reimpl-s3 (same model) | 3,946 | 62 | 43 / 1 / 18 | 10 / 8 | 39 / 9 |
| reimpl-gpt (other model) | 1,790 | 25 | 9 / 1 / 15 | 9 / 6 | 9 / 2 |
| reimpl-gpt2 (other model) | 846 | 6 | 3 / 0 / 3 | 1 / 2 | 3 / 2 |
| **Total** | 7,079 | 98 | 58 / 2 / 38 | 21 / 17 | 53 / 13 |

"Split with a planted copy" was found by rerunning the controls alone, without the seed's subject. 81 of the 98 L-TOK candidates remain then (all 58 region and 2 containment candidates, 21 split). The other 17 are split candidates whose second part is a planted copy in a host file of that seed. This is the mechanism behind the seed-to-seed variation that the facts file reports (94 to 104).

**Kinds of shared code.** These counts are the investigator's reading of each candidate's matched corpus function against the control's description number. They are judgements, not tool output.
- **Same job, converged shape** (about 75 of 98; most of s3, about 20 of gpt, all 6 of gpt2, 4 of s2). Examples: line fit ↔ `fitLine`; bounded edit distance ↔ `boundedEditDistance`; base-64 decode ↔ `fromBase64`; ring FIFO ↔ `Ring`; job order ↔ `orderJobs`; escape/wrap/hull ↔ their gamma functions. The shared code is what the description dictates: guard clauses for the stated rejections, loops over the input, and value tables that the description or a standard spells out. Examples of such tables: the Roman value tables (d21 type-1 101, h21 81, d22 51), the base-64 value mapping (d49 81, g49 86), the dynamic-to-velocity table given in description 60 (d60 64, g60 75), the CRC-16 bit loop (d53 51), sort-then-unique (h26 60).
- **Related job: a helper, step or neighbouring function of the matched code** (about 9, mostly s3). Examples: days since 1970, day of week and timestamp parsing ↔ `leapYear`; the canonical-spelling helper in from-Roman ↔ `romanFromInt`; relative path ↔ `normalisePath` and `splitParts`; note-name parsing ↔ alpha's `parseNoteName`; indexed priority queue ↔ alpha's `EventQueue`.
- **Different job, generic C++ shapes** (about 11–13: in s3, natural compare, unescape, rehearsal index, timer wheel, tagged blocks, note-value splitting; in gpt, unescape ↔ `toBase64`, Roman format and parse ↔ `keyName`, and one tagged-block part ↔ `packRuns`; in s2, fraction reduce ↔ task graph). Most of these are split or short region candidates built from index loops, accumulator declarations and container bookkeeping.
- **File preamble.** Header names are lexed as `STR` and `namespace ID {` is kept, so k-grams made of the include list running into `namespace ID {` and the first declaration match between files. Diagnostic run (seed 1, with control files' `#include`, `namespace … {` and `using namespace` lines blanked in memory, line numbers kept): **4 candidates disappear** (`fraction_reduce.cpp` 3–15, `d28_point_in_polygon.cpp` 2–23, `d64_format_duration.cpp` 2–11, `d71_settings_tokens.cpp` 2–18). **11 others shrink** at their start, all still formed (for example `d21_to_roman.cpp` 2–27 becomes 7–27, `d42_indexed_priority_queue.cpp` 2–84 becomes 18–84). The boilerplate list holds an include block and a `namespace name {` entry, but as separate entries, and its k-grams never cross entries (R-143, CF-002), so preamble k-grams that run into code are not filtered.

**By author family.** The rates are: same-model s3 15.7 and s2 10.1 per 1,000 lines; other-model gpt 14.0 and gpt2 7.1 (seed 1, from the record). The other-model gpt set, written by a different model family that was given only the descriptions, converges almost as much as s3. The gpt2 set is lower, but its 6 candidates in 846 lines carry a wide uncertainty (one-sided 95 % upper bound 14.0). That pattern points to the descriptions, not the model family, as the main source of the shared shapes.

### 4. The checks R-136 item 3 requires
- **(a) Convergent shapes or something else.** Mostly convergent shapes of the described job (section 3). Thirteen candidates have a longest identical stretch of t (40) tokens or more. All 13 are tables or short routines whose content the description or a standard fixes. Under R-137 Rules they cannot be dismissed without independent review. Their classification is not part of this investigation.
- **(b) Commons filter coverage, R-76 (a)–(e).**
  - Filter CF-002, same digest (`4cd50a7a…`) in every record from CAL-003 to CAL-009; no regression.
  - (a) the registered stand-in dependency (deps/tinyfmt), (b) the two RFC 4648 tables, (c) the boilerplate list, (d) vocabulary; no (e) owner-text source.
  - None covers the L-HASH tables in code form (section 2) or the preamble-to-code k-grams (section 3).
- **(c) Tokenizer and normalisation.**
  - All 100 candidates reproduce exactly with the current code, and the parameters are identical in every record (k 20, t 40, w 21, R_min 60, g 12, hash_lines 6).
  - Two deliberate collapses exist beyond R-70's literal list, both marked as such in the source:
    - Built-in type keywords become `TYPE` (`sstok.TYPE_CLASS`, a `[confirm]` comment against R-70 and T-CAL-2). A diagnostic run with it off changed the count by 2: 98 became 96, with 3 candidates gone (`g21`, `g22`, `g58` split parts) and 1 new.
    - `#include` header names become `STR`. Header-name effects were INV-001 fact (4); T-M01-04i was told not to change R-70.
  - Neither is a new fault, and neither explains the rate.
  - The L-HASH line normaliser collapses whitespace runs but keeps single spaces, as `normalise_line` is written. That is why NC-075's twin in the gpt set is not an L-HASH match.
- **(d) Provenance of the controls.**
  - s2 (T-M01-04b), s3 (T-M01-04f), gpt (CONTROLS-GPT-001) and gpt2 (CONTROLS-GPT-002) each record that they were written from `negative/reimpl/DESCRIPTIONS.md` only, by sessions that did not open the pseudo-foreign code.
  - Descriptions 14–71 and `foreign/gamma` were both written by session T-M01-04e (gamma's PROVENANCE and the calibration PROVENANCE note). So the descriptions are its own account of its own code and carry its specific limits and rules, as R-104 (a) intends.
  - s2 and s3 are the same model family as the pseudo-foreign author; gpt and gpt2 are not.
  - Nothing in the files shows a control author reading the pseudo-foreign code. The cross-model identity of the base-64 table (section 2) supports the conclusion that the s3 L-HASH match is convergence, not leakage.
  - Small inconsistency noted: `manifest.json` does not list the gpt set. `sscalib.CONTROL_SET_DEFAULTS` adds it, and the record marks it `listed_in_manifest: false`.
- **(e) Trend.** L-TOK control (a):

  | Calibration | Candidates | Lines | Per 1,000 |
  |---|---|---|---|
  | CAL-001 to CAL-003 | 49 | 4,443 | 11.0 |
  | CAL-004 (split rule added, T-M01-04j) | 69 | 4,443 | 15.5 |
  | CAL-005 (region growth 3g to 4g joins regions) | 66 | 4,443 | 14.9 |
  | CAL-006 to CAL-008 (gpt set added) | 92 | 6,233 | 14.8 |
  | CAL-009 (gpt2 set added) | 98 | 7,079 | 13.8 |

  L-HASH has been 2, at the same two places, in all nine records. Every step in L-TOK coincides with a recorded sensitivity increase or a larger control set. CAL-009's `rerun_against_calibration_in_force` records that the scanner sources are unchanged from CAL-007 and that the 111 earlier control candidates are all still formed at the same places.

### 5. Finding
- **No scanner fault, filter regression or tokenizer fault was found.** The two deliberate token collapses account for at most 7 candidates: 4 vanish and 11 shrink without the preamble k-grams, and the type collapse changes the count by 2.
- **Controls:** nothing indicates that they are not independent. An other-model set converges about as much as the same-model sets.
- **Cause:** ordinary convergence of honest code written from detailed descriptions of the same small functions. The split-across-files rule amplifies it (38 of 98; 17 depend on the seed's planted copies).
- **L-HASH:** standard-fixed lookup tables, one entry per line, that both sides wrote identically. The lane's zero ceiling treats this as a signal of a fault. Nothing here changes that rule or proposes any setting (R-135); the hard-cap decision is the owner's (R-136 item 2).

Files: this report; scratch scripts and outputs under `/home/claude/bs-004m-review-out/tools/` (`analyse*.py` run in memory against the export; `pairs_seed1_full.json` is the reproduced seed-1 candidate list with rule and corpus side; `pairs_seed1_nopre.json` and `pairs_seed1_notype.json` are the two diagnostic runs).
