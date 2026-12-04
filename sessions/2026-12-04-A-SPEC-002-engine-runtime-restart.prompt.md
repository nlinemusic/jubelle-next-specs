# Session: SPEC-002 engine runtime, restart (fresh agent)
Commissioned by the coordinator (session 2, 4 Dec 2026). The prompt is the 1 Dec prompt unchanged, plus the coordinator note at the end.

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
Write `specs/SPEC-002-engine-runtime.md` (status: **Draft**), the independent specification of the **engine runtime**: how SPEC-001's immutable snapshots are published and read across threads (editing thread, layout workers, playback/audio thread, autosave writer); memory reclamation of old snapshots; the threading model and which work may run where (the audio thread must never block or allocate); task scheduling and cancellation of stale layout work; error handling policy (no exceptions across module boundaries, or a stated rule), invariant checking in debug and test builds; logging (levels, local files, rotation, never containing score content or personal data by default); deterministic behaviour (same input → same output across runs and platforms where required); resource limits; how a WebAssembly-capable build (single thread, see the screened brief §AK) degrades. Keep it independent of any GUI framework.

Base it on:
- `specs/SPEC-001-score-data-model.md` (the model, which must be used consistently, by its requirement IDs);
- `architecture/ARCHITECTURE.md` and `architecture/BENCHMARKS-AND-TESTING.md`;
- `ROADMAP.md` (spec catalogue and numbering, decision D-009 in `DECISIONS.md`);
- `FEATURE_INVENTORY.md`;
- all of `inputs/`;
- any other `specs/SPEC-*.md` that exist (cite them; where they are still Draft, mark dependencies `[confirm]`).

Use numbered requirements `SPEC-002-R-xx` (MUST / SHOULD / MAY), measurable targets, test obligations, and open questions (`[owner]`, `[confirm]`). Cite the inventory IDs each section covers. Design from first principles and public standards only. Build a long spec in stages (outline first, then sections) so you don't lose work.

Reply briefly (under 300 words) with the main design choices and the open questions.

**Coordinator note (4 Dec 2026, session 2):** this is a restart. The first agent commissioned with this prompt on 1 Dec was interrupted at a usage limit before it wrote anything, so `specs/SPEC-002-engine-runtime.md` does not exist yet. Since then, `specs/SPEC-010-native-project-format.md`, `specs/SPEC-020-undo-journal-recovery.md` and `specs/SPEC-021-editing-operations.md` have been drafted (still Draft; other agents may be revising them while you work), and the architecture review R2 is being completed. Cite them where relevant and mark dependencies on them `[confirm]`. Write the file in stages so partial work is saved.

**Coordinator note (4 Dec, at launch):** correction to the note above: the architecture review is now complete; `architecture/ARCHITECTURE.md`, `architecture/BENCHMARKS-AND-TESTING.md` and `ROADMAP.md` are v0.3, "Reviewed (agent)". SPEC-010 v0.2, SPEC-020 v0.2 and SPEC-021 v0.2 are Drafts; SPEC-010 and SPEC-020 are under review (R3, R4) while you work.
