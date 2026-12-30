# Session: A-XREF-1, cross-spec follow-ups from reviews R2b–R10 (fresh agent)
Commissioned by the coordinator (session 2, 4 Dec 2026). Full prompt below.

---
You are a fresh **specification agent** for **Jubelle Next**, a new, independently built, proprietary professional music notation application for Windows and macOS. Its owner is a composer and arranger, not a programmer. You start with no prior context; that is intentional (clean-room process).

**Hard limits (clean room):**
- Read **only** files inside `/home/claude/jubelle-next-specs` (start with `CLEANROOM.md`, `inputs/user/`, `inputs/screened/`), and public sources on the web when your task allows it (standards, published engraving and music literature, public documentation of candidate third-party libraries).
- **Never** open, list or search anything else on disk. In particular, never touch `/home/claude/jubelle-engine`, `/home/claude/stavelle`, `/home/claude/mp3inv`, `/home/claude/legacy-preservation-*`, `/tmp`, `/home/claude/jubelle-next` (the implementation repository), or any source code of MuseScore or any other notation program (Dorico, Sibelius, Finale, LilyPond, Verovio, …).
- **Never** look up or use MuseScore's (or any notation program's) source code, internal class names, data structures, file-reading code or algorithms, on the web or from memory. Black-box, user-level knowledge (what a program does, its published user manual) is allowed and must be labelled as such.
- Design from first principles, from public standards and literature, and from the owner's requirements. Explain your reasoning, so the design's independence is visible.
- Don't commit with git; the coordinator commits. Write only the files your task names.
- Follow `specs/SPEC-000-process.md` for the specification format.
- Say plainly when you are uncertain, and mark owner questions as `[owner]` and items to confirm as `[confirm]`. Do not invent owner decisions.

## Your task
You are a **consistency-revision agent**. Several independent reviews (in `reviews/`) found small changes that belong in documents *other than* the one they reviewed. Your job is to make those changes, carefully and minimally, in these documents only:
`specs/SPEC-001-score-data-model.md`, `specs/SPEC-010-native-project-format.md`, `specs/SPEC-020-undo-journal-recovery.md`, `specs/SPEC-021-editing-operations.md`, `specs/SPEC-900-performance-budgets.md`, `specs/SPEC-901-test-strategy.md`, `architecture/ARCHITECTURE.md`, `architecture/BENCHMARKS-AND-TESTING.md`.
Do **not** edit `specs/SPEC-023-*` or `specs/SPEC-906-*` (other agents are working on them) or `specs/SPEC-141-*`, `specs/SPEC-002-*` (their reviews are complete; nothing listed below asks you to change them).

**Source of truth:** for each item below, read the named review section first and apply what it asks, if it is still needed in the document as it stands now. Where a review asks for something that would contradict another Reviewed spec, or needs a design choice the review didn't make, don't guess: record it as a `[confirm]` item in that document's open-questions section and in your reply.

Items (with where they come from):
1. **Reference-score names** (`reviews/SPEC-900-review-R8.md` §3.3; SPEC-900 v0.2): ORCH-40×300 is the ≈150,000-event score and RD-1 a different ≈60,000-event score; ORCH-40×300-H is withdrawn. Remove "RD-1 ≈ ORCH-40×300" from SPEC-020 §10 and SPEC-021 §22; correct SPEC-001's RD-1 staff count, RD-2/RD-3 aliases and counts, and make SPEC-001-R-198 point to SPEC-900 for thresholds; SPEC-901-R-119 to allow the RD-2/RD-3 aliases and the new document names; BENCH-T to keep ~150k for ORCH-40×300, add the new documents and the nightly 10% rule (5% on per-change instruction counts); ARCHITECTURE §9.2 wording on the latency definition and run count. Also check SPEC-010 §8 (P-22, P-23).
2. **SPEC-001 follow-ups:** R-008's "SPEC-09x is authoritative" → SPEC-010 (D-009; `reviews/ARCHITECTURE-review-R2.md` m-36, and m-26); allow an event to change between chord, rest and space keeping its ID (SPEC-021 C-21-15, `reviews/SPEC-021-review-R5.md`); the "pitch guessed" mark field needed by SPEC-141 (SPEC-141 §20.2 and C-141-*), and any other SPEC-001 fields SPEC-141 §20.2 requests; SPEC-001 m13 / SPEC-010 C-16 / SPEC-020 R-115 on save stamps: SPEC-010 v0.3 R-25 defines `stamp(S, w)` and SPEC-020 R-115 records stamps outside undo; make SPEC-001 consistent with that resolution.
3. **SPEC-010 follow-ups:** R-31 to name the `editing` member of clipboard fragments (SPEC-021 R-107; R5); R-41 step 12 and R-72 notifications "posted to the editing context" and R-50 "a failed save cancels the close" (`reviews/SPEC-002-review-R6.md`); schema names requested by SPEC-141 §20.
4. **SPEC-020 follow-ups:** R-23 merge row for edits to one Properties field and mark interface items I-6 and I-7 answered (R5); R-59 digest records computed in a background job, not on the journal I/O thread (R6); R-77 case for a file matching an earlier save, §1.2's mention of SPEC-011, and R-133's reliance on write-through (same doubt as SPEC-010 C-25) (`reviews/SPEC-010-review-R3.md`); R-112 to cite SPEC-901's shared banned-word list (`reviews/SPEC-901-review-R7.md`).
5. **SPEC-021 follow-ups:** adopt the safeguards and resolve the differences SPEC-141 lists in §20.3 (items 1–18) and `reviews/SPEC-141-review-R10.md` (R-005, R-106, R-175, R-176, R-179, R-183, R-187, R-188, R-190, R-191), where the review says SPEC-021 should change; R-229 to cite SPEC-901's shared banned-word list.
6. **SPEC-900 / SPEC-901 follow-ups:** SPEC-900 rows for SPEC-141 R-87..R-94; SPEC-900 to cite the machine-register ID in result records and accept that SPEC-901 defines the feature documents (R7); SPEC-901 to replace its test of the old "links set up in the full score" dialog (SPEC-141 Q-141-03 is open: test both behind the switch) and define the "RD-1 + links" documents (R10).
7. **ARCHITECTURE:** ARCH-R-19's recovery-prompt wording to follow SPEC-020 (R-71, R-124).

Rules:
- Keep requirement numbering stable: change text in place, add new IDs rather than renumbering. Where you replace a sentence, keep the old one visible with strikethrough only if the document already uses that convention.
- Bump each edited document's version by 0.1 and add a change-log entry naming this session (A-XREF-1) and the items applied. A spec that was "Reviewed (agent)" stays "Reviewed (agent)" **only** if your changes are confined to the listed items; say so in the change log. Anything larger: leave it as a `[confirm]` item instead.
- SPEC-001 is waiting for the owner's review: keep its changes minimal and list every one in its change log, so the owner sees exactly what changed since v0.2.

Edit only the eight documents named above. Reply briefly with, per document: new version, items applied, items left as `[confirm]` and why.
