# R27: Independent rigor assessment of SPEC-906 v0.4 (calibration, false alarms, classification)

| Field | Value |
|---|---|
| Assessed document | `specs/SPEC-906-provenance-and-similarity-scan.md` v0.4 (status **Reviewed (agent), awaiting owner approval**; commit fdf0afc) |
| Against | SPEC-906 v0.3 (ce02683), via `git diff ce02683 fdf0afc`; `DECISIONS.md` OD-902, OD-903, OD-913; review R26 (`reviews/SPEC-906-v0.4-review-R26.md`) |
| Assessor | R27, fresh agent (ENV-A); did not write or review SPEC-906; prompt `sessions/2026-12-15-R27-assess-SPEC-906-v0.4-rigor.prompt.md` |
| Date | 15 Dec 2026 |
| Measurements used | only the facts listed in the R27 prompt (implementation-agent reports recorded by the coordinator). **None is backed by a committed calibration record (R-110).** I have not seen the scanner, its calibration files or its outputs, and I treat every number as unverified |
| Web | none: no page fetched. Statistics below are standard Poisson and binomial calculations done locally |
| Specification edits | none |

---

## Part 1. Plain-language summary for the owner

**Verdict: Yes, with conditions.** The design of v0.4 is sound. It does not lower the scanner's ability to find copied code, and it handles false alarms in the right way: a person or operator checks them, and the scanner is never made less sensitive. **v0.4 is not yet rigorous enough to rely on for a first real scan**, for two reasons. First, one written test can let a short real copy be dismissed as coincidence. Second, nothing independent checks the operator's "coincidence" decisions, and you would see those only as a count. Both can be fixed in the specification. A few measurements also need to exist before the first real scan. Conditions are in Part 2, §7.

**The most important point first.** The weakest place in v0.4 is **not** the 5.0 number. It is how a real copy can be classed "F0, not evidence" (coincidence):
- **Classification test CT-6** classes any match shorter than 80 tokens (about 10 to 16 lines of code) as coincidence. It needs only one other condition: the operator found no "shared arbitrary choice". The scanner reports matches from 60 tokens. A copy with renamed variables, and even an exact copy of 60 to 79 tokens, can therefore be dismissed on its length alone, with no further evidence. Review R26 found this (its M2) and recommended a fix. The fix was **not** made; it was left for you to decide.
- Once a match is classed F0, **only the operator sees where it is**. The report gives you only the number of F0 matches. Nobody else is shown them unless the operator says "unsure". The re-checks built into v0.4 show the same past decisions to an operator again. They test whether the operator is consistent, not whether the operator is right.
- The operator is an AI from the same family as the AI that writes our code. The risk we scan for is that this AI reproduces code it has memorised. When that happens, the copied code will look to a same-family operator like "the natural way to write it". That is exactly the reason test CT-5 accepts for dismissing a match. No test can fully remove this shared blind spot. Independent checking of a sample of dismissals reduces it.

**1. Did v0.4 change a threshold from 0.5 to 5.0?** Not exactly, but your concern is justified in one respect.
- In v0.3, "no more than 0.5 false alarms per 1,000 lines" was a **pass/fail condition**. The scanner failed it (about 4 per 1,000). v0.4 **removes the number as a pass condition**. Calibration now passes on false alarms only if the operator, working blind, classes **none** of the control matches as copying. The raw number is still measured and reported every time. 5.0 is a **tripwire**: above it, an investigation must take place. It is not a pass mark.
- This does not weaken detection. The false-alarm number and the detection numbers are separate measurements. Every detection target and every scanner setting is unchanged (§4 below).
- The old 0.5 rule actually **pushed toward weaker detection**. The only scanner settings that met it lost too much ability to find edited copies (recall fell from at least 75 % to 66.7 %). v0.4 removes that pressure.
- Your suspicion is right about the 5.0 itself. It was chosen to sit **just above the one measurement we have** (4.0). The current scanner therefore does not trip it. With these small samples, it can do little more than notice a large change (§2).

**2. Was the old 0.5 well founded?** No.
- It was a first guess, never derived from evidence: v0.3 marked all its numbers "to be confirmed by calibration".
- On about 745 lines of controls, 0.5 per 1,000 means 0.37 expected false alarms. In effect the rule said "zero false alarms".
- Even a perfect zero on 745 lines would only show that the true rate is below about 4 per 1,000. The test could not prove 0.5 even when it passed. Proving 0.5 would need about 6,000 lines of controls with no false alarms at all.

**3. What the measurements show, and what is missing.**
- One measurement exists: the scanner flags 3 places in about 745 lines of honest re-implementations (about 4 per 1,000).
- Allowing for chance, the true rate could be anywhere from about 0.8 to 12 per 1,000.
- None of these numbers is in a committed calibration record.
- The 3 flagged places have **never** been classified by the new tests.
- The new split canary, the blind set and the per-lane recall tables have not been produced.
- The scanner's own "every target met" calibration test is currently marked as an expected failure.
- So **v0.4's machinery has never been run.** Its background paragraph (§5.20) states that "the scanner meets every detection target and the canary" as fact. That is not yet shown by any record.

**4. The tests CT-1 to CT-7, the blind set and the split canary**, explained in Part 2 (§5 and §6):
- They are a careful, written, ordered procedure. They are checked against planted copies as well as against honest code, which is the right design.
- Their weak points are the CT-6 short-match route already described and wording that a competent but unreliable operator could misapply.
- The sample sizes are small: 10 planted copies at calibration, 2 per gate. With these sizes, the checks can catch an operator who is badly wrong. They cannot show that an operator is reliably right.

**5. What I recommend you require before approval.**
- Fix CT-6 as R26 proposed (and close the exact-copy route).
- Change the "no lowering of sensitivity" rule so that it judges the effect of a change, not its stated purpose (R26 M1).
- Make the investigation compulsory before a gate, and add a hard upper limit that stops a gate until you decide.
- Report the honest re-implementations separately from idiom code.
- Correct the §5.20 background so that it does not state unverified facts.

**Before the first real scan (after approval):**
- A complete calibration record under the v0.4 rules, including the blind set and the split canary.
- A larger set of honest re-implementations: at least 2,000 lines, of which at least 300 lines are new and never seen in any tuning.
- An independent second check of the first real scan's coincidence dismissals.

**What no version of SPEC-906 can show (R-54).** The scan finds copied *text* only. It cannot detect:
- copied ideas, structure or algorithms written in new words;
- code copied from programs outside the comparison collection.

It is not a legal clearance. In addition, every number in its calibration comes from practice code that our own AI invented. It measures how well the scanner finds mechanical copies of that code. It does not measure how well it finds an AI's natural-looking partial reproduction of MuseScore.

---

## Part 2. Technical assessment

### 1. What actually changed

**v0.3 T-CAL-6 (pass condition):** "≤ 0.5 candidates per 1,000 lines before triage, per lane; none classed F2 or F3 by the operator". A calibration that misses any target fails (R-105).

**v0.4 T-CAL-6:**
- **Pass condition:** no negative-control candidate is classed F2 or F3 under R-137, classified blind (R-139 item 1).
- **Reported, not a pass condition:** the raw count, the lines and the rate per 1,000 lines before triage, per lane, against a **ceiling** of 5.0 per lane. Below 2,000 lines the ceiling is applied as a count rounded up. Exceeding it triggers the R-136 investigation and "never lower sensitivity".

So v0.4 does **not** change a threshold from 0.5 to 5.0. It **redefines a pass condition**:
- It deletes the numeric half of the old condition.
- It keeps and formalises the classification half. "None classed F2 or F3" was already in v0.3; it is now blind and test-driven.
- It adds a reported number with an investigation trigger. Exceeding the ceiling "is not a missed target" (R-105 item 4; R-136 item 3).

| What v0.4 guarantees | What v0.4 does not guarantee |
|---|---|
| The raw false-alarm count, lines and rate are computed and committed at every calibration and cited in every report (R-136 item 1, R-110) | Any upper bound on false alarms. The calibration passes at any rate, provided classification is right (see the hard-cap discussion in §2) |
| No change whose purpose is to cut false alarms may lower sensitivity (R-135) | That a change made for another stated purpose cannot lower sensitivity (R26 M1, unresolved) |
| False alarms are handled by a recorded, ordered, blind-checked human classification | That the classification is accurate. Only 10 plants at calibration and 2 per gate check it (§6) |
| A rate above 5.0 triggers a recorded investigation and an owner notice | That the investigation is finished before a gate relies on the calibration. It is only a SHOULD (R-136 item 4, C-906-22) |

**What 0.5 was meant to protect, and was it well founded?**
- Neither v0.3's §8 nor R-104 states a purpose for the value 0.5. R-104 calls the re-implementations "the main false-positive measure". R-72's last sentence makes the false-positive measurement one of the two inputs (with recall) by which calibration confirms R_min, g and the containment threshold.
- So 0.5 served two purposes:
  - as a **tuning constraint**, balancing recall against false alarms when the lane parameters were set;
  - as an implicit **workload and discrimination** bar: the detector should rarely flag honest convergent code.
- It was a first proposal (C-906-14: "first proposals, to be set by the M01 calibration"). No derivation is given.

**Statistical power** (Poisson approximation; candidates cluster by function, so the true uncertainty is somewhat larger):

| Quantity | Value |
|---|---|
| Expected candidates on 745 lines at a true rate of 0.5 per 1,000 | 0.37. The old rule in effect meant "zero candidates" |
| Chance of seeing zero candidates when the true rate is 2.0 per 1,000 (4 × the target) | 22 %. The old test would often pass a scanner 4 × worse than its target |
| One-sided 95 % upper bound on the rate after seeing zero in 745 lines | about 4.0 per 1,000. A perfect result could not demonstrate 0.5 |
| Lines needed to demonstrate ≤ 0.5 per 1,000 with 95 % confidence (zero observed) | about 6,000 |
| 95 % interval for the measured 3 in 745 lines | about 0.8 to 11.8 per 1,000 |

**Conclusion.**
- The old pass condition was not well founded. On the planned control sizes, it could neither be demonstrated nor reliably refuted.
- It was also set on a deliberately worst-case control set: functions re-written to do exactly what the foreign function does. On such controls a token-level detector with k = 20 is expected to find some convergence.
- Removing it as a pass condition is defensible. Your concern is right in one respect: v0.4 removed the condition after the scanner failed it, and set the new reporting ceiling at a value the scanner passes. That sequence should be visible to you, and it is. OD-913 records the decision, and the §5.20 background says it.

### 2. The technical reasoning for 5.0, and whether it is sound

**The reasoning given (R-136, items (i) to (v)) and my assessment:**
- (i) The only measurement is about 4.0 per 1,000: this is true, as reported, but it is unverified. Note also that the 745 to 747 lines **pool controls (a) and (b)**. The re-implementations alone were 577 lines. If the 3 candidates all lie in (a) (`[confirm]`), the rate on (a) alone is **5.2 per 1,000, above the ceiling as a rate**. Under the count rule (5.0 × 577 ÷ 1,000 = 2.9, rounded up to 3), 3 candidates are *at* the ceiling, not above it. Adopting R26's m8 (apply the ceiling to (a) alone) therefore leaves the current scanner exactly on the edge. That shows how closely the number was fitted to the measurement.
- (ii) The controls are a worst case, an upper bound for convergent honest code: this is reasonable for code written to the same description. It is not an upper bound for real code against MuseScore, and the spec says so.
- (iii) A change detector, set about 25 % above the measurement: as a rate this is 24 % headroom. As a count it is **one candidate** of headroom (3 measured, 4 allowed). With 747 lines:

| True rate (per 1,000) | Chance the ceiling (count > 4) is exceeded |
|---|---|
| 4.0 (unchanged) | 18 % (false trigger by chance alone) |
| 5.0 | 32 % |
| 8.0 (doubled) | 71 % |
| 10 | 87 % |
| 15 | 99 % |

  So at this sample size the ceiling **fires by noise about once in five calibrations** and **misses a doubling of the rate three times in ten**. As a change detector it is weak, though not useless: it reliably catches a gross regression such as a tokenizer collapse.
- (iv) Below 2,000 lines, use a count: this is sound. It stops one candidate from swinging the rate by 1.3. The rounding up gives a little extra headroom (an effective 5.35 per 1,000 at 747 lines). The 2,000-line switch has no discontinuity worth worrying about. "Lines" is undefined (R26 m11, open).
- (v) One value for all lanes: this is acceptable for now. Other lanes measured 0, so 5.0 is very loose for them. A rise in L-TXT or L-HASH false alarms from 0 to 3 in 745 lines would pass unnoticed, yet it would signal a real fault, because these lanes should almost never fire on honest code.

**Is 5.0 arbitrary?** Yes, in the sense that it was read off one measurement rather than derived. Its saving grace is that it **decides nothing about passing**, so a wrong value costs at most a missed or unnecessary investigation, not lost detection. Its role in safety is small. The owner should therefore not treat approving 5.0 as a statement that the scanner's false-alarm behaviour is acceptable; it only sets a tripwire.

**My recommendation for the ceiling** (`[owner]`):
1. **Report (a) and (b) separately**, and apply the ceiling to (a) (R26 m8). Set the ceiling for L-TXT, L-HASH and L-ID at **any non-zero count** on the controls, because any such candidate is investigated.
2. Keep **5.0 for L-TOK only as a provisional tripwire**, explicitly labelled "set from one unverified measurement". It expires at the first calibration with at least 2,000 lines of controls (a).
3. At that calibration, **re-derive** the ceiling from the data. I propose this rule: the ceiling is the one-sided 95 % upper bound of the baseline rate, so that exceeding it is a statistically meaningful rise. It is recorded by your decision with the measurements (R-136 item 2 already requires this).
4. No ceiling at all is also defensible, because the classification is what protects. I do not recommend it: the tripwire is cheap and is the only automatic signal of a filter or tokenizer regression.

**Is the missing hard cap a weakness? Yes, a moderate one.** Without a cap, a calibration passes at any false-alarm rate. Two risks follow:
- **(a) Operator workload.** Real runs scale with code size. At 4 per 1,000, a 100,000-line code base gives about 400 L-TOK candidates per full scan, before the commons filter and remembered dismissals (R-94). Each needs the full R-137 procedure.
- **(b) Classification pressure.** The more candidates, the more F0 decisions per operator per gate. Each is a chance to dismiss a real copy. A real copy among hundreds of convergent look-alikes is easier to miss, and the batch F0 decision of R-86 hides it from you.

A cap must not recreate the pressure to lower sensitivity, so it should **block, not fail**. I recommend:
- above a hard cap, for example 3 × the ceiling, no gate may rely on that calibration until the investigation is complete and you have decided;
- in real runs, if candidates exceed a number you set per gate, you are told before triage starts.

### 3. Measured results under both definitions

Sources: the R27 prompt's facts only. "Unverified" means no committed calibration record (R-110) exists.

| Run | Controls | L-TOK raw | Rate per 1,000 | v0.3 T-CAL-6 (≤ 0.5 and none F2/F3) | v0.4 ceiling (count) | v0.4 T-CAL-6 pass (none F2/F3, blind) | Other targets | Gaps |
|---|---|---|---|---|---|---|---|---|
| T-M01-04 | 518 lines, written by the scanner's own session (breaches R-104 (a)) | 1 | 1.93 | **Fail** (rate) | not exceeded (limit 3) | **not assessed** | reported met | controls not independent; no record; no classification |
| T-M01-04b | 13 re-implementations, 577 lines (a); about 745 lines (a)+(b) | 3 on every seed | 4.03 | **Fail** (rate) | not exceeded (limit 4); on (a) alone 3 vs limit 3: at the edge | **not assessed** | canary missed on one seed (defect) | no record; split of the 3 between (a) and (b) unknown `[confirm]` |
| T-M01-04c (current scanner) | same, about 747 lines | 3 | 4.02 | **Fail** (rate) | not exceeded (limit 4) | **not assessed**: the 3 candidates have not been classified under CT-1 to CT-7 | canary detected on seeds 1 to 4; other targets reported met | no R-110 record; "every target met" test is an expected failure; no per-lane, per-transformation recall table; split canary and T-CAN-2 not run; no blind set; T-CLS not measured |
| 04c variant: R_min 88 to 90 | same | 0 | 0 | rate met | n/a | n/a | **T-CAL-3 failed** (type-3, 20 %: 66.7 % on one seed, target ≥ 75 %) | not adopted; forbidden under v0.4 by R-135 |
| T-M01-04d: 238-entry boilerplate list | same | 3 | 4.02 | **Fail** | not exceeded | not assessed | **split-across-files type-3 recall 2 of 3 on one seed** (target 90 %) | not adopted; also forbidden by R-135 (it lowered recall) |
| Other lanes (04b to 04d) | same | 0 | 0 | met | not exceeded | n/a | n/a | per-lane records missing |

**Observations.**
- **Under v0.3** the current scanner fails T-CAL-6, and no parameter setting tried meets every target at once.
- **Under v0.4** the current scanner's calibration status is **unknown, not "passed"**. Passing needs:
  - the 3 candidates classified blind;
  - a blind set of at least 10 plants classed correctly (T-CLS);
  - the split canary and T-CAN-2;
  - an R-110 record.

  None exists.
- The recall evidence is itself thin. The decisive misses (66.7 %; "2 of 3") are **one plant** on one seed. Per-transformation recall seems to rest on about 3 plants per seed (`[confirm]`), so each plant moves recall by about 33 points. The conclusion that raising R_min costs recall is plausible and consistent with theory, but it rests on very few plants. This affects confidence in the targets themselves, not only in the false-alarm figure.
- **The §5.20 background overstates the facts.** It says "the scanner meets every detection target and the canary" and "about 747 lines of independent re-implementations". The 747 lines include idiom code (b), and no committed record shows the targets met. This should be corrected or marked unverified before you approve (condition C6).

### 4. Evidence that detection sensitivity was not weakened

I read the full v0.3 to v0.4 diff (92 insertions, 30 deletions).

| Item | v0.3 → v0.4 | Effect on detection |
|---|---|---|
| R-70 normalisation | unchanged | none |
| R-71 k = 20, t = 40, winnowing | unchanged | none |
| R-72 R_min = 60, g = 12, containment 30 % | unchanged (text identical; last sentence kept, overridden by R-135) | none |
| R-73 L-TXT 8 words / 50 characters | unchanged | none |
| R-74 L-HASH 6 lines | unchanged | none |
| R-75 L-ID 3 sub-words / 16 characters / ≤ 5 files / 3 shared | unchanged | none |
| R-69 lanes required | unchanged | none |
| R-76 commons filter rule | unchanged | none |
| R-77 parameter change only with recall evidence; never mid-gate | unchanged | none |
| R-90 look-back (t × 0.75) | unchanged | none |
| R-106 canary | sentence appended (pointer to R-141) | none (adds a check) |
| R-127 index integrity, self-recall | unchanged | none |
| R-109 when to calibrate | unchanged | none |
| T-CAL-1 to T-CAL-5, T-CAL-7, T-CAN, T-IDX, T-VAL | unchanged | none |
| T-CAL-6 | redefined (§1 above) | no direct effect on recall; removes pressure toward weaker parameters |
| R-141 split canary; T-CAN-2 | new | adds a check |
| R-135 | new | protects sensitivity (with the M1 gap) |
| R-84 to R-87, R-137 to R-140 | new or amended classification | **affect *effective* sensitivity** (below) |

**R-135 against R-72's last sentence and C-906-14.**
- R-72 still says its numbers are confirmed "by calibration (R-109) and the false-positive measurement of §8". C-906-14 says every threshold is "to be set by the M01 calibration and the first real runs".
- Read alone, both would allow raising R_min to meet a false-alarm goal, exactly as the 04c experiment did. R-135 names both and "prevails". Textually the conflict is resolved.
- Two gaps remain:
  - **R-135 only forbids a change "whose purpose is to reduce false alarms"** (R26 M1, unresolved). A sensitivity-lowering change justified by speed, by "tidying", or by "the scanner cannot reach T-CAL-3" is not covered, although T-906-27 tests effect "whatever its effect on false positives". C-906-14 and the §8 closing note still allow a target to be "changed by a recorded decision with the measurements". So lowering T-CAL-3 from 75 % to 66.7 % "because it is unreachable" is not forbidden by R-135's wording. **Fix:** an effect condition, as R26 proposed.
  - **R-72's and C-906-14's wording is left in place.** A future reader may still cite it. Adding an explicit cross-reference to R-135 in R-72 would cost nothing. Because R-72 is a protected requirement, this is your choice `[owner]`.

**Paths by which detection could be lowered without changing a detection parameter.**
- **Classification (the main path).** *Effective* sensitivity = scanner recall × probability that the operator classes a real copy F2 or F3. Recall is protected; the second factor is not, beyond the limited checks of §6.
  - **CT-6 (R26 M2, unresolved; the weakest point).** Any region shorter than 2t = 80 tokens with a CT-3 count of 0 → F0 `coincidental-short`. L-TOK candidates start at R_min = 60. Type-2 copies (renamed identifiers and literals) usually have a CT-3 count of 0, because renaming removes (b) and (c). Even a **type-1 exact copy** of 60 to 79 tokens reaches F0 here. CT-4 (b) requires at least 2t tokens *and* a CT-3 count of at least 1, so it does not catch such a copy. This also makes T-CLS internally inconsistent: blind-set plants start at t, so an operator applying CT-6 correctly fails T-CLS on short plants, and an operator who passes T-CLS has departed from the tests.
  - **CT-4 (b) and CT-5 for exact copies.** A type-1 region of 80 to 160 tokens, identical *including all identifier names*, with no distinctive identifier (R-75), comment or literal, has a CT-3 count that may be 0. Ordinary names such as `count` or `result` shared verbatim are not counted. It is then not F3, and CT-5 can class it F0 `convergent-required-shape`. Many identical ordinary names in the same order are evidence of copying that the tests ignore. **Fix:** a type-1 match of at least t tokens is never F0 or F1 without independent review (R-140). Alternatively, identifier names matching verbatim across the region count under CT-3.
  - **F0 decisions are invisible outside the operator.** Under R-79, F0 and F1 leave the VE only as counts; you decide them as a batch (R-86). Implementers can contest only pending, F2 or F3 entries (R-140 item 1 (c)), and you can ask for review of a classification you cannot locate. Unless the operator marks `unsure`, **an F0 decision on a real copy is seen by no one but the operator**. The mixed-in calibration items test the operator on calibration material, and the re-presentations test only consistency (§6).
- **The ceiling.** It cannot lower detection: exceeding it fails nothing, and the investigation's permitted actions exclude parameter changes. One textual point: for "adding a commons-filter entry ... then recalibrating", R-136 item 3 does not repeat "no recall lower than in the calibration in force", which it states for defect fixes. R-135 covers this case, because the purpose is evident, but R-136 should say it explicitly.
- **The commons filter.** R-76 forbids entries "to silence a particular finding" and requires recalibration, and R-135 forbids recall loss. Experience supports the guard: the 238-entry list lowered split-file recall and was not adopted. A residual risk remains with category (c) "common loop shapes", which is open-ended. Broad entries added at a full recalibration, with recall checked only on about 3 plants per transformation, could absorb short real copies without a measurable recall drop. **Fix:** each R-76 (c) entry must have a maximum token length below t, so that no filter entry can by itself cover a guaranteed-detection region.
- **The blind set.** It cannot lower detection directly. Its scoring could be satisfied by revising test wording after failures (R-139 item 1, last sentence). If the same few controls and plants are then re-used, the tests are tuned to the calibration set. **Fix:** after any wording revision, the next calibration uses newly drawn plants and at least some new controls.
- **Disputes.** Fail-safe: the more serious class stands (R-140 item 4), and gates stay closed (item 6). No lowering path, except your override with a reason code, which is your prerogative.

**Can a real copy be classed F0 or F1 without the required evidence, review or record?**
- **Evidence:** yes, through CT-6 (length alone) and through CT-5 on long type-1 regions (as above). For CT-5 the operator writes the behaviour description itself (calibration: the control's description; real runs: from requirement IDs, but in the operator's own words). It is a self-referential test with no check on how detailed the description may be.
- **Review:** yes. F0 is reviewed only if the operator says `unsure`, a mixed-in item happens to fail, or you ask. Nobody independent sees F0 locations.
- **Record:** no. R-138 requires an evidence record for every candidate, and that holds.

### 5. CT-1 to CT-7: method and assessment

**The method, test by test** (as the owner needs it). For each match the scanner reports, the operator answers these questions in order. The first that applies decides the class.

1. **CT-1 Shared licensed library?** Is the matched foreign code entirely inside a library that we also use legitimately (registered in `DEPENDENCIES.md`), and does our code use the same library? If yes: F1, not a problem.
2. **CT-3 is counted next, before CT-2.** The operator counts **"arbitrary choices"** the two pieces of code share. These are features the task does not force:
   - (a) the same wording in comments or messages;
   - (b) the same unusual names;
   - (c) the same specific numbers or limits;
   - (d) the same order where any order would work;
   - (e) the same handling of edge cases beyond what the specification requires;
   - (f) the same split into helper functions or the same data layout;
   - (g) the same oddity or the same bug.

   The count decides nothing by itself; later tests use it.
3. **CT-2 Dictated by a standard or by your own text?** Only if the count is 0: is everything that matches fixed by a public standard (MusicXML, MIDI, SMuFL) or by wording you specified, and can the operator name the document and section? If yes: F0.
4. **CT-4 Clear signs of copying?** Any of these: a copied comment or message together with matching code; a long exact match (at least 80 tokens) plus at least one shared arbitrary choice; three or more shared arbitrary choices together with matching code; an identical data file; a shared bug or redundant step. If yes: **F3, copying beyond reasonable doubt**.
5. **CT-5 The only natural way to do it?** Only if the count is 0: the operator writes down what our code must do (from our requirements). Is the match within one function whose whole behaviour that statement describes, so that any competent programmer would very likely write it this way? For long matches the operator must also justify the order of each group of statements. If yes: F0, "convergent".
6. **CT-6 A standard idiom, or short?** Only if the count is 0: is it a common programming idiom, or shorter than 80 tokens? If yes: F0.
7. **CT-7 Otherwise:** F2, probable copying.

If the operator is **unsure** at any step, the match is **disputed**. It stays open, is treated as copying for the gate, and goes to a second, independent operator.

**Assessment.**

| Aspect | Finding |
|---|---|
| **Overall design** | Good. It moves the question from "does this look copied?" to "which free choices are shared?". That is the right discriminator between convergent and copied code. CT-4 before CT-5 and CT-6 stops a plausible "natural shape" argument from outweighing positive evidence. Fail-safe defaults (`unsure` = disputed = F2 for gating; more serious class wins) are correct |
| **Ambiguity** | CT-3 (d) "where another order would behave the same" and (e) "beyond what the specification requires" need judgment about behaviour, and two operators can differ. CT-5's "very likely produce this token structure" is a prediction about other programmers, not a checkable fact. "Idiom of the kind R-76 (c) lists" refers to a list that, at the time of writing, was not adopted (T-M01-04d), so there is no list `[confirm]`. "Shorter than 2t tokens" does not say whether it means matched tokens or region span |
| **Gameability** | Nobody is expected to game deliberately. The risk is drift toward the cheapest path: CT-6 resolves a candidate in one step, and CT-5 lets the operator write the behaviour statement it then tests against. A more detailed statement makes more code "dictated". **Fix:** in real runs, CT-5's behaviour must be the requirement text itself (quoted by ID), not the operator's paraphrase |
| **Order effects** | Mostly well handled after R26 m1. Remaining: CT-1 is answered before CT-3, so a match that wrongly sits in a "registered component" sub-tree is never counted. This is acceptable, because labelling (R-57) is checked by the operator, but a wrong label is a single point of failure. CT-4 (b) needs a CT-3 count of at least 1, which links the strongest evidence (long exact copy) to the most subjective count (§4) |
| **Meaning of `unsure`** | Correct and fail-safe. Unmeasured: how often an AI operator says `unsure`. AI operators tend to give confident answers, and nothing rewards `unsure`. The rate of `unsure` per gate is reported only indirectly (`disputes_opened`). **Fix:** report it, and treat a gate with many candidates and zero `unsure` as a drift signal |
| **Competent but unreliable (AI) operator** | Plausible failure modes: applying CT-6 to short type-2 copies (sanctioned by the text); under-counting CT-3 (d) to (f) because a same-family model finds the copied choices "natural"; writing CT-5 behaviour statements after looking at the code; inconsistency across long queues. The blind set and mixed-in items catch gross errors only (§6). The decisive safeguard is independent review of a random sample of F0 decisions, which v0.4 lacks |
| **Calibrated against planted copies as well as controls?** | **Yes**, and this is the strongest feature: T-CAL-6 (controls must not become F2 or F3) and T-CLS (plants must become F2 or F3) pull in opposite directions in the same blind set. Limits: (1) the plants are **mechanical** transformations by a generator, not an AI's natural reproduction, so T-CLS measures an easier task than the real one; (2) the planted code's "our side" is made by a tool while the controls are written by a session, so code style may reveal which is which despite neutral names `[confirm]` (see §6); (3) CT-6 makes T-CLS unattainable for plants under 80 tokens (§4) |

### 6. Blind consistency set (R-139) and split canary (R-141)

**How the blind set works (plain language).**
- At each calibration, a tool mixes every false alarm from the honest controls with at least as many planted copies (at least 10, of every copy type, including 2 split across files).
- Every item gets a neutral name and the same kind of description, so the operator cannot tell which is which.
- Before the operator starts, the answer key is sealed: its fingerprint is committed, so it cannot be changed later.
- The operator classifies everything with CT-1 to CT-7. Then the key is opened.
- The calibration fails if any honest control was called copying, or if any type-1 or type-2 planted copy (or more than 5 % of type-3 ones) was called coincidence.

**How the gate checks work.** At every milestone, 2 planted copies and 2 honest false alarms from the practice material are secretly mixed into the operator's real work queue. Between 5 and 20 earlier "coincidence" decisions are also shown again under new names. A wrong answer, or a changed answer, opens an independent review.

**How the split canary works.**
- In every run, a tool takes an invented fragment of at least 160 tokens.
- It cuts the fragment into two halves and hides them in two different files of a copy of our code.
- It puts the whole fragment into a copy of the comparison index.
- Both halves must be found, at the right places, by two lanes. Otherwise the run counts as not run.

This proves, every time, that cutting copied code into pieces across files does not hide it from the scanner.

**Assessment.**

| Point | Finding |
|---|---|
| **Sample sizes (blind set)** | With 3 controls, the set is 10 plants plus 3 controls. Ten correct plants out of 10 only show (95 % confidence) that the operator's miss rate is below about 26 %. Twenty would show below about 14 %. T-CLS's "≥ 95 % of type-3" on perhaps 3 or 4 type-3 items is effectively "100 %", and says little about 95 %. Three controls test the false-alarm side very weakly. **Adequate as a gross check; not evidence of a reliable operator** |
| **Sample sizes (gates)** | 2 planted copies per gate: 2 of 2 correct is consistent with a miss rate up to about 78 %. Evidence accumulates only across gates, and the operator changes at every gate (R-124), so the evidence is about the procedure plus model family, not about one operator. **Too small to rely on per gate**. I recommend at least 4 planted copies per gate for the first three gates, the period in which the procedure is unproven |
| **Re-presentations** | They measure **consistency, not accuracy**. A same-family operator applying the same tests to the same region will usually repeat the same answer, right or wrong. Useful against random noise, useless against a shared systematic error |
| **Distinguishability** | Mixed-in calibration items come from invented pseudo-foreign code, while real candidates come from MuseScore and legacy code (G1, G2). Style, naming and topic may reveal test items `[confirm]`, and the group label may too (which group does a calibration item carry?). R26 m10's second recommendation (draw only unseen items) is still open. An operator who can spot test items may behave differently on them, even without intent |
| **Drift** | Listing all earlier results (item 3) makes drift visible. "Two consecutive gates with discrepancies" is a sensible trigger, but with 4 items per gate it will rarely fire |
| **Same model family (shared blind spots)** | This is the deepest limit. (1) The pseudo-foreign code and the controls are written by the same model family, so the 3 false alarms may measure "the model reproducing itself" as much as "honest convergence". (2) The threat (LR-03) is the model reproducing memorised MuseScore code. To a same-family operator such code looks like the natural answer, which is exactly what CT-5 accepts. Blind sets of invented plants cannot measure this blind spot. Partial mitigations: a person, or a different AI model family, independently checks a random sample of L-TOK F0 decisions per gate; and CT-5 uses requirement text verbatim |
| **Split canary: what it shows** | Every run proves that the pipeline maps both halves of a split verbatim copy to exact locations in two lanes. That is a good regression guard: it would have caught the T-M01-04b line-run defect. T-CAN-2 adds that all type-1 and type-2 split plants of at least 2t per part are found at calibration |
| **Split canary: what it cannot show** | It is verbatim, so it says nothing about edited split copies. Type-3 split recall stays under T-CAL-3, and the measured 2 of 3 under one tried variant shows this case is fragile. It also says nothing about splits into parts shorter than 2t: a copy cut into pieces of 40 to 79 tokens is only weakly guaranteed per part, and then meets CT-6 |
| **"2 split plants and 4 mixed-in items" enough?** | Two split plants in the blind set: enough to test that the operator does not dismiss the split halves (each half arrives as its own candidate). Four mixed-in items per gate: enough for a tripwire, not for assurance (above). Recommend 2 split plants plus at least 2 type-3 split plants in the blind set, and 4 planted copies per gate for the first three gates |

### 7. Overall verdict and conditions

**Verdict: Yes, with conditions.**
- The v0.4 *design* is the right response to OD-913: detection is untouched, false alarms are handled by an ordered, recorded, blind-checked classification, and failures default to safe.
- It is **not yet sufficiently rigorous to rely on for a first real scan**:
  - one test (CT-6) opens a documented route for short real copies;
  - F0 dismissals have no independent check;
  - none of v0.4's calibration machinery has yet produced a record.

**Needed before approval** (specification changes for a fresh specification agent, each `[owner]`):

| # | Condition | Reason |
|---|---|---|
| C1 | **CT-6:** length bound t (not 2t), and no short path for type-1 matches (R26 M2) | Closes the main route by which a real copy reaches F0 without evidence; makes T-CLS attainable |
| C2 | **Exact copies:** a type-1 match of at least t tokens is never F0 or F1 without R-140 review (or shared verbatim identifier names count under CT-3) | Identical code including ordinary names is strong evidence that the tests currently ignore |
| C3 | **R-135 by effect, not purpose** (R26 M1); R-136's filter-entry action states "no recall lower" | Purpose cannot be checked; T-906-27 already tests effect |
| C4 | **Independent sample of F0 dismissals:** at every gate, a second ENV-V reviewer (or a person) re-classifies blind a random sample of L-TOK and L-HASH F0 decisions (proposal: 10 %, at least 5, all at the first real gate) | The only check on accuracy, rather than consistency, of the decisions you cannot see |
| C5 | **Ceiling:** per control type, (a) separate from (b); 5.0 for L-TOK labelled provisional until at least 2,000 lines of (a); any non-zero count for L-TXT, L-HASH, L-ID; a **hard cap** (proposal 3 × the ceiling) that blocks gates until you decide; investigation **MUST** be complete before a gate relies on the calibration | Makes the tripwire honest and fits it to its purpose; bounds workload and classification pressure without lowering sensitivity |
| C6 | **Correct the §5.20 background**: state that the targets and canary are reported by implementation sessions but not yet shown in a committed calibration record, and that the 747 lines include idiom code | A specification should not record unverified facts as established |
| C7 | **CT-5 in real runs** uses the requirement text verbatim (IDs and quoted text), not the operator's paraphrase | Removes the self-referential step |

**Needed before the first real scan** (after approval; no spec change needed beyond C1 to C7):

| # | Condition | Reason |
|---|---|---|
| D1 | A **complete R-110 calibration record** under v0.4: the 3 candidates classified blind with evidence; a blind set; T-CLS; T-CAN-2 and the split canary; per-lane, per-transformation recall tables; seeds | Nothing in v0.4 has yet been demonstrated |
| D2 | **Enlarge controls (a) to at least 2,000 lines**, with at least 300 lines never used in any tuning run so far, written by sessions independent of the scanner's authors | The current 577 to 745 lines cannot distinguish 2 from 10 per 1,000; T-M01-04's controls breached R-104 (a) |
| D3 | **More plants per transformation** (proposal: at least 10 per transformation and size band, pooled over seeds) | Current recall evidence turns on single plants |
| D4 | A **dry run** of the full gate procedure (§7.3) in the VE on calibration material, including one dispute and one mixed-in miss (T-906-26 table-top), before the real corpus is loaded | Tests the human procedure and the isolation route (C-906-24) without exposure risk |

**Can follow** (before the first Testing release):
- the full-size calibration of R-133 item 2, with the ceiling re-derived from it;
- a different-model-family or human check of a sample of classifications;
- tests for whether calibration items can be told apart from real candidates (R26 m10);
- R26 m9 and m11.

**What v0.4 cannot show (R-54 and beyond).**
- The scan detects copied **text** (clone types 1 to 3) only. It cannot detect copied ideas, structure or algorithms in new text, or copying from programs outside the comparison collection. It is not a legal clearance.
- Its calibration measures recall on **mechanical transformations of code our own AI invented**, and false alarms on **re-implementations by the same AI family**. It cannot measure how well it finds an AI's natural, partial reproduction of real MuseScore code, or how well a same-family operator recognises one.
- The false-alarm rate on controls is not a forecast of the rate on our real code.

**Records and sources.** No web page was fetched. The repository files read were:
- `CLEANROOM.md`;
- `specs/SPEC-906-provenance-and-similarity-scan.md` (the sections named in the prompt, §5.9 to §5.14 for context, §7.3, §7.6, §8 to §11, Appendix B);
- `DECISIONS.md` (OD-902, OD-903, OD-908, OD-910, OD-913 rows);
- `reviews/SPEC-906-v0.4-review-R26.md`;
- `git diff ce02683 fdf0afc -- specs/SPEC-906-provenance-and-similarity-scan.md`;
- `git show ce02683:specs/SPEC-906-provenance-and-similarity-scan.md` (lines mentioning false positives).
