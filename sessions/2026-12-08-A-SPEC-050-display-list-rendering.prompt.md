# Session: SPEC-050 display list and rendering (fresh agent)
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
Write `specs/SPEC-050-display-list-rendering.md` (status: **Draft**): the **display list and rendering** (roadmap order 15, needed by milestone M05). The display list is the toolkit-independent description of what to draw that layout produces and that every output uses: the score canvas on screen, PDF, SVG and PNG export (SPEC-051, not yet written), printing (SPEC-052) and image comparison in tests (SPEC-901's golden formats). Cover at least:
- **the primitives**: glyph runs (SMuFL glyphs and shaped text from SPEC-031, being written at the same time: mark its interface `[confirm]`), lines, Bézier curves and filled shapes (slurs, ties, beams, hairpins), rectangles, images, clip regions, transforms, colours and opacity, line caps and joins, dashes; the coordinate system and units (staff spaces and points, page coordinates, y direction), and numeric precision;
- **structure**: pages and systems, layers (music, annotations and on-screen-only layers such as selection, link markers and "please check" marks that never print or affect layout, as SPEC-141 and SPEC-023 require), hit-testing information that maps drawn items back to SPEC-001 element IDs, and z-order;
- **incremental update**: how a relayout after an edit produces a changed display list cheaply (dirty regions per page/system, stable item identity across versions, diffing), coordinated with SPEC-002's snapshots and threads (layout on workers, the display list published like a snapshot) and SPEC-900's interaction budgets;
- **rendering on screen**: a renderer interface independent of any GUI toolkit (DN-01 is open), with candidate back-ends listed but not chosen (for example a GPU 2D library or the platform's own 2D API; check `DEPENDENCIES.md`, mark any new one `[owner]`); anti-aliasing, hinting off for music glyphs, high-DPI and fractional scaling, zoom levels, tiling and caching of rendered tiles, and colour management for screen vs export;
- **determinism and comparison**: which outputs must be pixel-identical on one platform and within calibrated tolerances across platforms (SPEC-002's determinism classes; SPEC-901 G-formats; SPEC-900's cross-platform rules), and a canonical text dump of the display list for golden tests;
- **serialisation** of the display list for tests and debugging only (not a file format users see);
- performance targets coordinated with SPEC-900 (frame budgets at stated zooms on the reference scores) and test obligations coordinated with SPEC-901.

Base it on:
- `specs/SPEC-001-score-data-model.md` (v0.4; use it consistently by its requirement IDs), and the other Reviewed specifications: SPEC-002, SPEC-010, SPEC-012, SPEC-013, SPEC-020, SPEC-021, SPEC-023, SPEC-141, SPEC-900, SPEC-901, SPEC-906 (cite them); `specs/SPEC-031-music-fonts-smufl-text.md` is being written by another agent at the same time;
- `architecture/ARCHITECTURE.md` and `architecture/BENCHMARKS-AND-TESTING.md`;
- `ROADMAP.md` (spec catalogue and numbering, decision D-009 in `DECISIONS.md`), `DEPENDENCIES.md` and `LEGAL_RISKS.md`;
- `FEATURE_INVENTORY.md`;
- all of `inputs/`;
- public graphics standards and literature (for example the PDF and SVG specifications for the primitive set, published work on 2D vector rendering and anti-aliasing), cited by title and section.

Use numbered requirements `SPEC-050-R-xx` (MUST / SHOULD / MAY), measurable targets, test obligations, and open questions (`[owner]`, `[confirm]`). Cite the inventory IDs each section covers. Design from first principles and public sources only. Build the spec in stages (outline first, then sections) so you don't lose work. Web fetches need the owner's approval and may time out; if one does, work from the repository and your knowledge of the public standards, and mark the point `[confirm]`. Do not write temporary files anywhere outside the file named here.

Reply briefly (under 300 words) with the main design choices and the open questions.
