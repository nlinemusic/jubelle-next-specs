# Session: SPEC-012 MusicXML import and export (fresh agent)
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
Write `specs/SPEC-012-musicxml.md` (status: **Draft**): **MusicXML import and export** (roadmap order 12, needed by milestone M04). Cover at least:
- the versions read (MusicXML 1.0 to 4.0, partwise and timewise, compressed `.mxl` and uncompressed) and the version written (4.0), with the public W3C Music Notation Community Group specification as the only source of the format;
- the **mapping** in both directions between MusicXML and the SPEC-001 model, by SPEC-001 requirement IDs: parts, staves, voices, measures, divisions and durations, pitches and spelling, transposition (written vs sounding), keys, clefs, time signatures (including irregular and additive), ties, slurs, tuplets, grace notes, chords, beams, articulations, ornaments, dynamics, wedges, text and tempo, repeats, endings and jumps, lyrics (verses, syllabic, extenders, elisions), chord symbols and fretboards, figured bass if in scope, tablature, percussion and unpitched notes, layout and appearance data (what is imported, what is deliberately ignored, what is kept for round-trip), credits and page layout, linked passages and other Jubelle-only data (what is lost on export and how the user is told);
- **robustness**: malformed and hostile files (XML entity expansion and external entities disabled, size and depth limits, zip-bomb limits for `.mxl`, coordinated with SPEC-010's file-reading limits and SPEC-002's resource limits), partial recovery with an import report the owner can read, never a crash;
- **round-trip** guarantees (Jubelle → MusicXML → Jubelle) and what "equivalent" means, using SPEC-001-R-208 and SPEC-901's golden formats;
- **interoperability** with other programs' MusicXML as **black-box** behaviour only: what an importer must tolerate (common deviations), described from the public specification and from files we author; never from another program's source code or test files (SPEC-901's corpus rules apply; DN-35 on third-party free files is open and must stay open);
- the **clipboard** flavour that SPEC-023 asks for (C-01..C-14 there: MusicXML on the Windows and macOS clipboards; the platform identifiers are not in the MusicXML pages, so record what you can confirm from public platform documentation and mark the rest `[confirm]`);
- performance targets coordinated with SPEC-900 (import and export of the reference scores) and test obligations coordinated with SPEC-901 (fuzzing of the reader, golden round trips).

Base it on:
- `specs/SPEC-001-score-data-model.md` (the model, which must be used consistently, by its requirement IDs), and the other Reviewed specifications: SPEC-002, SPEC-010, SPEC-020, SPEC-021, SPEC-023, SPEC-141, SPEC-900, SPEC-901 (cite them; SPEC-001 v0.3 may appear while you work after a consistency pass);
- `architecture/ARCHITECTURE.md` and `architecture/BENCHMARKS-AND-TESTING.md`;
- `ROADMAP.md` (spec catalogue and numbering, decision D-009 in `DECISIONS.md`), `DEPENDENCIES.md` (any XML or zip library must be consistent with its conservative policy; choosing a new one is an `[owner]` question) and `LEGAL_RISKS.md`;
- `FEATURE_INVENTORY.md`;
- all of `inputs/`;
- the public MusicXML 4.0 specification (W3C Music Notation Community Group) and its XSD/DTD, as public standards.

Use numbered requirements `SPEC-012-R-xx` (MUST / SHOULD / MAY), measurable targets, test obligations, and open questions (`[owner]`, `[confirm]`). Cite the inventory IDs each section covers. Design from first principles and public standards only. Build the spec in stages (outline first, then sections) so you don't lose work. Web fetches need the owner's approval and may time out; if one does, work from the repository and your knowledge of the public standard, and mark the point `[confirm]`.

Reply briefly (under 300 words) with the main design choices and the open questions.
