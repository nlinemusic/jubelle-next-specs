# Session A3: SPEC-001 score data model (fresh agent)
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
Write `specs/SPEC-001-score-data-model.md` (status: **Draft**), the independent **score data model** specification for Jubelle Next. Everything else (file handling, editing, undo, engraving, playback, presentation and condensing, the application) depends on it, so it must be complete, precise and implementable.

Read all of `inputs/` first, so that every feature the model must carry is covered. That includes Jubelle's own features: linked passages, condensing settings, articulation-playback levels (score, instrument, passage, element), swing feels, repeat-playback switches, timeline custom markers, recorded tempo, proofread "intentional" marks, engraving rules and presets, page-turn breaks, part layouts, the Big Band Harmony output, drum-kit maps for stem export, and project metadata.

Use public music-notation knowledge and standards as concept references, restated in your own words:
- the MusicXML 4.0 and MNX specifications (W3C Music Notation Community Group, under the W3C Community Final Specification Agreement); concepts only;
- the SMuFL glyph and range concepts;
- published engraving practice (e.g. Gould, *Behind Bars*).

Design the model **from first principles**. Do not reproduce any specific program's internal object model.

## The specification must define
1. **Scope and non-goals.** Layout geometry and the file format are out of scope here, beyond the hooks the model needs.
2. **Concepts and relationships**, with precise definitions:
   - **Project and score:** metadata; flows or movements.
   - **Players, instruments and staves:** instrument changes and doublings; transposition (written vs concert pitch); clefs; staff types (standard, percussion, tablature, slash); drum-kit definitions; tablature string definitions.
   - **Time:** exact rational durations and positions; how bars, meters and pickups relate to time; local and global meters; tuplets (nested); grace notes; ties; dotted values.
   - **Voices and events:** notes, chords and rests; note properties (pitch and spelling with letter, accidental and octave; notehead; tie state); unpitched percussion notes.
   - **Attachments:** articulations, ornaments (including jazz articulations: falls, doits, scoops, plops, lifts, smears, bends, jazz turns), dynamics, text (staff, system, tempo, rehearsal), lyrics (verses, syllables, extenders), chord symbols (root, quality, extensions, alterations, bass; display convention), fretboard diagrams, fingerings.
   - **Spanners:** slurs, hairpins, lines, octave lines, pedal, glissandos and other note-to-note lines, voltas, trills.
   - **Structure and navigation:** repeats, endings, jumps and markers (D.C., D.S., Coda, Fine), playback-repeat switches, section breaks.
   - **Tempo:** a tempo map, gradual tempo changes, recorded tempo (hidden, re-recordable), swing feels and their scopes.
   - **Key signatures:** including key changes and transposing instruments.
   - **Layouts:** the full score, parts and custom layouts as views over the same music; per-layout properties and overrides; breaks and locks per layout; condensing settings and manual condensing changes (anchored to musical time, never to bar numbers).
   - **Jubelle-specific data:** listed above.
3. **Identity:** stable unique IDs; references between objects; behaviour of references when objects are deleted or copied.
4. **Invariants:** a numbered, testable list (`SPEC-001-INV-xx`). For example: every voice in every bar sums to the bar length or is explicitly incomplete; ties connect equal pitches; spanner endpoints exist and are ordered; and so on.
5. **Operations:** the primitive mutations that every editing command is built from; the transaction and change-set model (atomic, reversible); change notification; immutable snapshots for concurrent readers (layout, playback and saving on other threads).
6. **Derived versus stored data:** what is never stored, such as layout positions and the presentation of condensing.
7. **Performance and scale targets:** e.g. a 40-staff, 300-bar orchestral score and a big-band score. Memory per object, edit latency and snapshot cost as measurable targets.
8. **Test obligations,** including property-based tests: random edit sequences preserve the invariants; undo is the exact inverse of an operation.
9. **Open questions** for the owner and for the later specifications (file format, editing, engraving).

Use numbered requirements `SPEC-001-R-xx` with MUST / SHOULD / MAY. Be thorough; this is the foundation. When finished, reply briefly: the main design choices and the open questions.
