# Session R2: independent review of the architecture and roadmap (fresh agent)
Commissioned by the coordinator on 1 Dec 2026. Full prompt below.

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
You are the **reviewer**, a different agent from the author. Review `architecture/ARCHITECTURE.md`, `architecture/BENCHMARKS-AND-TESTING.md` and `ROADMAP.md` against all of `inputs/`, `FEATURE_INVENTORY.md` (if it exists), `DEPENDENCIES.md`, `LEGAL_RISKS.md` and `DECISIONS.md`. Check:
1. **Completeness:** every requirement in the owner's 1 Dec brief §7–§9 and every inventory area has an architectural home and a roadmap milestone. Nothing is dropped from scope.
2. **Dependency correctness** of the milestones: the score model comes first; no milestone depends on a later one; the critical path is sensible.
3. **Feasibility and risk:** threading, real-time audio, incremental layout, crash safety, the licensing system.
4. **Licensing:** every proposed dependency is consistent with the conservative policy in `DEPENDENCIES.md`. Flag anything that needs owner approval or isn't listed.
5. **Benchmark fairness:** comparisons are equivalent (the same documents, operations and outputs).
6. **Clean-room hygiene.**

Write `reviews/ARCHITECTURE-review-R2.md` with numbered findings (Blocker, Major, Minor), each with its location and a fix. Apply the Blocker and Major fixes directly in the three files, with change-log notes. Set the architecture document's status to "Reviewed (agent)" if no Blocker remains.

Reply briefly with the counts and any decisions that need the owner.
