# Review R23 of SPEC-035 v0.1 (vertical and page layout)

| Field | Value |
|---|---|
| Reviewed document | `specs/SPEC-035-vertical-page-layout.md` v0.1 (Draft, 10 Dec 2026) |
| Against | its commissioning prompt `sessions/2026-12-10-A-SPEC-035-vertical-page-layout.prompt.md` |
| Reviewer | R23, fresh agent, not the author (prompt `sessions/2026-12-10-R23-review-SPEC-035.prompt.md`) |
| Date | 10 Dec 2026 |
| Read | SPEC-035 in full; the needed parts of SPEC-032 (R-10 table, R-14, R-15, R-24, R-25a, R-29, R-33, R-43, R-43a, R-63, R-66, R-70, §8), SPEC-033 (R-37, R-38, R-103, C-033-06), SPEC-034 (R-03, R-40, R-42, R-43, R-55, R-56, R-60, C-034-03, C-034-06, P-034-02), SPEC-030 (R-02 table, R-04, R-06, R-08, R-22, EQ-06, EQ-07, EQ-18, registry rows `staves.hideEmpty`, `brackets.braceMaxWidth`), SPEC-031 (R-75, R-100, R-104, R-105), SPEC-050 (R-01, R-30, R-31, R-34), SPEC-051 (R-15, R-16, R-64), SPEC-040 §1.2, SPEC-001 v0.4 (R-014, R-031, R-112, R-116 to R-118, R-120, R-124, R-125, R-147), SPEC-900 (A.2 ensembles, A.6 reference styles, BB-18 rows), SPEC-901 (R-159), `DECISIONS.md` Part 3, `FEATURE_INVENTORY.md` (ENG-025 to ENG-031, ENG-058, ENG-074 to ENG-077, ENG-094, ENG-096, ENG-098, APP-119 to APP-125, BUG-003), `inputs/screened/feature-brief.md` §A, §Q, §R, §W, §X, §AJ, `inputs/user/` (big-band template, layout headings) |
| Web | none: no search, no page fetched. Literature values stay `[confirm]` (C-035-01) |
| Result | **0 Blocker, 6 Major, 12 Minor.** All Majors applied in SPEC-035 v0.2, plus minors m2, m3, m5, m6, m7, m8, m9 (wording and small rules). Status set to **Reviewed (agent)** |

## 1. Summary

SPEC-035 is a careful and complete draft. The stage declarations, the contour (skyline) gap rule with settings as floors, the page-independent available width, the separate S5b bounds unit, the greedy page builder with one-system look-ahead and bounded look-back, the integer justification and the cross-specification answers fit SPEC-032's contract. The design is visibly independent: it reasons from the stage order, from Knuth's page builder and from Plass's argument against global pagination, and the only black-box material (the current Jubelle's Page turns tool, FB §W) is labelled.

The defects are: (1) items anchored **between** two staves (keyboard dynamics, cross-staff beams) get no room; (2) the incremental re-join ignores that a page's decision reads the **next** page's first system; (3) the height bounds miss items that exist already at M06; (4) the **default staff distances** make both reference ensembles overflow their pages, which also answers the big-band question; (5) two-sided parts have no way to start on a left-hand page; (6) the turn summary counts a note tied across the turn as rest, and S5b's declaration is incomplete.

## 2. Findings

Severity: **Blocker** (unusable, or contradicts an approved decision), **Major** (wrong result or broken guarantee in real cases; must be fixed before implementation), **Minor** (clarity, calibration, cross-document follow-up).

### Majors (all applied in v0.2)

**M1. Items between two staves get no room (R-40, R-42, R-45, R-60).** R-40 removes every item anchored between two staves (0 < κ < 1) from the skylines, and no clause of R-42 reserves room for them. Such items are common and expected by any pianist: dynamics and hairpins centred between the staves of a grand staff (Gould, keyboard chapter, `[confirm]` C-035-01), and the κ = ½ parts of cross-staff beams, for which R-42 (4) only checks SPEC-033's D_min (beam clear of the staff **lines**), not of the staves' other ink (a ledger-line chord, a dynamic). As written, a hairpin between the staves can sit on a low treble-staff chord's ledger lines while INV-035-03 reports the gap as clear. *Fix (applied):* new R-42 (6): each printed item anchored between a and b must keep `staves.minClearance` from B_a(x) and T_b(x) over its columns, with its vertices evaluated at d by R-44's form y + κ(d − D₀); both distances grow with d when 0 < κ < 1, so the smallest d is well defined and found per column in closed form. R-60 item 2 adds the same constraint with the staves' stacked extents to g_U; R-45 notes the keyboard case; T-035-01 and T-035-03 extended. Collisions **among** between-staff items stay SPEC-038's and SPEC-041's.

**M2. Incremental re-join ignores the look-ahead (R-84, R-85; S-032-R-43a).** Page p's decision reads the first system of page p + 1 (the fit test that sets k_max, and rest_start for the turn rule). SPEC-032-R-43a restarts at "the page holding the first system whose bounds … changed"; if that system is the first system of its page, the page **before** it read it as look-ahead and may now end differently (for example, a changed rest at the start of page 4 makes the turn after page 3 good or bad). Restarting one page late breaks SPEC-032-INV-01 (incremental = fresh). R-85 also did not say that a re-join is valid only past the last changed item. *Fix (applied):* R-85 now states the restart rule (the earliest page whose decision read a changed input, including its look-ahead and the frames before it) and the re-join rule (same first item, same page state, and the page starts after every changed item); T-035-08 adds the case. SPEC-032-R-43a should cite R-85 (listed in §3).

**M3. The height bounds miss items present at M06 (R-60).** R-60 item 2 adds class B and C items to the stacked extents only "from M07", but bar numbers (class C, R-36) and instrument names (R-40 puts them in the skylines; a two-line long name or one centred on a grand staff can reach beyond the staff) are produced at M06. A bar number above the first staff therefore makes a > a_U, and INV-035-01 fails on the first M06 golden with bar numbers shown. *Fix (applied):* the stacked extents include **every** item S4 can produce at the milestone in force, with names and bar numbers from their text styles' line metrics; T-035-07 runs at M06 with bar numbers and multi-line names.

**M4. The default staff distances overflow both reference ensembles; the big-band finding (QT-035-04, Appendix A).** I checked the author's arithmetic and it is right: 11 × 17 in landscape, 12.7 mm margins, 5.5 mm staves (sp = 1.375 mm) give 254.0 mm = 184.7 sp; 18 five-line staves take 72 sp; the 17 gaps are 13 within sections, 1 within the piano, 3 between sections; with 6.0 / 5.0 / 7.5 sp and 4 + 4 sp at the page edges they need 113.5 sp against 112.7 sp available, so even **empty** staves do not fit. The same defaults fail ORCH-40 harder: 11 × 17 portrait at 5 mm gives 325.1 sp; 40 staves take 160 sp; 31 within-group, 3 within-instrument (harp, piano, celesta) and 5 between-group gaps need 238.5 + 8 sp, i.e. 406.5 sp, 25 % too tall; even at 4 mm staves (406.4 sp) they are 0.1 sp too tall. Since SPEC-900 A.6 measures BB and ORCH "at the engraving defaults of SPEC-030", every reference page would be a W-035-01 overflow, QT-035-01 (EQ-07) could never pass on them, and PT-035-02/03/05 would measure a degenerate one-system-per-page layout.

The defaults also contradict the spec's own principle VP2: settings are **floors**, contours widen gaps where ink needs it, and justification (R-92) spreads the page. Large floors only help small scores, which justification fills anyway; they break every large one. *Fix (applied):* general defaults `withinGroup` 6.0 → **4.5** sp and `betweenGroups` 7.5 → **6.0** sp (`withinInstrument` stays 5.0 because grand-staff dynamics live in that gap). With these, empty BB-18 needs 161.5 sp of 184.7 (23 sp to spare). The big-band question belongs partly to SPEC-081, which owns house-style content, but SPEC-035 owns the settings and their arithmetic. So the review adds an **informative Appendix B** with a concrete big-band house-style proposal and its budget, and T-035-15 uses it:

| Setting (big-band score) | Proposed | Reason |
|---|---|---|
| page, staff size | 11 × 17 in landscape (owner T1); 5.5 mm (SPEC-900 A.6 value; the owner's own charts decide, FB §A) | — |
| margins top / bottom; inner / outer | 10 mm / 10 mm; 12.7 mm / 12.7 mm | gains 3.9 sp of height; width is not the constraint |
| `staves.distance.withinGroup` | 4.5 sp | one staff height plus a little; contours add room for shouts and dynamics where needed |
| `staves.distance.withinInstrument` (piano) | 5.0 sp | dynamics between the hands |
| `staves.distance.betweenGroups` | 6.0 sp | "wider between sections" (FB §X) |
| `staves.distance.extraAbove`, rule for the rhythm-section group | 2.0 sp | "extra room above the rhythm section", chord symbols above the piano (FB §X, APP-119) |
| `staves.minClearance` | 0.5 sp (0.69 mm) | tighter ink clearance, usual in dense charts; readable `[confirm]` owner PDFs |
| `pages.firstStaffDistance`, `lastStaffDistance` | 3.0, 3.0 sp | the real top is set by the rehearsal and tempo marks above the saxes (a ≈ 6 sp) |
| title frame on page 1 | ≤ 12 sp (16.5 mm): title, composer and arranger on one band | page 1 must still hold all 18 staves |

Budget (estimates for a and b `[confirm]` on BB-DENSE): pages after the first: H_m = 259.4 mm ÷ 1.375 = 188.7 sp; floors 72 + 58.5 + 5 + 18 + 2 = 155.5 sp, top a ≈ 6, bottom max(3, b ≈ 3) → 164.5 sp; **24 sp (33 mm) to spare** for contour growth. Page 1: + 12 sp frame + 2 sp frame gap → 178.5 sp, 10 sp to spare. My rough estimate of the densest tutti's contour growth (lead-trumpet shout four ledger lines up over the bari's dynamics, trumpets 2–4, sax soli, trombones in the tenor range, guitar chord symbols over the piano's left hand) is 20–24 sp at full 0.75 sp clearance. Skylines reduce it, because the worst ink of adjacent staves seldom shares a column, and 0.5 sp clearance saves up to 4 sp more. So the proposal fits with acceptable clearances on all but the most extreme page, where W-035-01 reports it honestly. If BB-DENSE still overflows, the remedy is a 5.0 mm staff (+19 sp), a look change that the owner decides on his PDFs (EQ-15). With the 12.7 mm margins of SPEC-900 A.6 the spare is 20 sp (pages 2+) and 6 sp (page 1).

**M5. Two-sided parts cannot start on a left-hand page (R-75, §4 turn boundary).** R-75 fixes the side by the displayed number's parity, so page 1 is always a right-hand page and in a two-sided part the first turn falls after page 1. A two-page part, which players set side by side, is therefore treated as having a turn, and R-83 may move up to two systems to page 2 for it (warning W-035-03 if no rest is found). Starting a short part on a left-hand page, so that pages 1–2 face each other, is a common part-preparation practice (Gould, parts chapter, `[confirm]` C-035-01). The screened Page turns tool (FB §W) uses "after odd pages", which this keeps as the default. *Fix (applied):* new setting `pages.firstPageSide` (`byNumber` default = v0.1's rule, `right`, `left`); the side drives margins, templates and turn boundaries; page numbers are unchanged; owner question **Q-035-05** added; T-035-09 and T-035-12 extended.

**M6. The turn summary counts a held note as rest; S5b's declaration is incomplete (R-82, R-03).** (a) rest_start is "the time from the system's start to its first **onset**". A note tied (or held) from the last system of page p into page p + 1 has rest_end(k) = 0 but rest_start(k + 1) = the tied note's length plus any rest after it, so a turn **during** a held note can be rated good. (b) Cue notes are printed but not played: whether they count as sounding was unstated, which matters because parts put cues exactly before entries after long rests (ENG-094). (c) The ms conversion needs the tempo in force at the system's start, which comes from earlier bars; R-03 lists "the tempo map" as a read without saying how it enters the trace, and SPEC-032-R-70 requires each lead to declare unit, reach, context, footprint, rounds and warnings, which R-03 did not. *Fix (applied):* rest_start ends at the first sounding note, including a note tied or held into the system; cue notes don't count as sounding; the start tempo is read as a **prefix value** (SPEC-032-R-33 needs this kind added, §3); R-03 completed (identity, reach own system, context, footprint, no rounds, no warnings). T-035-09 extended.

### Minors

**m1. PT-035-02 and S5b in SPEC-032's budget (§8).** SPEC-032 §8 gives S7 (affected page) ≤ 0.3 ms for ORCH and ≤ 0.2 ms for BB; PT-035-02 states 0.3 ms for both. S5b has no row in SPEC-032's per-edit table; one system's S5b (≤ 0.2 ms) must come from the reserve (0.9 / 0.6 ms). *Applied:* PT-035-02 split per document; PT-035-04 notes the reserve; SPEC-032 to add the row (§3).

**m2. Name classes (R-21, R-31).** R-20 creates the class `longNames` only when `instrumentNames.atSectionStart` = `long`, but R-21 and R-31 then show long names there only "when `instrumentNames.first` = `long`", so with `first` = `short` the setting has no effect. Also, the name column must include the names of **every instrument a staff holds in the flow**; big-band saxes doubling flute and clarinet change their short names mid-flow. *Applied:* R-21 and R-31 reworded.

**m3. R-23 placement wording.** "Placed at the page's inner-or-left margin" is ambiguous on even pages. *Applied:* systems are placed at the page's left margin (inner on right-hand pages, outer on left-hand pages).

**m4. Literature values.** Every cited number and practice (Gould, Ross, Read, Powell) is from memory and marked `[confirm]`; that is honest and enough for a draft. The values I am confident of as practice (not as cited numbers): dynamics below instrumental and above vocal staves; lyrics below; tempo and rehearsal marks topmost, repeated over section staves in large scores; braces for keyboard staves hidden and shown together; no initial barline on a single staff; barlines broken between families and not drawn through vocal staves; turns at rests; filled pages with evenly spaced systems. Uncertain and kept `[confirm]`: every numeric default, bracket versus brace column order inside a bracketed section, rehearsal mark versus tempo stacking, divider thresholds, and B4 (ISO 250 × 353 mm or JIS 257 × 364 mm). No change.

**m5. Joined barlines wording (R-35).** "Never across a gap between groups that are joined only at different levels" is hard to apply. *Applied:* a join crosses a gap when the **innermost** group containing both staves joins barlines (or an override says so).

**m6. Bar number on a flow's first system (R-36).** `everySystem` omits the number on a flow's first system even when the flow does not start at bar 1 (a continued numbering, a flow starting at bar 49). Showing it then is the usual practice. *Applied:* omitted only when the first displayed number is 1 (or the bar is a pickup).

**m7. Divider position (R-37).** "At the left margin" could put the glyph outside the text area, which EQ-07 forbids (R-122 does not list dividers). *Applied:* at the left edge of the text area, inside the margins. Dividers at both margins, which some publishers use, are a possible later setting (not added).

**m8. EQ-18 amendment incomplete (§5.14).** The requested wording covers EQ-18's "no room for the next system" clause, but its `pages.minFill` clause also fails for pages ended by a stored page break and for R-83's look-back (fill down to `pages.backtrackMinFill` = 0.5). QT-035-02 already exempts both. *Applied:* the requested amendment text covers both clauses.

**m9. Keyboard rows in the stacking table (R-45).** The table did not say that a grand staff's dynamics usually stand between the staves. *Applied:* a note under the table, referring to R-42 (6).

**m10. Combined parts and the turn rule (R-102).** For a layout showing two players (a combined part), "silence over all staves" requires both to rest, which is conservative (only one of two players at a stand turns). Acceptable as a default; SPEC-085 may refine it. Not applied.

**m11. Justification remainder (R-92).** With weights above 1, the last "one quantum each" step may leave a few quanta, which go to the bottom (step 3). Harmless (well under 0.01 sp); INV-035-05 holds. Not applied.

**m12. Orchestral reference size (SPEC-900 A.6).** Even with the new defaults, ORCH-40 at 5 mm on 11 × 17 needs 352.5 sp of 325.1 with empty staves. Large published scores use smaller staves; at 4 mm it fits with 54 sp to spare. This is SPEC-900's decision (§3). Recorded in SPEC-035's QT note. No other change.

## 3. Interfaces checked (task item 4)

- **One rounding (SPEC-050, SPEC-031-R-100):** page sizes, margins and millimetre settings convert once (R-13); κ vertices and multi-staff anchors are rounded once from exact values (R-44, R-47); justification shares are integers (R-92). Correct. R-13's "within ½ q of the MediaBox" matches SPEC-051-R-15/R-16.
- **Cross-staff (SPEC-033-R-37):** D₀ = d_style is computable in S4 (an override or `extraAbove` cannot apply inside one instrument's staves except through an override, which is in S4's reads); D ≥ D_min; κ = ½ evaluated once; such gaps are never stretched. Correct, completed by M1.
- **Courtesy items (SPEC-034-R-43, C-034-03):** SPEC-035 only extends the staff lines under them (R-30). The amendments to SPEC-030-R-02's row "courtesy clefs, keys and meters … SPEC-035" and to SPEC-040 §1.2's row "… courtesy keys, clefs and meters at system ends | SPEC-033, SPEC-035" are **justified** by C-034-03.
- **SPEC-032-R-10 amendment (S5b):** **justified.** SPEC-032-R-43 requires bounds from S1–S2 "alone"; putting them in a unit that does not read S4 is the only way to keep S7 from forcing S4. The row must say S0–S2 (S0 for the emptiness predicate and sounding times), as R-03 now declares.
- **EQ-18 amendment:** justified, completed (m8).
- **Page breaking (task item 3):** deterministic (the lexicographic key (p₁, p₂, −k) is unique per candidate; ties are impossible); prefix-decidable with one system of look-ahead (R-84) and look-back inside the page; incremental-safe after M2; decided with bounds (R-86) with an exact fallback that equals the exact decision; within SPEC-900 budgets (look-back adds at most `pages.backtrack` + 1 candidates per page, each an O(1) fill test with bounds).

## 4. Owner questions (task item 5)

Q-035-01 (hiding empty staves), Q-035-02 (page filling), Q-035-03 (page turns: 2 s, not on the score) and Q-035-04 (system dividers) are genuinely the owner's (house-style and part-preparation preferences, no right answer from the literature), each with a clear default. Q-035-05 (two-sided parts starting on a left-hand page) is added by M5, with v0.1's behaviour as the default. The 5.5 mm big-band staff size is a benchmark value, not an owner decision; his own charts decide it at the M06 visual check (no question added).

## 5. Testability and clean-room hygiene (task item 6)

Every requirement has a test; the new rules are covered (T-035-01, -03, -07, -08, -09, -12, -15 extended). Hygiene (SPEC-000 §4): no internal names, structures or algorithms of any notation program; the only black-box statements (FB §W, §Q) are labelled as observations; algorithms come from public literature (Knuth, Plass, Fenwick via SPEC-032) or are designed with reasons; no quotations. The term "skyline" is general computational-geometry vocabulary already used by SPEC-031-R-104. No web page was used by the author or by this review.

## 6. What other documents need (not edited here)

| Document | Needed |
|---|---|
| SPEC-032 | R-10: add the S5b row (unit system; reads S0–S2 of its bars, system context, spacers, staff overrides, tempo in force at the system start; reach own system) and S7's reads (S5b, exact S5 only where read); R-43: bounds "from S0–S2"; R-43a: restart and re-join by SPEC-035-R-85 (look-ahead page); R-33: add "tempo in force at a bar" to the prefix-value kinds; §8: an S5b row (≤ 0.2 ms) from the reserve (C-035-06) |
| SPEC-030 | R-02 table: courtesy clefs, keys and meters → SPEC-034; EQ-18 wording as SPEC-035 §5.14; registry: `staves.hideEmpty` unchanged, new `pages.firstPageSide` (C-035-05) |
| SPEC-040 | §1.2: courtesy keys, clefs and meters at system ends → SPEC-034 (C-035-05) |
| SPEC-900 | A.6: name the staff distances of the reference styles (SPEC-035 Appendix A defaults v0.2, and Appendix B for big band) and reconsider ORCH-40's 5 mm staff (at 5 mm no acceptable floors fit 40 staves; 4 mm fits) |
| SPEC-081 | big-band house style: start from SPEC-035 Appendix B; page-1 title band ≤ 12 sp at 5.5 mm |
| SPEC-033 | an S1 upper bound of D_min (C-035-02, unchanged) |
| SPEC-038, SPEC-041 | collisions among items between two staves; S6 never beyond the stacked extents (C-035-03) |
| SPEC-085 | use R-82's corrected turn summary (held notes, cue notes) and the side rule of R-75 |
| SPEC-001 | nothing required (P-035-01, P-035-02 stay optional) |
