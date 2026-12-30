# Review R22 of SPEC-034 v0.1 (horizontal spacing and line breaking)

| Field | Value |
|---|---|
| Reviewed document | `specs/SPEC-034-horizontal-spacing-line-breaking.md` v0.1 (Draft, 9 Dec 2026) |
| Against | its commissioning prompt `sessions/2026-12-09-A-SPEC-034-spacing-line-breaking.prompt.md` |
| Reviewer | R22, fresh agent, not the author (prompt `sessions/2026-12-10-R22-review-SPEC-034.prompt.md`) |
| Date | 10 Dec 2026 |
| Read | SPEC-034 in full; the needed parts of SPEC-030 (§5.1 division table, R-06, R-10, R-11, EQ-03 to EQ-06, EQ-11, registry rows), SPEC-032 (R-01, R-10, R-14, R-15, R-23, R-24, R-27, R-29, R-32, R-40 to R-44, R-48, R-66, R-68, R-70, §8), SPEC-033 (R-14, R-15, R-32, R-56, R-72, R-90, R-100 to R-104), SPEC-040 (R-42, R-53), SPEC-001 (R-112, R-116, R-117, R-119, R-147, R-148), ARCH §5.6 and Q18, DECISIONS DN-20, `inputs/screened/feature-brief.md` §S, §X, §Z, §AB, `inputs/screened/condensing-requirements.md`, `inputs/user/2026-11-14 Requirements (authoritative).md` §2 |
| Web | one search (query: Gould *Behind Bars* spacing proportions); no page fetched. The result list contained pages about another notation program's internals, which were **not opened**. Nothing usable was found, so literature values stay `[confirm]` |
| Result | **0 Blocker, 6 Major, 15 Minor.** All Majors applied in SPEC-034 v0.2, plus minors m2, m4, m7, m10 and m14 (wording only). Status set to **Reviewed (agent)** |

## 1. Summary

SPEC-034 is a strong, well-reasoned draft. The spring-and-rod model, the duration function and its exact integer evaluation, the one-bar reach declarations and the answers to SPEC-032's C-032-01 and C-032-04 are sound and fit SPEC-032's incremental total-fit and first-fit. The defects are in the **cost model** (the "instructions dominate quality" guarantee of R-64 does not hold with the stated constants; penalties grow with the number of staves) and in a few **feasibility and width gaps** (an over-wide lock leaves the DP with no admissible path; no rod between the last note and the barline; tie-restatement accidentals in the wrong width; a lyric hyphen across a barline gets no room). Each fix keeps bar independence and the position-only DP state.

## 2. Findings

Severity: **Blocker** (unusable or contradicts an approved decision), **Major** (wrong result or broken guarantee in real cases; must be fixed before implementation), **Minor** (clarity, calibration, cross-document follow-up).

### Majors (all applied in v0.2)

**M1. The demerits do not make instructions dominate quality (R-59, R-64, R-05).** R-64 promises that soft instructions are honoured whenever some breaking honours them all, "V dominates every quality term". With V = 10^10 this is false: one system's (l + b)² reaches 1.2 · 10^12 at the badness cap, a negative penalty term −p² reaches −4 · 10^10 with the registry's allowed −1 000 for `rehearsalMark` and `specialBarline`, and the guarantee must hold against the **sum** over a segment, not one system. F = 10^12 has the same problem. Also 10^4 · r_fp³ reaches about 2^73 before division, beyond 64 bits, while R-05 allows 128-bit products only "during justification". *Fix (applied):* the DP value becomes a **lexicographic triple (e, v, q)** of 64-bit integers: fallback systems, soft violations, quality demerits; q per system bounded (|q| < 2^41), so a segment of up to 2^21 systems cannot overflow; badness computed in 128-bit; R-60, R-64 restated. SPEC-032-R-41's "values are 64-bit integers" and its constant δ read componentwise (listed in §4 for SPEC-032; the shift-invariance argument is unchanged because tuples under lexicographic order and componentwise addition form an ordered group).

**M2. Break penalties scale with the number of staves (R-59).** p_j multiplies each penalty by the **count** of ties, beams, slurs and syllables crossing the boundary. In an orchestral or big-band score with sustained notes tied across a barline in 30 staves, p = 100 × 20 × 30 = 60 000 and p² = 3.6 · 10^9, three orders of magnitude above the line term (10^6) and the typical badness term: S3 would accept almost any stretch to avoid a boundary that every arranger considers a normal place to break (Gould treats ties across a system break as routine `[confirm]`). A score's penalties would also differ from its parts' for the same music. *Fix (applied):* each kind counts **once per boundary when present** (indicator, not count); the summary keeps the counts (for tests and SPEC-085), the cost uses presence. This also bounds |p| ≤ 7 · 10^5.

**M3. Feasibility is incomplete for locks and endpoint semantics (R-55, R-56, R-59, R-62).** (a) R-56 says a candidate "contains no hard-forbidden position" without saying whether the endpoints i, j count; a break is made **at** i and j, so the rule must be about endpoints. (b) A lock wider than the line (R-52 names this case) is a multi-unit candidate whose interior positions are hard-forbidden and which fails the width test, so **no admissible path exists** and best[n] is undefined, contradicting S-030-R-10 and SPEC-032-R-41's "a single over-wide bar is always feasible". (c) "A single-unit candidate MUST always be admissible" would admit a single unit inside a lock. (d) v counted soft-forbidden positions "inside or at j": a keep-together range lying wholly inside a system would be counted as violated. (e) A stored break inside a lock has no precedence rule. (f) `firstFit`'s last resort "i + 1" may be inside a lock. *Fix (applied):* admissibility is decided by endpoints; the exact lock candidate is always admissible (fallback when too wide); single-unit fallback only where neither endpoint is hard-forbidden; v counts j only; a stored break inside a lock splits it, with W-034-03; first-fit's fallback is the lock or the single unit.

**M4. No rod between the last column and the end barline (R-40).** R-40 bounds the first column against the start items but nothing keeps the last column's right ink (dots, flags, displaced heads, accidentals of a second, after-graces) off the end barline. At ρ = 0 (minimum width, used by R-52 and by M in S3) and in compressed systems the barline can touch or cross a dot or flag. *Fix (applied):* a rod from the last column's right ink to the end barline's left edge of at least `spacing.noteToBarline` (new setting, default 0.500 sp `[confirm]` C-034-02); R-31 and R-61's proof are unaffected (the rod only increases widths).

**M5. Tie-restatement accidentals are put in the mid-system width (R-42, R-45).** R-42 makes them "left ink of the first column (R-30)", i.e. part of the bar's ordinary rods, but they appear only when the bar starts a system (SPEC-040-R-42), and S-030-R-06 and SPEC-033-R-104, R-56 put them in the **system-start extra**. As written, every bar following a tie with an off-key alteration is widened mid-system, and S3 cannot cost the difference. *Fix (applied):* they are first-column left ink **in the system-start form only**, and Δstart_u includes them (per staff, maximised).

**M6. A lyric hyphen across a barline gets no room; bar independence needs the split rule for text too (R-33, R-34, Q-034-04).** R-33 keeps each syllable inside its bar with `textBarlineGap` (0.25 sp), so two syllables either side of a barline may end up about 0.7 sp apart (two gaps plus a thin barline), while a hyphen needs `lyricHyphenSpace` (1.5 sp): the hyphen collides with the barline or vanishes. This is the still-open FB §S item "lyric hyphen and extender spacing". The model needs no global coupling to fix it: R-34's split rule (each bar carries half of a cross-barline rod) applies unchanged. The same split makes Q-034-04's option (b) (text hanging over a barline) implementable without breaking DP2, which v0.1's question implied it could not. *Fix (applied):* R-34 generalised to "cross-boundary rods" (ties; hyphenated syllable pairs; under Q-034-04 (b), any text pair), each half measured net of the fixed barline region; R-33 refers to it; Q-034-04 reworded so that both options are equally implementable.

### Minors

**m1. Last-system discontinuity (R-58).** A final system at 0.74 fill costs b = 0; at 0.76 it is justified and costs about 1 700 (stretch 1.32). The DP therefore slightly prefers short final systems just below the threshold. Harmless but visible in the DN-20 package. *Proposal:* keep, and check at M06 (C-034-02); alternative is b = 0 for any final system with fill in [`lastSystemMinFill`, 1]. Not applied.

**m2. R-53's "only possible through the user's instructions or a fallback" is false.** A segment whose bars are each about 60 % of the line forces σ ≈ 1.67 with no instruction. *Applied:* wording corrected.

**m3. R-50 gives the residual to "the last duration spring".** If a rod binds at that gap, enlarging the spring does not move the edge. *Proposal:* add the residual to the position of the end barline (and the items after it) directly. Not applied (no wrong output under R-05's exactness, only an unclear rule).

**m4. R-43 "No courtesy item MUST appear"** reads as a missing requirement. *Applied:* "MUST NOT". Open: whether courtesy items show before a section start inside a flow that begins a new system (a new movement) `[confirm]` C-034-11 extended.

**m5. Mid-system items across staves (R-43).** R-42 aligns each item kind across staves at system starts; R-43 does not say the same for mid-system key and meter changes (different key signatures on transposing staves). Order of a mid-system key change against a start-repeat barline at the same boundary is not stated (Gould's practice `[confirm]`). *Proposal:* align as R-42; state the order. Not applied.

**m6. Exact arithmetic size (R-05, R-20).** r^e with |e| up to 12 at a thousandths-ratio, times Q and the interpolation, can exceed 128 bits. *Proposal:* say "arbitrary precision" (bounded, a few hundred bits), or tabulate f(2^c) per class as exact rationals. Not applied.

**m7. C-034-03 decided (division of work).** On the merits SPEC-034 is right: the visibility of courtesy clefs, keys and meters at a system end is a function of (next bar's change, the switch, "is this a system end, not the flow end"), all S2/S3 data; S3 must cost it exactly (S-030-R-06); SPEC-035 (vertical and page layout) has no input to it except that every page end is a system end, which R-43 already uses for ENG-098. SPEC-035 keeps only drawing staff lines under courtesy items. **SPEC-030 §5.1's row "restated accidentals and courtesy clefs, keys and meters that depend on a break … SPEC-035 (clefs, keys, meters)" should change to SPEC-034** (listed in §4). *Applied:* R-43 and C-034-03 state the decision, pending the SPEC-030 amendment.

**m8. A(i) depends only on the start position (C-034-06).** This is a precondition of the position-only DP state, not a mere check: page templates with different text widths on odd and even pages (asymmetric margins) would make A depend on page membership, decided after S3. *Proposal:* SPEC-035 MUST either keep the line width page-independent or SPEC-034's state must grow; keep C-034-06, raise it with SPEC-035 as a requirement.

**m9. Condensed tacet staves (R-71, C-034-08).** `condensing-requirements.md` says, for a tacet group, "rests (multimeasure rest if the whole system is tacet)". R-71 reads this as whole-bar rests per bar. In a score, an H-bar on one staff across bars that other staves fill is not standard, so R-71's reading is likely right, but it departs from a screened owner requirement. *Proposal:* SPEC-082 should confirm or turn it into an `[owner]` question; SPEC-034 needs no change.

**m10. P-034-01 to P-034-04 (SPEC-001 clarifications).** SPEC-001-R-117 names bars-per-system ranges, keep-together ranges and width factors but gives no fields or types, and R-119's anchoring list names only breaks, locks and spacers. **P-034-01, P-034-02 and P-034-03 are needed** (an implementation cannot store them otherwise); P-034-01 and P-034-02 should also add those ranges to R-119's anchoring. **P-034-04 is not needed:** SPEC-001's "bars to be kept on one system" is compatible with "exactly one system", and that layout meaning belongs to SPEC-034 (R-55), not to the data model. *Applied:* §10.3 annotated.

**m11. `totalFitLockedSegments` (R-63, C-034-04).** The claim is **correct**: locks are hard single systems bounded by forced positions under every method (R-55), and ARCH §5.6 option (c) is "total-fit with short segments created by the user's own locks", i.e. a way of **using** total-fit, not a different algorithm. *Proposal:* SPEC-030 keeps the value as a documented synonym (no file has stored it yet, so removal is also safe); the DN-20 package should explain (c) to the owner in those words. No change to SPEC-034.

**m12. Q-034-01 and the old Jubelle.** The question correctly notes that the old Jubelle ignored a break inside a multimeasure rest (FB §Z: "has no effect"). It should also say that the owner's 14 Nov decision (FB §AB: copy such breaks by default with a warning and a skip option) was taken under that old behaviour; with default (a) the "skip" option becomes the way to keep a rest whole. Not applied (wording for the coordinator's owner summary).

**m13. After-grace placement (R-18).** "as that item's left ink" is unclear for grace notes after a principal: they are the principal column's **right** ink, placed before the next column or barline. *Proposal:* reword; C-034-05 stays. Not applied.

**m14. Chord symbols and Q-034-04.** Lead-sheet and rhythm-part practice keeps chord symbols within their bar; lyric practice varies. *Proposal:* when the owner answers Q-034-04, consider separate answers for lyrics and chord symbols (the default (a) for both is safe). Applied in passing with M6 (the question now invites separate answers).

**m15. R-64 "under every method" overstates `firstFit`.** A greedy breaker cannot guarantee the segment-wide minimum number of soft violations that R-64 requires when not all can be honoured; R-62 only prefers violation-free systems locally. *Proposal:* R-64's minimisation clause applies to the total-fit methods; for `firstFit`, "honoured whenever the greedy choice of R-62 finds a violation-free system, otherwise warned". Forced and hard-forbidden instructions are honoured by every method (true as written). Not applied.

## 3. Checks requested by the prompt

### 3.1 Spacing quality against the literature
- **Duration function.** Sub-linear growth (space less than proportional to duration) is the consensus of Gould, Ross, Read and Wanske, and Gourlay's model; both families (constant ratio per doubling, constant increment per doubling) are recognisable restatements; offering both is right. **Confident:** shape, monotonicity, linear interpolation between powers of two (≤ 1.5 % from the power law; dotted values slightly tight, invisible at typical sizes), exact rational evaluation. **Stays `[confirm]`:** r = √2 as the default (a common starting point; no source verified in this review), Q = 3.5 sp, the `increment` default.
- **Shortest-note rule.** Per system, by class: matches the literature's "consistent within a system" and DP3 is correct (justification depends only on ρ·k, so k changes only natural width and S3 costs). The minimum space m = 2.0 sp for the system's shortest class is plausible `[confirm]`.
- **Optical adjustments.** The stem-direction correction's **sign** is genuinely uncertain in my reading of the literature too; keep C-034-10 and decide from the owner's PDFs. The left-ink share for accidentals is sound practice.
- **Alignment.** Union of onsets across staves and voices, governing duration over all voices and Δ/d sharing (Gourlay): correct; the anchor at the normal-side notehead's left edge is standard.
- **Text widths.** Correct in principle; M6 fixes hyphens across barlines.
- **Justification and last system.** Fixed items never stretch (agreed across sources); [0.90, 1.60] and 0.75 / 0.40 are reasonable starting values `[confirm]` C-030-09, C-034-02. Nothing here would strike a working arranger as wrong, except M2 (breaks avoided at tied barlines in full scores) and M6 (cramped hyphens), now fixed, and m1.

### 3.2 Springs and rods, no rod across a barline
Bar independence holds for accidentals, grace notes and clef changes at bar starts (all inside their bar by R-18, R-30, R-32), for mid-system key and meter changes (start items of the bar), and for courtesy items and repeat forms (declared one-bar reach). It failed for (a) tie-restatement accidentals (M5: wrong form, not a coupling) and (b) text across a barline (M6). The split-rod rule (each bar carries half of a cross-barline rod, net of the fixed barline region) restores independence in both the tie and the text case at a small, conservative cost; slurs need no rods. No coupling across bars is needed.

### 3.3 Costs and DP
Integer costs: yes, after M1 (triple) and M2 (bounded penalties). Tie rule "largest i": deterministic and shift-invariant. State = position alone: valid given A(i) depends on the start position only (m8) and every term's reads are position-indexed (R-60's k and m declaration is correct: a changed unit u gives k = u, m = u − 1). W: the proof is valid (every unit's content ≥ B_min; extras never reduce a system below its content sum); with M3 the over-wide lock is covered by L_lock. `firstFit`: R-62's reads (to j + 1) match SPEC-032-R-42. `totalFitLockedSegments` = `totalFit`: confirmed (m11).

### 3.4 Division of work
Decided for SPEC-034 (m7). SPEC-030 changes.

### 3.5 Owner questions
All four are genuinely the owner's (they change what appears on the page, not just how it is computed), each has a default. Q-034-01's default **differs from the old Jubelle's tested behaviour** (it ignored such breaks), and the question says so; see m12. Q-034-02, Q-034-03 and Q-034-04: the screened inputs record no tested behaviour of the old Jubelle (FB §S lists lyric hyphen spacing as still open). M6 changes Q-034-04's framing: both options are now implementable. DN-20 stays open.

### 3.6 Testability, determinism, performance, hygiene
- Tests cover every requirement; T-034-09's exhaustive comparison must use the triple order (M1); T-034-10 must include an over-wide lock and a break inside a lock (M3); T-034-04 must include a dotted note before a barline at ρ = 0 (M4) and a cross-barline hyphen (M6, M07); new T-034-22 (penalties per boundary, M2) and T-034-23 (restatement widths, M5). Applied in §9.
- Determinism: all decisions integer, binary search on the integer representation of ρ, data tie rules: D1 is achievable.
- Performance: S3 per segment O(n · W) with W ≈ 25 to 50 and O(1) terms by per-class prefix sums of N_u[c]; S4.1's binary search ≈ 22 forward passes per system; S2 summary ≈ 80 B per unit. PT-034-01 to 05 fit SPEC-032's PT-032-04 and PT-032-02 shares and PT-032-10 ("S2 ≤ 2 bars"). Plausible; `[confirm]` C-034-13 by measurement.
- Clean-room hygiene: no notation program's internals, names or algorithms; the literature is cited by title with `[confirm]` on chapter references; no black-box claims about other programs. The "spacing ratio" wording is the inventory's. Pass.

## 4. What other documents need (not edited by this review)

| Document | Change |
|---|---|
| SPEC-030 | §5.1 division table: courtesy clefs, keys and meters that depend on a break → SPEC-034 (visibility, widths, placement); SPEC-035 keeps staff lines under them (m7). Registry: add SPEC-034 Appendix A, including the new `spacing.noteToBarline`; `breaking.method`: document `totalFitLockedSegments` as identical in result to `totalFit` (m11) |
| SPEC-032 | R-41: the DP value may be a tuple of 64-bit integers compared lexicographically, δ componentwise (M1); C-032-01 answered by SPEC-034 R-59 to R-62 |
| SPEC-035 | A(i) MUST depend only on the start position (m8, C-034-06); staff lines extend under courtesy items |
| SPEC-001 (owner-approved; proposals only) | P-034-01, P-034-02 (with R-119 anchoring), P-034-03 needed; P-034-04 not needed (m10) |
| SPEC-082 | confirm C-034-08 against the condensing requirement's "multimeasure rest if the whole system is tacet" (m9) |
| SPEC-037, SPEC-041 (M07) | text extents as R-33 needs; hyphen pairs across barlines use SPEC-034-R-34 (M6) |
| Coordinator | Q-034-01 owner summary: mention the 14 Nov Apply Part Layout decision (m12); DN-20 package: explain option (c) (m11) |
