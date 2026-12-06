# Session: A-XREF-2, cross-spec follow-ups from review R9 (fresh agent)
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
You are a **consistency-revision agent** (second pass). Review R9 of SPEC-023 (`reviews/SPEC-023-review-R9.md`, especially its §3) and the first consistency pass A-XREF-1 (see the latest change-log entries of the specs below) found small changes that belong in documents other than the one reviewed. Make those changes, carefully and minimally, in these documents only:
`specs/SPEC-001-score-data-model.md`, `specs/SPEC-020-undo-journal-recovery.md`, `specs/SPEC-021-editing-operations.md`, `specs/SPEC-023-selection-clipboard-find.md`, `specs/SPEC-141-linked-passages.md`, `specs/SPEC-900-performance-budgets.md`.
Do **not** edit `specs/SPEC-012-*` or `specs/SPEC-906-*` (other agents are working on them) or any other file.

**Source of truth:** for each item, read the named review section first and apply what it asks, if it is still needed in the document as it stands now. Where an item would contradict another Reviewed spec, or needs a design choice no review made, don't guess: record it as a `[confirm]` item in that document's open-questions section and in your reply. Owner questions stay open: DN-38 (SPEC-023 Q-23-16, Delete leaves links, playback passages and breaks alone unless the filter is on; default yes) and DN-39 (Q-23-15) in `DECISIONS.md`; apply the defaults, don't decide them.

Items:
1. **SPEC-021:** R-020's default selection filter should leave out the three opt-in categories (links, playback passages, breaks) as SPEC-023-R-165 defines; R-099 item 5 cites "R-103" where it means R-102; R-099 item 1 should say where a paste starts when the selection is a list of several events (follow SPEC-023's rule, or record `[confirm]`).
2. **SPEC-001:** R-038 should allow the end-of-bar anchor for selection range ends (SPEC-023-R-164, matching SPEC-141-R-09); R-166 should give a range's filter categories, not only voices.
3. **SPEC-020:** cite SPEC-023-R-129 for how selections are stored with history steps (and its compaction of very large selections, SPEC-023 C-items).
4. **SPEC-900:** take in SPEC-023's performance targets (R-150..R-163 and any added by R9) under B-SELECT and B-FIND, and add B-CLIP, with Appendix C rows; R9 M14 renamed two SPEC-023 benchmark names that clashed with SPEC-900's: keep them consistent.
5. **SPEC-141 §7.1 and SPEC-023 must agree** (R9 §3): which voices a "Link to…" selection hands over; what Delete does to a link when its filter category is on; the words used for linked notes (leader, "your own", "please check"); SPEC-023's "your own" search criterion (C24) and its refusal message for selections across several flows versus SPEC-141's wording (`reviews/SPEC-141-review-R10.md`). Make both sides say the same thing, changing whichever side the reviews say should change.
6. **SPEC-023:** its line citing "reference machines (ARCHITECTURE §9.2, SPEC-900 `[owner]`)" should cite SPEC-900 §5.1 (A-XREF-1 noted it); its reference-document names must follow SPEC-900 v0.3 (ORCH-40×300 ≈150k events; RD-1 a different ≈60k score; ORCH-40×300-H withdrawn).

Rules:
- Keep requirement numbering stable: change text in place, add new IDs rather than renumbering. Follow each document's existing convention for replaced text.
- Bump each edited document's version by 0.1 and add a change-log entry naming this session (A-XREF-2) and the items applied. A spec that was "Reviewed (agent)" stays "Reviewed (agent)" **only** if your changes are confined to the listed items; say so in the change log. Anything larger: leave it as `[confirm]`.
- SPEC-001 (now v0.3) is waiting for the owner's review: keep its changes minimal and list every one in its change log.

Edit only the six documents named above. Reply briefly with, per document: new version, items applied, items left as `[confirm]` and why.
