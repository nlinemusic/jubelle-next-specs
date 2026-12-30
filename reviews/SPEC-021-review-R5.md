# Review R5: SPEC-021 Editing operations and note input (v0.2, Draft)

| Field | Value |
|---|---|
| Reviewer | R5, a fresh specification agent, not an author of SPEC-021 (session `sessions/2026-12-04-R5-review-SPEC-021.prompt.md`) |
| Date | 4 Dec 2026 |
| Document reviewed | `specs/SPEC-021-editing-operations.md` v0.2 (Draft; v0.1 author to §7.13, v0.2 author from §7.13) |
| Checked against | both commissioning prompts (`sessions/2026-12-01-A-SPEC-020-editing-operations.prompt.md` with its two coordinator notes, `sessions/2026-12-04-A-SPEC-021b-editing-operations-completion.prompt.md`); all of `inputs/` (REQ, BR, OM, FB, CR, BBH); `FEATURE_INVENTORY.md`; `architecture/ARCHITECTURE.md`; `ROADMAP.md`; `DECISIONS.md` (D-009 numbering); SPEC-001 v0.2 (Reviewed (agent)); SPEC-020 v0.3 (Reviewed (agent)); SPEC-010 v0.3 (Reviewed (agent)) |
| Sources used | only files inside `jubelle-next-specs` and the public literature cited below (from general knowledge of the published books, cited by title and chapter; nothing copied). No program source code, no internal design of any notation program. |
| Result | **1 Blocker, 11 Major, 20 Minor.** The Blocker and all Major findings were applied to SPEC-021 (v0.3). Minor findings are open (listed at the end with proposed fixes). Status set to **Reviewed (agent)**, since no Blocker remains. |

Severity: **Blocker** = the specification as written cannot be implemented correctly or contradicts a reviewed interface so that commands would fail; **Major** = a contradiction, a musically wrong rule, an uncovered owner requirement or a stale interface that would mislead implementers; **Minor** = clarity, examples, completeness at the edges, items for later.

Literature cited for musical points (restated, not quoted): Elaine Gould, *Behind Bars* (Faber, 2011), Part I chapters "Meter" (grouping notes and rests within the bar, simple and compound time, syncopation) and "Rests"; "Accidentals" (cautionary accidentals); "Vocal music" (lyrics, extenders); Kurt Stone, *Music Notation in the Twentieth Century* (1980), "Meter and rhythm"; Mark Levine, *The Jazz Theory Book* (1995), chapters on chord-scale theory, "sus" chords and "avoid notes".

---

## Part 1. Blocker

### B1. Commands that keep IDs while content changes bar cannot be expressed with `ReplaceItems` as §21 says
- **Location:** R-201 table rows "Insert-mode entry, insert time, delete time", "Split, join, set bar duration, pickups", "Time-signature change", first row (halve/double, set duration across barlines); and the identity promises of R-007, R-084 ("keep every shifted event's ID"), R-119/R-120 (re-barring keeps notation and IDs), R-113 (join bars), R-112 (split bar), R-115 (create pickup keeps the end of the content).
- **Problem:** every one of these commands moves events that keep their IDs from one (staff, bar, voice) cell to another (time-shifting pushes an event into the next bar; re-barring 4/4 → 3/4 moves beat 4 of bar 1 into bar 2; joining bars moves bar 2's content into bar 1). SPEC-001-R-209 (d) forbids moving an object into or out of a voice through `ReplaceItems` ("moving uses `Move`"), and R-209 (c) requires an ID that appears only in a new item list to be freshly allocated and not live elsewhere; R-209 (b) applies on-delete policies to an ID that disappears from a cell's old items. Decomposed as §21 says, the commands would either be rejected by the validator (`E-PRECONDITION`/`E-INVARIANT`) or, if the old cell is replaced first, delete the event (removing its ties, lyrics, slur anchors and linked-passage correspondence by policy) and then "re-create" a used ID, which SPEC-001-R-156 forbids. SPEC-020 could still record and invert the primitives, but the result would not be what R-007 promises, and the commands would fail validation.
- **Which side should change:** SPEC-021 (SPEC-001 is correct and reviewed).
- **Fix (applied):** new **SPEC-021-R-231** "Moving kept objects between cells": an event (or a tuplet container, or a note) that keeps its ID and ends up in a different cell, voice or chord MUST be moved with `Move` (M R-168) before the `ReplaceItems` of the destination and source cells, which then list it in both their old and new items as appropriate (M R-209 (a)); `ReplaceItems` is used only for objects created or deleted within one cell. R-201 rows amended to name `Move`; a test obligation added (R-222 checks that no ID is ever deleted and re-created within one transaction).

---

## Part 2. Major findings

### M1. Seam contradiction on note identity in repitch (R-062 v0.1 vs R-066 v0.2)
- **Location:** §7.13, R-062 and R-066.
- **Problem:** R-062 says that when the note count changes the notes are "replaced" (all new IDs); R-066 says one note keeps its ID (the first note when a chord replaces a single note; the nearest-in-pitch note when a single note replaces a chord). "First" is also undefined for a chord.
- **Fix (applied):** R-062 now defers to R-066 for count changes; R-066 says the old note is kept by the entered note **nearest in pitch** in both directions (ties: the lower), so the rule is symmetric and defined.

### M2. R-033 (octave choice for typed letters) has a confusing self-correcting sentence
- **Location:** R-033, "octave" bullet (flagged by the completing author).
- **Problem:** the sentence starts a tie-breaking rule, contradicts itself ("a fourth up versus a fifth down cannot tie… impossible by construction") and leaves the normative rule to be inferred. It also does not say which note of a chord is the reference.
- **Fix (applied):** rewritten as a plain total rule: of the two candidates (the letter at or above the reference and the letter below), choose the one **within three diatonic steps** (a fourth or less) of the reference; with seven letters exactly one candidate qualifies (distances d and 7 − d), so no tie exists; same letter = same octave (unison). Reference for a chord: the note that was entered last (for a MIDI-entered or selected chord, its top note `[confirm]`). No reference: nearest the middle line under the clef, by the same rule.

### M3. Rhythm-writing rules (R-070) disagree with standard practice in three places and contain a self-contradiction
- **Location:** R-070 (b), (c), (d); R-073 `splitAtHalfBar`; R-074 example; Q-21-09.
- **Problems:**
  1. **3/4: quarter–half.** Rule (a) forbids a half note on beat 2 of 3/4 (it crosses beat 3, of equal strength) and rule (c) covers only two-beat groups, so Regroup rhythms writes quarter + tied quarter. In standard practice the crotchet–minim pattern in 3/4 is written without a tie (Gould, "Meter": in simple triple time a note may occupy beats 2–3; Stone, "Meter and rhythm"). An arranger would find the tie wrong.
  2. **Compound time: eighth–quarter within a beat.** Rule (d) allows quarter–eighth but not eighth–quarter inside a dotted-quarter beat; rule (a) forbids it (the quarter crosses the third eighth, of equal strength). Eighth–quarter in 6/8 is standard (Gould, "Meter", compound time).
  3. **Rule (b) is too permissive in quadruple time.** As worded it permits a dotted half starting on beat 2 of 4/4 (its undotted half ends on beat 4) and a dotted quarter starting on beat 2 (crossing the half-bar). Gould's principle for 4/4 is that the half-bar stays visible except for whole-bar-start values and the recognised syncopations. The text of R-074 itself treats "a dotted half on beat 2 of 4/4" as a non-conventional typed value, which contradicts rule (b). The dotted quarter on beat 2 is common in popular and jazz charts, so it is a genuine owner choice.
  4. The parenthesis in (b) ("or the same one level down (… is **not** permitted …)") states a rule and its negation.
- **Fix (applied):** R-070 rewritten in place (amended in R5): (b) limited so that in quadruple meters with `splitAtHalfBar` on a dotted value may not cross the half-bar unless it starts on beat 1; the one-level-down clause stated plainly (a dotted value starting on a subdivision point is permitted only if its undotted part ends on the next point of the beat level, e.g. a dotted eighth on the beat in 2/4); new (e) for triple meters (a two-beat value on beat 2 of a simple triple bar); (d) extended with eighth–quarter. New preference `allowDottedAcrossHalfBar` (default off `[confirm]`), and Q-21-09 extended so the owner decides the dotted-quarter-on-beat-2 case on the printed sheet.

### M4. R-090 (tuplet from a range) states a rule and an example that disagree
- **Location:** R-090.
- **Problem:** the rule scales the range's content by n/a and pads with rests; for two eighths turned into a 3:2 triplet this gives triplet eighth, triplet eighth, triplet-eighth rest. The example says "a triplet quarter and eighth", which is a different rhythm (a swing conversion) and is not what the rule produces.
- **Fix (applied):** the example corrected to the rule's result, with the reasoning that members keep their notated values (as R-050 does for one event) and the tuplet's unused units are rests; the "swing to triplets" conversion is noted as a possible separate command, not part of tuplet creation.

### M5. Realise chord symbols omits the 11th from "11" chords (R-149)
- **Location:** R-149, "Chord tones".
- **Problem:** "the natural 11th is omitted on major and dominant chords unless typed as 'add11' or '11' with a minor quality" means a chord written C11 is realised without its 11th, i.e. as C9: the realisation contradicts the symbol. In jazz practice (Levine, chapters on "sus" chords and avoid notes) a dominant "11" chord is heard as a suspended chord: the 11th is kept and the **third** is left out (C11 ≈ B♭/C); the natural 11th is the note left out only when it is *implied* (C13, Cmaj13), because it clashes with the major third.
- **Fix (applied):** the bullet now says: extensions imply the lower ones (9 → 7; 11 → 7, 9; 13 → 7, 9), but an implied natural 11th is omitted on major and dominant chords; an **explicitly written** natural 11th (C11, Cadd11) is kept, and on a chord with a major third the third is then omitted (sus reading) `[confirm]`; minor chords keep the 11th.

### M6. Owner requirement "update courtesy accidentals when notes are edited" not covered on the editing side (NOT-060)
- **Location:** §2 cites REQ "Automatic courtesy accidentals" but no requirement uses it; NOT-060 is not in the header.
- **Problem:** accidentals are derived (M R-054), so derived courtesy accidentals update by themselves; but a note can carry an **accidental display override** (force-show, force-hide, parentheses). Pitch commands keep everything about the note (R-038), so a "force-hide" set on an F♯ survives a respelling to G♭ or a repitch to F♮, hiding an accidental that is now needed. A working arranger would read that as a wrong note. Gould ("Accidentals", cautionary accidentals) treats cautionaries as relative to the surrounding pitches, so an override chosen for the old pitch has no meaning for the new one.
- **Fix (applied):** new **SPEC-021-R-232**: any command that changes a note's displayed spelled pitch (repitch, accidental, chromatic or diatonic step, respell, transposition, MIDI repitch) MUST reset that note's accidental display override to `auto` in the same transaction, except an explicit editorial glyph the user set on a microtonal note, which is kept only if the alteration is unchanged; commands that do not change the displayed pitch keep it. Courtesy accidentals of *other* notes are derived and need no command. NOT-060 (editing side) added to the header and Appendix A; C-21-12 extended.

### M7. Linked passages: tuplet and grace-note changes depart silently from the owner-verified behaviour
- **Location:** R-174 (grace notes "never synced" for independent followers), R-179 (leader atomic blocks copied into the follower with guessed pitches), R-190, Q-21-13.
- **Problem:** the screened input records the delivered behaviour that the owner verified (FB F "the engine was verified by the owner"; FB AG, ROADMAP AG): "A rhythm change involving tuplets or grace notes in a linked passage is **refused with a message**, never guessed." The draft instead (a) creates tuplets in independent followers and fills new members with guessed pitches, and (b) silently does not copy grace notes to independent followers even though the follower syncs rhythm. Only the voice-1 and full-score limits were marked as limits to lift. Changing verified behaviour without asking contradicts FB U ("Do not invent my decisions").
- **Fix (applied):** new **SPEC-021-R-233**: for a follower with the `independent` pitch relation that syncs `rhythm`, a leader change that creates, removes or changes a tuplet or a grace group in the change span MUST be refused with `X-LINK-REFUSED` (the delivered behaviour), unless every member that the follower would need already has a corresponding follower event (no pitch would be guessed). Followers with a transposing or diatonic relation propagate tuplets and grace notes (R-183), because nothing is guessed. R-174's table row and R-179's atomic-block bullet now refer to R-233. New owner question **Q-21-25** asks whether to keep the delivered refusal or allow guessed pitches flagged for checking; Q-21-13 now says that the guess of R-180 differs from the delivered "never guessed" principle.

### M8. Clipboard fragment interface is stale against SPEC-010 v0.3
- **Location:** header "Depends on", §2, R-016, R-107, C-21-02.
- **Problem:** SPEC-021 describes SPEC-010 as v0.1 Draft and lays out its own serialisation ("a header … then the fragment's objects"). SPEC-010 v0.3 (Reviewed) now defines it: SPEC-010-R-30 (`encodeSubtree`/`decodeSubtree`), SPEC-010-R-31 (a package with `role: "fragment"`, `fragment/fragment.json`, `fragment/provenance.json`, assets) and SPEC-010-R-37 (refusing unknown incompatible features). SPEC-010-R-31's provenance lists only the source UUID, format version and `keep` values; SPEC-021's fragment shape (relative staff offsets, staff kinds for rebinding), editing provenance (source meters, keys, start Position) and the link payload of R-106 have no defined home. The refusal message rule of R-107 duplicates SPEC-010-R-37.
- **Fix (applied in SPEC-021):** R-016 and R-107 rewritten to use SPEC-010-R-30/R-31/R-37 and to define the editing members (shape, editing provenance, link payload) as SPEC-021-owned members of `fragment/provenance.json`; versions updated; C-21-02 restated.
- **Other side:** `[confirm]` **SPEC-010 should change**: SPEC-010-R-31 should name `provenance.json` members defined by SPEC-021-R-107 (or reserve an `editing` object for them), so that SPEC-010's unknown-data rules cover them.

### M9. SPEC-020 interface out of date (versions, Properties-field merging, selection after undo)
- **Location:** header, §2, R-015 (b), R-024, R-197, R-199, C-21-01.
- **Problems:** (1) SPEC-020 is cited as v0.1 Draft; it is v0.3 Reviewed (agent), with interface items I-6 and I-7 still `[confirm]` on SPEC-021. (2) SPEC-021 declares "consecutive changes to one Properties field" coalescible (R-015 (b), R-197, R-199), but SPEC-020-R-23's default table has no such row and ends with "every other command: each commit, no merging". SPEC-020-R-21 lets a command declare a merge key, so this is implementable, but the two documents disagree on the default. (3) R-024 remaps the *current* selection after undo and redo, while SPEC-020-R-06/R-07 restore the step's stored selection before/after; the order is undefined.
- **Fix (applied in SPEC-021):** versions updated; R-015 (b) now states the Properties-field merge as a request to SPEC-020 (per field editing session, ended as SPEC-020-R-22); R-024 states the order (on undo or redo the stored selection replaces the current one first, then the remap of R-024 makes it valid); C-21-01 restated as the I-6/I-7 answer.
- **Other side:** `[confirm]` **SPEC-020 should change**: add a row to SPEC-020-R-23 "Editing one field in the Properties panel: one step per field editing session"; mark I-6 and I-7 as answered by SPEC-021 §5.8 and §21.1.

### M10. "Turn into rest" relies on a deletion policy that does not fire; event kind change under a kept ID is not settled with SPEC-001
- **Location:** R-065 first bullet; R-080; R-065 bar-rest bullet.
- **Problem:** R-065 says articulations and lyrics are deleted "with the notes, M R-161 `cascade`". They are **event**-level attachments; the event survives (it keeps its ID as a rest), so `cascade` never fires and the transaction would fail SPEC-001-INV-029 (a rest cannot host them). Second, SPEC-001-R-048 defines chord, rest and space as variants of one event object, and SPEC-001-R-208 compares "kinds"; whether a variant change keeps the object (and so its ID) is not stated in SPEC-001. Third, the bar-rest rewrite would silently drop rests that carry a fermata or a spanner anchor.
- **Fix (applied):** R-065 now says the command itself emits `Delete` for event attachments that a rest cannot host (and reports nothing, since they belonged to the deleted notes); the bar-rest rewrite applies only to touched cells and is skipped where a rest carries an attachment or anchor; a `[confirm]` item C-21-15 asks SPEC-001 to state that an event's variant (chord, rest, space) may change under a kept ID.
- **Other side:** `[confirm]` **SPEC-001 should clarify** in R-048/R-209 that the event variant is a property of the event, so `ReplaceItems` with the same ID and another variant is a modification, not a delete and create.

### M11. Partial overwrite of a tie chain contradicts its own rationale (R-029 step 3)
- **Location:** R-029 step 3; R-078.
- **Problem:** overwriting the start of a note that is tied into the next bar keeps the later tied events as notes; the repair stage (R-049) removes the now-broken tie, so the remainder **re-attacks**, although the stated reason for step 3 is that a note does not survive without its attack. An arranger overwriting the downbeat of a held whole note would find a new note in the next bar.
- **Fix (applied):** step 3 now treats a tie chain as one sound: the parts of the chain after the overwritten span become implicit rests (still subject to Q-21-01).

---

## Part 3. Minor findings (open; proposed fixes for the next revision)

| # | Location | Finding | Proposed fix |
|---|---|---|---|
| m1 | R-128 | The example "C♯ major becomes D♭ major" does not follow the rule "simplified if it exceeds 7 accidentals": C♯ major has exactly 7. | Change the example to G♯ major → A♭ major, or ask the owner whether keys of 7 accidentals should also be simplified (consistent with SPEC-001 Q-14). |
| m2 | R-200 | One `AllocateIds` "at the start of the transaction" cannot know the count, since tidy, repair and propagation create objects later. | Allow one `AllocateIds` per pipeline stage, in a fixed order; determinism (R-002) is kept. |
| m3 | R-202 | Compaction "Create then Delete cancel" is not safe if another primitive referred to the object in between. | Restate exactly SPEC-020-R-24's rules and add: only when no surviving primitive refers to the object; test that the compacted inverse gives the same pre-state. |
| m4 | R-212 | Whole-score transposition command budget (≤ 500 ms) equals the model's share alone (SPEC-001-R-192), leaving nothing for the core. | Set the command budget to ≤ 800 ms, or state that the 500 ms is the model's share and give the core its own figure. |
| m5 | R-220 (c) | 98 % agreement for MIDI step-time spelling with past context only is plausible for common-practice melodies but uncertain for chromatic jazz lines; the corpus source is open. | Report the two repertoires separately; keep the target `[confirm]` until a pilot run. |
| m6 | R-226 | Asking the owner to review ≥ 500 rhythm cases on paper is heavy. | Give the owner a representative sheet (about 60 cases, one per rule and option) and keep the full set as an automated test. |
| m7 | Header, Appendix A | §20 claims NOT-076 (flow tacet) and §18 NOT-053, but neither is in the header or Appendix A. Entry of NOT-045 (figured bass, Roman numerals), NOT-052 (aleatoric boxes, graphic notation) and NOT-085 (harp pedal diagrams, sticking) is not covered at all; NOT-023 (multi-bar rests) has only a layout side. | Add NOT-076 and NOT-053 to the header; add a short entry requirement for NOT-045 and NOT-085 text-like items in §16, and list NOT-052 (beyond feathered beams) and NOT-023 as out of scope with their owning specs. |
| m8 | §4, §8 | Hygiene: the word "segment" is also the name of an internal structure in at least one well-known notation program. Here it has a different, independently defined meaning (a span of a voice stream), so this is not copying, but a distinct word avoids any appearance of it. | Rename to "span" or "piece" in a later revision (purely editorial; not done now to keep the diff small). |
| m9 | R-056 | Hold-based chord grouping in MIDI step-time turns legato playing (next key pressed before the previous is released) into chords, and delays the note until release. | Add a minimum overlap (e.g. 30 ms) or make `midiChordWindowMs` the default mechanism; test with recorded legato input. |
| m10 | R-060 | `durationKeyFirst` lists a single value. | List both values (duration first; pitch first) or remove the row. |
| m11 | R-071, R-140 | Dotted rests in simple time, and the number of slashes in 2/2 (two half-note slashes or four quarter slashes, which jazz charts often use) are conventions that vary. | Add both to the owner's sheet (Q-21-09, Q-21-18). |
| m12 | R-162 | Bar repeats: SPEC-001-INV-051 requires each covered cell to be absent or hold only a voice-1 bar rest, so secondary voices of rests or spaces must also be cleared, not only notes refused. | Say "the covered cells are made absent; cells holding notes need `clear = true`". |
| m13 | R-134 | Respelling one note of a chord can produce a spelled duplicate (F♯ and G♭ → two G♭), which SPEC-001-INV-018 forbids; the validator would then fail with a technical error. | Skip such a note in the cycle (go to the next spelling) and report. |
| m14 | R-063, R-064 | R-063 disables "pitched entry commands" on percussion staves, R-064 gives "pitch up/down" a percussion meaning. | State that pitch up/down are editing commands that R-064 redefines on percussion; letter and MIDI pitch entry are the disabled ones. |
| m15 | R-012 | The partial-completion report "available from the undo step's details" depends on SPEC-020-R-16 detail parameters, which hold counts and bar numbers but no list of places. | Store the first five places as step parameters (bar and beat, no IDs) and confirm with SPEC-020. |
| m16 | R-144 | The grammar lacks "2" ("C2", common in pop charts for add9 without the third) and does not say whether "sus" before an extension ("Csus7") is accepted. | Add both, with their meaning `[confirm]`. |
| m17 | R-036 | The chromatic-step rule is clear, but its sharps-up/flats-down principle is not applied to R-136 step 2 for **single** steps in MIDI entry, which can disagree with a following letter-keyed correction. | Add one test that compares R-036 and R-136 on the same chromatic line. |
| m18 | R-110 (a) | Ties across a deleted range are always removed; SPEC-001-R-162 item 5 allows conversion to the tie-from-elsewhere flag. The choice is fine but should cite that item. | Cite SPEC-001-R-162 item 5 and say removal is the chosen branch. |
| m19 | R-219 | "Within 20 % of RD-2" on RD-3 compares documents with different content; the B-NOTE cell must be comparable. | Measure on an identical dense bar inserted in both documents. |
| m20 | §22 | Performance targets cite "reference machines of ARCHITECTURE §9.2 (`[owner]`)"; SPEC-001 Q-18 places this in SPEC-900. | Cite SPEC-900 as the owner of the reference machine. |

---

## Part 4. Checks requested by the commission

### 4.1 Completeness (inventory and owner requirements)
- Every inventory item in the header has a section and an Appendix A row; spot checks of NOT-002 to NOT-028, NOT-036 to NOT-056, NOT-062 to NOT-086, ARR-059 to ARR-067, APP-026/042/084/086/088, PLY-009/070, CND-054 and WFP-004/005/009 found the behaviour specified.
- Gaps: **NOT-060** (M6, fixed); NOT-076, NOT-053 not in the header; NOT-045, NOT-052, NOT-085, NOT-023 (m7, open).
- Owner requirements in the inputs about editing: REQ Linked passages (all bullets covered by §19; "visually identifiable" is SPEC-141's, correctly delegated); REQ Courtesy accidentals (M6); REQ Timeline markers stay correct under bar edits (R-008, R-120, R-160); REQ Performance (§22); BR §3 and §7 (covered); FB P profiles (R-060, INV-12); FB U "do not invent my decisions" (E6; M7); FB W selection filter and Find and Select engine (§6); FB AF/AG linked passages (covered, M7 fixed the tuplet and grace case); CR "Editing" (R-004, R-198).
- Both commissions' topic lists are covered (Appendix A.2 is accurate). The completion prompt's request to correct old spec numbers was carried out (SPEC-012, SPEC-013, SPEC-020, SPEC-010 references are right; D-009 respected).

### 4.2 Consistency and interfaces
| # | Interface | Disagreement | Side to change |
|---|---|---|---|
| I-1 | SPEC-001-R-209 | cross-cell moves of kept IDs (B1) | SPEC-021 (fixed) |
| I-2 | SPEC-001-R-048, R-208 | event variant change under a kept ID (M10) | SPEC-001 to clarify `[confirm]`; SPEC-021 fixed its own wording |
| I-3 | SPEC-001-R-131 | "pitch guessed" marks need a model field (already C-21-03) | SPEC-001 (open, unchanged) |
| I-4 | SPEC-010-R-31 | home for the editing members of a fragment (M8) | SPEC-010 should change `[confirm]`; SPEC-021 fixed |
| I-5 | SPEC-020-R-23 | Properties-field merging (M9) | SPEC-020 should change `[confirm]` |
| I-6 | SPEC-020-R-06/R-07 vs SPEC-021-R-024 | selection order after undo (M9) | SPEC-021 (fixed) |
| I-7 | SPEC-020 I-6, I-7 | still `[confirm]` in SPEC-020 | SPEC-020 can mark them answered by SPEC-021 §5.8, §21.1 |
| I-8 | SPEC-020-R-24 vs SPEC-021-R-202 | compaction rules (m3) | SPEC-021 (open, Minor) |

Seam (§7.13): apart from M1 and m14, the second author's text is consistent with the first in terms (caret, input state, implicit and explicit rests, `X-` reason codes) and in numbering (R-064 onward, no reuse). Terminology agrees with SPEC-001 (Position, cell, voice, event, chord, rest, space, bar rest, spanner, attachment, layout, flow).

### 4.3 Musical correctness
Checked against Gould, Stone and Levine (chapters above): rhythm grouping (M3), ties and tie chains (M11), tuplets (M4; R-050's unit rule D / n is correct for 3:2, 2:3, 4:3 and 6:4), spelling (R-036, R-136 consistent with sharps-ascending and flats-descending; key windows reasonable and `[confirm]`), transposition (R-129 to R-132 exact; m1), time-signature rewriting (R-117 to R-121 sound; re-barring keeps typed notation), lyrics (R-151 to R-153 agree with Gould on hyphens, extenders only after word ends, melismas, elisions), chord symbols (M5; m16). Explode, implode, slash notation and bar repeats follow common practice; the open conventions are already owner questions.

### 4.4 Feasibility and testability
Targets are measurable and in line with SPEC-001 §10 and ARCHITECTURE §9.2 except m4 and m19. Every requirement and invariant has a test route in §23.2 (golden, property, metamorphic, parser, linked-passage, rhythm, spelling, profile, message and benchmark tests); B1's new requirement R-231 adds a property check. R-226's owner sheet is a heavy manual step (m6).

### 4.5 Clean-room hygiene
No program source, internal class names, data structures or algorithms of any notation program appear. Command names (Explode, Implode, Regroup rhythms, Fill with slashes, Paste special, Unroll repeats, Resequence rehearsal marks…) are user-visible names taken from the owner's own inputs (FB T, W). Statements about other programs are labelled "(black-box)" and described as user-level behaviour (R-015, R-017, R-022, R-029, R-045, R-060, R-078, R-143). Algorithms are designed from cited literature (GTTM metrical hierarchy, Temperley's line of fifths, Levine) with their reasoning. One editorial note (m8, "segment").

---

## Part 5. Applied and open

| Finding | Status |
|---|---|
| B1 | **Applied** (R-231 new; R-201 amended; R-222 amended) |
| M1 | **Applied** (R-062, R-066 amended) |
| M2 | **Applied** (R-033 rewritten) |
| M3 | **Applied** (R-070 rewritten; R-073 option added; Q-21-09 extended) |
| M4 | **Applied** (R-090 example corrected) |
| M5 | **Applied** (R-149 chord-tone bullet amended) |
| M6 | **Applied** (R-232 new; header, Appendix A, C-21-12) |
| M7 | **Applied** (R-233 new; R-174, R-179, R-190 cross-references; Q-21-13 amended; Q-21-25 new) |
| M8 | **Applied** in SPEC-021 (R-016, R-107, C-21-02); SPEC-010 side open `[confirm]` |
| M9 | **Applied** in SPEC-021 (header, §2, R-015, R-024, C-21-01); SPEC-020 side open `[confirm]` |
| M10 | **Applied** in SPEC-021 (R-065; C-21-15 new); SPEC-001 side open `[confirm]` |
| M11 | **Applied** (R-029 step 3) |
| m1 to m20 | **Open** (Minor) |

Owner decisions raised or sharpened by this review: **Q-21-25** (new: linked passages and tuplet or grace-note changes: keep the delivered refusal, proposed, or allow flagged guessed pitches); **Q-21-09** (extended: dotted quarter on beat 2 of 4/4; quarter–half in 3/4 now written untied by default); **Q-21-13** (now notes the delivered "never guessed" behaviour).
