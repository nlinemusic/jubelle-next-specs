# Session: SPEC-023 (selection-clipboard-find), fresh agent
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
Write `specs/SPEC-023-selection-clipboard-find.md` (status: **Draft**): **selection, the clipboard and Find and Select** at the model level (the UI comes later in SPEC-096): selection kinds and their stable anchoring across edits; the selection filter; extending and shrinking; 'select similar' scopes; the internal clipboard format (self-contained, versioned) and the system clipboard (plain text, MusicXML and image flavours, `[confirm]`); paste rules across staves, voices, transposing instruments, time signatures and partial bars; Find and Select queries from the owner's requirements (see the inputs), their query language or structured form, and results as a selection. Coordinate with SPEC-021 (editing operations, written by another agent; cite it if present, and do not duplicate its paste semantics — define the boundary).

Base it on:
- `specs/SPEC-001-score-data-model.md` (the model, which must be used consistently, by its requirement IDs);
- `architecture/ARCHITECTURE.md` and `architecture/BENCHMARKS-AND-TESTING.md`;
- `ROADMAP.md` (spec catalogue and numbering, decision D-009 in `DECISIONS.md`);
- `FEATURE_INVENTORY.md`;
- all of `inputs/`;
- any other `specs/SPEC-*.md` that exist (cite them; where they are still Draft, mark dependencies `[confirm]`).

Use numbered requirements `SPEC-023-R-xx` (MUST / SHOULD / MAY), measurable targets, test obligations, and open questions (`[owner]`, `[confirm]`). Cite the inventory IDs each section covers. Design from first principles and public standards only. Build a long spec in stages (outline first, then sections) so you don't lose work.

Reply briefly (under 300 words) with the main design choices and the open questions.
