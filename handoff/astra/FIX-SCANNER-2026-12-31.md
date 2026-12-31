# Scanner acceptance review 1, 31 Dec 2026 (for Astra)
Reviewer: Claude (OD-949). Reviewed at `edebf68`; continue on `impl/m01-t04u-gate-tooling`. Push nothing that changes `tools/simscan/`.

## Accepted in principle
W1 to W5 are well built. The scanner core is unchanged, the controls fail closed on reading, and the seed is no longer published. W5 is accepted for what it measures: 1,000,000 lines in about 38 seconds against an invented corpus. The size of the real corpus still has to be tried.

## Correction needed before acceptance
**S1 (Major). Safety rules without a failing test.** I broke 18 rules one at a time. The gate, calibration-builder and seed tests noticed 10. These eight breaks passed all of them:
1. a review not bound to the packet it reviewed;
2. a rewrite accepted without a full all-lane re-scan;
3. missing evidence accepted;
4. a provisional calibration used for a gate after the first;
5. pending items ignored in the final status;
6. other open flags ignored;
7. the owner's batch decision not required;
8. a missed split canary ignored.

Some may be covered by a second check elsewhere. For each one, add a test that fails when the rule is removed; or, if another check makes it redundant, say which and test that check directly. My check of two ledger rules in `pv_checks.py` (coverage of the population; an open finding) did not finish in time: include both.

**S2 (Minor).** `context`, `cal` and similar inputs are unchecked dictionaries; a missing key gives a Python error, not a clear refusal. Refuse with a plain reason.

## Known blocker, not yours
Q-P6 keeps every honest control classed F2 or F3 pending. In calibration that is about 4 in 5, so no gate could close today. You were right not to decide it. SPEC-906 v0.11 will.
