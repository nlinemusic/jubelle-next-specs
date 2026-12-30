# Scanner assessment: R27's findings on SPEC-906 v0.4

**Background only.** Astra's role is implementation, not repeating this review; the plain-language Part 1 below explains why the scan matters and how it will treat your code. This file reproduces R27's plain-language summary (Part 1), its measured-results section (§3) and its verdict, conditions C1 to C7, D1 to D4 and limits (§7) **word for word** from the original. The **complete original** R27 assessment (about 7,300 words, all sections including the CT-1 to CT-7 analysis in §5 and the blind set and split canary in §6) is at `references/R27-SPEC-906-v0.4-rigor-assessment.md` and the earlier review R26 at `references/R26-SPEC-906-v0.4-review.md`. Read both originals; this file is a convenience, not a replacement.

**Status of what follows.** R27 is the work of a fresh Claude agent (environment ENV-A) that did not write or review SPEC-906 and edited nothing. It is one model family's opinion. Astra is **not** asked to re-review it. **SPEC-906 v0.4 is not approved. C1 to C7 and D1 to D4 are R27's recommendations, not decisions and not specification text.** No scanner threshold, specification or decision was changed because of R27.

## What R27 had to work with (important limits)
- R27 saw **no scanner code, calibration files or outputs**. Every number in R27 comes from implementation-agent reports recorded by the coordinator. **No committed calibration record (SPEC-906 R-110) exists.** R27 labels all numbers unverified; so do we.
- The coordinator did **not** run the scanner (it must never operate it) and did not re-derive the numbers. R27's statistics (Poisson and binomial calculations, done locally by R27) have **not been independently re-checked** by anyone: please recompute them.
- The three flagged matches in the honest re-implementation controls have **never been classified** under the v0.4 tests (CT-1 to CT-7). The blind set, the split canary and T-CLS have never been produced.

## Original R27 Part 1 (plain-language summary for the owner), verbatim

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

## Original R27 §3 (measured results under both definitions), verbatim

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

## Original R27 §7 (verdict, conditions C1 to C7, D1 to D4, limits), verbatim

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
