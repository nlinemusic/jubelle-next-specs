# Astra task SCAN-REVIEW-001: independent review of 11 open calibration candidates (OD-925)

**Your role for this job:** independent reviewer (C-906-24, R-140) for the similarity scan, chosen because you are a **different AI model family** from the one that wrote both sides of the calibration material. You are not implementing anything: **write no code, change no repository files, push nothing.** Your output is a report you give to the owner, who passes it to the coordinator.

**Material (invented practice code only; no MuseScore code is involved):** repository `nlinemusic/jubelle-next`, branch `impl/m01-t04h-split-canary` at commit `a9c3c99`:
- control (our) files: `tests/tools/simscan/calibration/negative/reimpl-s2/` and `.../negative/reimpl-s3/`;
- invented "foreign" files: `tests/tools/simscan/calibration/foreign/`;
- descriptions the controls were written from: `tests/tools/simscan/calibration/negative/reimpl/DESCRIPTIONS.md`;
- records `tests/tools/simscan/calibration/records/CAL-002.json` (candidate list).
Specification: `specs/SPEC-906-provenance-and-similarity-scan.md` in `nlinemusic/jubelle-next-specs` (v0.5): R-137 (CT-1 to CT-7), R-138 (evidence), R-140 (disputes). The first operator's findings: `reviews/scan/INV-001-operator-investigation-CAL-001-002.md` (read it **after** forming your own view of each candidate, to keep your review independent).

**Never** open the branches `impl/m01-t05-platform` or `impl/m01-t06-model-structure`, never use any real program's source code, and never change the scanner.

**Do:** for each of **NC-009, NC-010, NC-011, NC-014, NC-016, NC-017, NC-024, NC-031, NC-035, NC-036, NC-038, NC-044**, compare our region with the matching foreign region and classify it with CT-1 to CT-7 (F0, F1, F2, F3 or `unsure`), recording the R-138 evidence: which choices are shared, and for each whether the description or a cited standard forces it. Then answer: (a) do these look like honest convergence, or like one side derived from the other? (b) where you disagree with the first operator, why? (c) is any shared choice of a kind an independently written program would rarely share?

**Report:** plain-language summary first (≤ half a page, for a non-programmer), then a table: NC, your class, deciding test, shared choices and whether each is forced, agreement with INV-001. Stop after the report.
