# Session: SPEC-034 horizontal spacing and line breaking (fresh agent)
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
Write `specs/SPEC-034-horizontal-spacing-line-breaking.md` (status: **Draft**): **horizontal spacing and line breaking** (roadmap order 21, milestone M06). `specs/SPEC-030-engraving-overview-style.md` (v0.2) assigns these stages and quality goals to SPEC-034; `specs/SPEC-032-layout-pipeline-incremental.md` (v0.2) already defines the breaking methods behind `breaking.method` (including total-fit with its convergence cutoff and early first-page finalisation), caching and invalidation: SPEC-034 defines the **spacing model and the costs** those methods use, not the pipeline mechanics. `specs/SPEC-033-notes-chords-rhythm-shaping.md` (v0.2) supplies element shapes and widths. Follow these; do not redefine them. DN-20 (line-breaking policy) stays open: support what SPEC-032 supports.

Cover:
- **rhythmic spacing**: the duration-to-space function (logarithmic or root-based families from the literature; the owner's preference if the inputs state one), the shortest-note rule per system, tuplets, grace notes, multiple voices and staves aligned on shared onsets, lyric and chord-symbol widths pushing notes apart, optical adjustments (stem-up/stem-down neighbours, accidentals, dots, rests);
- **justification**: stretching and compressing a system to the line width, limits, last-system rules, and what happens to fixed-width items (clefs, key and time signatures, barlines, courtesy items at system ends);
- **system-start and system-end items**: clefs, keys, courtesy time/key signatures and cautionary items at line ends, multi-bar rests (the owner's requirements on multi-rests and condensing interact: follow SPEC-030's assignments), repeats and voltas at breaks;
- **line-breaking costs** for SPEC-032's methods: badness, penalties (breaking inside a slur or beam group, ties across breaks, hyphenated lyrics, page turns handed to SPEC-035), the user's locks and manual breaks, the owner's "bars per system" preferences; how parts differ from the score;
- the condensing and linked-passage interactions SPEC-030 assigns here, if any.

Ground the rules in the public literature (Gould, *Behind Bars*, spacing and layout chapters; Ross; Read; Wanske; Gourlay's and Haken/Blostein's work on music spacing; Knuth–Plass for total-fit breaking), citing chapter or section; state where authorities disagree and which choice you take and why. Use SPEC-050's integer geometry with one rounding step.

Base it on SPEC-030, SPEC-032, SPEC-033, SPEC-040, SPEC-031, SPEC-050, `specs/SPEC-001-score-data-model.md` (v0.4, **approved by the owner**: propose changes only in a clearly marked list), SPEC-141, SPEC-900, SPEC-901; `ROADMAP.md` M06; `DECISIONS.md` (Part 3; DN-20); `FEATURE_INVENTORY.md`; `inputs/`. Read only the sections you need.

Use numbered requirements `SPEC-034-R-xx`, measurable targets, test obligations, open questions (`[owner]`, `[confirm]`). Cite inventory IDs. Keep it as short as completeness allows. Build it in stages. In your reply (under 200 words), separate owner decisions from technical points you settled.
