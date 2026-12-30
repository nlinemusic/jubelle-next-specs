# Session: SPEC-900 (performance-budgets), fresh agent
Commissioned by the coordinator. Full prompt below.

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
Write `specs/SPEC-900-performance-budgets.md` (status: **Draft**): the **performance budgets and benchmark protocol** for the whole product: the reference machines (state the assumptions, `[owner]` for the owner's own hardware), the reference scores (synthetic generators with exact parameters, e.g. a 39-staff orchestral score, a 300-bar big band chart, a 1,000-page stress score), and measurable budgets for: input-to-screen latency for note entry, incremental relayout after an edit, full layout, open, save, autosave, undo, playback start, audio dropouts (none at a stated buffer size), memory per bar/staff, export times (PDF, audio, video). Define how each is measured (warm/cold, percentiles, repetitions), how regressions are detected in CI (thresholds and noise handling), and how results are recorded. Reconcile with the targets already in `architecture/BENCHMARKS-AND-TESTING.md` (cite and refine them; flag conflicts).

Base it on:
- `specs/SPEC-001-score-data-model.md` (the model, which must be used consistently, by its requirement IDs);
- `architecture/ARCHITECTURE.md` and `architecture/BENCHMARKS-AND-TESTING.md`;
- `ROADMAP.md` (spec catalogue and numbering, decision D-009 in `DECISIONS.md`);
- `FEATURE_INVENTORY.md`;
- all of `inputs/`;
- any other `specs/SPEC-*.md` that exist (cite them; where they are still Draft, mark dependencies `[confirm]`).

Use numbered requirements `SPEC-900-R-xx` (MUST / SHOULD / MAY), measurable targets, test obligations, and open questions (`[owner]`, `[confirm]`). Cite the inventory IDs each section covers. Design from first principles and public standards only. Build a long spec in stages (outline first, then sections) so you don't lose work.

Reply briefly (under 300 words) with the main design choices and the open questions.

**Coordinator note (4 Dec 2026, session 2, at launch):** this prompt was written on 1 Dec and is first used on 4 Dec. Since then: `architecture/*` and `ROADMAP.md` are v0.3, Reviewed (agent); SPEC-001 v0.2, SPEC-010 v0.3 and SPEC-020 v0.3 are Reviewed (agent); SPEC-002 v0.1 (Draft, under review R6 while you work) and SPEC-021 v0.2 (Draft, under review R5) exist. Their performance targets (for example SPEC-010's P-22 and P-23 on the ORCH-40×300 reference score) must be reconciled with your budgets: cite them and flag conflicts as `[confirm]`.
