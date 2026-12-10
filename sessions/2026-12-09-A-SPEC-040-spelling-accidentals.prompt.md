# Session: SPEC-040 spelling and courtesy accidentals (fresh agent)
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
Write `specs/SPEC-040-spelling-courtesy-accidentals.md` (status: **Draft**): **pitch spelling, accidental state and courtesy accidentals** (roadmap order 19, milestone M06). `specs/SPEC-030-engraving-overview-style.md` (v0.2) assigns this stage to SPEC-040 and `specs/SPEC-032-layout-pipeline-incremental.md` (v0.2) defines the pipeline contract it plugs into: follow both, do not redefine them. `specs/SPEC-021-editing-operations.md` §12.6 already specifies automatic spelling at entry and transposition (line-of-fifths model after Temperley), and SPEC-013 relies on it: SPEC-040 becomes the owner of that algorithm for display and analysis; keep SPEC-021 §12.6 and SPEC-040 consistent and say which is authoritative for what.

Cover:
- **spelling**: when Jubelle chooses spellings (entry, transposition, import, concert/transposed views, written-key simplification per the owner's decision on SPEC-001 Q-14, OD-901) and when a stored spelling or override always wins (SPEC-001);
- **accidental state**: which accidentals are printed, per staff and per bar, across ties into a new bar, grace notes, cross-staff notes, multiple voices on one staff, octave transposition, key changes, and linked staves (standard and tablature);
- **courtesy (cautionary) accidentals**: the policy options (none, next bar only, octave-sensitive, within a beat range, across parts in a system), defaults per house style, the owner's requirements and the inventory's courtesy-accidental item (NOT-060 and others), and how SPEC-021-R-232's reset of hide/show overrides interacts; parentheses vs plain;
- **microtones and special accidentals** only to the extent the inventory requires (else `[confirm]` for later);
- determinism and incremental invalidation (which edits change which bars' accidentals, for SPEC-032), performance targets (SPEC-900) and test obligations (SPEC-901: golden cases from the literature, property tests).

Ground the rules in the public literature (Gould, *Behind Bars*, accidentals chapters; Read; Ross; Temperley's line-of-fifths work), citing chapter or section, and state where authorities disagree and which choice you take and why.

Base it on SPEC-030, SPEC-032, SPEC-021 §12.6, `specs/SPEC-001-score-data-model.md` (v0.4, **approved by the owner**: propose changes only in a clearly marked list), SPEC-012, SPEC-013, SPEC-141, SPEC-900, SPEC-901; `ROADMAP.md` M06; `DECISIONS.md` (Part 3); `FEATURE_INVENTORY.md`; `inputs/`. Read only the sections you need.

Use numbered requirements `SPEC-040-R-xx`, measurable targets, test obligations, open questions (`[owner]`, `[confirm]`). Cite inventory IDs. Keep it as short as completeness allows. Build it in stages. In your reply (under 200 words), separate owner decisions from technical points you settled.
