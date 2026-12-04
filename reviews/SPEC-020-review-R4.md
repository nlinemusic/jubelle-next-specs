# Review R4: SPEC-020 (Undo and redo, the autosave journal, and crash recovery)

| Field | Value |
|---|---|
| Specification | `specs/SPEC-020-undo-journal-recovery.md`, version 0.2 (Draft) as read on 4 Dec 2026; this review produced 0.3 |
| Reviewer | R4, fresh agent, `sessions/2026-12-04-R4-review-SPEC-020.prompt.md` (a different agent from the authors of 0.1 and 0.2) |
| Date | 4 Dec 2026 |
| Read | the commissioning prompts (`sessions/2026-12-01-A-SPEC-021-undo-journal-recovery.prompt.md`, written under the old number and renumbered by D-009, and `sessions/2026-12-04-A-SPEC-020b-completeness.prompt.md`); all of `inputs/`; `FEATURE_INVENTORY.md`; `architecture/ARCHITECTURE.md`; `architecture/BENCHMARKS-AND-TESTING.md`; `ROADMAP.md`; `DECISIONS.md` (D-009); `DEPENDENCIES.md`; `LEGAL_RISKS.md`; `specs/SPEC-000-process.md`; `specs/SPEC-001-score-data-model.md` v0.2 (Reviewed (agent)); `specs/SPEC-010-native-project-format.md` v0.2 (Draft, under review R3 at the same time; judged as it stood at 13:24 on 4 Dec) |
| Sources outside the repository | none consulted. The feasibility points rely on the public literature that the specification already cites (Pillai et al., OSDI 2014; Gray and Reuter) and on general, public operating-system documentation of `fsync`, `F_FULLFSYNC`, `FlushFileBuffers`, `MoveFileExW` and POSIX record locks |
| Result | 1 Blocker, 9 Major, 29 Minor. Blocker and 8 Major findings applied in 0.3; M9 (fix belongs to SPEC-010) and all Minor findings open. Status set to **Reviewed (agent)** |

## Summary

The design is sound and clearly reasoned: a history tree over SPEC-001 change sets, a write-ahead, write-behind journal of primitives rather than commands, self-contained bases, prefix semantics with CRC-32C and consecutive sequence numbers, recovery as an unsaved document, and plain-language prompts. Coverage of the commission is complete and the tests are unusually concrete.

The one serious problem was in how a base snapshot relates to the records that follow it. 0.2 tied "the records after a base" to the file layout (records after the `Begin` of the new segment). Rotation on save takes its base from the snapshot made at the **start** of a background save, while edits made during the save have already been written to the old segment. Read literally, recovery from the newest base would skip or fail to apply those edits and silently stop there, losing work the specification promises to keep. Several smaller retention rules made this worse (older bases deleted at once; middle segments deletable; the history tree rebuilt from records that may have been deleted). All of these are fixed in 0.3 by giving every base a **base position** in the single record sequence.

The interface with SPEC-010 agrees in substance (pipeline order, notifications, the subtree encoding, no second autosave, session-ID keying). Three disagreements remain on the SPEC-010 side: the dirty test by revision number, a file that disappears while open, and leftover "saved-file hash" wording.

## Findings

Severity: **Blocker** (must be fixed before "Reviewed (agent)"), **Major** (must be fixed or explicitly carried as an open interface item), **Minor**.

### Blocker

**B1. Replay from a base is defined by file position, not by record sequence (Blocker).**
*Location:* R-46 (`Begin`), R-50, R-55, R-56, R-57, R-60 step 5, R-67 items 3 and 4, INV-06.
*Problem:* (a) R-60 step 5 and R-56 checkpoint "from the saved bytes", i.e. the base is the state at the save snapshot (node N). A save takes hundreds of milliseconds (SPEC-010-P-02: RD-1 ≤ 400 ms median) and the journal writes each record within 50 ms (R-52), so edits made during the save are already in the **old** segment, before the new `Begin`. R-67 item 3 replays "every record after that base, in order"; read as "after the `Begin`", those edits are skipped and the first later record fails to apply (its parent node does not exist), which R-67 item 3 treats as the end of the valid prefix: recovery silently drops everything after the save. (b) R-57 allows a segment in the middle to be deleted once all its steps are pruned (for example a segment holding only pruned branches) while older segments are kept for main-line steps; that leaves a gap in the sequence numbers, and R-50 must then treat the gap as the end of the valid prefix. (c) INV-06 requires sequence numbers "consecutive from 1", which no longer holds once the first segment is deleted, as R-57 intends.
*Fix (applied):* new **R-128**: every base records its **base position** (the sequence number of the last record it includes); records form one sequence across segments; replay applies every replayable record with a greater sequence number, whichever segment holds it; records are appended at once even while a base is written; only the journal's first base holds records back until it is durable. New **R-129**: segments are deleted only from the oldest end. R-50, R-55 (struck sentence, kept visible), R-60 step 5, R-67 item 3 and INV-06 amended; INV-09 added; tests R-135 item 1.

### Major

**M1. Records wait for the base write during a checkpoint (Major, feasibility).**
*Location:* R-55 ("Commits made while the base is being written MUST be written to the new segment after its `Begin`").
*Problem:* the new `Begin` is appended only when the base is durable, so every record made during a base write waits for it: about 400 ms on RD-1 (R-93) and seconds on RD-3, against R-52 and R-89 (≤ 50 ms p99 to written) and R-98 (no loss of commits older than 50 ms after a process crash). It also contradicts D3 ("editing never waits for the journal") in spirit, since the work at risk grows with document size.
*Fix (applied):* the sentence is struck and replaced by R-128 (records keep going to the old segment; replay by base position).

**M2. Older bases are deleted at once, but recovery and tests rely on them (Major, consistency).**
*Location:* R-57 first sentence vs R-58 ("two base snapshots per document"), R-67 item 2 ("fall back to the previous retained base"), R-74 ("the newest usable base"), R-105 ("fall back to an older base when the newest base is damaged").
*Problem:* with R-57 as written there is never a previous base, so the fallback and its test cannot exist; a base damaged after its write (bad sector, faulty USB-attached application-data folder) would leave recovery with nothing.
*Fix (applied):* new R-129: keep the two newest durable bases that passed a read-back check of their SHA-256, and every segment needed from the older base's position on; the R-57 sentence is struck.

**M3. The history structure cannot always be rebuilt from retained records (Major, exactness).**
*Location:* R-46 `Begin` ("the history structure summary needed to attach later records"), R-57, R-66, R-67 item 4.
*Problem:* R-67 item 4 rebuilds the tree from all retained `Commit`, `Move`, `Prune` and `RemoveEmpty` records, but R-57 deletes a segment when none of its `Commit` records describes a retained step. Such a segment can still hold the `Move` record that set the preferred child of a node that is still retained (main-line nodes created earlier, branches pruned later). After the deletion, the rebuilt preferred child differs from the user's, against R-66 ("the same … preferred children"). The `Begin` row's "summary" was never defined.
*Fix (applied):* new R-130: every `Begin` carries the complete history structure as of its base position (nodes, parents, ordered children, preferred children, current, saved node with path and digest, pruned and unavailable nodes, where each step's data lives); R-46 and R-67 item 4 amended; test R-135 item 3.

**M4. A base may be copied from opened file bytes that do not describe the document (Major, correctness).**
*Location:* R-45.
*Problem:* R-45 allows copying "the bytes of the score file that was just opened", but after a D1/D2 repair (SPEC-010-R-59) or a migration from an older format version (SPEC-010-R-34), the bytes differ from the document in memory; and an older format version conflicts with the single format version recorded for bases and subtrees in the segment header (R-41). Replaying records against such a base fails or, worse, produces a different score. The "if and only if … as `onSaved` reports it" clause does not cover the opened case, so the text is ambiguous exactly where it matters.
*Fix (applied):* R-45 amended: copying an opened file is allowed only for outcome D0, the current format version, no migration or repair, with a read-back hash check; otherwise `serialize`. Both roles (`score` for a copy, `checkpoint`) are valid for a base (this also settles the R-44/R-45 role mismatch). Test R-135 item 4.

**M5. A clean document whose file disappears can be closed without a prompt, losing the score (Major, "never lose work").**
*Location:* R-31, R-62; SPEC-010-R-56 (last sentence).
*Problem:* SPEC-010-R-56 shows a bar when the file of an open document is moved or deleted outside Jubelle and not found again, but calls no SPEC-020 notification in that case. R-31 covers only content changes and rebinding. The document therefore stays clean; closing it gives no Save prompt (R-26), R-62 deletes the journal, and the only copy of the score is gone.
*Fix (applied here):* new R-131: on disappearance the saved node becomes "none" and an `ExternalChange` record is journaled; §12 I-5 amendment; C-20. **SPEC-010 should change:** R-56 should call `onExternalChange` (or a new `onFileMissing`) when it does not rebind. Test R-135 item 5.

**M6. Two different dirty tests (Major, interface).**
*Location:* SPEC-020 R-26, R-28, C-16; SPEC-010-R-41 step 12 ("mark revision *r* clean") and SPEC-010-R-49 ("clean … only if the current revision is still *r*").
*Problem:* undo is itself a new revision (SPEC-001-R-172), so SPEC-010's test would show a document that was undone back to its saved state as unsaved, and a document edited during a background save and then undone back to the saved node as unsaved too. 0.2 recorded this as C-16 but did not give SPEC-010 anything to call instead.
*Fix (applied here):* new R-132 (SPEC-020-R-26 is the only test; this spec provides `isDirty` and `onDirtyChanged`), interface I-11, INV-10, test R-135 item 6. **SPEC-010 should change:** R-41 step 12 and R-49 should report the save and read `isDirty` (C-21).

**M7. No folder flush or deletion order for journal files (Major, power loss).**
*Location:* R-44 (bases: flushed and renamed, folder flushed), R-52, R-55, R-57.
*Problem:* R-44 flushes the folder for base files, but nothing requires a folder flush after **creating a new segment file**, nor orders the deletion of old bases and segments after the new ones are durable in the directory. Pillai et al. (cited in §2) show that directory operations may be reordered or lost without an explicit flush; on power loss a new segment's directory entry can vanish while a deletion survives, leaving no usable journal.
*Fix (applied):* new R-133: flush the folder after creating a segment or renaming a base into place, before appending the `Checkpoint` that refers to it and before deleting anything; delete older bases first, then segments oldest-first. INV-09; test R-135 item 7.

**M8. Commits that create no step are not journaled (Major, exactness).**
*Location:* R-02, R-46, R-66; SPEC-001-R-168 (`AllocateIds`), SPEC-001-R-171 ("ID allocation alone is not a separate step"); R-37 (steps marked unavailable).
*Problem:* R-66 promises the exact allocator counter and the exact history, but there is no record for a commit that changes stored state without creating a step (an `AllocateIds` on its own), and none for R-37's marking of steps as unavailable. After recovery the counter can be lower than the user's (IDs could be handed out again, against SPEC-001-R-156) and failed steps become available again.
*Fix (applied):* new R-134 (`Commit` with flag "no step"; unavailable markings as a `Prune` record with reason "unavailable"); R-46 `Commit` row amended; test R-135 item 8.

**M9. SPEC-010 still describes recovery matching by a whole-file hash (Major, interface; fix belongs to SPEC-010).**
*Location:* SPEC-010-R-14 (content digest used for "the journal's base-file check"), SPEC-010-R-57 ("a matching saved-file hash"), SPEC-010-R-72 (`recoveryCandidates()` returns `savedFileSha256`; the `fileSha256` row says "SPEC-020 compares files by this"), SPEC-010-R-73 item 2 ("same UUID and base digest"). SPEC-020 side: R-119, R-64, C-11.
*Problem:* SPEC-020 0.2 settled the split (content digest to decide whether a file is the same; whole-file SHA-256 only for byte copies and its own base files). SPEC-010's text still says the opposite in four places, so an implementation following SPEC-010 would match recovery candidates by a hash that changes when a file is re-packaged and would need to hash or download whole files.
*Fix:* **SPEC-010 should change** those four places to follow SPEC-020-R-119. Nothing to change in SPEC-020 beyond recording it (C-22, which extends C-11). *Open.*

### Minor (all open)

| # | Location | Finding | Proposed fix |
|---|---|---|---|
| m1 | R-46, R-10, R-67 | The record type `Move` (a history move) has the same name as SPEC-001's `Move` primitive (SPEC-001-R-168), which also appears inside `Commit` records. | Rename the record type `HistoryMove` (or `Navigate`). |
| m2 | R-51, R-85, §9.2 | "Editing thread" is used for what SPEC-001-R-174 calls the **writer context** (and ARCHITECTURE the owner or UI thread). | Use "writer context" once with SPEC-001's term, or define "editing thread" in §4 as SPEC-001's writer context. |
| m3 | R-98 vs R-52, R-89 | R-98 says "0 commits older than 50 ms" are lost after a process crash, but R-52/R-89 allow 1% of records to take longer than 50 ms to be written; R-53 (queue full, disk full) also breaks the bound. | State R-98 as "no commit whose record had been written (R-89)" plus the p99 latency, and exclude the outage of R-53 explicitly. |
| m4 | R-58 | "SHOULD therefore be bounded by roughly" is not measurable. | Give a bound, e.g. ≤ history budget × 1.5 + two bases + 16 MB per document, tested on RD-1 and RD-2. |
| m5 | R-33, R-113 | "Measured value" of a step's memory is not defined, which makes ±25% untestable with structural sharing (C-09). | Define the measured value as the drop in live heap bytes when that step alone is discarded (allocator statistics), measured in a test build. |
| m6 | R-112 | The forbidden-word list includes "record", "node" and "snapshot"; undo-failure messages embed step names such as "Record tempo", so a naïve string test fails on correct text. | Test the message templates without their parameters, with word-boundary matching, and keep step-name parameters out of the check. |
| m7 | R-67 item 5, R-77 | For Save As, the `SaveIntent` target is the **new** path, but item 5 compares "the file on disk at that path" (the last `Saved` path). A Save As that completed just before a crash is then not recognised, and the candidate stays bound to the old path. | In item 5, compare each `SaveIntent` with the file at **its own** target path; if it matches, adopt that path and the new UUID as if `PathChange` and `Saved` had been written. |
| m8 | R-41, R-63, R-64, R-81 | The path is in segment headers only, and the start-up scan reads only headers; after a project rename or move (`PathChange` without a save) the header is stale until the next checkpoint, so matching on open (R-64) and the "open in another copy" check (R-81) can miss. | Start a new segment (checkpoint) after every `PathChange`, or keep a small atomically replaced "current path" file in the journal folder. |
| m9 | R-62, R-63 | A crash between appending `Close` and deleting the folder leaves a journal with a `Close` record; its handling at start-up is unstated. | Say that a journal whose last whole record is `Close` is deleted silently at the scan (or kept under Q-07). |
| m10 | R-42, R-63, R-71 | Two copies of Jubelle started together can both find the same interrupted session and both list it. | The scanning process takes the journal's lock when it lists a candidate and holds it until the user decides or Decide Later; another copy then sees it as live. |
| m11 | R-42 | POSIX `fcntl` record locks are released when the process closes **any** descriptor of the file, a known pitfall. | Specify `flock` (or `open` with `O_EXLOCK`) on macOS and `LockFileEx` on a handle kept open on Windows; the lock file is never opened elsewhere in the process. |
| m12 | R-75, R-79 | A newer version that adopts an older journal would append records in its own format to segments whose header names the older one. | On adoption, start a new segment with a fresh base in the running version's format before appending anything but `Recovered`. |
| m13 | R-53 | Steps made while the journal could not write are missing from the journal; after the fresh base they cannot be undone following a crash, against R-66. | On resumption, write the missing steps' `Commit` records (still held by the history) before or after the fresh base, or state the limitation in R-66. |
| m14 | R-71; COM-030, FB Y | When a crash report (COM-030, "Review report / Send / Don't send") and recovery are both due at one start, the order is not stated. | Propose: Recover Unsaved Work first, then the crash-report offer; mark `[confirm]` with SPEC-12x. Owner question. |
| m15 | Header, R-28, Q-01; inventory NOT-057, OD-28 | NOT-057 reads "optionally kept after saving" and OD-28 is an owner decision; R-28 keeps history across a save **always**, and the header maps the option to Q-01 (across reopen), following ARCH-R-15. The reading is plausible but is the reviewer's and author's interpretation, not the owner's. | Add to Q-01 (or a new Q) the question whether "kept after saving" means across a save (already the default here) or across reopening. Owner question. |
| m16 | Header, §1.3 | Not listed although partly covered here: APP-030 (works offline; R-123), COM-032 (journals never in reports; R-43), APP-114 (diagnostics list step names; R-15). APP-150 (Low Resource profile) may need to lower the history budget. | Add them as "in part"; add `[confirm]` whether APP-150 changes R-32's budget. |
| m17 | §13 C-01 | Stale: `ROADMAP.md` M03 and the catalogue, and ARCHITECTURE §5.2, now use D-009's numbering. | Close C-01. |
| m18 | R-116; SPEC-010-R-52 | "A state that arrives late MUST NOT be committed as part of that save" does not say what then happens to it. | Commit it after the save as an ordinary step (the document becomes dirty), unless the plug-in host crashed. |
| m19 | R-54, R-60 step 3 | One I/O thread serves all documents; a large base write for another document could delay `SaveIntent` beyond SPEC-010's 2 s wait, causing the false "changed by another program" warning. | Give `SaveIntent` and `Saved` priority over base writes and large records. |
| m20 | R-104; ROADMAP M03 exit criteria; ARCH-R-21 | ROADMAP M03 asks for "journal truncation at every byte of a sample" and ARCH-R-21 for truncation "at any byte"; R-104 cuts at every byte only inside selected records. | Add one small journal (e.g. 50 records with a checkpoint and a save) cut at every byte. |
| m21 | §2, R-48, R-59, R-101; DEPENDENCIES | No implementation source is named for SHA-256, CRC-32C or the property-testing framework, and none is in `DEPENDENCIES.md`. Nothing here needs the owner. | State that the hashes are implemented from FIPS 180-4 and RFC 3720 or taken from OS APIs (Windows CNG, Apple CommonCrypto), or register a permissive library; register the property-test library (e.g. a BSD- or MIT-licensed one) as build-time only. |
| m22 | R-52 | "Flush immediately when editing has been idle for 250 ms" can mean several `F_FULLFSYNC` or `FlushFileBuffers` calls per second during note entry; both flush the whole drive cache and can slow other programs. | Rate-limit flushes (at most one per 250 ms per volume), keeping the 1 s bound. |
| m23 | R-09 | "Revert to Saved" is defined only when the saved node is retained. | Say that otherwise it reopens the saved file as a new step "Revert to Saved" (a whole-document replace) or is unavailable; `[owner]` if a choice is needed. |
| m24 | SPEC-010-R-73 items 1–2; ARCH-R-19 | Prompt wording and choices still differ from SPEC-020-R-71 and R-124 (already C-14). | **SPEC-010 should change** to refer to SPEC-020-R-71 and R-124; the coordinator aligns ARCH-R-19. |
| m25 | SPEC-010-R-47, SPEC-010-R-72 | SPEC-010 says Save As calls `onPathChanged` "and then `onSaved`" without saying that neither is called on failure; R-72 says `onSaved` is "called after step 12" while step 12 itself calls it. | **SPEC-010 should change:** both only on success, in step 12. |
| m26 | R-22, R-23 | The 30 s and 1–2 s merge windows do not say which clock is used; a wall-clock jump would split or merge steps oddly. | Use a monotonic clock (merges are journaled as results, so replay is unaffected). |
| m27 | R-75 | If adopting the journal fails at recovery (disk full, read-only folder), the requirement gives no path. | Restore anyway, keep the old journal read-only, and show the notice of R-53. |
| m28 | §9.2 "Start-up scan" row vs R-65 | The table says an unreadable journal folder is "listed as a candidate whose recovery may fail (R-65)", but R-65 only covers folders without a valid `Begin`. | Add the unreadable-folder case to R-65 or correct the table. |
| m29 | R-92; SPEC-010-P-19 | "≤ 512 bytes" for a single-note `Commit` assumes small `ReplaceItems` payloads, but a `ReplaceItems` carries the old and new item sequences of a whole voice cell (SPEC-001-R-168), which in a dense bar (chords, articulations, lyrics) can exceed 512 bytes in canonical JSON. | Measure on RD-1 after the encoder prototype; state the target for a median bar, with `[confirm]`. |

## 1. Completeness
- **Commission topics:** history model, step names, merging, saved state, limits, redo branches, the journal (append-only, checksummed, write-behind, starting snapshot, rotation on save), recovery (exact rebuild including history; changed or missing file; plain prompts), several documents, and the named tests (cut at every record and random bytes; 10,000-step random sequences; undo exactness) are all covered by numbered requirements. SPEC-000 §2's eleven sections are present.
- **Inventory items claimed in the header:** each is covered where claimed (NOT-057, FIL-015, FIL-016 fully; NOT-028, NOT-083, ARR-007, ENG-045, ENG-067, ENG-073, ENG-075, PLY-047, PLY-070, CND-054 for the undo mechanism via R-17; FIL-014, FIL-024, FIL-049, APP-013, APP-047, APP-146, APP-151, APP-033, APP-147, APP-153, PLY-146, COM-030 in part). Gaps: APP-030, COM-032, APP-114 and possibly APP-150 (m16); the NOT-057 reading (m15).
- **Owner requirements in `inputs/`:** "saving never corrupts the last valid version" (REQ; D6, INV-08), "reliable crash recovery and autosave" (BR §4), undo and redo for every operation (BR §3, §7), benchmarks of undo and redo (BR §8; FB M, R), "no technical text on screen" (FB Y), every "one undo step" item (FB Q, Z, AA, AB, AF, AG; CR; BBH §1): all covered. The FB note that a condensed copy "adds nothing to undo" concerns a superseded feature (CND-001) and is consistent with R-82.

## 2. Consistency
- **Internal:** B1, M1, M2, M3, M8, m3, m7, m28 (all but the minors fixed).
- **With SPEC-001 v0.2:** citations resolve and keep their meaning (checked R-006 to R-008, R-152, R-155, R-156, R-158, R-159, R-164, R-166, R-168 to R-186, R-189, R-193, R-194, R-201, R-207, R-208, R-209, R-216, R-217, P1). Terminology matches except m1 and m2. C-12 (save stamps, SPEC-001 R1 finding m13) remains for SPEC-001 to settle.
- **With SPEC-010 v0.2, point by point (which side should change):**

| # | Point | SPEC-020 (0.3) | SPEC-010 (v0.2) | Side to change |
|---|---|---|---|---|
| 1 | Save pipeline order (snapshot, backup, temporary file, `SaveIntent`, replace, `onSaved`, rotation) | R-60 | R-41 | agree |
| 2 | `SaveIntent` wait 2 s, save continues without it | R-60 step 3 `[confirm]` | R-41 step 8a `[confirm]` | agree; m19 (SPEC-020) |
| 3 | Dirty test | R-26, R-132 | R-41 step 12, R-49 (by revision) | **SPEC-010** (M6, C-21) |
| 4 | File disappears while open | R-131 | R-56 (bar only) | **SPEC-010** (M5, C-20) |
| 5 | Fingerprint for matching | content digest (R-119) | R-14, R-57, R-72 `savedFileSha256` and `fileSha256` row, R-73 item 2 | **SPEC-010** (M9, C-22) |
| 6 | Recovery window and on-open prompt | R-71 to R-74, R-124, R-125 | R-73 items 1–2 (deferring note present) | **SPEC-010** (m24, C-14) |
| 7 | Save stamps outside undo | R-115 | R-25, R-26 | agree; SPEC-001 m13 to settle (C-12) |
| 8 | Plug-in state pulled at save | R-116 (commit before snapshot) | R-52 | agree; m18 (SPEC-020) |
| 9 | Save As / Save a Copy notifications | R-29, R-122 | R-47, R-72 | agree in substance; m25 (**SPEC-010** wording) |
| 10 | Recovery keyed by session ID | R-41, R-64 | R-57, R-72 | agree |
| 11 | Subtree encoding, assets and blobs in records | R-49, R-120 | R-30, R-72 last row | agree |
| 12 | No second autosave; undo history never in the file | R-05, R-61 | R-70, R-71 | agree |
| 13 | Base files: `serialize`, `writeAtomically`, roles | R-44, R-45 (0.3) | R-12 (`checkpoint` role), R-72 | agree after M4 |
| 14 | Recovery offline, no licence, safe mode | R-123 | R-74 | agree |
| 15 | Same file open in another running copy | R-81 | R-57 | agree (both `[confirm]` SPEC-090) |

## 3. Technical feasibility
- **Crash safety, Windows and macOS:** the choices are right: `F_FULLFSYNC` on macOS (plain `fsync` does not flush the drive cache there), `FlushFileBuffers` on Windows, temporary file plus rename plus folder flush for bases, CRC per record so torn or zero-filled tails (possible on NTFS and APFS after power loss, when a file's size was extended but its data not written) are detected. Gaps were the folder flush for new segments and the deletion order (M7), and lock details (m11).
- **Power loss:** the 1 s durability bound is achievable with group commit; with R-128 the bound no longer depends on base-write time (M1). Flush frequency (m22).
- **Full disk:** handled (R-53, R-58, R-107); remaining gaps m13 and m27.
- **Damaged files:** prefix semantics, digests and base fallback are sound once two bases are kept (M2) and segments are deleted oldest-first (B1).
- **Performance:** the targets are consistent with ARCHITECTURE §9.2, BENCHMARKS-AND-TESTING and SPEC-001-R-193/194. R-96 (≤ 3 s for RD-1 plus 5,000 edits) is plausible because checkpoints bound replay to about 500 records; R-130 adds about 1 MB at most per `Begin` for 10,000 steps. R-92 needs measuring (m29); R-33 needs a definition (m5).

## 4. Testability
Every requirement and invariant is mapped to tests in §11.1, now including R-128 to R-134, INV-09 and INV-10 (R-135). Weak points: m3, m4, m5, m6, m20.

## 5. Licensing
SPEC-020 adds no third-party library or format: it uses SPEC-010's encoding (JSON per D-06, candidate MIT), CRC-32C and SHA-256 (public algorithms), and OS file APIs. Vim's documentation and the SQLite documentation are cited as literature only, which is consistent with `CLEANROOM.md` §1 item 4. m21 asks that the hash and property-test implementations be named or registered. **Nothing needs the owner's approval** under `DEPENDENCIES.md`'s policy.

## 6. Clean-room hygiene (SPEC-000 §4)
No finding. The design is derived from database recovery literature (write-ahead logging, group commit, checkpoints), file-system crash-consistency research, the command and memento patterns and a published user-level description of undo branches; the reasoning is given for each choice. The names (`Begin`, `Commit`, `Checkpoint`, segment, base, saved node, preferred child, "Recover Unsaved Work") are generic database or general-software terms, not names from any notation program's internals or file formats. The one statement about other programs (R-20, how undo behaves in common notation programs) is labelled black-box and is user-level. No MuseScore or other notation-program names, structures, paths or code appear. Note for the implementation: R-20's reference to Vim is to its **user documentation**; Vim's source must not be used as a design basis either, to keep the reasoning independent.

## Applied and open
- **Applied in 0.3:** B1, M1, M2, M3, M4, M5 (SPEC-020 side), M6 (SPEC-020 side), M7, M8. New requirement IDs R-128 to R-135 and INV-09, INV-10; R-45, R-46, R-50, R-55, R-57, R-60, R-67 and INV-06 amended with their old text kept visible where it was replaced. No requirement was renumbered.
- **Open:** M9 (SPEC-010 side; C-22), the SPEC-010 halves of M5 and M6 (C-20, C-21), and m1 to m29 (listed as C-23 in SPEC-020 §13).
- **Status:** no Blocker remains, so SPEC-020 is set to **Reviewed (agent)** (version 0.3).
- **For the owner:** m14 (order of the recovery window and the crash-report offer) and m15 (meaning of NOT-057's "optionally kept after saving"), in addition to SPEC-020's existing Q-01 to Q-11.
