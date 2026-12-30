# Session: SPEC-031 music fonts, SMuFL and text (fresh agent)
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
Write `specs/SPEC-031-music-fonts-smufl-text.md` (status: **Draft**): **music fonts, SMuFL and text** (roadmap order 14, needed by milestone M05). Cover at least:
- **music fonts through SMuFL** (the public Standard Music Font Layout specification by the W3C Music Notation Community Group): glyph lookup by SMuFL name and code point, the font metadata file (engraving defaults, glyph bounding boxes, anchors such as stem attachment points and cut-outs, ligatures, optional and stylistic-set glyphs), what happens when a font lacks a glyph or metadata (fallback rules), and how a font is validated before use;
- **which music and text fonts ship**: candidate fonts and their licences (for example fonts under the SIL Open Font License) checked against `DEPENDENCIES.md`'s conservative policy and `LEGAL_RISKS.md`. Do **not** choose: any font, licence or cost is an `[owner]` decision; give the candidates and the trade-offs. The owner's requirements on fonts and templates are in `inputs/` (read them; there are earlier owner documents on templates and fonts among the screened inputs);
- **user-installed and embedded fonts**: using fonts installed on the computer, font substitution when a score names a font that isn't there (what the user sees, how the score keeps the original name), and embedding or subsetting fonts in exported PDFs (coordinate with SPEC-051, not yet written: mark `[confirm]`), with each font's licence flags respected;
- **text**: the text model the engraving needs (text styles, rich text runs, music symbols inside text, chord-symbol and lyric text, tempo text with note symbols), shaping and bidirectional text, line breaking in text frames, and the library question (a text-shaping library such as HarfBuzz and a font rasteriser such as FreeType are candidates; check `DEPENDENCIES.md` and mark any new one `[owner]`);
- **measurement**: units (staff spaces, points, the font's em), how glyph metrics feed layout (SPEC-030..035 later, `[confirm]`), caching of metrics and shaped runs, and determinism across Windows and macOS (SPEC-002's determinism classes; SPEC-900 and SPEC-901 on cross-platform comparison);
- **storage**: what a score file records about fonts (SPEC-010), and how missing fonts are reported on open;
- performance targets coordinated with SPEC-900 and test obligations coordinated with SPEC-901 (golden glyph and text rendering; fuzzing of font files a user might install).

Base it on:
- `specs/SPEC-001-score-data-model.md` (v0.4; use it consistently by its requirement IDs), and the other Reviewed specifications: SPEC-002, SPEC-010, SPEC-012 (MusicXML font and text mapping), SPEC-020, SPEC-021, SPEC-023, SPEC-141, SPEC-900, SPEC-901, SPEC-906 (cite them); `specs/SPEC-013-midi-files.md` (Draft) only if relevant;
- `architecture/ARCHITECTURE.md` and `architecture/BENCHMARKS-AND-TESTING.md`;
- `ROADMAP.md` (spec catalogue and numbering, decision D-009 in `DECISIONS.md`), `DEPENDENCIES.md` and `LEGAL_RISKS.md`;
- `FEATURE_INVENTORY.md`;
- all of `inputs/`;
- the public SMuFL specification, the OpenType specification, the Unicode standard (including the bidirectional algorithm, UAX #9, and line breaking, UAX #14), and published engraving literature (cite title and section).

Use numbered requirements `SPEC-031-R-xx` (MUST / SHOULD / MAY), measurable targets, test obligations, and open questions (`[owner]`, `[confirm]`). Cite the inventory IDs each section covers. Design from first principles and public standards only. Build the spec in stages (outline first, then sections) so you don't lose work. Web fetches need the owner's approval and may time out; if one does, work from the repository and your knowledge of the public standards, and mark the point `[confirm]`. Do not write temporary files anywhere outside the file named here.

Reply briefly (under 300 words) with the main design choices and the open questions.
