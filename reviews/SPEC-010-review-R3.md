# Review R3 of SPEC-010 (native project format and file handling)

| Field | Value |
|---|---|
| Specification | `specs/SPEC-010-native-project-format.md`, reviewed at **v0.2** (Draft, 4 Dec 2026) |
| Reviewer | R3, a fresh agent that did not write SPEC-010 or SPEC-020 (`sessions/2026-12-04-R3-review-SPEC-010.prompt.md`) |
| Date | 4 Dec 2026 |
| Result | **No Blockers. 13 Major findings, all applied in SPEC-010 v0.3. 30 Minor findings open** (findings 14–43). Status set to **Reviewed (agent)**. |
| Also handles | ARCHITECTURE review R2, minor finding **m-23** (treated as part of finding 1, applied) |

## 1. What was read, and how
Read in full or in the parts that bear on SPEC-010: `CLEANROOM.md`; `specs/SPEC-000-process.md`; the two commissioning prompts (`sessions/2026-12-01-A-SPEC-010-native-project-format.prompt.md`, `sessions/2026-12-04-A-SPEC-010b-completeness.prompt.md`) and `sessions/COMMON-PREAMBLE.md`; all of `inputs/user/` and `inputs/screened/` (the sections on projects, files, performance, standing rules, Phase 6 storage, refinement-phase imports, CP1 and AF projects, condensing and Big Band Harmony round trips); `FEATURE_INVENTORY.md` (all FIL items, the APP project, template, performance and rule items, COM-020 to COM-039, NOT-057); `architecture/ARCHITECTURE.md` §5.3, §5.4, §9.2, §11, §12.8; `architecture/BENCHMARKS-AND-TESTING.md` §1–§3; `ROADMAP.md` (M03, the specification catalogue); `DECISIONS.md` (D-005, D-006, D-009, DN-16, DN-22); `DEPENDENCIES.md`; `LEGAL_RISKS.md`; `reviews/ARCHITECTURE-review-R2.md` (m-23 and the SPEC-010 mentions); `specs/SPEC-001-score-data-model.md` v0.2 (every requirement and invariant SPEC-010 cites, the reference documents, derived data, open questions) and `reviews/SPEC-001-review-R1.md` (m13); `specs/SPEC-020-undo-journal-recovery.md`.

**SPEC-020 changed twice during the review.** When I started, SPEC-020 was v0.1; it then became v0.2 (13:37) and v0.3 after review R4 (13:38). The R4 items for SPEC-010 are handled in §3.3. The parallel completeness agent finished **v0.2** at 13:37 (its change log and §12.1 are complete). Every interface point below is judged against **v0.2**. Its §12.1 asks SPEC-010 to change on four points (its C-11, C-14, C-16, C-18); findings 2–5 deal with them.

Two Microsoft documentation pages (the `MoveFileExW` and `ReplaceFileW` reference pages on learn.microsoft.com) could not be fetched: the fetch permission was not granted in time. The Windows facts in finding 1 therefore rest on my recollection of that published documentation. They are marked `[confirm]` (C-25 in SPEC-010) and are to be checked by the platform layer and by tests T-47 and T-48.

No file outside `/home/claude/jubelle-next-specs` was opened. No notation program's source code or internal format was consulted, from the web or from memory.

## 2. Summary
SPEC-010 v0.2 is a careful, well-reasoned specification. The container and encoding choices are argued from first principles and public standards. The save pipeline is the right shape. Versioning and unknown-data preservation are unusually thorough, and the test obligations are strong. The completeness agent left a sound document.

The Major problems fall into four groups:
- **Durability:** a save could be reported as successful before its replace was durable (finding 1). On Windows, the replace call that R-43 prefers has no write-through option.
- **Internal contradictions:** the save stamps make INV-09 and R-42 false as written (finding 2); the thumbnail breaks INV-08 (finding 9); the name-length rule breaks the cross-platform promise (finding 10); the RD-1 document was equated with ORCH-40×300 (finding 12).
- **The interface with SPEC-020 v0.2:** clean and dirty decided by revision number (finding 3), outdated recovery prompts (finding 4), the interface table (finding 5).
- **Gaps in crash and forward-compatibility handling:** interrupted project creation (finding 6), open documents during folder operations (finding 7), images used only by newer data (finding 8), the first save of a document with no file (finding 13). Finding 11 is the licensing gap: image codecs.

All of these are fixed in v0.3 without renumbering. New requirements are R-117 to R-121, new targets P-22 and P-23, new tests T-47 to T-58, and new confirm items C-25 to C-27.

## 3. Findings

Severity: **Blocker** = the specification cannot be implemented safely as written; **Major** = a contradiction, a gap in a required topic, or a risk to the user's work, which must be fixed before implementation; **Minor** = should be fixed, but does not block implementation.

### 3.1 Major findings (all applied in v0.3)

**1. Major: a save can be reported as successful before it is durable (crash safety on power loss).** *Location:* R-41 steps 10–12, R-43, R-64, INV-02, T-13; ARCHITECTURE review R2 **m-23**.
- R-41 step 10 says "Windows: write-through replace, R-43", but R-43 prefers `ReplaceFileW`, which has no write-through option. As I recall Microsoft's documentation, `MOVEFILE_WRITE_THROUGH`'s flush guarantee is stated for moves done as copy and delete, not for a same-folder rename.
- On macOS, `fsync` on the folder does not ask the drive to empty its cache (Apple *fsync(2)*).
- After `onSaved`, the user may close the score, and SPEC-020-R-62 then deletes the journal. A power cut that undoes a cached rename would then lose a save the user saw succeed. INV-02 (old *or* new version) still holds, but "nothing the user saved is lost" (T-12, BENCH-T §3.6) does not.
- Also, as I recall the documentation, `ReplaceFileW` without a backup file name can, on some failures, leave the old file gone and the new one under its temporary name, which contradicts INV-02's "never absent".
- The backup made at step 5 was not required to be durable before the replace.
- **m-23:** R-42's read-back reads the OS cache, so it verifies the serialisation, not the medium. The spec did not say so.
- T-13 simulates POSIX ordering; it cannot show what real Windows and macOS calls achieve.

*Fix (applied):* new **R-117**: every save, backup, metadata write and rename is made durable before success is reported or relied on. macOS: `F_FULLFSYNC` on the folder, falling back to `fsync`. Windows: flush the replaced file and the folder by the tested method, without relying on the replace call. R-41 steps 8, 10 and 12 now order success after durability. R-43 gives `ReplaceFileW` a backup name and restores *P* at once on any failure. R-53 covers leftover `.old` files on all volumes. R-64 makes the backup durable before step 9. R-42 states the m-23 point. New tests **T-47** (power cuts on real or virtualised storage, including 0–5 s after success is reported) and **T-48** (every replace failure code). New **C-25** for the exact Windows calls and failure states.

**2. Major: save stamps make INV-09, R-42 and T-01 false, and their interface was incomplete.** *Location:* R-25, R-26, R-27, R-42, R-47, INV-09, T-01; SPEC-020-R-115 and SPEC-020 C-12.
- R-25 to R-27 write values into the file (dates, application version, composition name, tags, a new UUID on Save As or Save a Copy) that are not in the snapshot *S*.
- INV-09 (`load(save(S)) = S`), R-42's full check and T-01 therefore fail for every save.
- It was not said whether the open document takes these values afterwards.
- SPEC-020 v0.2 (R-115) now exempts save stamps from the history but needs their values in `Saved` and `PathChange`, which SPEC-010's `onSaved` and `onPathChanged` did not pass.

*Fix (applied):* §4 defines save stamps and `stamp(S, w)`. R-25 adds a five-item procedure:
- the writer serialises `stamp(S, w)`;
- verification and INV-09 compare with `stamp(S, w)`;
- after Save and Save As the document adopts *w* outside the history and passes it to SPEC-020;
- Save a Copy adopts nothing;
- on open, the manifest wins.

R-42, INV-09, T-01 and R-47 are amended (`onPathChanged` only after success, carrying the new UUID). New test **T-49**. Still `[confirm]` with SPEC-001 (review R1 finding m13), which is the other side; see §4.

**3. Major: clean and dirty were decided by revision number, contradicting SPEC-020.** *Location:* §4 "Clean revision", R-41 step 12, R-49 (SPEC-020 v0.2 C-16). An undo back to the saved state is a new revision (SPEC-001-R-172) but must make the document clean (SPEC-020-R-26, R-28). SPEC-010's test would have left it dirty. *Fix (applied):* §4 replaces the term with "Clean / dirty: decided only by SPEC-020-R-26". R-41 step 12, R-49 and R-50 defer to SPEC-020. New test **T-50**.

**4. Major: the recovery prompts in R-73 contradicted SPEC-020.** *Location:* R-73 items 1 and 2 (SPEC-020 v0.2 C-14). Version 0.2 deferred to SPEC-020 in a note, but left normative text with other choices ("[Open restored copy] [Compare] [Discard]", "[Open with the changes] [Open the saved version]"). It also left the matching rule "same UUID and base digest", which disagrees with SPEC-020-R-64 (path, or UUID plus the last-saved content digest). *Fix (applied):* items 1 and 2 now name the entry points and refer to SPEC-020-R-63, R-64, R-71 to R-74 and R-124. Item 5 includes undecided candidates (SPEC-020-R-125).

**5. Major: the interface table R-72 did not match SPEC-020 v0.2.** *Location:* R-72.
- `recoveryCandidates()` returned `savedFileSha256`, but SPEC-020-R-119 compares by content digest (SPEC-020 C-11).
- `fileSha256` was described as SPEC-020's file comparison.
- `onSaved` lacked the save stamps.
- `onPathChanged` lacked the old path and the new UUID (SPEC-020-R-46, R-29) and did not list creation or category operations.
- The asset row was still `[confirm]` although SPEC-020-R-120 agrees.

*Fix (applied):* all these rows updated. The table's heading now records the check against SPEC-020 v0.2. New §10.2 gives the status of every point between the two specifications.

**6. Major: interrupted project creation was neither completed nor cleaned up.** *Location:* R-87, R-89, T-12. The staging folder `.~new-…` holds the new score's only saved copy between steps 3 and 4. No requirement handled a crash there: R-53 covers only `.tmp` and `.old`, and R-89 covers only §5.12. T-12 nevertheless expects "no orphaned staging folders". Removing such a folder blindly could delete the only saved copy. Also, the final rename changes the open score's path without telling SPEC-020. *Fix (applied):* R-87 records creation in the intent log, completes a creation whose staging score verifies, and removes others. Step 4 makes the rename durable and calls `onPathChanged`. R-89 covers creation. New test **T-51**.

**7. Major: open documents were not followed during category rename, main-folder move and project delete.** *Location:* R-79, R-76, R-94, R-72. Only project rename and move told SPEC-020 and rebound open documents. After a category rename, an open score would save into a folder that no longer exists, with a misleading "can't be reached" message, and SPEC-020's recorded path would be wrong. Deleting a project whose score is open was unspecified. *Fix (applied):* new **R-118**: wait for saves, rebind, `onPathChanged` for every path-changing operation; deleting a project first closes its open scores (Cancel cancels); refuse while another running Jubelle has an affected file open. New test **T-52**.

**8. Major: images and blobs used only by newer data were dropped by an older Jubelle (forward compatibility).** *Location:* R-104, INV-07, R-38. R-104 keeps "exactly" the assets the known model references. An image referenced only from an unknown member, an opaque record or an unknown part is invisible to an older reader, so it would be dropped at save. That silently loses newer data, contrary to F6, FIL-026 and SPEC-001-R-167. R-38 item 4 recognises ID references, but not digest references. *Fix (applied):* new **R-119**: while preserved unknown data exists, keep every asset and blob present in the file as opened, and list `unknownData` as unverified; a version that understands everything drops unreferenced assets at its next save. R-104 and INV-07 amended. New test **T-53**.

**9. Major: the thumbnail broke determinism and could show music not in the file.** *Location:* R-15, INV-08, ARCH-R-53. R-15 took the thumbnail "from the most recent completed layout", which may belong to an earlier or a later revision than the snapshot. The bytes of two saves of one snapshot could then differ, contrary to INV-08 and ARCH-R-53. The picture could also show edits that are not in the saved file. *Fix (applied):* R-15 allows only a rendering of the snapshot's own revision, or the previous bytes reused when the content digest is unchanged, otherwise none; fixed PNG encoder settings; encoding through R-120. INV-08 explains how the thumbnail satisfies it, and that cross-platform byte tests run with the thumbnail disabled or fixed (rasterisation can differ between operating systems). New test **T-54**.

**10. Major: the derived-name length rule could produce names that are invalid on macOS.** *Location:* R-107 step 5, R-109, FIL-037, REQ §10. 100 UTF-16 code units of CJK text are about 300 UTF-8 bytes. macOS allows 255 bytes per name, and HFS+ stores names decomposed, which makes accented names longer still. With " (2)", a backup date, a pinned reason or the extension added, R-107's promise ("valid on both platforms") fails, and R-109 then refuses. *Fix (applied):* R-107 also limits the derived part to 150 UTF-8 bytes in NFD, and requires every composed name (backup, export, duplicate suffix) to be checked against both platforms' limits. New test **T-55**. New **C-26**.

**11. Major (licensing): image decoding and encoding had no stated means within the dependency policy.** *Location:* R-99, R-100, R-15; `DEPENDENCIES.md` policy (D-005). The card-image rules require decoding PNG, JPEG, HEIC and WebP, re-encoding to JPEG or PNG, applying orientation and stripping metadata. The thumbnail needs a PNG encoder. No codec is registered. A typical choice (for example a PNG library under its own licence, which is not on the pre-approved list, or a codec bundled inside another dependency) would breach the conservative policy or need the owner. *Fix (applied):* new **R-120**: use the operating system's imaging services (Windows Imaging Component, ImageIO); no third-party codec for these purposes without a register entry, and owner approval where the licence is not pre-approved; no extra codec packages required. New test **T-56**.

**12. Major: the performance targets equated two different documents.** *Location:* §8 preamble ("RD-1 = ORCH-40×300, RD-2 = BB-18×200"), R-17. RD-1 has about 60 000 events (SPEC-001-R-189); ORCH-40×300 has about 150 000 (BENCH-T §2.3). ARCHITECTURE §9.2's save and open budgets are stated on ORCH-40×300. Meeting P-02 and P-07 on RD-1 therefore does not show the architecture budgets. The M03 decision between JSON and binary encoding (R-17) would have been taken on a document about 2.5 times smaller than the budgeted one. *Fix (applied):* preamble corrected. New **P-22** (complete save on ORCH-40×300, ≤ 400 ms median, including the R-117 flushes and the `SaveIntent` wait) and **P-23** (open to first-page readiness on ORCH-40×300, ≤ 300 ms). The M03 gate is judged on ORCH-40×300 as well. New test **T-58**.

**13. Major: the first save of a document without a file was undefined.** *Location:* missing; SPEC-020-R-77 ("Save goes through the normal new-project flow (SPEC-010/SPEC-090)"), R-60, R-69, R-114. Imported scores, recovered untitled scores, repaired (D2/D3) and restored documents have no bound path. SPEC-020 relies on SPEC-010 for their Save, and SPEC-010 defined nothing. *Fix (applied):* new **R-121**: Save offers **Save as new project…** by default (R-87 for the open document, with the name and last category prefilled, and `onPathChanged` from "untitled"); Save As stays available. New test **T-57**.

### 3.2 Minor findings (open; not applied)

| # | Location | Finding | Proposed fix |
|---|---|---|---|
| 14 | R-82; FIL-027; FB AF | Recent files: FB AF asks for "the 10 most recently saved scores, by real last-saved time, newest first, no duplicates; updated after Save and Save As". R-82 defines only how entries are stored. | Add: ordered by the writer stamp's save time, at most 10 shown, deduplicated by project UUID or path, updated at R-41 step 12 for Save and Save As only (not Save a Copy or exports). |
| 15 | Header, §1.3 | Inventory items covered but not listed: APP-105 (file side of Save as Template and "supplied templates never overwritten", R-16); APP-110, APP-147, APP-153 (open and save measurements, §8); APP-013 (several documents, R-57); COM-028 ("user data outside the program folder", R-05). C-13 is stale (ROADMAP and ARCH §5.4 now strike through SPEC-011 and SPEC-022); C-14 is stale (SQLite is registered as D-26, Candidate). | Add the IDs with their scope; close C-13; restate C-14 as "D-26 must be Adopted before use". |
| 16 | T-05 | The owner's save-and-reopen checks omit Big Band Harmony output and generation records (BBH "save and reopen"), condensing settings surviving bar insertion and deletion before them (condensing requirements, round trip), applied page-turn breaks, the automatic swing marking setting (SPEC-001-R-214) and Apply Part Layout results. | Extend T-05's list. |
| 17 | R-41 steps 3–5; P-06 | P-06 says the backup copy is "overlapped with serialisation", but R-41 says "in order". | Allow steps 3 and 4–5 to run concurrently; require only that 4 and 5 finish before step 6. |
| 18 | R-43 (macOS) | Copying *P*'s metadata to *T* must happen before *T* is flushed (step 7); otherwise a second flush is needed. | Say "before step 7". |
| 19 | R-53 | A leftover `.tmp` that verifies while *P* also exists: "deleted only after verifying they are not the only copy of a newer version" is ambiguous (a verified, different `.tmp` *is* such a copy). ARCH §5.3 says "offered for recovery if newer". | If its writer stamp is newer and its content digest differs from *P*'s, move it into Backups as a pinned backup "(unfinished save)"; otherwise delete it. |
| 20 | R-17 vs §3.2 | R-17 adopts the binary encoding only if RD-1 misses the budget "by more than 25%", so a budget missed by up to 25% would be accepted silently. ARCH-R-44 allows budget changes only by recorded decision, and FB U says never weaken tests. | Any miss is recorded in `DECISIONS.md` with the choice made; the 25% tolerance applies only to the encoding choice, not to the budget. |
| 21 | R-18 rule 5 | "Shortest round-trip form" does not fix the text form (exponent notation, case of `e`, leading zeros), so byte identity across platforms depends on the library. | Specify the exact serialisation, e.g. ECMAScript's Number-to-String as RFC 8785 §3.2.2.3 restates it. |
| 22 | R-18 rule 6, R-40 | Sparse defaults: if a later version changes the schema default of an *existing* member, old files silently change meaning. R-40 covers only members added later. | State that schema defaults are frozen within a major version; a changed default needs a new member or a major change. |
| 23 | R-21 | "No other member name may end in `Id`/`Ids`" conflicts with natural names of non-reference identifiers in the model: the document UUID, a proofread check ID such as `range.professional` (SPEC-001-R-142), a plug-in identifier (SPEC-001-R-152). | Require such members to use other names (`documentUuid`, `checkKey`, `pluginKey`); state that the rule covers model parts only, not the manifest. |
| 24 | R-12, R-09 | The document UUID appears in both the manifest and `score.json`, without a rule for when they differ. | They MUST be equal; a mismatch is damage (D2) and `score.json` wins. |
| 25 | R-42, P-02, P-05 | The full check is mandatory on the first save of each session, so that save takes about P-02 + P-05 = 700 ms on RD-1, above ARCH §9.2's 400 ms. | Record a budget note (ARCH-R-44), or state that the ARCH budget excludes the first-save full check; measure it in T-29. |
| 26 | §8, last paragraph | "P-02 + P-07 must beat [8.1 s open + save] … with ORCH-39×285" compares internal timers with an external measurement of a different operation on a generated, not the owner's, score. That contradicts BT-R-01 (E1, E2, E3, E5). | Restate as context only, or require a BT-R-01-conformant comparison (B-SAVE-1 and B-OPEN-1, same file, external timing). |
| 27 | R-106 | Exports use "steps 6–10 of R-41", which include the native-format verification (step 8). | Steps 6, 7, 9 and 10 plus R-117, and the export's own self-check (ARCH-R-23). |
| 28 | R-48 | The "unverified copy" is written into Backups under a name that rotation (R-66) does not recognise, and it is not pinned. | Make it a pinned backup by definition; say what happens if the disk is full. |
| 29 | R-66 | "Never delete … the only copy of a version still referred to by recovery data" has no interface and cannot be tested. SPEC-020 recovers from its own bases (SPEC-020-R-44) and uses backups only as a last resort (R-74). | Delete the clause, or define a SPEC-020 query for it. |
| 30 | R-76 (b) | "Move my projects there" removes the old folder's contents permanently, whereas a project delete goes to the Recycle Bin or Trash (R-94). | Use the Recycle Bin or Trash where available; permanent deletion only after a second confirmation. |
| 31 | R-96 | Add to Projects loads and re-saves the file. A damaged file (D2/D3), or one with readOnly or incompatible features (R-36), cannot be re-saved by this version. | Refuse with a plain message (offer opening it first), or byte-copy with a pinned note; state which. |
| 32 | R-75, R-45 | macOS asks the user's permission before an app may use the Desktop; Windows Controlled Folder Access can block unknown apps from writing there. Either can make first-start folder creation, or any save, fail with an unexplained "not allowed". | Detect both and explain in plain words; offer Try again, or choose another location. |
| 33 | R-109 | A long-path-aware application manifest works only when the system's long-path setting is on; some shell services (for example sending to the Recycle Bin, R-94) may not accept extended-length paths. | Use the `\\?\` form for all file APIs; `[confirm]` each shell API used, with a fallback message. |
| 34 | P-14, R-82 | On a cloud-synced Desktop, `project.json` files may themselves be online-only, so a cold scan of 1 000 projects may download 1 000 files. | Apply P-14 to locally available files; show the cached index at once and update it progressively. |
| 35 | Dependencies | Not registered for this spec's needs: a ZIP reader and writer (own, or minizip, which R2 asked to register); the SHA-256 and CRC-32C source (OS cryptography services, libsodium D-23, or an own implementation from FIPS 180-4 and RFC 3720); simdjson if used; the JSON Schema validator (R-23) and the fuzzing engine (T-17) as build-time tools. | Name the intended sources in §2, and have the coordinator register them (all are on the pre-approved licence list or are OS services, so no owner approval is needed). |
| 36 | §9 | No named test for R-24 (dump tool), R-32 (refusing pre-release files), R-35 (pinned backup before upgrade), R-46 ("Save a copy elsewhere" defaults), R-54 (cloud placeholders, Cancel, time-out, conflict copies), R-112 (SMB shares). | Add tests; cloud placeholders can use a test sync provider on each OS. |
| 37 | T-03; ROADMAP M03 exit | ROADMAP M03 requires "format round trip: byte-identical re-save"; T-03 checks saving one snapshot twice, not open → save. | Add: opening a file written by the same version and saving it with the same clock reproduces its bytes (thumbnail rule of R-15). |
| 38 | R-63 | "<folder name of the score>" has no meaning for scores outside Projects. | Use the score file's name without extension. |
| 39 | R-114 vs SPEC-020-R-117 | "As one transaction" suggests an undo step, whereas SPEC-020-R-117 makes the imported document the root of a new, empty history. | Say that the import builds the document, which becomes the root of its history (no undo step). |
| 40 | R-55, R-56 | A manifest that cannot be read at the external-change check is not covered; reading the manifest of an online-only file makes the sync client download it. | Treat an unreadable manifest as "changed"; say that the manifest read happens only after size or time changed (already so) and may trigger a download. |
| 41 | R-85 | `extraCategoryIds` implements the provisional default of owner decision DN-22 (ARCH Q20) without citing it. | Add `[owner]` DN-22. |
| 42 | R-52 | Still says that how a pulled plug-in state appears in the history is open; SPEC-020-R-116 now defines it as an ordinary undoable commit before the snapshot. | Cite SPEC-020-R-116; leave only SPEC-07x `[confirm]`. |
| 43 | §0 summary item 3 | "Forces it onto the disk" is now fully true only with R-117. | No change needed. Noted so that the owner summary is re-checked if R-117 changes after C-25. |

### 3.3 Points raised by SPEC-020 v0.3 and its review R4 (taken as my own findings, at the coordinator's request)
SPEC-020 became v0.3 ("Reviewed (agent)", review R4, `reviews/SPEC-020-review-R4.md`) while this review was being finished. R4 names five changes for SPEC-010. I agree with all of them and applied them in v0.3, as part of finding 5 (interface):

| R4 item | Point | Severity here | Status |
|---|---|---|---|
| M9 / SPEC-020 C-22 | Recovery matching by content digest, not whole-file hash: R-14, R-57, R-72 (`savedFileSha256`, `fileSha256` row), R-73 item 2; also §3.3, which said the same | Major (within finding 5) | **Applied:** all five places now follow SPEC-020-R-119. |
| C-20 (R4 M5) | A file that disappears while open and is not found again must notify SPEC-020; otherwise the document stays clean and its journal is deleted at close | Major (within finding 5) | **Applied:** R-56 calls `onExternalChange`, and the next Save follows R-121. The R-72 row lists the case. |
| C-21 (R4 M6) | R-41 step 12 and R-49 must use SPEC-020's `isDirty` rather than revision numbers | Major (same as finding 3) | **Applied:** §4, R-49, and a new R-72 row for `isDirty`/`onDirtyChanged` (SPEC-020-R-132, I-11). |
| m24 | R-73 items 1–2 must refer to SPEC-020-R-71 and R-124 | Minor in R4; Major here (finding 4) | **Applied** (finding 4). ARCH-R-19 is left for the coordinator. |
| m25 | `onPathChanged` and `onSaved` only on success, inside step 12 | Minor | **Applied:** R-47 and the R-72 `onSaved` row. |

After these changes no point between SPEC-010 v0.3 and SPEC-020 v0.3 is open on the SPEC-010 side. On the SPEC-020 side, SPEC-020-R-133 makes journal renames durable with `MOVEFILE_WRITE_THROUGH` on Windows. The doubt in finding 1 and C-25 applies there too, so **SPEC-020 should** follow whatever T-47 establishes for SPEC-010-R-117.

## 4. Interface consistency (task item 2)

**SPEC-001 v0.2.** Every SPEC-001 requirement and invariant that SPEC-010 cites exists with the cited meaning (checked: R-001, R-003 to R-008, R-010, R-124, R-134, R-139, R-142 to R-146, R-152, R-153, R-155 to R-157, R-159, R-161, R-164 to R-168, R-170 to R-172, R-180 to R-182, R-186, R-187, R-189, R-194, R-196, R-197, R-201, R-208, R-214, R-216, R-217; INV-001, INV-014, INV-038, INV-042; Q-11, Q-17). Terminology agrees: Score, flow, layout, extension store, document identifier, fragment, canonical equality. Disagreements, and which side should change:
- **SPEC-001 should change** (m13): SPEC-001-R-007 and R-008 still describe the save stamps as ordinary document data. SPEC-010 (R-25, 0.3) and SPEC-020 (R-115) now agree on treating them as save stamps outside the history; SPEC-001 should say so, or move them to file-level metadata (either works with SPEC-010 v0.3).
- **SPEC-001 should change** (R2 m-36; SPEC-010 C-22): SPEC-001-R-008 says "the project library (SPEC-09x) is authoritative"; under D-009 the on-disk library is SPEC-010 (`project.json`, R-26).
- **SPEC-001 should clarify:** R-006's "kept for the file's life" is read by SPEC-010 as "for this file and its backups" (R-27). This is consistent with SPEC-001-R-217 but worth stating there.
- SPEC-001-R-143 allows the full style to be written (R-28): agreed.

**SPEC-020 v0.2 and v0.3.** See SPEC-010 §10.2 (added in 0.3) and §3.3 above. After 0.3, every point is agreed or resolved, except:
- **SPEC-020 should change:** R-77 has no row for a file whose content digest equals an **earlier** `Saved` digest (a backup restored outside Jubelle, or a save undone by a power cut where R-117 could not flush). Proposed: the saved node becomes that earlier node.
- **SPEC-020 should change (wording):** §1.2 still names "SPEC-010 / SPEC-011"; SPEC-011 is merged into SPEC-010 (D-009).
- **SPEC-020 may cite** SPEC-010-R-117 in R-62: deleting the journal at close is safe only because a reported save is durable.
- C-16 (save stamps) is agreed between SPEC-010 and SPEC-020 and open only with SPEC-001.

**SPEC-021 (outside the named scope, noted).** SPEC-021-R-107 defines its own clipboard fragment header (format version, application version, schema version, source UUID, shape, provenance, link payload) instead of citing SPEC-010-R-31's fragment package. **SPEC-021 should change** to cite R-31; any field it needs that R-31 lacks (the link payload of SPEC-021-R-106) should be added to `fragment/provenance.json` in SPEC-010's next revision (C-20).

**Architecture.** ARCH-R-19's recovery choices are superseded by SPEC-020-R-71 and R-124 (the coordinator should align ARCH-R-19). ARCH-R-47's "with write-through on Windows" should be read through SPEC-010-R-117. ARCH §5.3's "temporary files … offered for recovery if newer" matches minor finding 19.

## 5. Technical feasibility (task item 3)
- **Crash safety and power loss:** sound in design: temporary file in the same folder, flush, verify, atomic replace, folder flush; the two-step path for non-atomic volumes; the intent log for multi-step operations. The weaknesses were durability and the `ReplaceFileW` failure states (finding 1) and interrupted creation (finding 6), both fixed. The exact Windows flush calls remain `[confirm]` C-25 and must be settled by T-47 on real or virtualised storage. Simulation alone (T-13) cannot settle them.
- **Full disks:** handled (R-45; the backup failure does not block the save, R-64). Minor improvements: offer to remove old backups of that score in the disk-full message, and say that intent-log and metadata writes that fail refuse the operation before it starts. Neither is in the table above, because both are small; they can be added with finding 28.
- **Damaged files:** D0–D4 outcomes, salvage by scanning local headers (possible because data descriptors are forbidden, R-07), repair passes that invent no music, pinned "(damaged)" backups, and hostile-package limits are all feasible and well tested (T-09 to T-11, T-17).
- **Performance:** the estimates are plausible but unmeasured (C-01). The important correction is the document (finding 12). The flushes of R-117 (typically tens of milliseconds each on SSDs) are now inside P-22. The first-save full check needs a budget note (minor finding 25).
- **Cloud folders:** never keeping files open, tolerating placeholders, and retries for sync locks are right. Minor findings 32 and 34 cover the OS privacy prompts and placeholder metadata.

## 6. Testability (task item 4)
Test obligations are strong: round trip, determinism, compatibility in both directions, damage, fault injection, fuzzing, names, projects, interfaces. Version 0.3 adds T-47 to T-58 for the new and amended requirements. The remaining gaps are in minor finding 36. One structural point: T-13's simulated reordering cannot prove what real OS calls do, hence T-47.

## 7. Licensing (task item 5)
- ZIP and deflate (zlib, D-04 Candidate), JSON (nlohmann/json, D-06 Candidate), SQLite for the cache index (D-26 Candidate) and the OS file APIs are consistent with the conservative policy, provided each is Adopted (pinned and licence file checked) before use.
- The public standards cited (APPNOTE, RFC 1950/1951/8259/8785/3720/9562, FIPS 180-4, Unicode UAX #15) carry no licence obligations for an implementation. No patent issue is known for the ZIP subset chosen: no encryption, deflate only.
- Image codecs were the gap (finding 11, fixed by R-120). Unregistered build or runtime pieces are listed in minor finding 35.
- **Owner approval is needed only if** someone later wants a third-party image codec whose licence is not on the pre-approved list (for example a PNG library under its own licence), or the media-type and extension names (O-01, C-02) go ahead before the trademark search (LR-09).

## 8. Clean-room hygiene (task item 6; SPEC-000 §4)
No problems found. Checked:
- No notation program's internal names, classes, file paths, element names or algorithms appear.
- The legacy `.mscz` extension appears only where the owner's requirements quote it, with an explicit statement that nothing about that format is used (§2), and as the DN-04 non-goal.
- The container conventions (an uncompressed `mimetype` first entry, a manifest with digests) are attributed to public standards (OpenDocument and EPUB packaging, the SQLite articles, ext2/3/4 feature flags), and the reasoning for each choice is given.
- Black-box statements about current Jubelle are marked as such (§8, FB citations).
- No long quotations.
- The folder names are the owner's own (REQ §3).

My own fixes introduce only operating-system API names and public documentation.

## 9. Status and what remains
- **Applied in v0.3:** findings 1–13, including R2's m-23 (in finding 1). Requirement numbers unchanged. New: R-117 to R-121, P-22, P-23, T-47 to T-58, C-25 to C-27, §10.2.
- **Open:** minor findings 14–43 (above); SPEC-001 m13 and m-36 (other side); SPEC-020 points in §4 (other side); SPEC-021-R-107 (other side); C-25 (Windows durability calls) to be settled by the platform layer with T-47 and T-48.
- **Status:** no Blocker remains, so SPEC-010 is set to **Reviewed (agent)** (v0.3). Implementation may start provisionally under DN-03, subject to the owner's later approval.

## 10. Owner decisions
No new owner decision is created by this review. The existing questions O-01 to O-14 remain, together with DN-16 (file extension, backup retention) and DN-22 (a project in several categories; minor finding 41). One possible cost: if the power-cut test T-47 needs a physical test machine rather than virtual machines, that equipment would cost money and needs the owner's approval (C-27).
