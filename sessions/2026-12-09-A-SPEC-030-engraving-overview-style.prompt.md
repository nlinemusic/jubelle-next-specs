# Session: SPEC-030 engraving overview and style model (fresh agent)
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
Write `specs/SPEC-030-engraving-overview-style.md` (status: **Draft**): the **engraving overview and style model** (roadmap order 17, needed by milestone M06). It is the frame that the detailed engraving specifications fit into (SPEC-032 pipeline and incremental layout, SPEC-040 spelling and courtesy accidentals, SPEC-033 notes, chords, accidentals and rhythm shaping, SPEC-034 horizontal spacing and line breaking, SPEC-035 vertical and page layout, and later SPEC-036..039, SPEC-041, SPEC-080..085): define the shared vocabulary and contracts once, so those specifications don't each invent their own. Keep the detailed algorithms for them.

Cover:
- **the engraving pipeline at overview level:** stages from the SPEC-001 model to SPEC-050's display list, what each stage consumes and produces, what is derived vs stored (SPEC-001 §9), and the division of work among SPEC-032..035 and SPEC-040 (a table: stage → owning spec → inputs → outputs);
- **the style model:** every engraving setting as a typed, named value with units (staff spaces, points, ratios), defaults, ranges and documented meaning; the precedence chain (house style → layout → scoped engraving rules → element overrides; SPEC-001-R-115 and its Q-21 `[confirm]`) and "where does this value come from?"; versioning of style defaults so old scores don't reflow silently when defaults change; style presets and the owner's engraving presets requirement (inputs);
- **engraving quality goals** in measurable form, grounded in the public literature (Gould, *Behind Bars*; Ross, *The Art of Music Engraving and Processing*; Read; Powell; Wanske, *Musiknotation*), and the owner's own engraving requirements and bug reports (for example the "squished" symbols report BUG-002 and the engraving standards audit among the screened inputs): what "professional-grade" means here, so the detailed specifications and SPEC-901's golden and owner-review tests can check it;
- **the interfaces with SPEC-031 (font metrics, one rounding step) and SPEC-050 (integer geometry in 1/1024 staff space, stable item identity)**, and with SPEC-002 (layout on worker threads, snapshots, determinism class) and SPEC-900 (layout budgets);
- **collision and placement policy at overview level** (priorities among element kinds, what may move and what may not), leaving algorithms to SPEC-033..035;
- the cross-cutting `[confirm]` items other specs have already sent to "SPEC-030" or "SPEC-03x" (search the specs repository for them: SPEC-050 notehead snapping and stretched braces, SPEC-012 C-12-07 beaming/accidental/stem derivation needed at M04, SPEC-031's items, and any others): answer them or assign each to its owning spec.

Base it on `specs/SPEC-001-score-data-model.md` (v0.4, **approved by the owner**: cite it; propose changes only in a clearly marked list for the owner), the other Reviewed specifications (SPEC-002, SPEC-010, SPEC-012, SPEC-013, SPEC-020, SPEC-021, SPEC-023, SPEC-031, SPEC-050, SPEC-051, SPEC-141, SPEC-900, SPEC-901, SPEC-906) where they touch engraving; `architecture/ARCHITECTURE.md`; `ROADMAP.md` (M06 and §3's order); `DECISIONS.md` (Part 3 owner decisions; DN-20 on line breaking stays open); `FEATURE_INVENTORY.md` (ENG items); all of `inputs/`.

Use numbered requirements `SPEC-030-R-xx` (MUST / SHOULD / MAY), measurable targets, test obligations, and open questions (`[owner]`, `[confirm]`). Cite the inventory IDs each section covers. Keep it as short as completeness allows: it is an overview and contract, not the algorithms. Build it in stages. In your reply (under 250 words), separate owner decisions from technical points you settled.
