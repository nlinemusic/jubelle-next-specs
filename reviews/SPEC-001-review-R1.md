# Review R1 of SPEC-001 (Score data model)

| Field | Value |
|---|---|
| Specification | `specs/SPEC-001-score-data-model.md`, version 0.1 (Draft, session A3) |
| Reviewer | Session R1 (`sessions/2026-12-01-R1-review-SPEC-001.prompt.md`), a fresh specification agent, not the author |
| Date | 1 Dec 2026 |
| Reviewed against | `inputs/user/` (all three files), `inputs/screened/` (feature brief, condensing, Big Band Harmony), `FEATURE_INVENTORY.md` (draft 1, A1b), `CLEANROOM.md`, `specs/SPEC-000-process.md`; for consistency only, `architecture/ARCHITECTURE.md` §5.1–5.3 and §8.7 |
| Sources outside the repository | None. No web sources were needed. No notation-program source code, internal names or internal documentation were consulted. |
| Result | **0 Blocker, 13 Major, 24 Minor.** All 13 Major findings were applied in SPEC-001 version 0.2. The 24 Minor findings remain open. Status set to **Reviewed (agent)**. |

## Summary for the owner (plain language)
The data model is well reasoned and covers almost everything the inventory needs: exact rhythms, concert pitch with spelling, bars with permanent identities so markers never drift, music stored once for score and parts, and every edit undoable exactly. I found no fatal flaw. I did find thirteen important gaps, all now fixed in the document. The main ones: what happens to time signatures, keys and tempos when you delete, insert or move bars (version 0.1 would have refused or silently changed the music after the cut); how labels, bar numbers and beams that the program works out can still be dragged and locked; the automatic swing marking for a whole score in swing; per-change condensing options; and a few precise rules that keep undo exact and note identities stable. Four new questions for you or a later specification are listed (Q-21 to Q-24); two of them are yours: what bar deletion should do to the time signature and key after the cut (Q-22), and whether the automatic swing marking is on by default (Q-23).

## Overall assessment
- **Completeness:** high for notation, layout, condensing settings, playback settings and the Jubelle-specific data. Gaps are listed in M6, M8, M9, M10 and m14.
- **Consistency:** good terminology. The main contradictions were between the bar-map operations and the invariants (M4, M5, M11) and in property precedence (M7).
- **Feasibility:** the persistent-snapshot, single-writer design (Driscoll et al.; Okasaki; Bagwell) is sound and standard. The performance targets are plausible for this design. Some memory targets are tight (m12). Rebasing was undefined (M12).
- **Testability:** strong (property-based tests, negative tests per invariant, traceability). The one gap was the undefined notion of "identical document" (M2).
- **Clean-room hygiene:** nothing suggests source-derived design. Some vocabulary coincides with words used by existing programs; it should be labelled as user-level or public vocabulary (m1).

Severity scale: **Blocker** = the specification cannot be implemented or is unsafe as written; **Major** = a contradiction, an undefined behaviour in a core mechanism, or a missing representation for an owner requirement; **Minor** = wording, a local ambiguity, or a lower-priority gap.

---

## Major findings (all applied in version 0.2)

### M1. Header inventory IDs do not match the final inventory (Q-19)
- **Location:** header, "Inventory items covered".
- **Problem:** The header cites draft-0 IDs. Against the final `FEATURE_INVENTORY.md`: PLY-031 is now "export individual instrument parts as audio", but the drum-component data is PLY-061, PLY-074 and PLY-075. PLY-016 is a listening-quality requirement with no model data. NOT-002, NOT-003 and NOT-027 are interface and editing features. NOT-001, NOT-014, NOT-030 and NOT-031 are now under ARR. Many items whose data this specification defines are not claimed at all, among them NOT-082 (the model itself), NOT-058, NOT-059, NOT-061, NOT-073, NOT-084, ENG-003, ENG-042 to ENG-045, ENG-052, ENG-060 to ENG-075, CND-006, CND-033 to CND-044, CND-056, PLY-013, PLY-037, PLY-040 to PLY-045, PLY-051, PLY-059 to PLY-061, PLY-068 to PLY-070, PLY-079 to PLY-081, PLY-131 to PLY-133, APP-088, APP-090, APP-143, ARR-003, ARR-059 to ARR-067. SPEC-000 §2 makes this field the traceability link, so wrong IDs break coverage tracking.
- **Fix (applied):** the header was rewritten from the final inventory, grouped by area, marking "(data)" and "partial" claims and listing the IDs removed and why. Q-19 was marked done. §2 now names the final inventory as [INV]; the four `INV0` IDs cited in the body were checked and have the same meaning.

### M2. "Structurally identical" is undefined, so undo exactness is not testable as written
- **Location:** SPEC-001-R-172, R-200, R-201 items 2–4.
- **Problem:** R-172 says undo yields a document identical "except revision number and allocator counter", but R-201 item 3 ("undoing an entire sequence returns the initial document") and item 4 ("byte-identical serialisation") use undefined or not-yet-existing notions. The serialisation is SPEC-010, which does not exist yet, and the allocator counter is part of the stored document.
- **Fix (applied):** new **SPEC-001-R-208** defines canonical document equality, says when the allocator counter is included (failed transactions) and excluded (undo and redo), and requires a canonical text dump independent of the file format.

### M3. `ReplaceItems` leaves identity and delete policies undefined
- **Location:** §8.1 primitive table (`ReplaceItems`), R-156, R-161, R-131 (correspondence map).
- **Problem:** The most common edit replaces a voice's whole item sequence. The draft does not say whether events present before and after keep their IDs, or whether removing an event triggers the on-delete policies of ties, spanners, overrides, dismissals and linked-passage correspondence. Two implementations could both comply and differ in whether a slur survives a duration change. That makes stable IDs and exact undo ill-defined.
- **Fix (applied):** new **SPEC-001-R-209**: `ReplaceItems` equals the equivalent Delete/Create/Set sequence; a shared ID is the same object; removed IDs trigger delete policies in the same transaction; created IDs must be freshly allocated; no moves through `ReplaceItems`; commands should preserve the identity of surviving events and notes.

### M4. Inserting bars before the first bar contradicts the invariants
- **Location:** §8.3 "Insert bars" ("No other object changes"); INV-006, INV-011, INV-038; R-192.
- **Problem:** The first meter, first key, first tempo mark and each player's first instrument change must be at the flow start. Inserting bars at index 0 leaves them on what is now bar 2, so the transaction fails validation. The benchmark in R-192 ("insert 10 bars at bar 1") is therefore unachievable as specified.
- **Fix (applied):** new **SPEC-001-R-210** (flow-start objects are moved to the new first bar, or equivalents are created); §8.3 corrected.

### M5. Deleting or moving bars has no rule for state-carrying objects and ties
- **Location:** R-162, R-163; INV-010, INV-011, INV-027, INV-035–INV-037; REQ Linked ("inserted, deleted, or rearranged"); REQ Timeline.
- **Problem:** (a) R-162 item 1 deletes tempo marks in deleted bars, which silently changes the tempo of the music after the cut. Meter and key changes in deleted bars are not covered at all: deleting the bar of a 3/4 change leaves later 3/4 bars marked "regular" under the old meter, which violates INV-010, so ordinary deletions would be rejected. Deleting the first bar violates INV-011. (b) Ties across the cut or into deleted notes are not handled (INV-027). (c) Moving bars (R-163) covers only spanners, not meter, key and instrument state, ties, repeat structure or ranges that contained the moved bars.
- **Fix (applied):** R-162 item 1 amended, item 5 added (ties). New **SPEC-001-R-211** carries the last state-carrying object of each kind and scope to the first surviving bar. New **SPEC-001-R-212** defines bar moves (state kept, ties, ranges by new bar order, repeat structure). The musical choice is put to the owner as **Q-22**.

### M6. Per-layout overrides cannot reach derived items
- **Location:** R-121, R-122, R-024, §9 (derived list); inventory ENG-010, ENG-052, CND-045; Q-16.
- **Problem:** Overrides are keyed by element ID, but beams (R-121 even lists "beam slope overrides"), bar numbers, multi-bar rests, instrument-change labels, courtesy clefs, tuplet brackets, cue labels and condensing labels are derived and have no ID. The owner's "keep my position" lock and "manual overrides always win" [FB W, AA] could not apply to them.
- **Fix (applied):** new **SPEC-001-R-213**, derived keys = (source object ID, role, ordinal) with a closed role list owned by SPEC-03x. Unresolved overrides stay dormant and are never re-applied to a different item.

### M7. Property precedence omits the element's own stored value
- **Location:** R-115 (versus R-064 placement, R-048 stem direction, R-051 beam mode, R-049 rest position, R-121 per-layout placement).
- **Problem:** Several properties exist both on the element (all layouts) and as a per-layout override. R-115's chain has no level for the element's own value, so their order is undefined. The "where does this value come from" display (APP-143, P6) needs a total order.
- **Fix (applied):** R-115 rewritten with six levels, including the element's own value, and with a requirement to expose the winning level. The author's placement of engraving rules relative to layout style was kept and flagged as **Q-21** `[confirm]`.

### M8. The automatic swing marking for a score-wide feel is not representable
- **Location:** R-105, R-107, INV-041; REQ "Automatic swing marking" ("when swing is enabled"); FB AB ("just above the first tempo marking (or at the start)… can be switched off"); inventory PLY-037.
- **Problem:** A generated marking may link only to a positional swing change (INV-041), but the commonest case is the score default feel being swung, which has no positional change. The marking style (text / equation / custom) and the on/off option had no defined home.
- **Fix (applied):** R-107 and INV-041 amended (a marking links to a swing source: the score default at a flow start, or a positional change). New **SPEC-001-R-214** for the score-level setting (enabled, style, placement). The default is put to the owner as **Q-23**.

### M9. Condensing options cannot be overridden per change
- **Location:** R-128; CR Options ("per layout, overridable per change"); inventory CND-044.
- **Problem:** The owner-approved condensing behaviour lets each manual change carry option overrides, but the condensing-change object had no field for them. Live condensing is the owner's final gate.
- **Fix (applied):** R-128 amended with a sparse option-override block.

### M10. Playing techniques have no semantic identity
- **Location:** R-072 (playing technique "changes playback technique state until cancelled"; expression "by explicit playing-technique link only"); CR Markings ("mute"); inventory PLY-015, PLY-022; FB Y (a plain text silently overrode playback).
- **Problem:** Without a technique identifier and cancel groups, playback and condensing would have to interpret text, which is exactly the failure P6 forbids. The "explicit link" of R-072 has nothing to point to.
- **Fix (applied):** new **SPEC-001-R-215** (technique identifier, cancel group, displayed text; state derived from identifiers only). The catalogue is deferred to SPEC-06x as **Q-24**.

### M11. Bar repeats contradict the cell invariants
- **Location:** R-094 versus R-045, R-048 (event kinds), INV-014.
- **Problem:** A `barRepeat(n)` event "occupying voice 1 of n bars" cannot exist in a model where each cell's voices sum to their own bar, and it is not among the event kinds of R-048.
- **Fix (applied):** R-094 rewritten as a bar-aligned staff spanner (group size 1, 2 or 4, count label), with a spanner-table row, a deletion rule and new **SPEC-001-INV-051**.

### M12. Rebasing and background ID allocation are undefined
- **Location:** R-174, R-175, R-156; P8.
- **Problem:** A "rebasable" background transaction (e.g. the tempo recorder or Big Band Harmony) may be applied after newer commits, but nothing says how its preconditions and inverse data are re-established. A background producer allocating IDs would race with the writer's allocator. This is the one soundness gap in an otherwise sound concurrency design.
- **Fix (applied):** R-175 amended: rebasing re-checks every precondition against the latest revision, takes inverse data from the revision actually applied, fails with `E-STALE` otherwise, and uses provisional IDs that the writer remaps.

### M13. ID persistence on disk and document identity on copies
- **Location:** R-157, Q-11 (option "renumber densely on save"), R-006 (document UUID "kept for the file's life"), R-164, R-165; ARCHITECTURE ARCH-R-04, ARCH-R-16, ARCH-R-19.
- **Problem:** (a) Q-11's renumbering option contradicts R-157 and would break the recovery journal, which replays ID-bearing primitives against the saved base file. (b) Documents created from one template, or by Save As, would share a document UUID while their ID counters diverge, so a cross-document paste treated as "same document" could keep references (`keep` policy) that point to a different object.
- **Fix (applied):** new **SPEC-001-R-216** (IDs and counter stored unchanged; Q-11 first point settled). New **SPEC-001-R-217** (fresh identifier on template, Save As, Duplicate and import; `keep` references verified by value on paste).

Tests for all of these were added as **SPEC-001-R-218**.

---

## Minor findings (open)

| # | Location | Finding | Proposed fix |
|---|---|---|---|
| m1 | Glossary; §5.9; R-028; R-051; R-124 | **Hygiene.** No sign of source-derived design. Some vocabulary coincides with words other programs use, internally or in their user manuals: "spanner" (also an internal type name in at least one open-source notation program and in another's public internals documentation), beam modes "begin/continue", bar "nominal/actual duration" and "irregular", "frames", and "flow/player/layout". Most come from the owner's inputs (FB Z "staff spacers", inventory "irregular measures", ENG-036 "flows") or from MusicXML (`<beam>` begin/continue/end). | Add a short provenance note to §2 or the glossary: these are user-level or public-standard terms, with their source (MusicXML beam values; Gould for secondary-beam breaks; inventory wording; black-box user documentation). Consider renaming "spanner" to a neutral term such as "span marking" in the next revision; names are illustrative (§5 conventions), so this costs nothing. |
| m2 | R-003 | "Pitch class step" means a diatonic step number with octave, not a pitch class. | Rename it "diatonic step number". |
| m3 | INV-018 | It forbids two notes with the same spelled pitch in one chord, but unison double-stops and guitar unisons on different strings are real notation. | Allow equal pitches when the notes have different string assignments (or a flag). |
| m4 | R-038, INV-013, R-052 | There is no delete policy for anchors at a grace slot when grace notes are removed. Where after-grace notes at the end of a bar sit in Position terms is unclear. | Add a `clamp` policy (move to the nearest surviving grace slot, else 0). State the Position of after-grace groups. |
| m5 | R-045 versus R-020, INV-007 | A missing cell means a bar rest, yet mirror staves must have no cells. | Exclude mirror staves (and ossia-owned cells) from R-045. |
| m6 | R-161 table | Delete policies are missing for: players referenced by layouts' player lists, condensing groups, system-item staves, swing player sets and per-instrument swing overrides; instruments and groups named in engraving-rule scopes; relative tempo references ("Tempo I"); cue sources; passages on a deleted staff or instrument. | Add rows (mostly `nullify` or `cascade`; a condensing group below 2 players is deleted). State that the table must list every reference field. |
| m7 | R-010, R-085, R-131, R-136 | Linked passages and playback passages appear both as spanner kinds and as separate flow collections. | State one ownership: passages are spanner-kind objects owned by their group or by the flow's spanner list. |
| m8 | R-085 "tremolo (two-note across staves)" versus R-062 | A cross-staff tremolo spanner between events on two staves gives each member its full value, which conflicts with R-062's timing. | Drop the spanner kind. Use the R-062 container with staff shift (R-048). |
| m9 | R-180 | Structure invariants (INV-035 to INV-037) are flow-wide, but incremental validation is limited to "structure in touched bars". | Revalidate the whole flow's structure whenever any structure object changes (cheap). |
| m10 | R-176 | Dirty regions are given as bar-ID ranges, which is ambiguous for bars deleted in the same change set. | Define regions in the new revision's bar order, plus a list of deleted bar IDs. |
| m11 | R-189 RD-1; ARCHITECTURE §8.7 | 34 players with 2 two-staff instruments make 36 staves, not 40. ARCHITECTURE assumes about 150 k events and 120 MB (with undo) for a similar score; SPEC-001 has about 60 k events and 48 MB. | Fix the arithmetic. Reconcile the two documents' reference score and memory budget (SPEC-900). |
| m12 | R-190; R-172 | The 32 MB SHOULD (about 170 bytes per object, indexes included) is aggressive for persistent structures. Undo memory is not budgeted anywhere in SPEC-001. | Keep the MUST of 48 MB; mark the SHOULD `[confirm]` until a prototype measures it. Leave undo memory to SPEC-02x but cross-reference ARCH-R-15. |
| m13 | R-007 | Last-modified date and "application version that last saved" are document data, but saving is not a transaction. | Move them to file-level metadata (SPEC-010), or define them as set outside the undo history. |
| m14 | Whole specification | **Coverage gaps (lower priority, mostly professional-baseline items):** NOT-045 figured-bass content and Roman numerals; NOT-052 aleatoric boxes and graphic notation; NOT-085 percussion sticking; NOT-076 "tacet al fine" inside a flow; NOT-053 custom staff types as library objects; PLY-032 temperaments; PLY-018 audio-track reference; PLY-004 and PLY-028 insert effects and master bus; PLY-022 expression maps as library objects; APP-050 proofread thresholds (score or user setting?); ENG-082 house-style provenance; ENG-099 doubling-list field token. | Add data hooks or explicit deferrals; several depend on OD-01 (acceptance of baseline items). |
| m15 | R-006, §4.1 | The list of score-owned items omits image assets (R-124), player groups (R-014) and key-switch or expression maps (R-152). | Complete the list. |
| m16 | R-134 | FB Z shows a source "from Trumpets", which may mean an instrument type or a section rather than one instrument. PLY-044 says "shorter staccato for trumpets than strings". | `[confirm]` whether the "instrument" level is per instrument, per instrument type or per player group; the model can store any of them. |
| m17 | R-091, R-092; PLY-068 | PLY-068 offers a "Repeat playback" section on Segno and Coda markers, which have no switch. "Volta `play` = false" has no defined meaning. | Define the meaning (e.g. skip that ending's pass), or route marker Properties to the jumps that use the marker; defer the semantics to the playback specification. |
| m18 | R-164 | FB Z says passage overrides move "with copy and paste", but R-164 gives no copy policy for playback passages. | Copy passages lying wholly inside the fragment (new IDs, rebound to the destination instrument). |
| m19 | R-008; body | R-008 cites "REQ §3 Additional Project Setup"; that heading is under REQ §4 (New Score Setup). | Correct the citation. |
| m20 | R-127, INV-044 | With 2–4 players per custom group, "Trumpet 1 alone, 2–4 together" (CND-014) needs a rule for players outside custom groups. | State that once a layout has any custom group, grouping is fully explicit (players in no group are not condensed). |
| m21 | R-016 | NOT-019 expects doublings shown "on a staff". The model keeps each instrument's own staves, and nothing says whether a player's instruments share one presented staff. | Add a per-player presentation hint ("instruments share one staff", default on except percussion) for SPEC-03x. |
| m22 | INV-017, INV-036 | INV-017's wording ("no tuplet ancestry of their own outside their group") is unclear. INV-036 forbids voltas without a preceding end repeat, which some D.S. structures use. | Reword INV-017. `[confirm]` INV-036 against Gould. |
| m23 | R-016 | "Staff attachments that sound" is undefined. | List the attachment kinds that count as sounding content. |
| m24 | R-197; R-158 | R-197's "already-parsed stream" is undefined until SPEC-010. R-158 (no IDs in on-screen text) cannot be tested at the model level. | Define a model-level bulk-construction interface for R-197. Move R-158 to the application specification, keeping a model test that error messages carry no IDs. |

---

## Feasibility notes (no finding)
- **Snapshots:** O(1) acquisition by reference-count increment (no allocation) and O(k log n) path copying are standard properties of persistent trees and hash-array mapped tries. R-194's ≤ 1 µs and ≤ 64 KB per superseded single-note snapshot are plausible.
- **Edits:** 1 ms at p99 for a single-note transaction, with incremental validation scoped to one cell plus its references, is plausible. 500 ms for transposing about 80 k notes is plausible if the transaction mutates its working state transiently and publishes it once.
- **Rationals:** 64-bit checked rationals easily cover four tuplet levels with terms up to 64 together with 1024th notes with four dots (denominators below 2^40).
- **Undo:** with M2, M3 and M12 applied, exact undo follows from the closed primitive set and is checked by R-200 and R-201.

## Clean-room statement
This review used only files inside `/home/claude/jubelle-next-specs` and general computer-science and music-notation knowledge. No other folder on disk, notation-program source code, or internal documentation was opened. Black-box remarks about terminology (m1) concern words, not designs.

## Applied versus open
- **Applied in SPEC-001 v0.2:** M1–M13 (new R-208 to R-218 and INV-051; amended R-094, R-107, R-115, R-128, R-162, R-163, R-175, INV-041, §8.3, Q-11, Q-19; new Q-21 to Q-24).
- **Open:** m1–m24, for the author or the next revision. None blocks "Reviewed (agent)".
