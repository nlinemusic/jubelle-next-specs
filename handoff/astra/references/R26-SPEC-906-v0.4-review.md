# Review R26 of SPEC-906 v0.4 and of the SPEC-001 v0.5 answers (OD-913)

| Field | Value |
|---|---|
| Reviewed documents | `specs/SPEC-906-provenance-and-similarity-scan.md` v0.4 draft; `specs/SPEC-001-score-data-model.md` v0.5 (three answers recorded). Both written by session A-906v04, commit 689522b |
| Against | owner decision OD-913 (`DECISIONS.md`, 13 Dec 2026); OD-902, OD-903; SPEC-906 v0.3 (ce02683) R-61, R-63, R-67, R-71 to R-80, R-84 to R-110, R-123, R-124, R-127, R-133, Table 3, §7, §8, §9, Appendix B; review R25 (`reviews/SPEC-001-v0.5-review-R25.md`) m5, m9 |
| Reviewer | R26, fresh agent, not the writer (prompt `sessions/2026-12-13-R26-review-SPEC-906-v0.4.prompt.md`) |
| Date | 13 Dec 2026 |
| Method | `git diff ce02683 689522b -- specs/` read in full; the SPEC-906 sections named above read in the current text; ID search across the repository |
| Web | none: no page fetched |
| Result | **SPEC-906 v0.4: faithful to OD-913; 0 Blocker, 4 Major, 12 Minor.** M3, M4 and m1 to m7, m10, m12 corrected in place ("0.4 corrections by review R26"); M1, M2, m8, m9, m11 returned to the owner as `[confirm]` items. Status set to **Reviewed (agent), awaiting owner approval**. **SPEC-001 v0.5: faithful; 0 Blocker, 0 Major, 2 Minor; no correction made** |

## 1. Summary

The revision does what OD-913 asks. Every detection target and parameter rule is textually unchanged; a new requirement (R-135) forbids lowering sensitivity to reduce false alarms and prevails over the older "confirm by the false-positive measurement" wording; the raw count, lines and rate are reported at every calibration (R-105, R-110, R-136); the classification is a fixed sequence of tests with recorded evidence (R-137, R-138), checked blind at calibration and by mixed-in items at gates (R-139); disputes go to an independent ENV-V reviewer and keep the gate closed (R-140, R-97, INV-07); and a split canary is verified at every run and calibration (R-141, T-CAN-2). The design is well reasoned: false alarms are handled by a consistent, auditable human decision rather than by tuning the detector.

The four Major findings are gaps in that machinery, not departures from OD-913: one inconsistency between R-135 and its test (M1), one test path that lets short real copies be classed as coincidence (M2), one leak that would break the blind calibration set (M3), and a missing route for the dispute reviewer and its record under the isolation rules (M4).

## 2. SPEC-906 v0.4: fidelity to OD-913

| OD-913 requirement | Where | Verdict |
|---|---|---|
| Detection targets unchanged: T-CAL-1 to T-CAL-5, T-CAL-7, T-CAN, T-IDX | §8 rows (diff touches only T-CAL-6 and adds T-CAN-2, T-CLS) | Unchanged. Confirmed |
| R-71, R-72, R-76, R-109, canary rules unchanged | R-71, R-72, R-76, R-109, R-127 not in the diff; R-106 only has a sentence appended (pointer to R-141) | Unchanged. R-72's last sentence ("proposals… and the false-positive measurement of §8") is left as it was and overridden by R-135, which is the right way to keep R-72 unchanged |
| Explicit rule: sensitivity never lowered to reduce false alarms | R-135; §8 closing note; T-906-27 | Present. Purpose condition creates a gap with T-906-27 (M1) |
| Raw false-positive count and rate at every calibration | R-105 (1), R-110, R-136 item 1, T-CAL-6 "reported", T-906-CAL | Present. Pooling of controls (a) and (b) noted (m8) |
| Defined, consistent classification process | R-84 addition, R-85, R-137, R-138, R-139, T-CLS, T-906-25 | Present. CT-2 bypass (m1, corrected), CT-6 short bound (M2), blind-set leak (M3, corrected) |
| Independent review of disputes; gate closed until resolved | R-86 addition, R-140, R-97, INV-07, §7.6, T-906-26 | Present. Reviewer route and outbound record under the isolation rules missing (M4, corrected) |
| Canary and split copies verified at every calibration and every run | R-106 addition, R-141, R-97, T-CAN, T-CAN-2, T-906-10 (d), (e), §7.3 step 3 | Present |

T-CAL-6's change from a rate limit (0.5 per 1,000 lines) to a classification pass condition plus a reported ceiling is within OD-913 ("a human operator decides"; "raw false-positive count and rate reported"), and is recorded as such.

## 3. Findings

### Major

**M1. R-135's purpose condition is weaker than its own test, and is a loophole.** R-135 forbids a change "whose purpose is to reduce false alarms, if it lowers detection sensitivity". A change that lowers sensitivity but is described as made for another reason (speed, memory, "tidying the filter") escapes the rule, although its effect on false alarms is the same. T-906-27, by contrast, rejects any change whose recalibration lowers any recall, localisation or canary result "whatever its effect on false positives". The requirement and the test disagree. *Fix (design choice, `[confirm]`):* replace the purpose condition with an effect condition: "No change that lowers detection sensitivity (as defined here) MAY be made, whatever its stated purpose, unless the owner records a decision for it with the measurements; such a decision MUST NOT cite false alarms as a reason." T-906-27 then matches as written. *Recommended default:* adopt this; reason: purpose cannot be checked, effect can, and T-906-27 already tests effect. Not edited, because it widens the rule beyond OD-913's wording.

**M2. CT-6 lets a short real copy be classed F0 on length alone, and conflicts with T-CLS.** CT-6 classes as F0 `coincidental-short` any region shorter than 2t tokens (80 with t = 40) with a CT-3 count of 0. A renamed (type-2) copy of 40 to 79 tokens with no distinctive identifier, comment or literal will usually have a CT-3 count of 0, so it is classed F0 without the behavioural evidence that CT-5 demands. The blind set (R-139 item 1) contains planted copies "at sizes of at least t", and T-CLS requires 100 % of type-1 and type-2 plants to be classed F2 or F3, so an operator who applies CT-6 as written fails calibration by construction. Since L-TOK candidates are at least R_min = 60 tokens, most of the false alarms OD-913 is about could take this shortcut. *Fix (design choice, `[confirm]`):* lower CT-6's length bound from 2t to **t** (the guarantee threshold, below which no detection is promised), and exclude type-1 matches (identical including identifiers) from the short path. L-TOK candidates then reach F0 only through CT-5, with the written behaviour and, above 4t, the order justification. *Recommended default:* adopt this; reason: it removes the evidence-free route and makes T-CLS attainable without changing any detection target.

**M3. The blind calibration set revealed which items are controls (corrected).** CT-5 at calibration takes "the control's plain-language description" as the behaviour. Only negative controls (a) have such descriptions; planted copies do not. An item that arrives with a description is therefore a control, and the blind is broken. *Fix applied:* R-139 item 1 now requires every blind item, planted copy or control, to carry the plain-language description of the pseudo-foreign function it matches, written as for R-104 (a).

**M4. The dispute reviewer and its record had no route under the isolation rules (corrected in part; hosting stays C-906-24).** R-140 puts the reviewer in a second ENV-V context that shares no files with the operator's, but the reviewer must receive our region and the matched foreign region (R-140 item 3). R-123 item 3 allows only the subject archive and the report to cross between contexts, and R-61 item 1 keeps foreign code on VE storage. Likewise, the dispute record of R-140 item 5 is created inside the VE but Appendix B had no field for it, so it had no validated way out (R-80, R-82). *Fix applied:* R-140 item 2 now states that the review packet is assembled inside the VE, passes only between the two ENV-V contexts, never leaves the VE, holds no more foreign code than the matched region with its enclosing function (OD-903's "minimum code needed"), and is the one further exception to R-123 item 3; R-140 item 5 sends the dispute record out only through the validator; Appendix B gains a `dispute` object (m12). Whether OD-903's scanning project can host a second isolated context is still C-906-24 (a).

### Minor

- **m1 (corrected).** CT-2 (standard or owner text → F0) came before CT-3, so a region could be classed F0 without the shared arbitrary choices ever being counted. R-137 Rules: the CT-3 count is now made first and CT-2 is `yes` only when it is 0.
- **m2 (corrected).** R-79 says the report contains "exactly" a list that lacked the split canary, the consistency counts, the evidence and the dispute record that Appendix B now carries. Added.
- **m3 (corrected).** R-67 (VE log) and §7.3 step 5 named only the canary. The split canary and the removal of mixed-in calibration items added.
- **m4 (corrected).** R-108 said canary insertion happens only inside the VE, but R-141 and T-906-10 put canaries into calibration runs, which may run outside it. Now limited to real runs.
- **m5 (corrected).** C-906-16 cited SPEC-901's "R-137 item 8" and "R-138" without the prefix; SPEC-906 now has its own R-137 and R-138. Qualified as SPEC-901-R-137 and SPEC-901-R-138. (The header's "Depends on" list is already under a SPEC-901 heading and is unambiguous.)
- **m6 (corrected).** T-906-26 expects PV-05 to reject a reviewer who is the operator or a coordinator, but R-140 did not give PV-05 that check. Added to R-140 item 2.
- **m7 (corrected).** No test covered R-139 item 2 (b) (re-presented decisions) or item 3 (drift records). Added to T-906-26.
- **m8 `[confirm]`.** R-136 pools controls (a) independent re-implementations and (b) idiom code into one rate. Idiom code should be absorbed by the filter, so adding its lines dilutes the rate (the first measurement, about 4.0 per 1,000, was on (a) only). *Recommended:* report (a) and (b) separately as well as pooled; apply the ceiling to (a) alone, the measure it was set from.
- **m9 `[confirm]`.** R-136 item 3 permits "replacing a control whose provenance is shown to be defective". *Recommended:* require the evidence to be the control's stored prompt (showing it gave code, not only a description), named in the investigation record, and the owner told before the replacement calibration is used.
- **m10 (corrected).** R-139 item 2 did not say how calibration items become indistinguishable candidates in a real run (their paths must exist and their counterparts must be in the index). Now inserted like the canary. *Also recommended (`[confirm]`):* draw them only from items that the gate's operator has not classified at a calibration, so they are not recognised.
- **m11 `[confirm]`.** "Lines" for the rate and for the 2,000-line threshold is undefined (physical, non-blank or non-trivial). *Recommended:* non-blank physical lines, as the 747-line measurement presumably used `[confirm]` against the first calibration record.
- **m12 (corrected).** Appendix B's finding entry lacked two items R-138 sends outward (operator and date) and the dispute record of R-140 item 5. Added `operator`, `classified_on`, `dispute`.

## 4. Loopholes checked and found closed

- **Real copy classed as coincidental without evidence, review or record:** classes come only from R-137 (R-84 addition); CT-4 precedes CT-5 and CT-6; any shared arbitrary choice rules out F0 by CT-5 and CT-6 (and now CT-2, m1); `unsure` is disputed and gates as F2; blind calibration and gate mixing check the operator; the owner still decides under R-86. Remaining routes: M2 (short region), and the owner's batch decision of F0 and F1 (R-86), which OD-913 leaves alone (C-906-25).
- **Ceiling or classification lowering detection:** exceeding the ceiling fails nothing and permits only defect fixes, R-76-justified filter entries and control replacement, each with no recall lower than the calibration in force (R-136 item 3); a dispute is never resolved by a change R-135 forbids (R-140 item 6). Remaining route: M1.
- **Isolation:** the coordinator relays only templated dispute requests (finding ID, ground code, requirement IDs) and commissions ENV-I work for investigations; it never operates the scanner (R-124 respected). The investigation record concerns calibration material only (R-108). Outbound content stays enumerated (R-138, Appendix B). The reviewer route is now stated (M4).
- **OD-902/OD-903:** no GPL tool introduced; disputes keep the no-merge rule in force (gate "matches under review"); the AI operator of OD-903 is kept, with C-906-25 asking whether "human operator" means a person.

## 5. Correctness and consistency

- **New IDs:** R-135 to R-141, T-CAN-2, T-CLS, T-906-25 to T-906-27 and C-906-22 to C-906-25 did not exist in v0.3 and are defined once. The only clash was textual (SPEC-901's R-137 and R-138 cited bare in C-906-16), corrected as m5. No other document cites the new SPEC-906 IDs.
- **Cross-references:** checked R-43, R-57, R-63, R-73, R-75, R-76 (a) to (e), R-79, R-86, R-90, R-92, R-94, R-97, R-104 (a) to (c), R-105, R-108, R-110, R-123, R-124, R-133 item 2, PV-05, PV-16, INV-07; all hold, with m4 and m6 corrected.
- **Appendix B:** `split_canary`, `consistency`, `tests`, `disputed`, the reason `convergent-required-shape` and the dispute grounds match R-137 to R-141; `operator`, `classified_on` and `dispute` added (m12). The "fixed list" of standards for `tests.standard` is not yet written; it belongs with the scanner tooling.
- **Test coverage:** R-135 → T-906-27; R-136 → T-906-CAL; R-137, R-138, R-139 item 1 → T-906-25; R-139 items 2 and 3, R-140 → T-906-26 (extended, m7); R-141 → T-906-10 (d), (e) and T-CAN-2. Every new requirement is covered.

## 6. The ceiling and the open items: recommended defaults

| Item | Recommended default | Reason |
|---|---|---|
| Ceiling (R-136, C-906-22) | **Accept 5.0 per 1,000 lines per lane, as a count rounded up below 2,000 lines** (applied to control (a), m8) | Just above the only measurement (4.0), so it flags a change without failing today's scanner; it decides nothing about passing, so a wrong value costs only an investigation |
| C-906-22 timing | **SHOULD before the next MILESTONE gate, MUST before the next RELEASE gate**; an open investigation is stated in the gate record | Keeps M01 moving while nothing ships with an unexplained rise in alarms |
| C-906-23 T-CLS and sample sizes | **Accept** (100 % type 1 and 2, ≥ 95 % type 3; blind set ≥ 10 plants; 4 items and 5 to 20 re-presentations per gate) | Type-1 and type-2 copies are unambiguous; the sizes are the smallest that still test the operator, which conserves credits |
| C-906-24 (a) reviewer's context | **A second scanning-only project, separate from the operator's, used only for dispute reviews; if that costs anything or cannot be isolated, the owner reviews in the VE** | A second conversation in the same project would share project memory and files, which R-140 forbids |
| C-906-24 (b) outcome rule | **Accept: the more serious class stands unless the owner records otherwise** | Fails safe, and the owner keeps the final word (ARCH-R-60) |
| C-906-25 "human operator" | **Keep the AI operator of OD-903 and the owner's decision of R-86; the operator's class is not final for F0 and F1** | Reads OD-913 as "a person, not the tool, decides", which R-86 already guarantees, without reopening OD-903 |
| M1 | **Effect, not purpose:** any sensitivity-lowering change needs a recorded owner decision not citing false alarms | Purpose cannot be checked; T-906-27 already tests effect |
| M2 | **CT-6 length bound t, not 2t; no short path for type-1 matches** | Removes the evidence-free route and makes T-CLS attainable |
| m8, m9, m10 (second part), m11 | As recommended in §3 | Small clarifications; no detection target affected |

## 7. SPEC-001 v0.5: the three answers

**Scope.** The diff touches only: the status line, R-064, R-117 (bars-per-system bullet and width-factor bullet), the R-161 `nullify` row, INV-052, §12 (three items struck and answered) and a change-log row. Nothing else changed. Confirmed.

| OD-913 answer | Where | Verdict |
|---|---|---|
| Older bars-per-system range split around a new one | R-117: an enclosing older range is split into two, each keeping its values, citing the tempo-take precedent (R-102, which does split) | Matches |
| Width factor 1000 never stored | R-117: setting 1000 removes the record; INV-052 "never exactly 1000" | Matches |
| Deleted layout removed from attachments' layout sets | R-064 and R-161 `nullify` row; empty set kept, applying to no layout | Matches. The empty-set clause is the default R25 m9 proposed ("the same empty-set rule chosen for Q-29"), so it is part of the default the owner accepted |

**INV-052 "never exactly 1000".** It follows directly. "Never stored" is a property of every committed document, which is what an invariant states; R25 m5 offered exactly this as one of its two options, and the writer applied both (the invariant and the command behaviour), which together are the plain reading of "never stored".

**Minor (not corrected; outside the parts this review may change):**
- **s1.** R-222's test list does not yet cover the three answers (an enclosing range split in two; setting 1000 removing the record; a deleted layout removed from an attachment's set, including the empty-set case). *Fix:* add them to R-222 at the next revision, or in the coders' task tests now.
- **s2.** A file or import holding a width factor of 1000 would violate INV-052 on load. *Fix:* SPEC-010 (load) and SPEC-012/SPEC-013 (import) drop such a record when reading `[confirm]`; until then, the score-model task should normalise on load.

**Verdict:** faithful to OD-913; status **Approved (owner), OD-912, with OD-913 answers** stands; no correction made.
