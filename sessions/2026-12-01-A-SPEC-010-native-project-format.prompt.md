# Session: SPEC-010 (native-project-format), fresh agent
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
Write `specs/SPEC-010-native-project-format.md` (status: **Draft**), the independent specification of the **native Jubelle project format and file handling**: the project folder structure (the owner's requirements: main project folder, categories, per-project subfolders for Backups, PDF Exports (Full Score / Individual Parts / Combined Parts), Audio Exports, Video Exports, Other Exports; exports never generated automatically); the score file container and encoding (choose and justify, e.g. a ZIP container with a structured, versioned document); a schema and versioning policy (forward and backward compatibility, unknown-data preservation); **crash-safe saving** (write to a temporary file, flush, atomic replace, never corrupt the last valid version); integrity checks; backups (rotation policy); **autosave** coordinated with the journal (SPEC-021); recovery entry points; large-score performance targets (open and save times); import of pictures and project card images; safe rename and move; duplicate-name handling; cross-platform paths (Unicode, case sensitivity, long paths); round-trip test obligations. MusicXML and MIDI import/export get their own later specs (011, 012); define here only the shared interchange hooks.

Base it on:
- `specs/SPEC-001-score-data-model.md` (the model, which must be used consistently, by its requirement IDs);
- `architecture/ARCHITECTURE.md`, if present;
- `FEATURE_INVENTORY.md`;
- all of `inputs/`.

Use numbered requirements `SPEC-010-R-xx` (MUST / SHOULD / MAY), measurable performance targets, test obligations, and open questions (`[owner]`, `[confirm]`). Cite the inventory IDs each section covers. Design from first principles and public standards only.

Reply briefly with the main design choices and the open questions.

**Coordinator note added at launch (1 Dec, late evening):** SPEC-001 is under agent review (R1) in parallel and may change slightly; cite its requirement IDs as they are now. SPEC-010, SPEC-020 and SPEC-021 are being written at the same time by separate agents; where your spec depends on another of them, state the interface you assume and mark it `[confirm]`.

**Coordinator correction sent to the running agent (1 Dec, late evening):** numbering per D-009 (editing = SPEC-021; undo, journal and recovery = SPEC-020, which also replaces SPEC-022; SPEC-010 also covers SPEC-011; MusicXML = SPEC-012, MIDI = SPEC-013).
