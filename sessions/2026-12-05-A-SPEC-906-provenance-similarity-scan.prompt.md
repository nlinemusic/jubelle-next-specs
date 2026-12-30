# Session: SPEC-906 provenance records and similarity scan (fresh agent)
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
Write `specs/SPEC-906-provenance-and-similarity-scan.md` (status: **Draft**): the **provenance records and the similarity scan** that make Jubelle Next's clean-room process checkable (added to the roadmap by review R2; needed by milestone M01). Start from `CLEANROOM.md`, `PROVENANCE.md`, `LEGAL_RISKS.md` (especially LR-03), `architecture/ARCHITECTURE.md` (ARCH-R-59 provenance records, ARCH-R-60 similarity scan, and the rest of its clean-room sections), `architecture/BENCHMARKS-AND-TESTING.md` §4, `ROADMAP.md` (§1 item 7, M01, the COM rows), `FEATURE_INVENTORY.md` (COM-013, COM-015, COM-047, COM-048 and any other COM items), and `specs/SPEC-901-test-strategy.md` v0.2 (Reviewed (agent)), which places both in its CI gates (§5.22, §5.23, R-138) and leaves their definition to you.

Cover at least:
1. **Provenance records** for every module, test, data file and generated asset in the implementation repository: required fields (which approved specification and version it implements, by SHA-256; which session wrote it and from which environment class, as `PROVENANCE.md` defines them; third-party dependencies with their register IDs; generated assets with their generator and seed), the machine-readable format, where records live, and how a CI check verifies them (the existing guard script is named `tools/cleanroom_guard.py`; you have not seen it and must not try to: specify what the checks must do, not how the current script does them).
2. **The similarity scan:** what is compared (our new code against MuseScore and other GPL notation code, per ARCH-R-60), the **isolated verification environment** that alone holds the comparison corpus, what it may report (match / no match with locations in *our* code only, never the matched foreign text), who may run it (only a session that writes no specifications or code), thresholds and how matches are triaged, what happens to a match (rewrite from the specification by a fresh agent, never by someone who has seen the matched text), when it runs (per milestone, per release; SPEC-901 R-138's statuses), and how its own correctness is tested (planted known matches in a test corpus we author, never foreign code).
3. **Choice of scanning technique:** describe candidate public techniques (for example token-based fingerprinting such as winnowing, Schleimer, Wilkerson and Aiken 2003; abstract-syntax-tree comparison) from the published literature, their strengths and limits, and candidate tools with their licences, checked against `DEPENDENCIES.md`'s conservative policy. **Do not choose a tool or obtain any corpus**: any tool, licence, hosting or cost is an `[owner]` decision.
4. Spec-level provenance as well: how specifications record their sessions, inputs and reviews (as this repository already does), and how the implementation repository's copies in `specs/approved/` are checked against their recorded SHA-256.

**Additional clean-room rule for this task:** you design the process only. You must not obtain, open, search or quote any MuseScore or other notation program's code, even to illustrate the scan; examples must use code you invent.

Base it on:
- `specs/SPEC-001-score-data-model.md` and the other Reviewed specifications where they touch provenance (SPEC-002, SPEC-010, SPEC-020, SPEC-021, SPEC-900, SPEC-901);
- `architecture/ARCHITECTURE.md` and `architecture/BENCHMARKS-AND-TESTING.md`;
- `ROADMAP.md` (spec catalogue and numbering, decision D-009 in `DECISIONS.md`);
- `FEATURE_INVENTORY.md`;
- all of `inputs/`.

Use numbered requirements `SPEC-906-R-xx` (MUST / SHOULD / MAY), measurable targets, test obligations, and open questions (`[owner]`, `[confirm]`). Cite the inventory IDs each section covers. Design from first principles and public sources only. Build the spec in stages (outline first, then sections) so you don't lose work. Web fetches need the owner's approval and may time out; if one does, work from the repository and mark the point `[confirm]`.

Reply briefly (under 300 words) with the main design choices and the open questions.
