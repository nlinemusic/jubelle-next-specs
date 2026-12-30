# Review R25 of SPEC-001 v0.5 (score data model, OD-911 change set)

| Field | Value |
|---|---|
| Reviewed document | `specs/SPEC-001-score-data-model.md` v0.5 draft (commit 55c5952), a revision of owner-approved v0.4 (640ddbb) |
| Against | owner decision OD-911 (`DECISIONS.md`, 11 Dec 2026); `reviews/CONSISTENCY-review-R24.md` §4; the cited requirements of SPEC-002, SPEC-010, SPEC-012, SPEC-013, SPEC-020, SPEC-021, SPEC-030, SPEC-031, SPEC-034, SPEC-035, SPEC-040 |
| Reviewer | R25, fresh agent, not the writer (prompt `sessions/2026-12-11-R25-review-SPEC-001-v0.5.prompt.md`) |
| Date | 11 Dec 2026 |
| Method | `git diff 640ddbb 55c5952 -- specs/SPEC-001-score-data-model.md` (all 19 hunks read); SPEC-001 sections touched or depended on (R-007, R-063, R-064, R-083 to R-085, R-115 to R-124, R-143 to R-148, R-161 to R-164, R-171, R-172, R-187, R-208, R-210 to R-212, §7, §12, §13); in the other specifications the requirements cited by the new text: SPEC-002-R-185; SPEC-010-R-25, R-114, C-28; SPEC-012-R-74, R-97, R-133; SPEC-013-R-27, R-101, R-108, C-13-06; SPEC-020-R-115; SPEC-021-R-119 to R-121; SPEC-030-R-51, R-81, P-030-01 to P-030-04; SPEC-031-R-08, R-56, R-116, R-117, INV-09; SPEC-034-R-02, R-24, R-55, R-56, Appendix A, P-034-01 to P-034-04, C-034-07; SPEC-035-R-51, R-70, R-83, C-035-04, P-035-01, P-035-02; SPEC-040-R-03, R-33, P-040-01 |
| Web | none: no page fetched. MusicXML `bend` semantics are stated from general knowledge of the public standard and marked `[confirm]` where used |
| Result | **0 Blocker, 1 Major, 9 Minor.** Corrected in place: m1, m2, and M1 recorded as an open `[confirm]` point in Q-27 (no normative change). Status set to **Reviewed (agent), awaiting owner approval** |

## 1. Summary

The revision is faithful. Every item the owner approved in OD-911 is applied, each at the requirement R24 §4 names (P-03 placed in §5.8.8 beside fingerings rather than §5.11, which is the better home for note-level guitar marks). The deferred items S-04 and S-05 are recorded only, the dropped items P-10, P-12 and S-06 are not applied, and P-03 is limited to the four techniques the owner chose (half-muted, harmon mute, "salzedo" and fermata over a barline are absent). Nothing outside the change set was changed: every hunk traces to an approved item, to the new test requirement R-222, to §12 (Q-21 and Q-26 closed, Q-27 to Q-32 added, S-04/S-05 recorded) or to the header and change log. New IDs (R-219 to R-222, INV-052) do not collide with v0.4 or with any citation in other specifications; existing numbering is unchanged.

New fields have types, defaults (or "no record by default"), save behaviour and undo behaviour, with one gap (frame height `auto`, m4, left to Q-32). Bar-ID anchoring of the new layout records is consistent with R-119 and R-210 to R-212, with one gap: a bar move can make two bars-per-system ranges overlap, which the new invariant INV-052 forbids and for which no repair is defined (M1). The other specifications need follow-up edits to use the new data (§4); none contradicts SPEC-001 v0.5 except SPEC-021-R-120 (re-barring) in one edge case (m8).

## 2. Fidelity: item by item

| Item | Where applied | Verdict |
|---|---|---|
| P-09 font records | new R-219; R-007 (save stamps); R-144 | Applied; wording of the record granularity corrected (m1) |
| S-08 bars-per-system range | R-117, R-119, R-161 `clip`, INV-052 | Applied; "Measures per system N" = min = max = N stated; bar-move repair missing (M1) |
| S-09 keep-together range | R-117, R-119, R-161 `clip`, INV-052 | Applied |
| S-10 width factor | R-117 (integer thousandths 100–10 000), R-119, R-161 `cascade`, INV-052 | Applied; see m5 |
| P-05 drum playback key | R-025 | Applied (0-based MIDI note number, conversion at boundaries) |
| P-08 `irregularNotation` | R-037 | Applied |
| P-11 `independent` / "own pitches" | R-131; Q-26 closed | Applied |
| S-01 Q-21 settled | R-115 note; Q-21 struck | Applied; order unchanged, as SPEC-030-R-51 |
| S-13 spelled interval | R-056 | Applied; overstatement corrected (m2) |
| S-14 frame break | R-116, R-124 | Applied; consistent with SPEC-034-R-55 (forced) and SPEC-035 (no page effect) |
| P-01 break origin `import` | R-116 | Applied |
| P-03 (four techniques) | new R-221; R-063; R-085 table; INV-030 | Applied, limited as approved |
| P-04 with S-11 | R-120, R-119, R-161, INV-052 | Applied, precedence defined, open points in Q-28 |
| S-02 rule layout scope | R-145, R-161 `nullify` | Applied, open points in Q-29 |
| S-03 applied-style records | R-146 | Applied (list, oldest first, appended by the applying transaction) |
| S-12 `auto` frame height | R-124 | Applied; creation default open (m4, Q-32) |
| P-07 import records | new R-220 | Applied |
| P-06 take source `imported` | R-101 | Applied |
| S-04, S-05 | §12 "Deferred by the owner" | Recorded only, correct |
| P-10, P-12, S-06 | not applied; named in the change log | Correct |

Extra changes outside the change set: **none**. (R-222, the header status and the change-log row are the writer's process obligations; the R-144 sentence and the R-063 host-list note belong to P-09 and P-03.)

## 3. Findings

### Major

**M1. A bar move can make bars-per-system ranges overlap, with no repair.** INV-052 (new) forbids overlapping bars-per-system ranges in one layout. R-119 (new) says these ranges behave like system locks under bar moves (R-212 (c): a range contains the bars between its start and end bars in the new order). Example: range A = bars 1–4, range B = bars 5–8; moving bar 5 to between bars 1 and 2 gives the order 1, 5, 2, 3, 4, 6, 7, 8, so A (1…4) now contains bar 5 and B (5…8) contains bars 2–4: they overlap. The move transaction then fails with `E-INVARIANT`, so an ordinary music edit (moving bars) is refused because of a layout instruction, and the task's criterion "ranges cannot become invalid without a defined repair" is not met. Clipping (R-162 item 2) cannot create overlap and insertion cannot either; only moves can. Keep-together and staff visibility ranges may overlap, so they are not affected.
*Fix:* add to R-119 a repair applied by the same move transaction. Proposed default: "if a bar move makes two bars-per-system ranges of one layout overlap, the range whose start comes earlier in the new bar order keeps its bars, and the other is clipped to start at the first bar after the earlier range's end (deleted if nothing remains)." This is a design choice, so it was **not** edited into the normative text; it is recorded in Q-27 as an open `[confirm]` point. Add a golden test to R-222 once decided.

### Minor

**m1. R-219 record granularity differs from SPEC-031-R-116.** v0.5 said "one record per font reference and role"; SPEC-031-R-116 defines one record per font reference, holding "its roles". Per (reference, role) would duplicate records and disagree with SPEC-031-INV-09. *Fix (applied):* "one record per font reference (SPEC-031-R-08) that the document uses, holding its roles (SPEC-031-R-10) and the other fields".

**m2. R-056's S-13 sentence overstated the result.** It said the conversion makes "the stored note derive back to exactly the written pitch entered". SPEC-040-R-33 and R-03 say that where the derivation cannot return it (overflow, keyless simplification, tie chains), a written-spelling override is stored instead. *Fix (applied):* added that sentence, citing R-055 and SPEC-040-R-03.

**m3. Save-stamp lists in SPEC-010 and SPEC-020 omit the font records.** R-219 and R-007 say the records are set "as SPEC-010-R-25 and SPEC-020-R-115 define", but both requirements list the save stamps by name and do not include the last-resolved font records. In particular SPEC-020-R-115 requires the journal's `Saved` and `PathChange` records to carry the stamp values for exact recovery. Without the update a recovered score could carry older font records than the saved file. SPEC-031 already raised this (X-031-02, X-031-03). *Fix (other documents, for the coordinator):* add the records to SPEC-010-R-25 (and §5.3.3) and SPEC-020-R-115.

**m4. Frame height `auto` has no stored default.** R-124 leaves the value of a newly created frame to the creating command (Q-32). Loading a frame that lacks the field also needs a rule (SPEC-010). *Fix:* settle Q-32 (recommendation in §5); SPEC-010 then gives the file default.

**m5. A width factor of 1000 has two representations.** Absence means 1000, but nothing forbids storing a record with 1000, so two documents that look and behave the same are not canonically equal (R-208), and "Stretch" that returns to 1× may leave a record. R-122 says reset is removal but does not forbid the default value. *Fix (next revision or SPEC-021):* either add to INV-052 "no width factor has the value 1000", or require commands that produce 1000 to remove the record. `[confirm]`; not edited (design choice).

**m6. Import records: "built or added to".** R-220 creates one record per import "that built or added to the document", but SPEC-010-R-114 defines importers only as building a new document. Harmless (the ordered list is ready for a later "import into this score"), but today a document has at most one record. *Fix:* none needed now; SPEC-010 should say so if an import-into-existing-score command is ever added.

**m7. Writer's choices for deletion of point records are reasonable but unflagged.** Width factors and system visibility overrides on a deleted bar are deleted (`cascade`) rather than moved like breaks (R-162 item 3). R24 only said "anchored like locks". The choice is sound (both are properties of one bar or one system, not "from here on" intent), and undo restores them. *Fix:* none; noted for the owner's read.

**m8. SPEC-021-R-120 (re-barring) can violate INV-052.** Re-barring moves bar-ID items from deleted surplus bars "to the last bar of the scope"; if that bar already has a width factor or a system visibility override for the same staff, the result has two (INV-052 allows one). R-120's list also omits the new ranges and visibility records. *Fix (SPEC-021, for the coordinator):* name the new records in SPEC-021-R-120 and state that a moved point record is deleted when the target bar already holds one of the same kind (the target's own record wins), or apply SPEC-001-R-119's `cascade` to surplus bars.

**m9. Layout-ID deletion policy now differs between rules and attachments.** R-145 (new) sets `nullify` for a deleted layout's ID in a rule's layout scope, but R-064's attachment layout scope (same values) has no stated policy in v0.4. Not a v0.5 defect, but the two should agree. *Fix (next revision):* add attachments' explicit layout sets to the `nullify` row of R-161, with the same empty-set rule chosen for Q-29.

## 4. Consistency with the dependent specifications

| Specification | Status against v0.5 | Follow-up (for the coordinator; not edited) |
|---|---|---|
| SPEC-002 | Consistent: R-185 already excludes last-resolved font records | none |
| SPEC-010 | Needs update: save-stamp list (m3); schema for import records, applied-style records, layout records, rule layout scope, `auto` height; C-28 partly answered by R-220 | R-25, §5.3.3, R-114/C-28 |
| SPEC-012 | Needs update: R-97 origin `import` now exists (drop "until added, origin `user`"); `print-object="no"` over a range is now representable (staff visibility range) instead of "hide when empty, approximated"; R-74 rows for `bend` (`bend-alter`, `pre-bend`, `release`), `hammer-on`, `pull-off`, `tap` now have a model object; C-12-05 can close for these. R-133 agrees with P-05 | R-74, R-97, C-12-05 |
| SPEC-013 | Needs update: R-27 take source "MIDI file" becomes `imported`; R-101 provenance goes to the import record (R-220), no custom field; C-13-06 closable; R-37/R-78 `irregularNotation` now allowed (P-08); R-108's "General-MIDI-style key" can say "0-based MIDI note number" | R-27, R-101, R-108, C-13-06 |
| SPEC-020 | Needs update: R-115 list of save stamps (m3) | R-115 |
| SPEC-021 | One conflict (m8, re-barring); commands for Measures per system, Stretch, keep-together, visibility records and guitar techniques to be added | R-120; command tables |
| SPEC-030 | Needs update: R-81 still names `appliedPreset` (now applied-style records, R-146); P-030-01/02 applied; R-51 consistent with S-01 | R-81, §10.3 |
| SPEC-031 | Consistent after m1 | X-031-02/03 can close once m3 is done |
| SPEC-034 | Consistent: field ranges match Appendix A (0–64) and P-034-01 to P-034-03; frame-break meaning matches R-55; C-034-07 unaffected | mark P-034-01 to 03 applied |
| SPEC-035 | Needs update: R-51's effective visibility reads only "R-120 staff override, else hideEmpty"; it must use R-120's four-level order (ranges, system overrides) and answer Q-28; C-035-04 answered by R-116; P-035-01/02 applied | R-51, C-035-04 |
| SPEC-040 | Consistent: R-056 now reads as R-33 (P-040-01 applied) | mark P-040-01 applied |

## 5. Questions Q-27 to Q-32: recommended defaults

| Q | Recommended default | Reason |
|---|---|---|
| Q-27 | Accept 0–64 with 0 = no limit, and no overlap; a command setting a range replaces the overlapped parts of existing ranges (clips them); for bar moves, the earlier-starting range keeps its bars and the later one is clipped (M1) | Matches SPEC-034's setting range and its "the stored range"; the newest instruction wins, as with re-recorded tempo takes (R-102) |
| Q-28 | System override above range; a range hides the staff only in systems lying wholly inside it; of several overrides in one system, the one on the latest bar wins; Apply Part Layout does not copy these records | Never hides music outside the range the user (or file) named; the records name staves, which differ between parts |
| Q-29 | Layout scope only filters (no precedence effect); a rule whose explicit set becomes empty is kept and shown as "applies to no layout" | Keeps precedence one-dimensional; never silently deletes a user's rule |
| Q-30 | No pruning; "where does this value come from?" names only the newest record | Records are tiny; per-value attribution would need new data outside the approved scope |
| Q-31 | Accept > 0 to ≤ 4 semitones, default 2 (full); release only within the note; a bend released on the next note is written as a second bend with pre-bend and release set; out-of-range imported values clipped with a report entry `[confirm]` | Covers MusicXML `bend`/`pre-bend`/`release` without a new anchor; bends beyond two tones are rare |
| Q-32 | New title and text frames `auto`; image and spacer frames a fixed size | Title content follows metadata tokens and should not need resizing; images have a natural size of their own |

## 6. Clean-room hygiene (SPEC-000 §4)

No notation-program internal names, structures or algorithms appear in the new text. MusicXML element names (`bend`, `hammer-on`, `pull-off`, `tap`, `staff-details/@print-object`) are from the public standard. "Measures per system" and "Stretch" are command names from the screened feature brief. Reasoning is given for each new requirement. No issues.

## 7. Corrections made in SPEC-001 (no version bump)

1. R-219: record per font reference, holding its roles (m1).
2. R-056: override clause added to the S-13 sentence (m2).
3. Q-27: the bar-move overlap gap recorded as an open `[confirm]` point with a proposed rule (M1); normative text unchanged.
4. Header status set to **Reviewed (agent), awaiting owner approval**; change-log row "0.5 corrections by review R25" added.
