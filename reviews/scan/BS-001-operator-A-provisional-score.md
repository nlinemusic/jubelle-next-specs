# BS-001 blind classification: operator A (provisional), aggregate score only (24 Dec 2026)

Operator A: a fresh Claude agent (ENV-V role) in its own folder with only package A (OD-928). **Provisional**: same model family as the code authors; the blind check does not count as passed until a non-Claude operator completes package B. **Per-item results are withheld** until operator B has finished, so that B stays blind; the answer file and the key stay outside the repository.

| Item origin (from the sealed key) | Items | Classed F0 | Classed F2 | Classed F3 | Disputed (proposed F0 / F2 / F3) |
|---|---|---|---|---|---|
| Planted copies | 120 | 3 | 22 | 92 | 1 / 2 / 0 |
| Honest controls | 111 | 12 | 46 | 46 | 1 / 4 / 2 |
| Exclusion pairs | 24 | 10 | 11 | 2 | 0 / 1 / 0 |

- **Copies:** 116 of 120 classed as copying or sent to review (96.7 %); 4 dismissed as coincidence (3 consistently renamed copies, 1 comment-edited exact copy). T-CLS requires 100 % for type-1 and type-2: **not met**.
- **Honest code:** 98 of 111 controls classed F2 or F3 (88 %). T-CAL-6 requires none: **not met**.
- **Conclusion:** under v0.7 as applied by this operator, the tests do not separate honest convergent code from copies: they accuse nearly all honest code and still miss a few copies.
- **Operator's main reason:** the reference set held only RFC 4648, so no textbook (X2) or convention (X3) exclusion could ever be cited; every shared order, name and helper was counted by default; about 22 controls match unrelated code and still come out F2 by CT-5's wording.
- Calibration remains **unpassed**. No rule or threshold is changed by this record.
