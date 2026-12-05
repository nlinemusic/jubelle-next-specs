# Session: SPEC-141 (linked-passages), fresh agent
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
Write `specs/SPEC-141-linked-passages.md` (status: **Draft**): **linked passages**, from the owner's requirements and the screened behaviour (feature brief §AF, §AG, §AL, and the authoritative requirements): the model (how a link is stored on SPEC-001 entities and anchored to stable positions), what can be synchronised and how each option is applied, the rule that targets keep their own pitches and octave, hand-edited ('own') notes and re-sync, behaviour under bar insertion/deletion, cut/paste and copy, parts vs full score, refusals (tuplets, grace notes) with messages, what is drawn on screen and never printed, and lifting the earlier limits (voice 1 only; full score only) where feasible. Every synchronised edit happens in the same transaction as the source edit. Coordinate with SPEC-021 (editing operations; cite it if present and define the boundary).

Base it on:
- `specs/SPEC-001-score-data-model.md` (the model, which must be used consistently, by its requirement IDs);
- `architecture/ARCHITECTURE.md` and `architecture/BENCHMARKS-AND-TESTING.md`;
- `ROADMAP.md` (spec catalogue and numbering, decision D-009 in `DECISIONS.md`);
- `FEATURE_INVENTORY.md`;
- all of `inputs/`;
- any other `specs/SPEC-*.md` that exist (cite them; where they are still Draft, mark dependencies `[confirm]`).

Use numbered requirements `SPEC-141-R-xx` (MUST / SHOULD / MAY), measurable targets, test obligations, and open questions (`[owner]`, `[confirm]`). Cite the inventory IDs each section covers. Design from first principles and public standards only. Build a long spec in stages (outline first, then sections) so you don't lose work.

Reply briefly (under 300 words) with the main design choices and the open questions.

**Coordinator note (5 Dec 2026, session 2, at launch):** this prompt was written on 1 Dec and is first used on 5 Dec. SPEC-021 v0.3 (Reviewed (agent)) already specifies the **editing side** of linked passages in its §19 (sync categories, propagation inside one undo step, hand-edited notes in followers, refusals, re-sync and unlink, paused sync) and lists the interface it assumes from this spec, marked `[confirm]` (including a "pitch guessed" mark, the paused-sync state and "one note belongs to at most one passage"). Build on it: define the model and the rest, answer its `[confirm]` items, and where you would change SPEC-021, record that as `[confirm]` rather than contradicting it silently. Three owner questions are open in `DECISIONS.md` and must stay open (use the defaults shown there): DN-29 (new triplets or grace notes in the leader), DN-31 (guessed pitches for new follower notes) and SPEC-001 Q-05 (whether follower edits flow back to the leader). SPEC-023 v0.1 (Draft) covers selection.
