# Review R10 of SPEC-141 (Linked passages), v0.1 Draft

| Field | Value |
|---|---|
| Specification | `specs/SPEC-141-linked-passages.md` v0.1 (Draft, 5 Dec 2026) |
| Reviewer | R10, fresh agent (session `sessions/2026-12-05-R10-review-SPEC-141.prompt.md`), not the author |
| Date | 5 Dec 2026 |
| Checked against | the commissioning prompt `sessions/2026-12-01-A-SPEC-141-linked-passages.prompt.md` with its launch note; `inputs/user/2026-11-14 Requirements (authoritative).md` ("Defined Linked Musical Passages"); `inputs/screened/feature-brief.md` §F, §T, §Y, §AA, §AE, §AF, §AG, §AL; `FEATURE_INVENTORY.md` (NOT-030, ARR-059 to ARR-067, ENG-013, ENG-055, BUG-035); `DECISIONS.md` (DN-18, DN-29, DN-31); SPEC-001 v0.2 §5.15.1, INV-047; SPEC-021 v0.3 §5.1 (R-005), §10.6, §10.7, §11, §19; SPEC-020 v0.3 (journal records primitives, R-46, R-121; design point D2); SPEC-023 v0.1 (R-08, R-112, R-127, C9, C24, C-13); SPEC-900 v0.2 (PB-145, B-LINK); SPEC-901 v0.2 (R-225 row, L13 row) |
| Sources | repository only; no web fetch was needed |
| Result | **0 Blocker, 5 Major, 14 Minor.** All Majors applied in SPEC-141 v0.2, plus Minors m1, m2, m3, m4, m10 and m11 (cheap and safety-related). Status set to **Reviewed (agent)**. |

## 1. Summary

The draft is complete, careful and well reasoned. It covers every bullet of the owner's "Defined Linked Musical Passages" requirement and every screened behaviour of FB §AF, §AG and §AL; it keeps DN-18 (SPEC-001 Q-05), DN-29 and DN-31 open with the defaults in `DECISIONS.md`; and it builds on SPEC-021 §19 instead of replacing it. Clean-room hygiene is good: no other program is named, the design reasoning is given for every choice, and statements about the current Jubelle are phrased as what "the version you tested" did, with the screened brief cited.

**What "unlinking deletes the follower" means.** I traced it through R-07, R-08, R-15, R-40, R-41, R-42 and INV-08. The "follower" that is deleted is the **link record** (the object that says "Trumpet 3, bars 5–8, follows Trumpet 1", with its options, correspondence and marks). The follower's **music is never deleted**: R-40 says "keep its music unchanged", and SPEC-141-INV-08 requires `link.unlink` (and `link.delete`, `link.setRange`, etc.) to leave the canonical dump of all music unchanged, checked by the metamorphic test of R-98 ("link then unlink leaves the music identical"). So unlinking is safe for the owner's notes. The only things lost on unlinking are the "your own" dots (harmless: once unlinked, nothing can overwrite the notes) and the "please check" marks on guessed pitches (a real loss of information, Minor m2). The wording "Unlinked followers are removed, not kept" invites exactly the misreading the coordinator worried about, so I reworded it (m1, applied).

**Where music could be lost.** Although unlinking is safe, four other paths can remove or replace music without a clear warning, and these are the Major findings: the "Fill with the leading staff's notes" and "Take the leading staff's rhythm" start options overwrite a follower that already has notes (M1); "Make the same length" may **delete bars in every staff** of the score (M2); a cut link can be pasted back as a **second** link after the cut is undone, contradicting the tested "a pasted copy is not a second link" (M3); and follower notes removed by propagation, possibly in staves not shown in the current part, are reported only the first time per session (M4). In addition, §20.3 does not list every difference from SPEC-021 §19 (M5).

Behaviour the owner tested is preserved by default: linking changes nothing (R-23 `keep`), own notes are skipped (R-185 via R-28, INV-10), pitches and octaves are kept (R-29, INV-11), tuplet and grace-note changes are refused (R-31 with the DN-29 default), unlinking one leaves the others and unlinking the leader promotes the next staff (R-40, R-41). The two changes of tested behaviour are flagged as owner questions: guessed pitches marked for checking (DN-31, open, the default from `DECISIONS.md`) and linking from a part (Q-141-03).

## 2. Findings

Severity: **Blocker** (must be fixed before "Reviewed (agent)"), **Major** (must be fixed; applied in v0.2), **Minor** (should be fixed; applied only where stated).

### Major

**M1. "Start with" options can overwrite a follower's existing music without warning.** *Location:* R-22, R-23 (`copyLeader`, `matchRhythm`), R-24; R-96 item 2 tests `copyLeader` on non-empty followers. *Problem:* the dialog offers "Fill with the leading staff's notes" and "Take the leading staff's rhythm and markings now" for every target, not only for empty ones. On a follower that already holds the arranger's own second-trumpet line, `copyLeader` replaces every note in the span, and `matchRhythm` (= Re-sync) replaces own rhythm, removing notes whose onsets the leader lacks. Nothing in the draft makes the dialog say so; R-38's confirmation is only a SHOULD for Re-sync and is not stated to apply to `matchRhythm` at creation. This is the opposite of the tested "linking changes nothing" (FB AG) and of REQ "should not unexpectedly overwrite independent musical differences". Undo can restore it, but the owner should not have to notice it first. `copyLeader` is also a new behaviour not present in SPEC-021-R-176 and not listed in §20.3 (see M5). *Fix (applied):* new **SPEC-141-R-103**: when a writing start option would remove or change any note of a target that has notes in its span, the dialog MUST state per target how many notes would be replaced, the option MUST NOT be preselected for that target, and confirmation MUST be explicit (Cancel default); the step report repeats the counts. R-24 amended to point to it.

**M2. "Make the same length" may delete bars in every staff.** *Location:* R-51 first method ("inserts (or deletes) bars … in every other passage's region"); SPEC-021-R-191 has the same wording. *Problem:* deleting bars is a whole-score operation (SPEC-021-R-110): it removes the music of **every** instrument in those bars, including staves that have nothing to do with the link. The draft's warning text covers only insertion ("This adds 2 bars…"). A one-click "fix" for a link state that deletes, for example, two bars of the rhythm section is a silent loss of music in the owner's sense. *Fix (applied):* new **SPEC-141-R-104**: the deleting variant MUST count the notes, rests excepted, that the deletion would remove in every staff, name the staves (up to a few, then "and n more"), and need explicit confirmation with Cancel as default; if the bars to delete hold any note **outside** the group's passages, the method MUST NOT be preselected and the alternative "Stop linking the extra bars" MUST be offered first. **SPEC-021-R-191 should change likewise** (the safeguard belongs to both; SPEC-021-R-114's `discard` pattern is the model).

**M3. A cut link can be pasted back as a second link after the cut is undone.** *Location:* R-56. *Problem:* the "already pasted?" test is "no live group has `restoredFrom` equal to the payload's origin". Sequence: cut a whole group G (fragment origin = G); Undo the cut (G is live again, with its own ID G and no `restoredFrom`); paste. No live group has `restoredFrom = G`, so the paste recreates the link on the pasted music: the document now has G **and** a copy of it, i.e. "a pasted copy is a second link", contradicting the tested behaviour (FB AG) and SPEC-021-R-106. *Fix (applied):* R-56 second condition extended: no live group has `restoredFrom` **or ID** equal to the origin. With SPEC-001's rule that IDs are never reused, this is still deterministic, journal-safe and correct under undo and redo (the decision is made from document data when the paste is applied, and the journal records the resulting primitives, SPEC-020 D2, R-121). Test added to R-96 item 6.

**M4. Follower notes removed by propagation are not always reported.** *Location:* R-60 ("the step report MUST mention followers outside the current layout the first time per session"), R-70 (report list). *Problem:* with `rhythm` synced, deleting notes in the leader turns the corresponding follower notes into rests, and a rhythm rewrite (SPEC-021-R-179, also R-49's rearrangement case) drops follower notes that have no counterpart. When the owner works in Trumpet 1's part, Trumpets 2–4 are not on screen, and after the first notice of the session these removals are silent. This is how the feature is meant to work, but the owner must be told when music he cannot see disappears. *Fix (applied):* new **SPEC-141-R-105**: whenever propagation removes or replaces sounding follower notes, the step's notice MUST say so with counts per follower, every time (not only the first time per session), and it MUST be in the undo step's details; placed after R-70, and R-60 amended to refer to it.

**M5. §20.3 does not list every difference from SPEC-021 §19.** *Location:* §20.3; R-02 promises that "every proposed difference is listed in §20.3". *Problem:* these differences are not in §20.3 (some appear only in §20.1 or §20.2, others nowhere):
1. R-07 and R-40: unlinking removes the follower record; SPEC-021-R-188 says "set the follower to unlinked". No behavioural difference for the music. **SPEC-021 should change** (wording only).
2. R-23 `copyLeader`: a third start option, not in SPEC-021-R-176. **SPEC-021 should change** (add it, with M1's safeguard), or SPEC-141 drops it if the reviewers of SPEC-021 object.
3. R-25 "Add bars and link": SPEC-021-R-175 refuses a follower past the end of the flow. **SPEC-021 should change** (offer the action; refusal stays the result without it).
4. R-56 "restore once" decided from document data: after the restored group is removed (`link.delete`), a later paste of the same fragment restores again, whereas SPEC-021-R-106 says any later paste is ordinary music. **SPEC-021 should change** to SPEC-141's rule (it is deterministic; a clipboard flag is not journal-safe), with M3's correction.
5. R-12 `X-RANGE-LIMIT` refusal for a relation pushing a pitch out of range: SPEC-021-R-183 is silent. **SPEC-021 should change** (add the refusal to R-190's list).
6. R-15 item 1 discards the promoted follower's **guessed** marks as well as own marks; SPEC-021-R-188 mentions own marks only. **SPEC-141 should change** (see m2: report them); SPEC-021 then adds "and guessed marks, reported".
7. R-38 asks before a Re-sync replaces own music; SPEC-021-R-187 does not. **SPEC-021 should change** (note the confirmation; owner question Q-141-09).
8. R-39 Re-sync refuses `rhythm`/`durations` in the paused state; SPEC-021-R-187 does not say. **SPEC-021 should change** (add the case).
9. R-11 `writtenInterval`: a fourth pitch relation, not in SPEC-021-R-183 (which knows transpose and diatonic shift). Listed for SPEC-001 in §20.2 only. **SPEC-021 should change** (R-183 applies it through R-12).
*Fix (applied):* §20.3 items 10 to 18 added, each `[confirm]`, with the side that should change.

### Minor

**m1. "Unlinked followers are removed, not kept" reads as if music were removed.** *Location:* R-07 heading, R-42 ("remove the group and all its passages"), §0. *Problem:* "follower" and "passage" are used both for the link record and, in plain speech, for the music. The design is safe (INV-08), but the wording is not. *Fix (applied):* R-07 and R-42 reworded ("removes the link record; the notes stay"); new **SPEC-141-R-106**: no link command removes or changes music except the writing commands listed (`copyLeader`, `matchRhythm`, Re-sync, make-same-length), each under its safeguard; new **SPEC-141-INV-15** restating it for testing; §0 item 9 added in plain language.

**m2. Unchecked guessed pitches lose their mark on unlink and on leader promotion.** *Location:* R-36, R-40, R-15 item 1. *Problem:* under the DN-31 default, a guessed pitch carries a "please check" mark; after unlinking, the notice gives a count only, and on promotion nothing is said. The owner may then never find them. *Fix (applied):* R-36 and R-15 amended: the notice offers "Select them" (selects the notes after the step, as SPEC-021-R-173 (b) already does as a fallback), and promotion reports the count too.

**m3. Header and §18–§19 call SPEC-900 and SPEC-901 Draft.** Both are v0.2, Reviewed (agent). *Fix (applied):* header updated; the `[confirm]` on them in R-95 and §19 kept only for the new cases they do not yet list.

**m4. R-86's document differs from SPEC-900 PB-145.** R-86 uses RD-2; PB-145 uses BB-18×200. *Fix (applied):* R-86 names BB-18×200 for the end-to-end figure (PB-145) and keeps RD-2 for the command share. SPEC-900 should add R-87 to R-94 as new budget rows (already requested in §20.6).

**m5. SPEC-901 tests the legacy "links are set up in the full score" dialog.** SPEC-901's L13 row "Linked passages in a part: the explaining dialog" checks behaviour that SPEC-141-R-61 replaces pending Q-141-03. *Fix (not applied, other document):* **SPEC-901 should change** the row to "linking from a part as SPEC-141-R-61, or the explaining dialog if the owner keeps it (Q-141-03)".

**m6. Two wordings for the several-flows refusal.** SPEC-023-R-08 gives "This works on one flow at a time. Select music within one flow."; SPEC-141 `L-SEVERAL-FLOWS` gives "Links work within one flow…". *Fix (not applied):* use SPEC-023's key, or agree one wording in SPEC-094.

**m7. §20.5 asks SPEC-023 for a "your own" criterion that exists.** SPEC-023 criterion C24 already has "in a linked follower; marked as own edit". *Fix (not applied):* §20.5 should cite C24 and ask only for "pitch to check" and the leader/follower values of C9.

**m8. "Paused" has two meanings.** The derived "rhythm paused" state (R-16, R-50) and the optional per-follower "Pause following" (R-46, Q-141-04) share the word, on screen and in the model (`paused`). If the owner adopts Q-141-04, users will see two different "paused" states. *Fix (not applied; owner wording):* keep SPEC-021's "rhythm suspended" for the derived state internally, and on screen say "Rhythm not followed (different lengths)"; reserve "paused" for Q-141-04.

**m9. Make-same-length by inserting bars may affect other groups.** Inserting bars in the whole score can extend or pause other groups whose passages contain the insertion point. *Fix (not applied):* R-51 should require the dialog and report to name other links affected.

**m10. FB AF "deleting bars outside a link shifts it" is not stated explicitly.** It follows from anchoring (R-09), but R-48 and the R-96 item 5 matrix mention only deletion of first, last, inner and all bars. *Fix (applied):* R-48 now states deletion before a passage moves it earlier; R-96 item 5 adds "deletion before and after a passage".

**m11. Both settings of the DN-29/DN-31 switch must be tested.** R-31 requires both alternatives to be implemented, but R-96 and R-97 test only the defaults, so the alternative could rot before the owner decides. *Fix (applied):* R-96 item 1 and R-97 run under each of the four combinations of the switch.

**m12. Unmeasurable values in the drawing rules.** R-73 "about 24 characters", "about 9 px". *Fix (not applied):* fix exact values in SPEC-094/SPEC-096, or state them as defaults with a tolerance.

**m13. Test documents "RD-1 + links" are not defined.** R-90 to R-92 and R-94 need a defined linked-passage overlay. *Fix (not applied):* SPEC-901's generator (feature tag `linked-passages`) should define "RD-1 + n groups × f followers × b bars" deterministically, or R-90 should name the generator parameters.

**m14. Delete on a selected marker.** R-75 makes Delete unlink a follower. This is safe (music kept, one undo step), but Delete normally deletes music, so the notice should say "Unlinked Trumpet 3; the notes stay". *Fix (not applied):* SPEC-023 and SPEC-096 to confirm (already `[confirm]` in §20.5).

## 3. Checks requested by the prompt

1. **Completeness.** All of REQ Linked and FB §AF, §AG, §AL are traced (Appendix A of the specification, checked line by line). Inventory: NOT-030, ARR-059 to ARR-067, ENG-055, BUG-035 covered; ENG-013 interface only, as stated; NOT-028 links only. No inventory gap found. ARR-067 carries "[confirm] which parts the owner verified" in the inventory; SPEC-141 covers all three (save/reopen, insert/delete, rearrange) regardless.
2. **Agreement with SPEC-021 §19.** Nine differences were listed; nine more were not (M5, applied). No silent contradiction of SPEC-021 remains; SPEC-021 governs until resolved (R-02).
3. **Owner expectations and safety of music.** Unlink: safe (see §1). Other paths: M1 to M4 (applied). Tested behaviour preserved by default; changes flagged (DN-31, Q-141-02, Q-141-03).
4. **Model and undo.** Every propagated edit is in the source transaction (R-28, INV-09; SPEC-021-R-005 step 4). Link command writes are in their own transaction and do not propagate (R-19, listed). Cut/paste restoration: deterministic from document data, the journal records the resulting primitives (SPEC-020 D2, R-121), so undo, redo and recovery replay it exactly; the one hole was M3. Invariants INV-01 to INV-14 are sound; INV-04's grace-event clause and INV-05's "not both guessed and own for pitch" agree with R-36 and SPEC-021-R-186. R-54's removal of contained passages "before the Cut's delete core" is a pre-step outside SPEC-021-R-005's listed stages; it is listed in §20.3 item 8 and SPEC-021-R-005 should name it.
5. **Feasibility and testability.** The targets are plausible for the data sizes (500 groups × 3 followers × 16 bars is about 200,000 correspondence entries at most, within 8 MB). m4, m11, m12, m13.
6. **Clean-room hygiene.** No other program, internal name, structure or algorithm from any program's source. Public literature cited by title (Gould; Cormen et al.; MusicXML 4.0). Black-box statements are labelled as what the tested version did. No findings.

## 4. Applied and open
| Finding | Applied in v0.2? |
|---|---|
| M1, M2, M3, M4, M5 | yes |
| m1, m2, m3, m4, m10, m11 | yes |
| m5 (SPEC-901), m6 (SPEC-023/SPEC-094), m7, m8 (owner wording), m9, m12, m13, m14 | open; m5, m6, m13 belong to other documents |

**Other documents that should change** (not edited by this review): SPEC-021-R-188, R-176, R-175, R-106, R-183, R-187, R-190, R-191 and R-005 (M2, M5); SPEC-901 L13 row and its generator (m5, m13); SPEC-900 new rows (m4); SPEC-023 C24 citation and the flows message (m6, m7).

## 5. Owner decisions
Unchanged and still open: **DN-18** (SPEC-001 Q-05), **DN-29**, **DN-31**, with the defaults in `DECISIONS.md`. Q-141-01 to Q-141-10 stay as proposed. No new owner question is required by this review; m8 (the word "paused") is a wording choice the owner may want to see.
