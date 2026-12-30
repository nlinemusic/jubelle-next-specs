# Review R21: SPEC-033 (notes, chords, accidental placement and rhythm shaping), v0.1 Draft

| Field | Value |
|---|---|
| Reviewer | R21, fresh specification agent (not the author) |
| Session | `sessions/2026-12-09-R21-review-SPEC-033.prompt.md` |
| Date | 9 Dec 2026 |
| Reviewed | `specs/SPEC-033-notes-chords-rhythm-shaping.md` v0.1 (Draft), against `sessions/2026-12-09-A-SPEC-033-notes-chords-rhythm.prompt.md` |
| Checked against | SPEC-030 v0.2 (R-01, R-02, R-06, R-11 sub-steps, stage table §5.1, namespace table §5.4, R-21, R-31, R-42, R-45, R-100, R-104, EQ-01 to EQ-18, §10 hand-over table, DP7); SPEC-032 v0.2 (R-10 table, R-11, R-12, R-23, R-24, R-25, R-25a, R-26, R-28, R-47, R-68, R-70); SPEC-040 v0.2 (R-40 to R-43, R-71, R-80 to R-82, C-040-06, C-040-15); SPEC-031 (R-32, R-33, R-76, R-98, R-100, R-103, R-104, R-126); SPEC-050 (R-06, R-11a, R-36); SPEC-012 (R-53, R-67, R-73, R-109, C-12-07); SPEC-001 v0.4 (R-032, R-034, R-037, R-041, R-047 to R-049, R-051 to R-054, R-121, R-213); `FEATURE_INVENTORY.md` (NOT-007, NOT-042, ENG-006, ENG-043, ENG-083, NOT-084); `inputs/user/` (requirements §2 "Custom engraving controls", swing section, owner messages of 1 Dec, BUG-002); `inputs/screened/feature-brief.md` §B, §S, §AA |
| Web pages fetched | none. Literature points are checked from knowledge of the published books (Gould, Ross, Read, Powell, Wanske) and of SMuFL 1.4; numbers I could not verify stay `[confirm]` (§3). |
| Outcome | **0 Blocker, 8 Major, 12 Minor.** All Major fixes and Minors m1, m2, m3, m4, m7, m8, m10 applied in SPEC-033 v0.2. No Blocker remains: status set to **Reviewed (agent)**. |

## 1. Summary

The draft is thorough, well grounded and clearly independent: every placement problem is stated as an enumerate–constrain–cost procedure on integer quanta (DP5), the reasoning is given beside each rule, and the literature is cited by chapter with its disagreements named (beamed-group direction, tuplet side). Several rules check out exactly by hand: the chord-side walk for seconds and clusters (R-14), the single-note and chord stem rules (R-22), the hook directions for dotted rhythms (R-33), the key-signature steps for treble, bass, alto and tenor clefs including the low tenor-clef sharps (Appendix E, every entry verified), dots on lines (R-45), the outer-first accidental order (R-52), and the SMuFL glyph and engraving-default names used. The white-wedge constraint (R-35 H2) is a good idea: with a quarter-space grid it reproduces Ross's sit/straddle/hang positions, and it also rules out the double-beam positions that trap a staff line in the quarter-space gap between beams, which a fixed table would have to list separately.

The problems are:
- a sign error in the step formula (M1);
- S0 reading an S1 result to place rests in several voices, against the stage order and INV-01 (M2);
- two beaming-table errors a working arranger would notice at once: sixteenths joined across beats by the "join when uniform" rule, and 5/4 or 7/4 eighths beamed across three beats when the meter's beat grouping is 3+2 (M3, M4);
- an inverse-beaming property that cannot hold for every MusicXML target (M5);
- a second rounding step in cross-staff beams (M6);
- an undeclared S1 reach for cross-staff partner staves (M7);
- a `beams.minWedge` default that admits a visible wedge with thin-line fonts (M8).

## 2. Findings

Severity: **Blocker** (wrong results or an unmeetable MUST, preventing review status), **Major** (a correctness or completeness gap implementation would hit), **Minor** (an error or unclear point that doesn't change the design).

### Major

**M1. Step formula has the wrong sign (R-10).** *Location:* R-10. *Problem:* "step = 7 × (octave − o_c) + (letter index − l_c) − s_c". For the treble clef (reference G4 on step −2), G4 gives 0 + 0 − (−2) = +2, a fourth line instead of the second line. Every pitched note would be misplaced by 2·s_c. *Fix (applied):* "+ s_c", with a worked example (treble G4 → −2, B4 → 0; bass F3 → +2; alto C4 → 0; tenor C4 → +2).

**M2. S0 rest positions read an S1 result and font-dependent values (R-41 item 3).** *Location:* R-41 item 3, R-01 style footprint, INV-01. *Problem:* item 3 measures clearance from "beam (nominal: the group's R-38 envelope …)" and "stem (nominal length R-23)". R-38 is an S1 output that depends on `engraving.beamThickness` and `beamSpacing`, which are font-valued (SMuFL engraving defaults). S0 must not read S1 or any font (S-030-R-06; S-032-R-25 relies on it to keep S0 out of font invalidation; INV-01). R-01's footprint also lists `stems.*` and `beams.*` for "direction settings" only, while item 3 needs lengths. *Fix (applied):* R-41 item 3 now uses **geometry-free nominal extents in steps**, defined in S0 from settings only: stem end at the beam-side note's step ± round-up(2 × `stems.length`), extended to step 0 as R-23 item 3 says; for a beamed group, the band from the nearest to the farthest possible primary-beam position (the stem ends ± round-up(2 × `beams.maxSlant`) steps) widened by `beams.nominalBeamSteps` (new internal constant: 1 step per beam level, plus 1 for thickness, conservative for beam pitches ≤ 1 sp). R-01's footprint lists `stems.length`, `beams.maxSlant` and the constant; Appendix A marks `stems.length` and `beams.maxSlant` as read by S0. R-38's last sentence (rest extents "used by S0's rest rule") is corrected: Appendix A.3's step extents are a table of constants, not an S1 output. The exact result is still verified by the overlap checker (T-033-12).

**M3. "Join when uniform" beams sixteenths across beats (R-30 (b), Appendix A.2).** *Location:* R-30 item (b), R-31 item 2 (i), A.2 rows 4/4, 3/4, 6/4. *Problem:* the join condition is "every event in the joined span is a note of the same notated value". Eight sixteenths filling a half bar of 4/4, or twelve in 3/4 with `wholeBar`, therefore get one primary beam across the beat (secondaries broken at the beat). Gould (ch. 6, beaming in simple time) beams sixteenths by the beat in 4/4 and 3/4; the half-bar (and whole-bar 3/4, half-bar 6/4) grouping is an allowance for **eighth notes only**, and Q-033-01 presents it to the owner that way ("Rhythms with sixteenths … are beamed by the beat either way"). The spec contradicts its own owner question. *Fix (applied):* `joinWhenUniform` applies only when every event of the joined span is a note with exactly **one** beam (an eighth, not dotted, not in a tuplet), stated in R-30 (b), R-31 (i) and the record type; T-033-08 adds the eight-sixteenths case.

**M4. Derived beaming for simple meters with combined beat groups (R-30, A.2 "other: derived").** *Location:* R-30 last sentences; A.2 row "other". *Problem:* the derived record takes `primary` = the meter's beat grouping (M R-032). For 5/4 entered as 3+2 (beat grouping 3/4, 2/4) or 7/4 as 2+2+3, every group of eighths up to three quarters long gets one beam. In x/4 and x/2 meters the beat is the denominator's note, and eighths are beamed by that beat (Gould ch. 6, irregular and additive meters: the grouping of beats is shown by the beaming of beats, not by beaming across them). Only for eighth and shorter denominators (5/8, 7/8, 2+2+3/8) is the group itself the beamed unit. *Fix (applied):* derivation rule restated: for meters whose denominator is 8 or shorter, `primary` = the beat groups; for denominator 4 or longer, `primary` = one span per denominator unit, except compound groups (numerator a multiple of 3 greater than 3), which use the dotted unit; `joinWhenUniform` none; `secondary` = `primary`. A.2 gains rows for 5/4 and 7/4 (by the quarter); `[confirm]` C-033-17 extended.

**M5. The inverse-beaming property is not true for every target (R-121, INV-08, T-033-19).** *Location:* R-121, INV-08, T-033-19. *Problem:* the property "applying R-31/R-32 to the returned modes reproduces the target's joins at every level" is claimed for any target, and T-033-19 tests random targets. But stored modes cannot express everything MusicXML can: (a) a beam across a tuplet boundary that R-31 (ii) forbids (R-32 then ignores `continue` with W-033-01); (b) a beam joining an event that R-31 item 1 says is not beamable (a quarter or longer, a grace note with a principal, a rest when `beams.acrossRests` = `never`, a space); (c) a join at level k without a join at level k − 1 (possible in MusicXML, not in the model's nested levels); (d) hook directions (already noted). A random test would fail. Separately, the sentence "A `none` chosen for event i is revisited at event i + 1 if the target beams i + 1 to i" is self-contradictory (if the target beams i + 1 to i, event i is beamed and `none` was not chosen). *Fix (applied):* R-121 defines the **representable** targets (no join of a non-beamable event, no join across a tuplet boundary against R-31 (ii), levels nested); a non-representable target is first reduced to its nearest representable target (drop the offending joins, nest levels by taking the smallest joined prefix) and SPEC-012 reports an `approximated` entry; the property and INV-08 are stated for representable targets; T-033-19 generates both kinds and checks the reduction. The contradictory sentence is replaced by the rule that actually needs stating: a `none` on event i also breaks the pair (i, i + 1), so at i + 1 J_c is computed with it (the left-to-right recomputation already does this).

**M6. Cross-staff beams round twice (R-37).** *Location:* R-37. *Problem:* S4 outputs the geometry at D₀ in quanta (a derived beam y at a stem's x is already rounded once, R-130), and SPEC-035 then adds round(κ × (D − D₀)). For κ = ½ vertices this is two roundings of one value, against S-030 DP7 and SPEC-031-R-100, and the result can differ by 1 q from a from-scratch evaluation at D, which breaks the "pure function of D" claim. *Fix (applied):* S4 outputs each κ = ½ vertex as an **exact rational** y at D₀ (κ = 0 and κ = 1 vertices may be integers, since adding an integer D − D₀ needs no rounding); SPEC-035 computes y = round(y_exact + κ × (D − D₀)) once, half to even. Also (Minor m10, applied with it): D_min must also keep the beam's ink clear of both staves' outer lines by `beams.crossStaffClearance` (new, default 0.5 sp `[confirm]`), otherwise a small gap puts the beam inside a staff where H2 was never checked.

**M7. S1 reach for cross-staff partner staves is not declared (R-04).** *Location:* R-04. *Problem:* S1 reads "S0 results … of partner staff-bars for cross-staff events printed here", but R-04 declares no reach, and SPEC-032-R-10's S1 row says "own unit". The planner finds candidates by declared reach (S-032-R-23); an edit to a cross-staff event's home staff-bar must make the printing staff's S1 unit a candidate. SPEC-032-R-70 requires every lead to declare reach. *Fix (applied):* R-04 gains a Reach row ("own staff-bar; the partner staff-bars of the same instrument in the same bar, for cross-staff events printed here") and the matching Unit/Reads wording. SPEC-032-R-10's S1 row needs the same amendment (listed in §4).

**M8. `beams.minWedge` = 0.2 sp admits a visible wedge with thin staff lines (R-35 H2, Appendix A).** *Location:* R-35 item 4 H2; A.1 `beams.minWedge`; C-033-08. *Problem:* inside the staff the only position on the quarter-space grid that H2 must exclude is the "quarter off" position, whose gap to the nearer line is 0.25 sp − half the staff-line thickness. With Bravura-like lines (0.13 sp) that gap is 0.185 sp and 0.2 excludes it; with a font whose staff lines are 0.08–0.10 sp it is 0.20–0.21 sp and is accepted, giving exactly the thin wedge EQ-16 forbids. The legitimate positions (sit, straddle, hang) leave gaps of at least about 0.33 sp to the other neighbouring line for beam thicknesses up to 0.6 sp. *Fix (applied):* default 0.300 sp, with the reasoning above added to R-35's reasoning (a threshold between the excluded quarter-off gap, < 0.25 sp for any line thickness, and the smallest legitimate gap, ≥ 0.33 sp for beams ≤ 0.6 sp thick). Still calibrated at M06 (C-033-08). I checked the arithmetic of the sit/straddle/hang derivation for single and double beams; it holds.

### Minor

**m1. End repeat barline (R-103).** "start and end repeats (thick–thin plus `repeatDot` …)": an end repeat is thin–thick with the dots on its left (Gould ch. 1, barlines). *Fix (applied):* worded per kind.

**m2. Footprints incomplete (R-01, R-04).** S1 builds the tie and hook rods (R-90) from `ties.minLength`, `ties.innerGap` and `beams.hookLength`, which R-04's footprint omits; S0's footprint needs the lengths of M2. *Fix (applied).*

**m3. Invalidation table misses override and S4-only rows (R-06).** Missing: a layout override on a SPEC-033 item (tie placement and stem hide → S0.3 and onward of its staff-bar; beam slope, stem length → S4 of the containing system); an S4-only setting (`beams.slantPerStep`, `ties.outerInset`, …) → S4 of the systems in scope; a tuplet's display option → S0.3. *Fix (applied).*

**m4. Beam groups continuing over more than one barline (R-01, R-02 item 5).** S0 reads only the next staff-bar, but R-24 decides direction over "the group's notes". *Fix (applied):* the first bar of a cross-barline group decides direction over its own events and the next bar's events of the group; later bars inherit it through the context (item 5).

**m5. Tie direction when the tied notes' stems differ (R-70).** Gould (ch. 2, tie direction) notes that when the two notes' stems point different ways the tie usually curves above; R-70 (3) uses the source note only. *Not applied*: added to C-033-13 for the literature check (applied as a `[confirm]` only).

**m6. Stage-wording alignment with SPEC-030 (for SPEC-030).** S-030-R-11's S0 sub-step (3) does not name tie directions, and S4 sub-step (2) does not name tie endpoints, although the stage table (S4 row) does. SPEC-036 in S4 sub-step (4) may need to move endpoints computed in (2) to enclose or avoid articulations of (3) (EQ-17). *Not applied in SPEC-033* (wording belongs to SPEC-030 and SPEC-036; listed in §4).

**m7. Hidden stems (P-033-01) need stated consequences (R-23, R-26).** A stem hidden by the override of P-033-01 must also suppress the flag, and the event must not be beamed (it breaks the group like `none`); and because overrides are stored per layout (M R-121), SPEC-012's import must write it in every layout of the score (score and parts) for `stem none`. *Fix (applied):* new R-23 item 6; the SPEC-012 point is listed in §4. P-033-01 itself needs **no** SPEC-001 change: M R-121 already lists "visibility in this layout" and M R-213 already allows derived keys with a role list owned by SPEC-03x.

**m8. Services need an entry context for an arbitrary range (R-120).** At M04 there is no pipeline; the services must derive the entry context (clef, key, meter from the stored maps; incoming ties and beam groups from the previous bar's content) themselves. *Fix (applied):* one sentence in R-120.

**m9. 6/8, 9/8, 12/8 secondary beams.** Gould allows breaking the sixteenth beams of a dotted-quarter group into eighth units to show the subdivision; the table leaves them unbroken (also acceptable). *Not applied:* added to C-033-17 as an optional record the owner may prefer.

**m10. Cross-staff beam clearance from staves (R-37).** Applied with M6.

**m11. Rounding mode named (R-130).** "Half to even" agrees with SPEC-031-R-100; fine. No change.

**m12. T-033-05 property wording.** "Reflecting all steps … flips every derived direction except middle-line ties": with `stems.middleLine` = `followNeighbours` the neighbour rule also reflects; the exception is only the full-tie default. Wording note for the test author; not applied.

## 3. Literature check (item 1)

Confident (agrees with Gould, Ross, Read as I know them):
- stems up below the middle line, down above, middle line down by default; chords by the outer note farther from the middle line, majority on a tie (R-22); octave stem length 3.5 sp and extension to the middle line (R-23 items 1, 3);
- seconds: lower note left of the stem pair, clusters alternating (R-14); shared unisons only for identical heads and dots (R-15 items 1, 3);
- beat 3 of 4/4 never hidden; compound meters by the dotted beat; additive /8 meters by their groups; 2/2 by the half (with M3, M4 applied);
- dotted rhythms' hook directions (R-33);
- beams follow the outer notes, flat for equal ends and concave groups, slant 1/4 sp per step up to about 1 sp; quarter-space quantisation inside the staff leading to sit/straddle/hang (R-35, with M8);
- dots always in spaces, line notes' dots above (lower voice below) (R-45);
- accidental order top, bottom, then inwards; octaves aligned (R-52, R-53);
- tuplet bracket omitted when the beam covers exactly the tuplet; brackets for unbeamed tuplets (R-60);
- tie direction opposite to the stem, voices outward, chords split (R-70);
- key-signature order and steps for treble, bass, alto and tenor clefs (Appendix E, verified entry by entry); cancellation of only what changes, all when going to C (R-101);
- rests in several voices moved by whole spaces (R-41 item 3); whole rest from the fourth line, half rest on the middle line (R-40).

Remain `[confirm]` (as the spec says; I agree): every numeric default marked †, in particular `beams.minStem` and its +1 beam pitch per extra beam, `stems.extraPerFlag`, the outward-shortening progression, `rests.mergeIdentical`, the 0.65 grace and 0.75 cue scales (some editions use about 2/3 for cues), `clefs.changeScale`, the side of the up-stem voice in an offset second (R-15 item 2: up-stem voice to the right is the common practice, but it should be checked against Gould ch. 2 figures), the middle tie of an odd chord, and the new m5 point.

Swing context: the owner's requirement keeps written eighths unchanged under swing (requirements, "Automatic swing marking"); nothing in SPEC-033 depends on swing, and the big-band half-bar grouping of eighths is Q-033-01. Correct as written.

Would a working arranger find anything wrong? Before the fixes: yes, M3 and M4 (sixteenths over the half bar; 5/4 eighths in sixes). After them, no remaining rule contradicts common practice; the `[confirm]` numbers decide the look, not the correctness.

## 4. Scope (item 2), services (item 3), interfaces (item 4), owner questions (item 5), testability and hygiene (item 6)

**Scope.** SPEC-030 §5.4 assigns the namespaces `clefs.`, `keys.`, `meters.`, `barlines.` to SPEC-033; its class table puts clefs, keys, meters and barlines in class A with rules in S1/S4 by SPEC-033 and SPEC-035; ROADMAP M06 lists them; SPEC-040 §1.2 names SPEC-033 for key-signature drawing. The added §5.12 is therefore in scope. It draws one-staff shapes only and leaves courtesy decisions, positions at system ends and joined barlines to SPEC-035, multi-bar rests to SPEC-034, tie curves to SPEC-036 and articulation placement to SPEC-037. No overlap found.

**M04 services.** `beamGroups` (with hooks, for export `beam` levels including `forward hook`/`backward hook`), `beamModesFor`, `stemDirections`, `tieDirections` and `tupletDisplay`, with SPEC-040-R-82 (`wouldShow` for `@print-object="no"`, `resolvedAccidentals`), cover SPEC-012-R-53, R-67, R-73 and R-109. With M5 and m8 applied, the inverse-beaming round trip is sound for representable targets and reports the rest.

**Interfaces.** One rounding: R-130 and R-12 follow SPEC-031-R-98/R-126 and SPEC-050-R-06; M6 removes the one double rounding. Incremental: with M7, m3 and m4 applied, R-06's rows match the declared reads and reach.

**Owner questions.** Q-033-01 to Q-033-04 are genuine house-style choices a composer-arranger would make, each with a default and an engraving-rule escape. They are the owner's. P-033-01 is handled without changing SPEC-001 (m7).

**Testability, determinism, performance, hygiene.** Tests cover every requirement group; T-033-08 and T-033-19 are extended by M3 and M5. Determinism: integer and rational arithmetic, fixed candidate order, data tie-breaks (R-130, R-35 item 6). Performance: R-35's candidate count (about 30 positions × 5 slants, doubled outside the staff) fits PT-033-05's 10 µs. Hygiene: no program's code, names or algorithms; the only black-box behaviour is the owner's screened FB items, labelled. Clean.

### What other documents need (not edited here)
| Document | Needed |
|---|---|
| SPEC-032 | R-10 S1 row: reach "own staff-bar and partner staff-bars of the same instrument in the same bar (cross-staff)" (M7). |
| SPEC-030 | R-11: S0 sub-step (3) names tie directions; S4 sub-step (2) names tie endpoints, and (4) allows SPEC-036 to adjust them for enclosed or avoided marks (m6); C-033-10 and C-033-11 wording as listed in SPEC-033; EQ-16 threshold now proposed 0.3 sp (M8, C-030-16). |
| SPEC-035 | Evaluate cross-staff vertices once from exact rationals with κ; honour D_min including `beams.crossStaffClearance` (M6, C-033-06). |
| SPEC-012 | `stem none` → hide override on (event, `stem`) in every layout of the score, once SPEC-033 is approved (m7, P-033-01); non-representable beamings reported `approximated` (M5). |
| SPEC-036 | Ties: the m5 rule (stems in opposite directions) if confirmed; endpoint adjustment in S4 (4) (m6). |
| SPEC-901 | Resolved-notation dump (C-033-12), unchanged. |
