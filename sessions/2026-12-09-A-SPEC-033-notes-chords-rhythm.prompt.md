# Session: SPEC-033 notes, chords and rhythm shaping (fresh agent)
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
- *(added 9 Dec 2026, from review R11 and the owner's instructions)* Don't read or search past conversations, chat history or any memory store; your only context is this prompt, the specs repository and public sources.
- If you fetch any web page, list its address in your reply, so the coordinator can record it. If a fetch is refused or times out, don't wait: work from the repository and your knowledge of the public standard, and mark the point `[confirm]`.
- Don't write temporary or backup files anywhere outside the files your task names.


## Your task
Write `specs/SPEC-033-notes-chords-rhythm-shaping.md` (status: **Draft**): **notes, chords, accidentals placement and rhythm shaping** (roadmap order 20, milestone M06). `specs/SPEC-030-engraving-overview-style.md` (v0.2) assigns these stages and their quality goals to SPEC-033; `specs/SPEC-032-layout-pipeline-incremental.md` (v0.2) gives the stage contract; `specs/SPEC-040-spelling-courtesy-accidentals.md` (v0.2) decides **which** accidentals print (SPEC-033 only places them). Follow these; do not redefine them. Horizontal spacing and line breaking belong to SPEC-034, vertical and page layout to SPEC-035.

Cover the shapes and placement of: noteheads (types, sizes, cue and grace sizes, seconds in chords, unisons and shared heads across voices), stems (direction rules for one and several voices, lengths, shortening near the staff edge, cross-staff), flags, beams (grouping by time signature and beat, the owner's beaming requirements, slope and quantisation against staff lines, beam thickness and spacing, feathered and cross-staff beams, secondary-beam breaks), rests (positions in one and several voices, multi-bar rests handed to SPEC-034 if appropriate), dots (placement on lines and spaces, in chords), ledger lines, the accidental stack in chords (column arrangement), tuplet brackets and numbers, ties and their direction (placement of slurs may be split with SPEC-036/037 if SPEC-030 says so: follow it), articulation placement relative to heads and stems, augmentation of SPEC-012 C-12-07 (beaming, accidental and stem derivation needed at M04 for import: provide what M04 needs).

Ground the rules in the public literature (Gould, *Behind Bars*; Ross; Read; Powell; Wanske), citing chapter or section, and state where authorities disagree and which choice you take and why. Use SPEC-031's font metrics and anchors (stem attachment, cut-outs) and SPEC-050's integer geometry with one rounding step. Include the owner's engraving requirements and reported problems from `inputs/` (including the "squished" symbols report BUG-002).

Base it on SPEC-030, SPEC-032, SPEC-040, SPEC-031, SPEC-050, `specs/SPEC-001-score-data-model.md` (v0.4, **approved by the owner**: propose changes only in a clearly marked list), SPEC-012, SPEC-900, SPEC-901; `ROADMAP.md` M06; `DECISIONS.md` (Part 3); `FEATURE_INVENTORY.md`; `inputs/`. Read only the sections you need.

Use numbered requirements `SPEC-033-R-xx`, measurable targets, test obligations (golden layouts from cases you author and from the literature's examples, property tests), open questions (`[owner]`, `[confirm]`). Cite inventory IDs. Keep it as short as completeness allows. Build it in stages. In your reply (under 200 words), separate owner decisions from technical points you settled.
