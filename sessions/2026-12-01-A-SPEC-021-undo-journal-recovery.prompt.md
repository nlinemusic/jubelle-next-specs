# Session: SPEC-021 (undo-journal-recovery), fresh agent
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
Write `specs/SPEC-021-undo-journal-recovery.md` (status: **Draft**), the independent specification of **undo/redo, the autosave journal and crash recovery**: history model (transactions from SPEC-001, step names, merge rules for typing), the saved/clean state, history limits, redo branches; the journal (append-only, checksummed records, write-behind without blocking editing, starting snapshot, rotation on save); recovery (rebuild exactly the last whole record, including undo history; behaviour when the original file changed or disappeared; user prompts in plain language); multi-document behaviour; test obligations (cut the journal at every record and random bytes; 10,000-step random sequences; undo exactness).

Base it on:
- `specs/SPEC-001-score-data-model.md` (the model, which must be used consistently, by its requirement IDs);
- `architecture/ARCHITECTURE.md`, if present;
- `FEATURE_INVENTORY.md`;
- all of `inputs/`.

Use numbered requirements `SPEC-021-R-xx` (MUST / SHOULD / MAY), measurable performance targets, test obligations, and open questions (`[owner]`, `[confirm]`). Cite the inventory IDs each section covers. Design from first principles and public standards only.

Reply briefly with the main design choices and the open questions.

**Coordinator note added at launch (1 Dec, late evening):** SPEC-001 is under agent review (R1) in parallel and may change slightly; cite its requirement IDs as they are now. SPEC-010, SPEC-020 and SPEC-021 are being written at the same time by separate agents; where your spec depends on another of them, state the interface you assume and mark it `[confirm]`.

**Coordinator correction sent to the running agent (1 Dec, late evening):** numbering per D-009 (editing = SPEC-021; undo, journal and recovery = SPEC-020, which also replaces SPEC-022; SPEC-010 also covers SPEC-011; MusicXML = SPEC-012, MIDI = SPEC-013).
