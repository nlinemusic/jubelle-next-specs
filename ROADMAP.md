# Jubelle Next: roadmap

| Field | Value |
|---|---|
| Status | **Reviewed (agent)** (not yet approved by the owner). Reviewed by R2 and completed by R2b (fresh agents; `reviews/ARCHITECTURE-review-R2.md`); Blocker: none; Major fixes applied in v0.2 and v0.3 |
| Version | 0.3, 4 Dec 2026 |
| Authoring session | A2 (`sessions/2026-12-01-A2-architecture-roadmap.prompt.md`), ENV-A |
| Based on | `architecture/ARCHITECTURE.md` (ARCH-001), `architecture/BENCHMARKS-AND-TESTING.md`, the owner's brief of 1 Dec (BR §7–§12), the screened inputs |

## 0. Plain-language summary for the owner
- We build Jubelle Next in **22 milestones up to release (M01–M22)**, plus **M23**, which holds the features you or the inputs marked "later" (for example Drop 3 voicings, string divisi in condensing, MIDI 2.0) and anything you choose to defer. The 74 "professional baseline" items that await your decision (OD-01) are scheduled provisionally in the milestone where they naturally belong (most in M01–M22); if you decline one it leaves the plan, and if you defer one it moves to M23 (corrected by R2b). Nothing is dropped: every item in `FEATURE_INVENTORY.md` has a milestone (§7a). Each milestone is a finished, tested, permanent part of the final product. None is a throw-away demo.
- **The score model comes first (M01).** Everything else is built on it.
- **Before the application window exists (M12),** you will still be able to check progress. We will send you **PDFs, MIDI files and audio files** made by the new engine from your own scores (imported through MusicXML), with a short checklist.
- **Windows and macOS are built and tested at every milestone,** not added at the end.
- **The longest chain of work runs:** score model → editing → engraving → presentation → the editing interface → the playback interface → Big Band Harmony → profiles, Learning Center and Report a Bug → performance certification → release (corrected by review R2; live condensing runs beside it, not on it). The interface-toolkit decision (**DN-01**) is needed before M12 starts. If it comes late, it delays the whole plan.

## 1. Principles for milestones
1. **Production quality:**
   - each milestone delivers a layer of the final architecture, with its SPEC approved (or "Reviewed (agent)" under DN-03), tests, benchmarks and provenance records;
   - later milestones extend layers (more notation elements, more formats), but never replace them.
2. **Independently testable:**
   - every engine milestone is testable headless through `jubelle-cli` (ARCH-R-03);
   - every milestone ends with an **owner hands-on check** in plain language (BENCHMARKS-AND-TESTING §5);
   - a milestone is **done only when the owner confirms it** (FB §U). Until then its status is "built, tested, awaiting owner".
3. **Both platforms:** each milestone's exit criteria include passing the Windows (MSVC x64) and macOS (universal, macOS 13+) builds and tests.
4. **No scope reduction:** the full scope is the whole of `FEATURE_INVENTORY.md` (Draft 1, 771 items). Each inventory area is assigned below by area code and feature-brief section, and **§7a maps the inventory's IDs to milestones** (the item-by-item table is in `reviews/ARCHITECTURE-review-R2.md`, Appendix A). The inventory's `M?` placeholders are filled in from these (coordinator task).
5. **Sizes are rough and relative:**
   - **S** ≈ 2–4 weeks;
   - **M** ≈ 1–2 months;
   - **L** ≈ 2–3 months;
   - **XL** ≈ 3–5 months.

   These are calendar estimates for AI-assisted implementation with review, and they are `[confirm]`: they will be recalibrated after M01 and M02 from measured velocity. Some milestones run in parallel (§6).
6. **Before M02 starts (coordinator task, added by R2):** screen the allowlisted documents not yet screened (the inventory's BUG-009, BUG-010 and its "Items to confirm"), so that their issues get inventory IDs and milestones before the editing work is specified.
7. **Clean-room gates at every milestone (added by R2):** provenance records (ARCH-R-59) and the similarity scan (ARCH-R-60) are part of "built and tested" (BENCHMARKS-AND-TESTING §4).

## 2. Milestones

### Engine

#### M01: Score model and core foundations
- **Goal:** the independent score data model (SPEC-001), implemented as a library with snapshots, invariants and primitive operations, plus the engineering base every later milestone uses.
- **Scope:**
  - `core`: rationals and time, IDs, results, persistent containers, logging, task scheduler, settings schema;
  - `platform` basics: files, atomic replace, threads, clocks;
  - `model`: all concepts in SPEC-001, including Jubelle data;
  - the invariant checker;
  - snapshot publication;
  - `jubelle-cli` skeleton;
  - the build system with pinned dependencies (SHA-256 verified);
  - CI on both OSes;
  - sanitizer builds;
  - the provenance scaffolding: per-module provenance records checked in CI (ARCH-R-59), `THIRD_PARTY_NOTICES` generation including transitive components;
  - the **similarity-scan** tool and its isolated environment (ARCH-R-60; LR-03; COM-048), validated before the first engine code is merged;
  - the single-threaded engine mode (ARCH-R-64);
  - the deterministic **score generator** (BENCHMARKS-AND-TESTING §2.3).
- **Inventory areas:** NOT (all data aspects), CND (condensing settings data), ARR (linked-passage and BBH data), PLY (playback settings data), FIL (project metadata data). FB §F, §Z (data), CR (data).
- **SPECs:** SPEC-001 score data model (v0.2, Reviewed (agent) after review R1); SPEC-002 engine runtime (snapshots, threads, reclamation, errors, logging); SPEC-900 performance budgets and benchmark protocol; SPEC-901 test strategy and golden-test formats; SPEC-906 provenance records and similarity scan (added by R2).
- **Depends on:** nothing. DN-02 (repositories) is needed for off-machine backup.
- **Exit criteria:**
  - every SPEC-001 invariant has a test;
  - property tests: 10⁶ random primitive-operation sequences preserve the invariants;
  - snapshot cost is O(change): ≤ 50 µs for a single-note edit on ORCH-40×300;
  - the generator produces ORCH-40×300 and BB-18×200 deterministically;
  - model memory ≤ budget (ARCH §8.7);
  - both platforms green.
  - **Owner check:** a plain-language summary of the model's concepts, with musical examples; the owner confirms nothing they use is missing.
- **Size:** L.

#### M02: Editing engine (transactions, undo and redo, operations)
- **Goal:** every musical edit as a headless, undoable, invariant-checked transaction.
- **Scope:**
  - transaction manager;
  - undo and redo (exact inverses);
  - change sets with regions;
  - notification bus;
  - selection model (range, list, filters);
  - editing operations library: note input semantics (pitch, duration, rests, chords, voices, ties, tuplets, grace notes), delete, copy, paste with merge rules, transpose, respell, regroup rhythms, explode and implode;
  - instruments and staves operations;
  - **linked-passage propagation** with the edit categories and "your own" differences preserved;
  - Find and Select engine (criteria, counts);
  - large transactions computed off the UI thread and applied with a revision check (ARCH-R-58).
- **Inventory areas:** NOT (editing, selection, undo), ARR (linked passages engine), APP (Find and Select engine). FB §F, §Q, §W.
- **SPECs (numbering per D-009):** SPEC-020 transactions, undo and redo, change sets, the journal and recovery (one specification; its journal and recovery parts are implemented in M03); SPEC-021 editing operations; SPEC-023 selection, clipboard and Find and Select; SPEC-141 linked passages.
- **Depends on:** M01.
- **Exit criteria:**
  - undo exactness property test (snapshot equality) on random command sequences;
  - linked-passage golden cases (the REQ trumpet example);
  - edit-operation latency ≤ 2 ms of model work on ORCH-40×300;
  - fuzzed command sequences without invariant failures.
  - **Owner check:** a scripted walk-through: CLI-driven edits rendered later in M06 (until then, a readable text listing of the music before and after each edit, in musical terms).
- **Size:** L.

#### M03: Persistence: native format, autosave journal, recovery, projects (headless)
- **Goal:** never lose work.
- **Scope:**
  - the native format (ZIP container, manifest, hashes, versioning, deterministic bytes);
  - atomic save with cloud-sync tolerance;
  - backups rotation;
  - write-ahead journal;
  - checkpoints;
  - recovery;
  - safe-mode logic;
  - the project folder model (categories, project folders, `project.json`, rename and move as journalled file-system transactions, duplicates, "Add to Projects" copy and fingerprint);
  - the library index (SQLite).
- **Inventory areas:** FIL (save, autosave, recovery, backups, format, versioning), APP (project management engine). REQ "Project Organization"; FB §G.
- **SPECs (numbering per D-009):** SPEC-010 native project format, project folders and library (absorbs the former SPEC-011); SPEC-020's journal and recovery sections (the former SPEC-022).
- **Before the format writer is implemented (OD-933):** the additive SPEC-001 v0.6 playback-setup changes recommended in `architecture/ARTMAP-EARLY-DECISIONS.md` (ED-02, ED-04, ED-08, ED-09, ED-12; ~~owner approval~~ *(OD-936)* approved in principle by the owner, OD-936 item 1) and SPEC-010's embedded-profile part (ED-05), so that plug-in instances, mixer channels, named states and profiles are saved without a later migration (SPEC-064 §5.17). This adds no M03 scope beyond serialising those objects.
- *(OD-936)* **Written:** SPEC-001 v0.6 (R-223 to R-236, INV-053 to INV-058; additions only) and SPEC-010 v0.7 (R-123 to R-126, INV-13). Before the M03 format writer, a small M01 addition task adds the new model kinds, references and delete policies, validators, canonical-dump entries and test generators listed in SPEC-001 §0.1; M01 and M02 work in progress continues unchanged.
- *(OD-937)* **Also before the format writer:** SPEC-001 v0.6 §5.15.13 (sends in their final form, the instrument-channel output, inactive routing records, SPEC-001-INV-059/060; ED-18 to ED-20, `[owner]` approval with v0.6) joins the same M01 addition task, with the routing guard as a pure function; M03 serialises them and runs the load-time routing guard (SPEC-010 §5.3.8, R-127 to R-129). Exit adds SPEC-010 T-63 to T-65 and SPEC-077 T-11, T-23. M02 is unaffected (undo needs no change, ED-23).
- *(OD-942)* **Imported title pages, storage only:** the format writer and reader implement SPEC-010 §5.13.5 (R-130 to R-133, INV-15): `pdf`, `svg`, `png` and `jpg` asset parts with original bytes, the import limits and checks, the static-drawing-only reading rule and the D2 handling of a damaged imported page. No drawing of the page is needed in M03. The layout member `importedTitlePage` is provisional until SPEC-001's additive record exists (C-29); if that record is not ready, M03 still ships the asset rules, and the member is added at M08 with no migration (no format is released before M22). Exit adds SPEC-010 T-66 to T-68 (T-67 with the fuzz target).
- **Depends on:** M01, M02.
- **Exit criteria:**
  - fault-injection suite: kill at random points during save, journal append, checkpoint, rename and move; journal truncation at every byte of a sample; 0 lost committed transactions beyond the 1 s flush window, and 0 damaged saved files;
  - format round trip: byte-identical re-save;
  - load and save budgets met (ARCH §9.2);
  - a forward-compatibility test with a synthetic "newer minor" file;
  - both platforms, including a folder synced by OneDrive on Windows `[confirm]` (the test needs an account).
  - **Owner check:** none needed beyond a written explanation; the recovery UI check comes in M12.
- **Size:** M.

#### M04: Interchange: MusicXML and MIDI import and export, and the corpus pipeline
- **Goal:** bring real music into the engine early, so that engraving and playback are developed against the owner's scores and public-domain material rather than toy examples.
- **Scope:**
  - MusicXML 4.0 import and export (partwise; `.musicxml` and `.mxl`);
  - import reports;
  - the Noteflight path through MusicXML;
  - duplicate-import detection hook;
  - Standard MIDI File import (quantisation options) and export (from M09 once available; notated-rhythm export first);
  - corpus manifest tooling and normalised-comparison tools.
- **Inventory areas:** FIL (MusicXML, MIDI, import report, real-world compatibility). FB §G.
- **SPECs:** SPEC-012 MusicXML; SPEC-013 MIDI files.
- **Depends on:** M02 (imports are transactions). M03 to save the result.
- **Exit criteria:**
  - MusicXML round trip (normalised) on the corpus with an agreed pass rate (target 100% of supported elements, with every unsupported element listed in the report);
  - fuzzing of both parsers (24 h with no crash);
  - the owner's scores, exported from current Jubelle as MusicXML, import with a report.
  - **Owner check:** the owner exports 5–10 of their charts from current Jubelle as MusicXML. We return the import reports in plain language, and the owner confirms the listed differences are understood.
- **Size:** L.

#### M05: Fonts, text and rendering
- **Goal:** draw anything the engraver produces, identically on screen, in PDF, SVG and PNG, and on both OSes.
- **Scope:**
  - font manager (bundled OFL music and text fonts; system text fonts);
  - SMuFL metadata loading and generated glyph tables (LR-06);
  - HarfBuzz shaping;
  - display list;
  - Skia back-ends (raster tiles, PDF with font subsets, SVG, PNG);
  - never-printed layers;
  - hit-testing index;
  - font compatibility test harness (coverage score, overlaps, reference pictures; FB §X).
- **Inventory areas:** ENG (fonts, SMuFL, PDF and print output, SVG and PNG export), BUG ("squished symbols"). FB §B, §N.
- **SPECs:** SPEC-031 music fonts, SMuFL and text; SPEC-050 display list and rendering; SPEC-051 PDF, SVG and PNG output.
- **Depends on:** M01 (core only). Can run in parallel with M02–M04.
- **Exit criteria:**
  - glyph-metric tests for every bundled music font: rendered bounds equal the font's metrics × staff space, within 1/100 space, at 5 zoom levels, screen and PDF, both OSes (prevents BUG-002);
  - display-list identity between the screen and PDF paths;
  - PDF/A validation `[confirm]` whether PDF/A is wanted.
  - **Owner check:** a symbol sheet PDF for each bundled font. The owner confirms the symbols look right and choose the default font (DN-07).
- **Size:** M.

#### M06: Engraving core
- **Goal:** professional automatic engraving of the notes-and-rhythm core, with incremental relayout.
- **Scope:**
  - pipeline stages S0–S3, S5 and S7 (resolve, shape, spacing, line breaking, vertical layout, page layout) for notes, rests, chords, accidentals (with the courtesy-accidental rules engine), stems, flags, dots, beams (including cross-staff), ties, tuplets (nested), grace notes, clefs, keys, meters, barlines, multiple voices, multimeasure rests, bar numbers, instrument names, brackets and braces, hidden empty staves;
  - caching and region invalidation;
  - visible-first scheduling;
  - determinism quantisation;
  - **the minimal `present` that engraving needs (moved here from M08 by R2, M-2):** the full-score layout, the style model, and the settings resolver with source levels (ARCH §5.5); M08 extends it to parts and custom layouts;
  - local meters (different time signatures per staff with the same bar length, SPEC-001's polymeter scope; NOT-084) and microtonal accidental display (NOT-051);
  - several flows in one score: each flow starts a new system (ENG-036; titles and numbering in M08);
  - the line-breaking modes for the owner's decision Q18 (ARCH §5.6).
- **Inventory areas:** ENG (automatic engraving, page and system layout, staff spacing, beams and ties, spacing controls, courtesy accidentals), NOT (display of every rhythm element). FB §S (notes and rhythm), §F (courtesy accidentals).
- **SPECs:**
  - SPEC-030 engraving pipeline overview and style model;
  - SPEC-032 pipeline, caching and incremental layout;
  - SPEC-033 notes, chords, accidentals and rhythm shaping;
  - SPEC-034 horizontal spacing and line breaking;
  - SPEC-035 vertical layout and page layout;
  - SPEC-040 spelling and courtesy accidentals.
- **Depends on:** M02 (change sets), M05 (shapes and rendering). M04 for the corpus: M06 can start with the generator's documents (M01), but its exit check needs the owner's charts imported through M04, so M04 must finish before M06 ends (the dashed edge in §4; clarified by R2b).
- **Exit criteria:**
  - golden layouts on the corpus (BENCHMARKS-AND-TESTING §3.3);
  - incremental relayout equals from-scratch relayout after random edit sequences;
  - layout decisions identical on both OSes;
  - full layout of ORCH-40×300 ≤ 2 s; single-edit relayout ≤ 8 ms p95;
  - engraving checks from FB §S (notes and rhythm) pass.
  - **Owner check:** PDFs of 5 of the owner's charts and 3 public-domain works, with a checklist of the FB §S rules (spacing, beaming by beat, accidentals, stems); the same chart laid out with each line-breaking mode, for Q18.
- **Size:** XL.

#### M07: Engraving complete and the joint layout system
- **Goal:** every remaining notation element, placed to professional standards, plus collision avoidance, magnetic layout and engraving rules and presets as one system.
- **Scope:**
  - slurs; tie curves; all spanners (hairpins, lines, octaves, pedal, trills, glissandos, voltas);
  - articulations; ornaments; jazz-articulation symbols (with the jazz-turn glyph fallback);
  - dynamics; text (staff, system, tempo, rehearsal, swing marking at metronome-mark size);
  - lyrics; chord symbols (styles; "jazz handwritten look"); fretboards;
  - tablature; percussion and drum-kit staves; slash notation and repeat bars;
  - cues, ossias, tremolos, arpeggios, fermatas, breaths, fingering and bowing;
  - figured bass and Roman-numeral text (NOT-045); harp pedal diagrams, percussion sticking, shape-note noteheads (NOT-085); custom staff types (NOT-053);
  - contemporary notation per the inventory (NOT-052: feathered beams, aleatoric boxes, graphic notation);
  - S4 and S6 in full: the priority table, nudging, magnetic rows, "keep my position" locks;
  - engraving rules and presets (Standard, Jazz big band, Choral, Orchestral; user presets);
  - manual adjustments.
- **Inventory areas:** ENG (all remaining items), NOT (all symbol kinds). FB §S (markings), §AA, §W (magnetic layout), §X (fonts and looks).
- **SPECs:** SPEC-036 curves and spanners; SPEC-037 markings and text placement; SPEC-038 joint layout system (collision, magnetic, rules, presets); SPEC-039 lyrics, chord symbols and fretboards; SPEC-041 tablature, percussion and slash notation.
- **Depends on:** M06.
- **Exit criteria:**
  - golden layouts extended;
  - "laying out twice changes nothing";
  - the collision-overlap checker finds 0 unintended overlaps on the corpus;
  - magnetic and collision extra time ≤ 10% on 39 staves;
  - big-band test material (FB §X) laid out without collisions.
  - **Owner check:** PDFs of the owner's charts with dynamics, chord symbols, falls and doits, rehearsal marks and lyrics; the owner judges readability.
- **Size:** XL.

#### M08: Presentation: layouts, parts, house styles, part preparation
- **Goal:** the full score and every part as first-class, independently formatted views, and the music-preparation tools.
- **Scope:**
  - layouts (score, parts, combined parts, custom);
  - per-layout overrides, breaks and locks;
  - house styles per ensemble type (FB §X);
  - page sizes and US/A classes;
  - frames and title pages, with title alignment (FB §Z); flow titles and numbering (ENG-036); system dividers (ENG-031);
  - *(OD-942)* **imported title pages** (owner-requested, ENG-115 to ENG-122, FIL-054 to FIL-056): import a PDF page (first or chosen), PNG, JPEG or SVG `[owner]` Q-TP-1; it replaces the generated title page of the full score and, by choice, of each part (Q-TP-2) on screen, in print and in PDF, PNG and SVG export; vector content stays vector in PDF export and printing; Fit, Fill or Centre with a warning on a size or orientation mismatch, never distorted (Q-TP-3); the generated title page and its data kept, removal restores it in one undo step; a layout without a separate title page handled by Q-TP-4; no active content; MusicXML and MIDI export unchanged with title metadata. The behaviour is specified in SPEC-081. It needs an approved PDF reader and SVG reader (licensing review `[owner]`), an additive SPEC-001 layout record (owner approval) and an "embedded page" display-list item in SPEC-050/051. The coordinator commissions all three before M08 starts (`reviews/TITLE-001-review.md` §6);
  - Apply Part Layout (owner's decisions, FB §AB);
  - page-turn optimisation (FB §W);
  - "Prepare parts" (tacet indications, part title pages with doublings, multimeasure-rest rules, cues);
  - librarian export data;
  - Apply Part Layout for a range of bars (ENG-107);
  - the settings resolver (built in M06) extended to parts, custom layouts and passages.
- **Inventory areas:** ENG (part extraction and linked parts, page templates, custom paper sizes, title pages), FIL (librarian export), APP (part preparation). FB §A (formats), §K, §S (score and parts), §W (page turns), §Z.
- **SPECs:** SPEC-080 layouts and parts; SPEC-081 house styles, page formats and frames (*(OD-942)* including imported title pages); SPEC-084 Apply Part Layout and part preparation; SPEC-085 page-turn optimisation.
- **Depends on:** M07. *(OD-942)* For imported title pages also: the licensing review's decision on PDF and SVG readers; SPEC-001's additive layout record; SPEC-050/051's embedded-page item (an addition to the M05 rendering module, made in M08 if M05 has finished).
- **Exit criteria:**
  - parts never condensed and always complete (a test);
  - Apply Part Layout is one undo step, with reports;
  - page-turn solver golden cases, with "no good turn" warnings;
  - title alignment within 0.1 mm on odd and even pages;
  - *(OD-942)* imported title pages: for each accepted format, the exported PDF's first page draws the imported page and no generated title item (G9 and G3 records); a PDF or SVG import is vector in the exported PDF (no image primitive stands in for it); each mismatch mode on portrait-into-landscape and landscape-into-portrait pages keeps the aspect ratio exactly and shows the warning; import, replace and remove are each one undo step, and remove-then-undo gives a canonically equal document; score and parts use one stored asset; MusicXML and MIDI exports equal those of the same score without the import (SPEC-010 T-69); SPEC-010 T-66 to T-68 still pass; no exported file contains an action, script, form or attached file.
  - **Owner check:** a full Big Band score (11×17 landscape) and all its parts, as PDFs, from one of the owner's charts. The owner judges against their *I Just Might* layout (FB §A).
  - *(OD-942)* **Owner check, imported title page:** the owner imports a title page of their own design (a PDF from their design program, and a PNG or JPEG) into that chart. He confirms that the PDF export's first page looks the same as his original, stays sharp at high zoom, and is not stretched, that the parts show what he chose, and that "Remove imported title page" brings back Jubelle's title page unchanged.
- **Size:** L.

#### M09: Playback interpretation
- **Goal:** musically correct, deterministic interpretation of the score, fixing the swing problem by design.
- **Scope:**
  - repeat unrolling with per-repeat switches and jump options;
  - the tempo map (written, gradual, fermatas, recorded tempo);
  - swing feels (presets clearly distinct, tempo-dependent, role-aware Basie, custom; scopes; explicit precedence);
  - the articulation levels (passage → instrument → score → default);
  - jazz articulations and the jazz turn as per-note curves;
  - glissando start and speed;
  - dynamics in dB per family;
  - chord-symbol playback;
  - playback of ornaments, trills, tremolos, arpeggios and grace notes (PLY-033);
  - tuning systems, temperaments and microtonal pitches (PLY-032, NOT-051; professional baseline, OD-01);
  - seeded humanisation, off by default (PLY-023);
  - incremental re-preparation;
  - MIDI export from performance events;
  - *(OD-933)* the **technique vocabulary** and **performance intent** at each sounding attack (SPEC-064 §5.2, refined in SPEC-062/063);
  - *(OD-933)* the **playback plan** with its phase order, lead times, attack compensation, pre-roll and **switch-state tracking, reset and chase** (SPEC-064 §5.3, §5.8 to §5.10);
  - *(OD-933)* the **instrument-profile format** and the generic **mapping engine** (techniques, combinations, expression paths and response curves, playback transposition, lengths and legato, routes and slots, shared-route conflicts, drum maps, explanation of a note's playback, profile import and export), all plug-in independent and tested against synthetic traces and the **mock instrument** (SPEC-064 §5.4 to §5.16, §5.22);
  - *(OD-933)* the performance-MIDI-for-this-setup export mode, separate from ordinary MIDI export (SPEC-064 §5.23; SPEC-013 revision).
  - *(OD-936)* **downloadable instrument profiles** (engine side): install with validation and provenance, versioning and updates that never overwrite the user's edits, removal that never changes a project, and loading a profile or package to configure a score in one undo step (SPEC-064 §5.26, R-122 to R-129); data only, nothing executed; no network contact unless the user starts it.
  - *(A-PLAY-001)* **First-sound slice, part 1** (`architecture/FIRST-SOUND-PLAN.md`, steps FS-0 to FS-3): playback order, tempo map from printed marks, ties, tuplets, grace notes, transposing instruments, basic lengths and loudness, the plan for built-in sounds and the event dump (SPEC-060's requirements marked [FS]). It starts as soon as M01's read-only model allows and is the first work of M09, not a separate milestone.
- **Inventory areas:** PLY (all interpretation items), BUG (swing); *(OD-933)* PLY-022, PLY-098, PLY-122, PLY-147 to PLY-177 (engine parts). FB §C, §F (repeats), §R (glissandos, swing styles, Basie), §Y (swing requirements), §Z, §AB.
- **SPECs:** SPEC-060 performance model and repeats; SPEC-061 tempo, recorded tempo and swing (after the owner-requested research into another professional application's published swing controls, done as black-box documentation reading); SPEC-062 articulations, ornaments and jazz articulations; SPEC-063 dynamics, expression maps and per-note expression; *(OD-933)* **SPEC-064 third-party instrument integration and articulation mapping** (owner-requested, OD-933, OD-934; its M09 requirements are tagged `[M09 → …]`, SPEC-064 §10).
- **Depends on:** M02 (can start after M01 with a read-only model). Runs in parallel with M05–M08.
- **Exit criteria:**
  - onset-time golden tests for every swing feel at 80/120/160/200/240 bpm, with measured ratios within the specification's tolerance;
  - a test that a text marking never silently overrides the chosen feel;
  - repeat-unrolling cases (D.C., D.S., Coda, switches);
  - deterministic output (hash-identical event streams);
  - *(OD-933)* SPEC-064's tests T-01 to T-17, T-19, T-20, T-23, T-24, T-26, T-27, T-29 to T-33, T-35 to T-37 and T-39 pass (at plan level) on synthetic traces and the mock instrument (the mock exists, SPEC-064-R-121); targets SPEC-064-P-01 to P-05 met;
  - *(OD-933)* the no-hard-coding check (SPEC-064 T-31) passes.
  - **Owner check:** MIDI and audio renders (once M10 is done, otherwise MIDI through the owner's current player) of the owner's swing charts for A/B listening against reference recordings (FB §Y). **The owner's listening decides.** *(OD-933)* Also: a plain-language sheet showing, for one of his charts, what each marked note would play as on a mock profile (the explanation of SPEC-064 §5.16), for him to check the musical reading; the listening on his libraries is M11's.
- **Size:** L.

#### M10: Audio engine, built-in sounds, MIDI I/O, audio export
- **Goal:** glitch-free real-time playback and identical offline renders.
- **Scope:**
  - device layer (WASAPI shared and exclusive; CoreAudio; ASIO module if DN-05 is approved);
  - the graph and mixer engine;
  - the limiter;
  - the gain table at about −20 dBFS (FB §D);
  - the built-in SF2/SF3 sampler;
  - the SFZ player (sfizz);
  - the default sound set (`[owner]` Q3);
  - MIDI device I/O with hot-plug;
  - offline render;
  - audio export (WAV, FLAC, Ogg, Opus, MP3/AAC per Q4);
  - dither;
  - stems and drum-component stems with groups and presets (REQ §6);
  - automatic export-settings verification;
  - built-in effects: reverb, EQ, compressor, as channel inserts and on buses (PLY-028; SPEC-076);
  - the metronome click and count-in sound (PLY-025);
  - hybrid audio: cached renders of unchanged regions where invalidation is provable (PLY-137; ARCH §5.9);
  - *(OD-933)* delivery of SPEC-064 plans: per-route event blocks in phase order, pre-roll and chase on start, seek, loop and repeat, stop and route-change release; latency compensation in the graph; mixer channels independent of instruments, fed by several outputs; identical plans for live playback and offline export (SPEC-064 §5.8, §5.10, §5.12, §5.18).
  - *(OD-937)* **feedback prevention in the engine** (SPEC-077): the routing graph including built-in sidechains and routing-automation destinations; graph blocks built off the audio thread, checked for loops, stamped with their revision and retried when routing changed; published all at once at a buffer boundary without interrupting playback; the defence-in-depth refusal; no audition of an unvalidated route.
  - *(A-PLAY-001)* **First-sound slice, part 2** (`architecture/FIRST-SOUND-PLAN.md`, steps FS-4 to FS-9): the real-time base with test devices, a built-in tone generator, instrument channels, main mix and limiter, offline rendering to WAV (**milestone A** of the slice), then transport and one sound-card adapter for live playback (**milestone B**; the adapter's library is `[owner]` Q-70-01). SPEC-070's requirements marked [FS].
- **Inventory areas:** PLY (engine, mixer engine, SoundFont, MIDI I/O, audio export, stems), FIL (WAV, FLAC, MP3, Ogg), BUG (export quality, BL-007). FB §D, §J (audio), §R (stems).
- **SPECs:** SPEC-070 audio engine and real-time rules; SPEC-071 built-in sampler and sound set; SPEC-072 MIDI device I/O; SPEC-073 audio export and stems; SPEC-076 built-in effects (added by R2); *(OD-937)* SPEC-077 mixer routing and feedback prevention (engine parts).
- **Depends on:** M01 (core). Integrates with M09 for score playback. Can start early, in parallel.
- **Exit criteria:**
  - RT-safety trap: 0 allocations or locks on the audio thread in a 1-hour soak;
  - 0 dropouts at a 256-frame buffer on RM-W and RM-M with ORCH-40×300 on built-in sounds;
  - export bit-identical on repeat;
  - never above −1 dBFS;
  - chosen settings verified;
  - time to first sound ≤ 150 ms;
  - *(OD-933)* SPEC-064 T-21 (latency alignment), T-22 (attack offset with pre-roll), T-25 (multi-output stems), T-28 (live = offline plan) and T-34 (MIDI Learn from the fake MIDI device) pass with the mock instrument.
  - *(OD-937)* SPEC-077 T-01 to T-06, T-07 (built-in sidechains), T-08, T-09 (with playback), T-13, T-14, T-16 to T-18, T-21 and T-22 pass with the fake audio device; targets SPEC-077-P-01, P-02 and P-04 met on MIX-L.
  - *(A-PLAY-001)* the first-sound slice's own checks (FIRST-SOUND-PLAN §5) come earlier and replace none of these criteria.
  - **Owner check:** a listening test: the owner's 40-bar big band chart and a ballad (FB §AC: tone, dynamics pp–ff, falls, swing, blend); export files open in the owner's usual player.
- **Size:** L.

#### M11: Plug-in hosting (VST3)
- **Goal:** realistic playback through the owner's VST3 libraries, without risking the document.
- **Scope:**
  - the out-of-process plug-in host;
  - shared-memory audio;
  - a watchdog;
  - scan, rescan, enable, disable and failure messages;
  - editors (embedded on Windows, separate windows on macOS);
  - per-instrument presets saved with the score;
  - trims;
  - ~~key switches and expression maps~~ *(OD-933)* delivery of SPEC-064's key switches, controllers, parameters and note expression to real plug-ins (the mapping engine itself is built in M09);
  - VST3 note expression;
  - an in-process option `[confirm]`;
  - *(OD-933)* plug-in instances shared by several instruments (multi-timbral slots), output buses to mixer channels, reported latency;
  - *(OD-933)* profile matching that suggests verified profiles, asks when ambiguous and offers manual setup; automatic configuration on confirmation (for example drum maps; the 23 Dec request); missing-patch handling with suppression of unverified switches;
  - *(OD-933)* audition and MIDI Learn from observable input (MIDI devices, plug-in event outputs);
  - *(OD-933)* saving and restoring named plug-in states and profile pins; crash recovery with state restore and chase; per-instance isolation;
  - *(OD-933)* compatibility diagnostics and the troubleshooting test; plug-in processing on several cores (23 Dec request: "as fast as possible");
  - *(OD-933)* the compatibility matrix for the owner's libraries (SPEC-064 Appendix A), every cell "unverified" until verified with the actual instrument.
  - *(OD-936)* loading a downloaded profile or package creates or reuses the plug-in instance it describes, also when the plug-in is not installed (marked, nothing sent; SPEC-064-R-129).
  - *(OD-937)* plug-in sidechain inputs, plug-in audio inputs (every input assumed to feed every output) and plug-in effect inserts as edges of the routing graph; profile packages' channels validated like any routing change (SPEC-077-R-05 items 5–6, R-30).

  CLAP and AU follow as extensions in M21, or earlier if the owner prioritises them.
- **Inventory areas:** PLY (VST3, realistic playback, key switches, trims). FB §D, §E, §R (plug-in compatibility). *(OD-933)* PLY-147 to PLY-177 (plug-in parts); OR-V (23 Dec).
- **SPECs:** SPEC-074 VST3 hosting; SPEC-075 plug-in host process and sandbox; *(OD-933)* SPEC-064's requirements tagged `[M11 → …]`, refined in SPEC-074 and SPEC-075; *(OD-937)* SPEC-077's requirements tagged `[M11 → …]`.
- **Depends on:** M10.
- **Exit criteria:**
  - a deliberately crashing test plug-in never takes the app down, and the document is untouched;
  - bend-range and per-note expression tests;
  - plug-in load-time report;
  - *(OD-933)* SPEC-064 T-18 (reload and crash with chase), T-21, T-38 (preserved without the plug-in) and T-39 pass with the mock instrument and the test host; targets SPEC-064-P-06 and PB-084 met;
  - *(OD-933)* no library or plug-in is described as compatible unless its matrix row is verified (SPEC-064-R-03).
  - *(OD-937)* SPEC-077 T-07 (plug-in sidechain case) and T-10 (c) (profile package) pass with the test plug-in host.
  - **Owner check:** the owner's own VST3 instruments load, play the big band chart, and save and restore their presets. *(OD-933)* Then SPEC-064's owner checks OC-01 to OC-05: the proposal's eight cases on Straight Ahead Jazz Horns and Session Horns Pro with profiles from authorised documentation or his own testing, then listening; drums on Steven Slate Drums; Shreddage 3 Stratus; Kontakt 8 and SINE Player as hosts; each result recorded in the matrix as verified, unsupported or awaiting hardware.
- **Size:** L.

### Application
**DN-01 must be decided before M12.**

#### M12: Application shell, platform integration, distribution basics
- **Goal:** the real Jubelle Next application frame, installable on both OSes, into which every later UI feature fits.
- **Scope:**
  - UI toolkit integration (per DN-01), confined to `app-ui-*`;
  - windows and documents, several documents, split views;
  - the score canvas (tiles, scroll, zoom, page and continuous views);
  - the **command registry**, menus, toolbars, shortcuts and command search;
  - preferences (schema-driven);
  - the Jubelle theme (FB §Y colours) with light, dark and high contrast;
  - status bar;
  - accessibility base (the accessible tree for the canvas);
  - localisation infrastructure;
  - open, save, the recovery dialog, safe mode; recent files (FIL-027);
  - **printing and print preview** through the display list (ARCH-R-61; ENG-038);
  - workspaces: panel arrangement saved, switched and restored (ARCH-R-62; APP-011);
  - **unsigned installers** (MSI, DMG), with the installer tool chosen by the owner (ARCH Q19);
  - crash capture and local reports (Crashpad);
  - diagnostics;
  - generated third-party notices;
  - *(OD-937)* every routing command routed through the routing guard (SPEC-077-R-28), a routing-error theme token (red in the Jubelle theme, with a non-colour cue), the blocked-connection message pattern and the load-time routing notice (SPEC-077-R-24, R-25, R-34).
- **Inventory areas:** APP (UI, menus, toolbars, canvas, shortcuts, preferences, window management, accessibility, localisation, themes, high DPI), COM (installers in draft, crash reporting local, notices). FB §H, §I (crash), §T (principles).
- **SPECs:** SPEC-090 application architecture and command system; SPEC-091 score canvas and views; SPEC-052 printing (added by R2); SPEC-105 workspaces and customisation (added by R2); SPEC-902 accessibility; SPEC-903 localisation; SPEC-120 installers and packaging; SPEC-123 crash reporting and diagnostics; SPEC-125 release process and third-party notices.
- **Depends on:** DN-01, M03, M04 (the owner check opens an imported chart; R2 m-1), M05, M06. The installer tool needs the owner's answer to ARCH Q19.
- **Exit criteria:**
  - "no command disappears" test;
  - frame time ≤ 16.7 ms p95 scrolling ORCH-40×300;
  - recovery after a forced kill, shown in the UI;
  - screen-reader smoke test on Narrator and VoiceOver;
  - 100/150/200% scaling;
  - installs and uninstalls cleanly alongside current Jubelle (coexistence).
  - *(OD-937)* SPEC-077 T-20 (every routing command goes through the guard) passes.
  - **Owner check:** install on Windows (and Mac if available); open an imported chart, scroll, zoom, print to PDF, kill the app, and see the work recovered.
- **Size:** XL.

#### M13: Editing interface: note input, palettes, properties, selection
- **Goal:** full notation editing in the application.
- **Scope:**
  - note input: keyboard, mouse, MIDI step-time and real-time; on-screen piano keyboard and fretboard (NOT-086); out-of-range note colouring (APP-049);
  - the shortcut editor (APP-037) and customisation of toolbars, palettes and panels (APP-027; ARCH-R-62);
  - selection and Find and Select UI;
  - palettes (searchable);
  - the contextual Properties panel with "value / default / Use default";
  - instruments dialog;
  - text editing;
  - drag editing;
  - copy and paste;
  - transposition;
  - concert and transposed pitch toggle;
  - the linked-passages UI (bracket, "Link to…", Properties, dots);
  - the courtesy-accidental UI;
  - engraving rules and presets UI;
  - style dialogs;
  - Apply Part Layout, page turns, title alignment UIs;
  - the Proofread panel;
  - the **Jubelle workflow profile** complete.
- **Inventory areas:** NOT (entry and editing UI), APP (palettes, properties, note-entry interface, customisation), WFP (Jubelle profile), ARR (linked-passage UI). FB §F, §Q, §T, §W, §Z.
- **SPECs:** SPEC-092 workflow profiles and shortcuts; SPEC-093 note input; SPEC-094 palettes and properties; SPEC-096 selection and Find and Select UI; SPEC-143 proofreading.
- **Depends on:** M12, M07, M08.
- **Exit criteria:**
  - keypress-to-note ≤ 16 ms p95 on BB-18×200;
  - every editing command has a UI path and a test;
  - Properties shows the source level everywhere.
  - **Owner check:** enter a 16-bar big band passage from scratch, with articulations, dynamics and chord symbols; edit, undo and save.
- **Size:** XL.

#### M14: Playback interface: transport, mixer, timeline, tempo recording
- **Goal:** control and hear playback in the application.
- **Scope:**
  - transport and playback cursor;
  - mixer UI (strips, plug-in slots, presets, meters);
  - Swing dialog (compact, presets plus "Edit values…");
  - Articulation Playback dialog and the passage popup;
  - Repeats dialog and Properties section;
  - the **Timeline** (rehearsal-mark markers, custom markers, recorded-tempo lane, playhead, zoom, resize, findings);
  - **Record tempo** (tapping, count-in, smoothing, re-record a range; MIDI tap input with delay calibration, PLY-135); "follow me" tap-driven playback is later (PLY-134, PLY-071; M23);
  - metronome and count-in controls, loop playback of a selection (PLY-025, PLY-026);
  - the plug-ins page (audio and scripts together);
  - audio device preferences;
  - the swing marking options;
  - a status-bar line naming the sound source that plays the score, with details on hover (FB §AE; added by R2b);
  - *(OD-933)* the interface of SPEC-064: instrument-profile and mapping editor (audition, manual entry, MIDI Learn, timing and curve controls, presets, per-project overrides, import and export), assignment of instruments to plug-in slots, output and mixer routing, ~~automation if approved (Q-64-06)~~ *(OD-936)* automation of mixer volume, pan and plug-in parameters (Q-64-06 decided), installing, updating, removing and loading downloadable profiles (SPEC-064 §5.26), the "what this note plays as" view in Properties, and compatibility diagnostics.
  - *(OD-937)* the mixer **routing view** with feedback prevention (SPEC-077 §5.6 to §5.8): destinations that would loop shown unavailable with a reason; a refused change shown with the loop path in red and the proposed connection separately, a plain explanation, Cancel and Choose another destination, existing routing unchanged; routing presets checked on import and when applied ("Apply the rest" `[owner]` Q-77-02); inactive routing records listed and repaired; the limits in Help.
- **Inventory areas:** PLY (mixer, controls, metronome, loop), APP (playback controls, mixer UI, timeline). FB §C, §Q, §T (Properties rows), §V, §W, §Z, §AB.
- **SPECs:** SPEC-097 timeline and markers; SPEC-098 transport, mixer and playback UI; ~~SPEC-064~~ *(OD-933)* **SPEC-066** tempo recording (renumbered: SPEC-064 is the owner-requested instrument-integration specification; ~~`[coordinator]` confirm~~ *(OD-936)* confirmed by the coordinator); *(OD-937)* SPEC-077's interface requirements, refined in SPEC-098.
- **Depends on:** M13, M09, M10, M11.
- **Exit criteria:**
  - markers stay correct when bars are inserted, deleted or rearranged;
  - custom markers never printed;
  - tempo recording is one undo step;
  - *(OD-937)* SPEC-077 T-09, T-10, T-11 (repair in the view), T-12 (red highlight, all themes), T-15, T-24 and P-05 pass.
  - **Owner check:** play the owner's chart with swing and the owner's plug-ins; add markers; record a rubato passage; adjust staccato for the trumpets only. *(OD-937)* Also SPEC-077 OC-01 and OC-02: try routing loops during playback on his own mix (nothing heard, playback continues, the red path and the explanation make sense) and open a prepared project with a loop.
- **Size:** L.

#### M15: Projects, templates, New Score, import and export interface, video
- **Goal:** the owner's project-organised workflow, from New Score to exported files.
- **Scope:**
  - project library UI (categories managed in the app, cards, pictures, search);
  - New Score (name, category, template, instruments, key, time, tempo, pickup, metadata);
  - "Add to Projects";
  - Import… (several files);
  - the **template set** re-authored (FB §A, §X: the owner's required list, the Big Band 11×17 landscape with 5 saxes, 4 trumpets, 4 trombones including bass trombone, rhythm section, plus the owner's *I Just Might*-based template without Alto Sax 3 and Hand Clap);
  - Save as Template;
  - export dialogs (into project subfolders; scrolling, resizable; settings labelled per format; remembering their last settings, APP-048); batch export of score, parts and combined parts in one step (FIL-020); print dialog options (booklet, two-sided);
  - project tags and several categories per project (APP-092; ARCH Q20); version history browsing the project's backups (FIL-025);
  - **video export** with the page-sequence builder and preview;
  - librarian export;
  - YouTube publishing (Q14).
- **Inventory areas:** APP (projects, templates, new-score wizard, import and export interface), FIL (export to folders, batch export, video), BUG (Big Band template, export dialogs). FB §A, §G, §J, §R (video, export dialog), §X.
- **SPECs:** SPEC-095 projects and library UI; SPEC-099 templates and house-style content; SPEC-053 video export; SPEC-054 librarian export; SPEC-104 publishing.
- **Depends on:** M13, M08, M10. M03 for the project engine.
- **Exit criteria:**
  - every template passes the automatic layout check (no collisions or overflow, bars per system within the specification);
  - video audio matches the WAV within tolerance (timing, pitch, loudness, joins; FB §R);
  - exports land in the correct folders and nothing is created automatically.
  - **Owner check:** create a new big band project from the template, enter music, export the score, parts, audio and video; judge the Big Band template on real music (FB §X: "the owner's verdict decides").
- **Size:** L.

#### M16: Live condensing
- **Goal:** the owner's "final gate" feature: live, reversible condensing in the full score (CR).
- **Scope:**
  - group detection and custom groups;
  - phrase segmentation;
  - texture classification and smoothing;
  - shared-staff accidentals;
  - markings rules;
  - labels;
  - layout interaction (bounded passes; continuations across divisi changes);
  - editing on condensed staves (selection mapping; the a2 question; voice-to-player routing);
  - commands (Show players separately, Condense here, Reset to automatic);
  - View › Show condensing;
  - options per layout;
  - the on/off control;
  - the "Condensed score" command (CND-069) and exporting a full and a condensed PDF of the same score in one step (CND-071).
- **Inventory areas:** CND (all). CR in full; FB §R (condensing), §Y (direction change).
- **SPECs:** SPEC-082 condensing behaviour; SPEC-083 condensing editing and UI.
- **Depends on:** M08, M13 (M07 for labels and collisions).
- **Exit criteria:** CR test obligations 1–6 (no note lost; reversibility; golden classification; convergence; incremental equals from scratch; round trip), and ≤ 2 ms per edit and ≤ 10% on full layout.
  - **Owner check:** the CR visual review set (big band, wind ensemble, classical orchestra, film score). **Explicit owner approval required** (CR, FB §R).
- **Size:** L.

#### M17: Arranging and analysis tools
- **Goal:** the built-in arranging assistants other than Big Band Harmony.
- **Scope:**
  - **chord identification** (standard, extended, altered and jazz chords; inversions; spelling; conventions; Roman numerals, FB §AL; selection or whole score);
  - unroll repeats as an editing command (NOT-080; uses M09's repeat unrolling);
  - explode and implode;
  - realise chord symbols;
  - fill with slashes;
  - the proofread **voicing checks** between instruments;
  - doubling-change warning time;
  - the "who is playing" analysis per passage (ARR-072); its Timeline lane is added in M18, because the Timeline arrives in M14 and M17 does not wait for it (R2b);
  - instrument ranges in proofreading.
- **Inventory areas:** ARR (chord identification, music-preparation checks), APP (proofread extensions). REQ "Built-in chord identification"; FB §K, §AD.
- **SPECs:** SPEC-140 chord identification; SPEC-144 arranging utilities; SPEC-143 (extended).
- **Depends on:** M13, M09 (repeat unrolling for NOT-080; added by R2).
- **Exit criteria:**
  - the chord-identification golden set (≥ 500 labelled voicings `[confirm]` source: constructed by us from public chord-theory definitions);
  - proofread zero findings on a clean score.
  - **Owner check:** identify chords in the owner's piano and guitar parts; review the voicing checks on a chart.
- **Size:** M.

#### M18: Big Band Harmony and Orchestration
- **Goal:** non-AI, rule-based harmonisation as the owner specified (BBH).
- **Scope:**
  - the whole BBH document: the chord families, closed voicing, ensemble soli, reduced textures, non-chord-tone tools, shout chorus and ranges, trumpet triads, alterations on V, the half-step slide (off), the nine sax voicings, spelling rules, the owner's decisions and defaults, explanations and the report, up to four kept versions, preview and listen, apply as one undo step;
  - the Proofread "looks like a third" check;
  - "write into another staff" (the missing option);
  - the "who is playing" Timeline lane from M17's analysis (ARR-072; needs M14's Timeline).
- **Inventory areas:** ARR (BBH, one item per technique and decision). BBH §1–§2; BR §4.
- **SPECs:** SPEC-142 Big Band Harmony (DN-11: the source material or general practice).
- **Depends on:** M17 (chord identification), M14 (preview playback), M13.
- **Exit criteria:**
  - golden cases per technique, constructed from the BBH rules;
  - determinism;
  - the melody and protected staves never change (a property test);
  - the spelling-priority tests.
  - **Owner check:** the owner's test material (ballad, medium and fast swing, fast figures, chromatic passages…) across every method. **The owner's listening decides musical quality** (BBH §1).
- **Size:** L.

#### M19: Workflow profiles, Learning Center, Report a Bug, scripting
- **Goal:** complete the application experience.
- **Scope:**
  - the "MuseScore-style", "Finale-style" and "Noteflight-style" profiles (behaviour only; names per DN-10; LR-08);
  - user profiles (save, export, share);
  - first-run profile choice;
  - **Learning Center** (guides, tutorials, shortcuts, instrument ranges and transposition with ensemble presets, search);
  - onboarding; contextual tooltips and in-app tips (APP-045); bundled sample and tutorial scores with verified licences (APP-046);
  - the user documentation, written from the same source as the Learning Center (COM-009);
  - the interface consistency pass: dialogs, wording and the light theme (APP-134 to APP-136, BUG-036);
  - **Report a Bug** end to end (screenshots, preview, sanitizer, offline queue);
  - the **scripting** sandbox and API.
- **Inventory areas:** WFP (all), APP (Learning Center, help, onboarding, Report a Bug, plug-in or scripting interface), BUG (Report a Bug bugged). FB §L, §O, §P, §E (scripting).
- **SPECs:** SPEC-092 (extended); SPEC-100 Learning Center and help; SPEC-101 Report a Bug; SPEC-102 onboarding; SPEC-110 scripting API and sandbox; SPEC-904 security.
- **Depends on:** M13–M18 (profiles and guides need the full command set).
- **Exit criteria:**
  - every command reachable in every profile;
  - the Report a Bug end-to-end test on both OSes, including offline;
  - script sandbox escape tests;
  - Learning Center search finds the planned topics (e.g. "tempo", "jazz turn").
  - **Owner check:** switch profiles live; follow two guides; file a bug report with screenshots.
- **Size:** L.

### Commercial and release

#### M20: Commercial infrastructure
- **Goal:** sell and maintain the product.
- **Scope:**
  - licensing and activation (subscription and lifetime; offline grace; trial; deactivation; offline activation) with the provider per DN-08;
  - the updater (Ed25519 manifest, channels, rollback, previous installer);
  - **signed** installers and notarisation (DN-09);
  - the crash and bug report sending channel (Q5);
  - opt-in telemetry (Q12);
  - EULA and privacy text (LR-12, legal review flagged);
  - About › licences and fonts.
- **Inventory areas:** COM (all). FB §I, §Y (updates, crash reports).
- **SPECs:** SPEC-121 updater; SPEC-122 licensing and activation; SPEC-124 telemetry and privacy; SPEC-120 and SPEC-123 (extended).
- **Depends on:** M12. Can run in parallel from M13 onwards. Needs DN-08 and DN-09 before release.
- **Exit criteria:**
  - the licence-state matrix (valid, expired in grace, expired, invalid, offline) never blocks save, export or recovery (ARCH-R-46);
  - updater tamper tests (bad signature or hash means the download is deleted; a one-byte-damaged file and an altered checksum list are refused, FB §AE);
  - a packaging check that unpacks each installer and confirms that the updater holds the release public key and no other vendor's update addresses (FB §AE; added by R2b);
  - a rollback test.
  - **Owner check:** activate, go offline for the grace period (simulated), update from Testing to a newer Testing build, roll back.
- **Size:** L.

#### M21: Performance and platform certification
- **Goal:** prove Jubelle Next beats current Jubelle on equivalent comparisons, on both platforms.
- **Scope:**
  - the full benchmark plan (BENCHMARKS-AND-TESTING §1) against current Jubelle on RM-W and RM-M;
  - optimisation where budgets are missed;
  - the macOS parity audit of every feature;
  - an accessibility audit;
  - memory and leak soak tests;
  - CLAP and AU hosting if prioritised.
- **Inventory areas:** APP (performance targets), all areas (parity). BR §8; FB §M.
- **SPECs:** SPEC-900 (final); SPEC-905 platform parity checklist.
- **Depends on:** M19, M20.
- **Exit criteria:** every §9.2 budget met; every equivalent comparison reported with confidence intervals; zero open parity gaps.
  - **Owner check:** a side-by-side session with current Jubelle on the owner's largest scores.
- **Size:** M.

#### M22: Release candidate and launch readiness
- **Goal:** a releasable 1.0.
- **Scope:**
  - beta on the Testing channel;
  - a full requirement status audit (FB §V: "a successful build alone doesn't mean feature-complete");
  - the final hands-on checklist;
  - documentation;
  - the trademark search (LR-09);
  - the legal review list handed over;
  - *(OD-936)* the owner's licensing review of downloadable instrument profiles (source, hosting, publisher, catalogue, use of library, vendor and host names, signing; SPEC-064-R-118, R-123, R-126, Q-64-07) before any profile is published; Jubelle ships no third-party plug-ins or content (SPEC-064-R-122);
  - a release only after the owner's approval (FB §U).
- **Inventory areas:** all.
- **SPECs:** none new.
- **Depends on:** M21.
- **Exit criteria:** every inventory item marked done by the owner, or explicitly deferred by the owner; the owner's release approval.
- **Size:** M.

#### M23: Extensions after 1.0 (owner-scheduled; added by R2)
- **Goal:** keep every item that the owner or the inputs marked "later", and any item the owner defers (including professional-baseline items under OD-01, which are otherwise scheduled provisionally in M01–M22; corrected by R2b), inside the plan with an architectural home, so that nothing is dropped from scope (BR §1, §12). The owner may move any of these into an earlier milestone.
- **Scope:**
  - audio tracks: a recording aligned to the score, with manual sync points first (PLY-018; ARCH-R-63; OD-27);
  - optical music recognition of scanned PDFs and images (FIL-023; OD-27). **Licence note:** well-known open-source OMR engines are under copyleft licences (for example Audiveris, AGPL `[confirm]`), which the policy doesn't allow; an own implementation or a permissively licensed engine is needed;
  - MNX import and export when the standard is mature (FIL-021);
  - MIDI 2.0 device I/O (PLY-144); LV2 plug-ins (PLY-117); other sound-library formats (PLY-007);
  - tap-driven "follow me" playback (PLY-071, PLY-134);
  - Big Band Harmony later candidates and extras (ARR-074 to ARR-079; OD-13) and harmonisation for other ensembles (ARR-080; OD-31);
  - condensing later items: string divisi, different instruments, three or more voices (CND-066 to CND-068);
  - CLAP and Audio Units if not done in M21 (PLY-115, PLY-116; OD-29);
  - non-aligned polymeter (staves whose barlines fall at different times), only if the owner wants it (SPEC-001 Q-02; NOT-084; SPEC-001 v0.2 reserves a data hook and M06 builds aligned local meters) (added by R2b);
  - any professional-baseline item (OD-01) or other item the owner defers (added by R2b).
- **SPECs:** SPEC-065 audio tracks; SPEC-015 MNX; SPEC-016 OMR; extensions of SPEC-072, SPEC-074, SPEC-082 and SPEC-142.
- **Depends on:** M22 by default; each item's own technical dependencies are earlier milestones (audio tracks: M10, M14; OMR: M04; MNX: M04; LV2/CLAP/AU: M11; BBH extras: M18; condensing extras: M16).
- **Size:** per item, sized when the owner schedules it.

#### Optional, owner-gated
- **MX-01: MuseScore-format import (DN-04).** An isolated, black-box-derived module (ARCH §13.3). Only if the owner chooses option (b) or (c). Needs LR-05 consideration.
  - **SPECs:** SPEC-014 (a black-box format study).
  - **Depends on:** M04.
  - **Size:** L.

## 3. Specification schedule (in writing order)
SPEC numbers follow `specs/SPEC-000-process.md` §1. Each SPEC is written by a fresh agent, reviewed by another fresh agent, then sent to the owner. A SPEC should be at "Reviewed (agent)" at least one milestone before implementation needs it.

| Order | SPEC | Title | Needed by | Status, 31 Dec 2026 *(A-PLAY-001)* |
|---|---|---|---|---|
| 1 | SPEC-001 | Score data model (in progress, A3) | M01 | v0.5 Approved (owner, OD-912); v0.6 additions Draft |
| 2 | SPEC-002 | Engine runtime: snapshots, threads, reclamation, errors, logging | M01 | Reviewed (agent), v0.4 |
| 3 | SPEC-900 | Performance budgets and benchmark protocol | M01 | Reviewed (agent), v0.6 |
| 4 | SPEC-901 | Test strategy, corpus and golden formats | M01 | Reviewed (agent), v0.5 |
| 4a | SPEC-906 | Provenance records and similarity scan (added by R2) | M01 | Approved (owner), v0.10 (OD-940) |
| 5 | SPEC-020 | Transactions, undo and change sets, journal and recovery (D-009: absorbs SPEC-022) | M02 (journal and recovery parts: M03) | Reviewed (agent), v0.7 |
| 6 | SPEC-021 | Editing operations | M02 | Reviewed (agent), v0.8 |
| 7 | SPEC-023 | Selection, clipboard and Find and Select | M02 | Reviewed (agent), v0.4 |
| 8 | SPEC-141 | Linked passages | M02 | Reviewed (agent), v0.4 |
| 9 | SPEC-010 | Native project format, project folders and library (D-009: absorbs SPEC-011) | M03 | Reviewed (agent) to v0.6; v0.7 additions Draft |
| 10 | ~~SPEC-022~~ | merged into SPEC-020 (D-009); number not reused | — | merged |
| 11 | ~~SPEC-011~~ | merged into SPEC-010 (D-009); number not reused | — | merged |
| 12 | SPEC-012 | MusicXML import and export | M04 | Reviewed (agent), v0.5 |
| 13 | SPEC-013 | MIDI files | M04 | Reviewed (agent), v0.5 |
| 14 | SPEC-031 | Music fonts, SMuFL and text | M05 | Reviewed (agent), v0.4 |
| 15 | SPEC-050 | Display list and rendering | M05 | Reviewed (agent), v0.4 |
| 16 | SPEC-051 | PDF, SVG and PNG output | M05 | Reviewed (agent), v0.2 |
| 17 | SPEC-030 | Engraving overview and style model | M06 | Reviewed (agent), v0.4 |
| 18 | SPEC-032 | Pipeline, caching and incremental layout | M06 | Reviewed (agent), v0.3 |
| 19 | SPEC-040 | Spelling and courtesy accidentals | M06 | Reviewed (agent), v0.3 |
| 20 | SPEC-033 | Notes, chords, accidentals and rhythm shaping | M06 | Reviewed (agent), v0.3 |
| 21 | SPEC-034 | Horizontal spacing and line breaking | M06 | Reviewed (agent), v0.3 |
| 22 | SPEC-035 | Vertical and page layout | M06 | Reviewed (agent), v0.4 |
| 23 | SPEC-060 | Performance model and repeats | M09 (parallel track); its [FS] part first (first-sound slice) | **Draft v0.1 (31 Dec 2026); review needed** |
| 24 | SPEC-061 | Tempo, recorded tempo and swing | M09 | Not written |
| 25 | SPEC-062 | Articulations, ornaments and jazz articulations | M09 | Not written |
| 26 | SPEC-063 | Dynamics, expression maps and per-note expression | M09 | Not written |
| 26a | SPEC-064 | Third-party instrument integration and articulation mapping (owner-requested; Draft v0.1 written 30 Dec 2026) *(OD-933)*; *(OD-936)* v0.2: downloadable profiles, decisions applied | M09 (engine and profiles), M10 (delivery), M11 (plug-ins); its data-model and format items before M03 (ED-02, ED-04, ED-05, ED-08, ED-09, ED-12) | Draft v0.3 |
| 27 | SPEC-070 | Audio engine and real-time rules | M10 (parallel track); its [FS] part first (first-sound slice) | **Draft v0.1 (31 Dec 2026); review needed** |
| 28 | SPEC-071 | Built-in sampler and sound set | M10 | Not written |
| 29 | SPEC-072 | MIDI device I/O | M10 | Not written |
| 30 | SPEC-073 | Audio export and stems | M10 | Not written |
| 30a | SPEC-076 | Built-in effects (added by R2) | M10 | Not written |
| 30b | SPEC-077 | Mixer routing and feedback prevention (owner-requested; Draft v0.1 written 30 Dec 2026) *(OD-937)* | M10 (engine graph), M11 (sidechains, plug-in buses), M12 and M14 (interface, refined in SPEC-090, SPEC-105, SPEC-098); its model and format items before M03 (ED-18 to ED-20; SPEC-001 v0.6 §5.15.13, SPEC-010 §5.3.8) | Draft v0.2 |
| 31 | SPEC-036 | Curves and spanners | M07 | Not written |
| 32 | SPEC-037 | Markings and text placement | M07 | Not written |
| 33 | SPEC-038 | Joint layout system | M07 | Not written |
| 34 | SPEC-039 | Lyrics, chord symbols and fretboards | M07 | Not written |
| 35 | SPEC-041 | Tablature, percussion and slash notation | M07 | Not written |
| 36 | SPEC-074 | VST3 hosting | M11 | Not written |
| 37 | SPEC-075 | Plug-in host process | M11 | Not written |
| 38 | SPEC-080 | Layouts and parts | M08 | Not written |
| 39 | SPEC-081 | House styles, page formats and frames *(OD-942: with imported title pages; storage already in SPEC-010 §5.13.5)* | M08 (storage M03) | Not written |
| 40 | SPEC-084 | Apply Part Layout and part preparation | M08 | Not written |
| 41 | SPEC-085 | Page-turn optimisation | M08 | Not written |
| 42 | SPEC-090 | Application architecture and command system (**after DN-01**) | M12 | Not written |
| 43 | SPEC-091 | Score canvas and views | M12 | Not written |
| 43a | SPEC-052 | Printing and print preview (added by R2) | M12 | Not written |
| 43b | SPEC-105 | Workspaces and customisation (added by R2) | M12 | Not written |
| 44 | SPEC-902 | Accessibility | M12 | Not written |
| 45 | SPEC-903 | Localisation | M12 | Not written |
| 46 | SPEC-120 | Installers and packaging | M12 | Not written |
| 47 | SPEC-123 | Crash reporting and diagnostics | M12 | Not written |
| 48 | SPEC-125 | Release process and notices | M12 | Not written |
| 49 | SPEC-092 | Workflow profiles and shortcuts | M13 | Not written |
| 50 | SPEC-093 | Note input | M13 | Not written |
| 51 | SPEC-094 | Palettes and properties | M13 | Not written |
| 52 | SPEC-096 | Selection and Find and Select UI | M13 | Not written |
| 53 | SPEC-143 | Proofreading | M13 | Not written |
| 54 | SPEC-097 | Timeline and markers | M14 | Not written |
| 55 | SPEC-098 | Transport, mixer and playback UI | M14 | Not written |
| 56 | ~~SPEC-064~~ SPEC-066 | Tempo recording (renumbered, OD-933; *(OD-936)* confirmed by the coordinator) | M14 | Not written |
| 57 | SPEC-095 | Projects and library UI | M15 | Not written |
| 58 | SPEC-099 | Templates and house-style content | M15 | Not written |
| 59 | SPEC-053 | Video export | M15 | Not written |
| 60 | SPEC-054 | Librarian export | M15 | Not written |
| 61 | SPEC-104 | Publishing (YouTube) | M15 | Not written |
| 62 | SPEC-082 | Condensing behaviour | M16 | Not written |
| 63 | SPEC-083 | Condensing editing and UI | M16 | Not written |
| 64 | SPEC-140 | Chord identification | M17 | Not written |
| 65 | SPEC-144 | Arranging utilities | M17 | Not written |
| 66 | SPEC-142 | Big Band Harmony | M18 | Not written |
| 67 | SPEC-100 | Learning Center and help | M19 | Not written |
| 68 | SPEC-101 | Report a Bug | M19 | Not written |
| 69 | SPEC-102 | Onboarding | M19 | Not written |
| 70 | SPEC-110 | Scripting API and sandbox | M19 | Not written |
| 71 | SPEC-904 | Security | M19 | Not written |
| 72 | SPEC-121 | Updater | M20 | Not written |
| 73 | SPEC-122 | Licensing and activation (after DN-08) | M20 | Not written |
| 74 | SPEC-124 | Telemetry and privacy | M20 | Not written |
| 75 | SPEC-905 | Platform parity checklist | M21 | Not written |
| 76 | SPEC-065 | Audio tracks (added by R2) | M23 | Not written |
| 77 | SPEC-015 | MNX (added by R2) | M23 | Not written |
| 78 | SPEC-016 | Optical music recognition (added by R2) | M23 | Not written |
| opt | SPEC-014 | MuseScore-format black-box study (only if DN-04 ≠ a) | MX-01 | Not written |

**Notes:**
- SPEC-082 (condensing) may be drafted early, because the screened requirements are detailed and the owner approved the behaviour on 18 Nov. Its model hooks must be in SPEC-001 anyway.
- SPEC-142 (BBH) likewise can be drafted early for review, though it is implemented in M18.

## 4. Dependency graph

```mermaid
flowchart LR
  DN01{{DN-01 UI toolkit}}
  M01[M01 Score model + core] --> M02[M02 Editing engine]
  M01 --> M05[M05 Fonts, text, rendering]
  M01 --> M10[M10 Audio engine + export]
  M02 --> M03[M03 Persistence + recovery]
  M02 --> M04[M04 MusicXML + MIDI]
  M02 --> M09[M09 Playback interpretation]
  M02 --> M06[M06 Engraving core]
  M05 --> M06
  M04 -. corpus .-> M06
  M06 --> M07[M07 Engraving complete + joint layout]
  M07 --> M08[M08 Presentation + parts]
  M10 --> M11[M11 VST3 hosting]
  M09 --> M10
  DN01 --> M12[M12 App shell + distribution basics]
  M03 --> M12
  M04 --> M12
  M05 --> M12
  M06 --> M12
  M12 --> M13[M13 Editing UI]
  M07 --> M13
  M08 --> M13
  M13 --> M14[M14 Playback UI + timeline]
  M09 --> M14
  M11 --> M14
  M13 --> M15[M15 Projects, templates, export UI, video]
  M08 --> M15
  M10 --> M15
  M08 --> M16[M16 Live condensing]
  M13 --> M16
  M13 --> M17[M17 Chord id + arranging tools]
  M09 --> M17
  M17 --> M18[M18 Big Band Harmony]
  M14 --> M18
  M14 --> M19[M19 Profiles, Learning Center, Report a Bug, scripting]
  M15 --> M19
  M16 --> M19
  M18 --> M19
  M12 --> M20[M20 Commercial infrastructure]
  M19 --> M21[M21 Performance + platform certification]
  M20 --> M21
  M21 --> M22[M22 Release candidate]
  M04 --> MX01[MX-01 optional mscz import, DN-04]
  M22 --> M23[M23 Extensions after 1.0, owner-scheduled]
```

(The M09 → M10 edge means score playback integration; M10's device and engine work can start right after M01.)

## 5. Critical path
**Longest chain (corrected in v0.2, R2 M-1):** M01 → M02 → M06 → M07 → M08 → M13 → **M14 → M18** → M19 → M21 → M22.

v0.1 named M13 → M16 → M19. But M19 also waits for M18, and M18 waits for M14 (preview playback) and M17. After M13, the chain M14 (L) → M18 (L) is longer than M16 (L) alone, and longer than M17 (M) → M18 (L). So the playback interface and Big Band Harmony are on the critical path; live condensing (M16) has about one L of slack.

That chain is L + L + XL + XL + L + XL + L + L + L + M + M: 6 × L (2–3 months) + 3 × XL (3–5 months) + 2 × M (1–2 months) = **about 23–37 months, roughly 2 to 3 years** of calendar time `[confirm]` after recalibration at M02. (v0.1's "2½–3½ years" didn't match its own size estimates.) Two side conditions keep it this short: the application shell M12 (XL) must run beside M07 and M08, which needs DN-01 by the end of M06; and the playback track M09 → M10 → M11 must finish before M13 ends, because M14 needs it. M05 feeds M06 in parallel and is not on the path if it starts with M02.

**Risks to the critical path:**
1. **DN-01 late.** M12 needs it once M06 is done. If DN-01 is undecided at that point, the application track becomes critical.
2. **Engraving quality iterations** (M06, M07): the owner's visual judgement may require extra rounds. Mitigation: owner PDF checks at every engraving milestone, not only at the end.
3. **Condensing approval (M16)** is an explicit owner gate. It has slack, but repeated approval rounds can use it up.
4. **BBH (M18)** is on the critical path. It depends on the owner's listening tests and DN-11. Mitigation: draft SPEC-142 early (§3 notes) and prototype the rules headlessly (they need only M02 and M17's chord reading) so the listening rounds start before M14 is finished.
5. **Playback UI (M14)** is on the critical path and needs M11 (VST3). Mitigation: start M09–M11 early, in parallel with M05–M08.
6. **Release blockers outside engineering:** DN-08 (provider), DN-09 (certificates), the installer-tool decision (ARCH Q19), the legal items (LR-01, LR-09, LR-12).

**Parallel tracks** that keep the path short:
- rendering (M05);
- playback and audio (M09 → M10 → M11);
- interchange (M04);
- persistence (M03);
- commercial (M20, from M12 onwards).

## 6. How the owner can follow progress before the application exists
| After | The owner receives | The owner checks |
|---|---|---|
| M01–M02 | a plain-language description of what the new score model can hold, with musical examples | nothing they use is missing |
| M04 | import reports for their own charts (from MusicXML exported by current Jubelle) | the differences listed are acceptable or flagged |
| M05 | symbol sheets per music font | symbols look right (BUG "squished"); default font choice (DN-07) |
| M06–M08 | PDFs of their charts and of public-domain works, score and parts | engraving quality against the FB §S standards; the Big Band layout |
| M09–M11 | audio files of their charts, swing A/B renders | swing and playback quality by ear |
| M12 onward | installable test builds | hands-on checklists |

## 7. Inventory traceability (feature brief and other inputs → milestones)
| Input section | Milestone(s) |
|---|---|
| FB A Templates and formats | M08 (formats, house styles), M15 (template set) |
| FB B Fonts | M05, M07 (looks), M15 (font picker) |
| FB C Swing and jazz | M09, M14 |
| FB D Sounds and levels | M10, M11 |
| FB E Plug-ins | M11, M14 (page), M19 (scripting) |
| FB F Repeats, linked passages, courtesy accidentals | M02, M06, M09, M13 |
| FB G Projects | M03, M04, M15 |
| FB H Interface | M12 |
| FB I Updates, crashes | M12 (local crash), M20 |
| FB J Export | M05, M10, M15 |
| FB K Music preparation | M08, M17 |
| FB L Learning Center | M19 |
| FB M Performance | M01–M21 budgets; M21 certification |
| FB N Bugs (1 Dec) | swing M09; symbols M05; template M15; Report a Bug M19 |
| FB O Report a Bug | M19 (M12 diagnostics) |
| FB P Workflow profiles | M13 (Jubelle), M19 (the others) |
| FB Q Find and Select, Proofread, Timeline, Record tempo, Page turns | M02, M08, M13, M14 |
| FB R Requirement mapping (several) | M08, M09, M10, M14, M15, M16, M17 |
| FB S Engraving standards | M06, M07, M08, M13 (proofread) |
| FB T Menus and Properties | M12, M13 |
| FB U Standing rules | all (process) |
| FB V, W Phase 6 | M02, M07, M08, M13, M14 |
| FB X Templates, fonts, falls, gain | M05, M09, M10, M15 |
| FB Y Refinement (branding, swing, updates, crash) | M09, M12, M13, M20 |
| FB Z Apply Part Layout, alignment, articulation levels | M08, M09, M13, M14 |
| FB AA Joint layout | M07 |
| FB AB Phase 5 playback | M08, M09, M14 |
| FB AC Libraries | M10, M11 |
| FB AD Observations | M10, M13, M17 |
| FB AE RC1, RB3, RB2 (later screening) | M07, M09, M11, M12, M14, M15, M20, M21; details in §7b (added by R2b) |
| FB AF Projects, New Score, chord identification, courtesy | M03, M06, M07, M12, M15, M17; §7b |
| FB AG Linked passages, courtesy rules, condensed copy | M02, M06, M13, M16; §7b |
| FB AH Phase 5 behaviour decisions | M09, M14; §7b |
| FB AI CP1 acceptance expectations | BENCHMARKS-AND-TESTING §5; M03, M04, M06, M12; §7b |
| FB AJ Templates, plug-ins page, falls | M09, M12, M14, M15; §7b |
| FB AK Web version (intent only) | ARCH-R-02, ARCH-R-64 (M01); no browser milestone (research only) |
| FB AL Testing register | M07, M08, M14, M15, M17, M21; §8 item 13; §7b |
| REQ: timeline, linked passages, projects, New Score, video, stems, repeats, swing, chord identification, courtesy accidentals, condensing, engraving controls, Windows and macOS | M14, M02/M13, M03/M15, M15, M15, M10, M09/M14, M09, M17, M06/M13, M16, M07, all |
| Condensing requirements | M16 (data in M01) |
| Big Band Harmony requirements | M18 (chord identification M17, data M01) |
| BR §5 Big Band template (5 saxes, 4 trumpets, 4 trombones incl. bass, rhythm, 11×17 landscape) | M15 |
| BR §6 FDK remediation | legacy; not in Jubelle Next. ARCH-R-45 prevents a recurrence |

## 7a. Inventory IDs → milestones (added in v0.2 by review R2)
Based on `FEATURE_INVENTORY.md` Draft 1 (771 items). This table maps each area's groups; the complete item-by-item mapping, regenerated by script by R2b so that no ID is missing (772 IDs including the retired FIL-002), is in `reviews/ARCHITECTURE-review-R2.md`, Appendix A. Where Appendix A is more specific than a group row here (for example FIL-027 Recent files in M12, the templates in M15), Appendix A governs. ENG-103 (M15) and APP-115 (M20) are placed in the milestone column of their group rows. The range PLY-036 to PLY-053 includes the unused numbers PLY-046 and PLY-049. "Rule" means a process or design constraint verified at every milestone, not a feature built once. Where an engine and a UI milestone are both given, the first builds the behaviour headlessly and the second gives it a user interface.

| Area | Group (inventory IDs) | Milestone(s) |
|---|---|---|
| NOT | model and editing core: NOT-082, NOT-083, NOT-057; rhythm, voices, ties, tuplets, measures, transposition, respelling, regrouping (NOT-003 to NOT-006, NOT-012, NOT-021, NOT-028, NOT-047, NOT-050, NOT-056, NOT-062, NOT-065) | M01, M02 → UI M13 |
| NOT | display of notes, rhythm, clefs, keys, meters, beams, cross-staff, grace notes, multimeasure rests, courtesy accidentals (NOT-004 to NOT-011, NOT-020, NOT-023, NOT-029, NOT-036, NOT-042, NOT-058 to NOT-061, NOT-084, NOT-051 display) | M06 (UI M13) |
| NOT | markings, text, lyrics, chord symbols, jazz articulations, ornaments, lines, guitar and drums, contemporary and special notation (NOT-008, NOT-013, NOT-015 to NOT-019, NOT-022, NOT-024 to NOT-026, NOT-037 to NOT-041, NOT-043 to NOT-046, NOT-052 to NOT-055, NOT-066, NOT-073, NOT-081, NOT-085) | M07 (playback M09; UI M13) |
| NOT | palettes, Find and Select, note-input interface (NOT-002, NOT-027, NOT-049, NOT-067 to NOT-070, NOT-072, NOT-086) | M02 engine, M13 UI |
| NOT | realise chord symbols, explode/implode, slashes, unroll repeats (NOT-048, NOT-079, NOT-080, NOT-044) | M02 / M17 |
| NOT | tacet indications (NOT-076) | M08 |
| ENG | fonts, SMuFL, glyph sizes, PDF/SVG/PNG (ENG-001, ENG-015, ENG-016, ENG-037, ENG-078 to ENG-081, ENG-102, ENG-104 to ENG-106, ENG-111, ENG-113, ENG-114) | M05 (font picker ENG-080, ENG-103: M15) |
| ENG | engraving core, spacing, system and page layout (ENG-002 to ENG-004, ENG-006, ENG-021, ENG-024 to ENG-028, ENG-030, ENG-041, ENG-057, ENG-083 to ENG-085, ENG-091, ENG-112) | M06 |
| ENG | markings placement, joint layout system, presets, text styles, lyrics spacing (ENG-005, ENG-007 to ENG-010, ENG-022, ENG-023, ENG-032 to ENG-034, ENG-042 to ENG-057, ENG-086 to ENG-090, ENG-109) | M07 (style UI M13) |
| ENG | parts, page formats, house styles, Apply Part Layout, alignment, page turns, part preparation, flows, dividers (ENG-011 to ENG-014, ENG-020, ENG-029, ENG-031, ENG-035, ENG-036, ENG-058 to ENG-077, ENG-082, ENG-092 to ENG-101, ENG-107) | M08 (UIs M13) |
| ENG, FIL | *(OD-942)* imported title pages (ENG-115 to ENG-122, FIL-054 to FIL-056) | M08; storage, limits and reading rules M03 (FIL-054, FIL-055, ENG-122); FIL-056 also M04; import interface M13, M15 |
| ENG | printing and print preview (ENG-038) | M12 (options M15) |
| PLY | interpretation: swing, tempo, repeats, articulations, jazz articulations, glissandos, dynamics, ornaments, tuning, humanisation (PLY-001, PLY-011 to PLY-017, PLY-022 to PLY-024, PLY-032 to PLY-034, PLY-036 to PLY-053 interpretation items, PLY-059, PLY-060, PLY-064 to PLY-069, PLY-079 to PLY-093, PLY-123 to PLY-129, PLY-139, PLY-143) | M09 (UI M13/M14) |
| PLY | audio engine, sounds, levels, SoundFont/SFZ, MIDI I/O, effects, export, stems (PLY-002 to PLY-006, PLY-009, PLY-010, PLY-020, PLY-021, PLY-025, PLY-028, PLY-030, PLY-031, PLY-035, PLY-052, PLY-053, PLY-055, PLY-061 to PLY-063, PLY-074 to PLY-077, PLY-114, PLY-120, PLY-121, PLY-137, PLY-138) | M10 (UI M14/M15) |
| PLY | VST3 and plug-ins (PLY-008, PLY-054, PLY-094 to PLY-100, PLY-118, PLY-119, PLY-122, PLY-145, PLY-146) | M11 (UI M14) |
| PLY | *(OD-933)* third-party instrument integration and articulation mapping (PLY-147 to PLY-177; with PLY-022, PLY-098, PLY-122): engine and profiles PLY-147, PLY-148, PLY-150 to PLY-156, PLY-159, PLY-161, PLY-162, PLY-164, PLY-165, PLY-173, PLY-174, PLY-176; delivery and graph PLY-158, PLY-160, PLY-163, PLY-168; plug-ins PLY-149, PLY-157, PLY-166, PLY-167, PLY-169 to PLY-172, PLY-175; release rule PLY-177; *(OD-936)* downloadable profiles PLY-178 | M09; M10; M11 (UI M13/M14); PLY-167's saving M03; PLY-177 M22; *(OD-936)* PLY-178 M09 (engine), M11, UI M14, licensing review M22 |
| PLY | transport, mixer, record tempo, timeline lane (PLY-026, PLY-027, PLY-029, PLY-057, PLY-070, PLY-072, PLY-073, PLY-130 to PLY-133, PLY-135, PLY-140, PLY-141) | M13 / M14 |
| PLY | video export (PLY-019, PLY-101 to PLY-113) | M15 |
| PLY | later: CLAP, AU (PLY-115, PLY-116) | M21 if prioritised, else M23 |
| PLY | later: LV2, other formats, MIDI 2.0, follow me, audio tracks (PLY-007, PLY-018, PLY-071, PLY-117, PLY-134, PLY-144); camera conducting excluded by rule (PLY-136) | M23 |
| FIL | save, autosave, recovery, backups, format, versioning, integrity, cross-platform (FIL-003, FIL-014 to FIL-017, FIL-024, FIL-026, FIL-037, FIL-049) | M03 |
| FIL | MusicXML, MIDI, Noteflight, import reports, corpus (FIL-005 to FIL-008, FIL-018, FIL-022, FIL-028, FIL-030, FIL-048, FIL-052, FIL-053) | M04 (MIDI export from performance: M09) |
| FIL | audio formats and export quality (FIL-001, FIL-010 to FIL-013, FIL-019, FIL-036, FIL-042 to FIL-047) | M10 (dialogs M15) |
| FIL | export dialogs, batch, librarian, YouTube, recent, version history, score info (FIL-009, FIL-020, FIL-025, FIL-027, FIL-029, FIL-034, FIL-038 to FIL-041) | M08, M12, M15 |
| FIL | base-program format (FIL-004, FIL-032, FIL-033) | MX-01 (DN-04; until then MusicXML) |
| FIL | MNX, OMR (FIL-021, FIL-023) | M23 |
| FIL | FIL-002 (retired in the inventory: merged into APP-016) | via APP-016, M15 |
| APP | shell, menus, toolbars, canvas, preferences, themes, windows, status bar, workspaces, accessibility, localisation, branding, coexistence (APP-002 to APP-005, APP-008, APP-010, APP-011, APP-013, APP-019, APP-020, APP-028 to APP-030, APP-036, APP-038 to APP-043, APP-062 to APP-065, APP-109, APP-137 to APP-141, APP-149, APP-150) | M12 |
| APP | palettes, properties, note-entry interface, proofread, customisation (APP-006, APP-007, APP-026, APP-027, APP-037, APP-049, APP-050, APP-106, APP-107, APP-142, APP-143, APP-145, APP-154, APP-155) | M13 |
| APP | transport, timeline, plug-ins page (APP-009, APP-024, APP-061, APP-083 to APP-090, APP-108, APP-144) | M14 |
| APP | projects, New Score, templates, Big Band template, import/export interface, dialog memory (APP-012, APP-014 to APP-018, APP-025, APP-035, APP-048, APP-052 to APP-059, APP-091 to APP-105, APP-116 to APP-129) | M03 engine, M15 UI |
| APP | Learning Center, help, Report a Bug, scripting, tips, samples, consistency pass (APP-001, APP-021 to APP-023, APP-044 to APP-046, APP-067, APP-111 to APP-114, APP-130 to APP-136) | M19 (diagnostics M12; online sending APP-115: M20) |
| APP | performance (APP-031 to APP-033, APP-051, APP-110, APP-146 to APP-148, APP-151 to APP-153) | budgets from M01; certified M21 |
| APP | rules (APP-047, APP-157); web version research only (APP-034) | Rule; ARCH §1.2 non-goal |
| WFP | profile infrastructure and the Jubelle profile (WFP-001, WFP-002, WFP-009, WFP-011 to WFP-013) | M13 |
| WFP | other profiles, user profiles, first run, sharing, names (WFP-003 to WFP-008, WFP-010, WFP-014 to WFP-016) | M19 |
| ARR | linked passages (NOT-030, ARR-059 to ARR-067) | M02 engine, M13 UI |
| ARR | chord identification and arranging checks (NOT-014, ARR-055 to ARR-058, ARR-070 to ARR-072) | M17 |
| ARR | Big Band Harmony (NOT-001, NOT-031 to NOT-035, ARR-001 to ARR-054, ARR-069, ARR-073, ARR-081) | M18 |
| ARR | later candidates and other ensembles (ARR-074 to ARR-080) | M23 |
| CND | condensed copy (CND-001 to CND-003): superseded by live condensing; condensing data (CND-006, CND-044, CND-056) | M01 data; M16 |
| CND | live condensing (ENG-017 to ENG-019, CND-004 to CND-065, CND-069, CND-071) | M16 |
| CND | later (CND-066 to CND-068) | M23 |
| COM | installers, notices, crash capture, diagnostics, uninstaller (COM-001 to COM-003, COM-008, COM-011, COM-023, COM-024, COM-030 to COM-033, COM-035, COM-036, COM-038, COM-049) | M12 |
| COM | updater, licensing, signing, telemetry, EULA, privacy, report sending (COM-004 to COM-007, COM-016 to COM-022, COM-025 to COM-029, COM-034, COM-037, COM-046) | M20 |
| COM | documentation and onboarding (COM-009, COM-010) | M19 (final pass M22) |
| COM | provenance, register, similarity scan (COM-013, COM-015, COM-047, COM-048) | M01 and every milestone gate |
| COM | process rules (COM-012, COM-014, COM-039 to COM-045, COM-050, COM-051) | Rule (release rules: M22) |
| BUG | swing BUG-001, BUG-011 to BUG-013, BUG-029 → M09; symbols BUG-002, BUG-008 → M05; swing marking BUG-014 → M07; swing dialog BUG-015 → M14; template BUG-003, BUG-007 → M15; Report a Bug BUG-004 → M19; audio export BUG-006, BUG-022 to BUG-028 → M10; video and export dialogs BUG-016 to BUG-021, BUG-031 → M15; glides BUG-030, sound engines BUG-037 → M11; edit cost BUG-032 → M21; condensing BUG-033, BUG-034 → M16; linked-passage text BUG-035 → M13; wording and theme BUG-036 → M19; realistic big band BUG-038 → M10/M11 | as listed |
| BUG | BUG-005 (FDK AAC, legacy) | legacy remediation; prevented by ARCH-R-45 |
| BUG | BUG-009, BUG-010 (documents not yet screened) | screening task before M02 (§1 item 6), then assigned |

## 7b. Feature-brief sections §AE–§AL (added in v0.3 by review R2b)
These sections were screened into the brief after `FEATURE_INVENTORY.md` Draft 1 and after this roadmap's first draft, so the inventory has no IDs for them and §7a could not map them. Until the inventory's next draft gives them IDs (coordinator task), their requirements are placed here. Where an inventory ID already covers the requirement it is named; "new" means no ID covers it yet.

| FB | Requirement (short) | Inventory ID | Milestone |
|---|---|---|---|
| AE (RC1) | video sound sample-aligned with the WAV export (encoder priming compensated); pages at least 96% white; no cursor | PLY-101, PLY-102, PLY-110 | M15 (ARCH §5.4) |
| AE (RC1) | installs beside other notation programs and uninstalls cleanly, verified with negative controls | APP-064, COM-024 | M12 |
| AE (RC1, RB2) | damaged files and altered checksum lists refused; the updater holds the release public key (checked by unpacking the installer) and only the product's own release addresses (checked automatically) | COM-004, COM-025 | M20 (exit criteria) |
| AE (RC1) | an in-app updater on macOS as well | COM-004 | M20 |
| AE (RC1) | one note on a 39-staff score in under 100 ms | APP-031 | ARCH §9.2 sets a stricter budget; certified M21 |
| AE (RC1) | Testing releases offered only when switched on | COM-020 | M20 |
| AE (RB3) | the owner-approved redesign (Home with tabs, rounded controls, purple accents, Properties cards, dark-theme desk); the light theme stays readable | APP-062, APP-136 | M12 (review M19) |
| AE (RB3) | a status-bar line naming the sound source that plays the score, with details on hover | new | M14 |
| AE (RB3) | linked passages: the "own" dot on screen only; Re-sync; "All linked passages…" | ARR-062, ARR-065 | M13 |
| AE (RB3) | VST3 windows: a Preset list and "Open preset file…"; the choice saved with the score | PLY-054 | M11 (UI M14) |
| AE (RB2) | "Jazz handwritten look" and "Standard engraved look" are each one undo step and never change notes | ENG-033 | M07 |
| AE (RB2) | a crash report is offered only after an abnormal exit | COM-030 | M12 |
| AF | Projects page: Recent (10, by real save time); categories with counts, create, rename, delete, reorder; tags with All/Any filters; several categories per score; square cards and the card-image editor; Rename options | FIL-027, APP-052, APP-055, APP-058, APP-092 | M03 engine; M12 (Recent); M15 UI; ARCH Q20 |
| AF | Home: Projects, Plug-ins, Template Library, Learning Center, Settings; no account features | APP-062 | M12, M15 |
| AF | New Score Project row (composition name, category with "New category…", "Will be saved in…", suggested templates; a failed creation removes the empty folder) | APP-035, APP-056 | M03 engine, M15 UI |
| AF, AG | courtesy accidentals: off by default, "also in other octaves", 1–4 bars, other staves of the instrument, parentheses (display only); later rule types | NOT-058, NOT-059 | M06 (UI M13) |
| AF, AL | Identify chords: one symbol per beat above the top staff, never replaces an existing symbol, one undo step, unusual clusters not named; selection or whole score; Roman numerals; highlighting | NOT-014, ARR-055 to ARR-058 | M17 |
| AF | engraving presets as plain style files in the user's Styles folder | ENG-023 | M07 (UI M13) |
| AF, AI | accented (non-ASCII) file names; save over an existing file; export and re-import | FIL-014, FIL-037 | M03 (tests), M04 |
| AG, AL | linked passages: linking changes nothing at first; options changeable later; unlinking rules; tuplet or grace-note rhythm changes refused with a message; the legacy limits (voice 1 only, full score only) lifted where feasible; in a part, the dialog explains that links are made in the full score; "Show" highlights the linked bars | ARR-059 to ARR-067 | M02 engine (SPEC-141), M13 UI |
| AG | condensed-copy behaviour (superseded by live condensing, CR) and the 48-bar four-trumpet "no note lost" case | CND-001 to CND-003, CND-059 | M16 |
| AH | overlapping articulation-playback passages: the later-starting passage wins, per articulation | PLY-041, PLY-045 | M09 |
| AH | two articulations on one note: the rule is decided afresh in SPEC-062 and asked of the owner (the legacy rule is not adopted) | PLY-013 | M09 `[owner]` |
| AH | Repeats… in the top-level Playback menu; "Play this repeat" in Properties and in the dialog | PLY-051, PLY-067, PLY-068 | M14 |
| AI | the owner's kind of test (open, edit, save, reopen; save over; export and re-import; a separate data folder; coexistence); switching every courtesy option off restores the exact look | COM-043 | BENCHMARKS-AND-TESTING §5; M03, M04, M06, M12 |
| AJ | Chamber Piano Trio and String Trio at 9×12; parts never inherit the full score's page or spacing; the Big Band order with Bass Trombone; open questions T6 | APP-016, APP-096, ENG-096 | M15 (house styles M08) |
| AJ | no first-launch setup and no third-party sound-service warnings at start | APP-065 | M12 |
| AJ | falls: no snap back, a fade, a smooth pitch path; doits, scoops and glissandos smooth too | PLY-038, PLY-064 | M09 |
| AK | a later browser companion: the core builds without the GUI toolkit and without threads; file and audio-output abstractions; PDF download instead of printing; no native plug-ins | APP-034 | ARCH-R-02, ARCH-R-64 (M01); the companion itself is research only |
| AL | test register: live tempo (steady, rit., accel., rubato, re-record, storage conditions), page turns, magnetic layout, video, large scores and long sessions | PLY-129 to PLY-133, ENG-074 to ENG-077, ENG-053, PLY-111, APP-032 | M14, M08, M07, M15, M21 |
| AL | the order of the owner's earlier process | — | §8 item 13 `[confirm]` |
| AL | the owner's checklist format (where to find it, what to do, what to see, what would be wrong, pass/fail, notes; critical items first; dependencies marked) | COM-043 | BENCHMARKS-AND-TESTING §5 (updated by R2b) |
| AL | MIDI pedal input for live tempo (later) | PLY-009 | M14 (with PLY-135) |
| AL | the YouTube connection needs the owner's approval; Learning Center content in the final phase | FIL-038, FIL-039, APP-022 | M15 (ARCH Q14), M19 |

## 8. Contradictions and tensions found in the inputs (for the owner and coordinator)
1. **Audio export defaults:** 17 Nov (24-bit, 48 kHz) and 18 Nov (44.1 kHz; WAV 32-bit float; FLAC 16-bit; MP3 128 kbps) conflict. This was already flagged `[confirm]` in FB §J.
2. **Magnetic layout default:** FB §AA (G3, approved) says "on for new scores, off for existing scores". FB §W (Phase 6 plan) says each behaviour is "off by default at first". `[owner]`
3. **Condensing:** CR goal 1 says condensing "happens automatically", while the options table says enabled is **off** by default for the full score (an earlier decision). Not strictly contradictory (automatic once on), but the default needs reconfirming for Jubelle Next. `[owner]`
4. **"MuseScore-style" profile = "the base program's menu layout and default shortcuts"** (FB §P) is in tension with BR §12 ("do not copy the existing MuseScore-based interface") and LR-08. The architecture limits profiles to behaviour (shortcuts, command placement), with no copied wording or design. Whether reproducing a whole menu arrangement is acceptable needs legal review. `[owner]`, DN-10.
5. **MP3 via platform encoders (D-17):** macOS AudioToolbox is believed to have no MP3 encoder `[confirm]`, so the decision may not deliver MP3 on macOS (ARCH Q4).
6. **Video encoder:** FB §R (RPM G9) says "native, with a bundled encoder", while D-20 holds FFmpeg pending owner approval. ARCH recommends platform encoders, which still meets "no external application required" (REQ).
7. **Crash and bug report submission** "through the browser to a private repository" (D7) can't work for customers of a commercial product (ARCH Q5).
8. **REQ texts that assume the MuseScore base** ("integrated into the existing MuseScore application", "retain MuseScore's New Score dialog", the `.mscz` main file in the project example) are superseded by BR (independent application) and D-006. The architecture keeps the *functional* requirement (a familiar New Score flow, a single main score file) and replaces the base-program specifics.
9. **Startup time:** the owner accepts a longer launch (FB §M), while the professional baseline item APP-051 asks for start-up targets. The ARCH sets a modest ≤ 3 s budget. `[confirm]`
10. **Default music font:** current Jubelle defaults to Leland (FB §B), while DN-07's provisional default is Bravura. The decision is pending; not a conflict yet.
11. **`FEATURE_INVENTORY.md` is referenced as the final scope** (placeholder ROADMAP; README) but did not exist when this roadmap was written. Only the draft 0 existed, which predates the screened inputs. Milestone mapping is therefore by area and FB section; IDs are to be filled in by A1b or the coordinator.
12. **Basie swing values:** FB §R lists research-based numbers "as the owner received them", while FB §Y and §AB say no Basie numbers are settled. SPEC-061 must treat them as research input only.
13. *(added by R2)* **Order of work:** FB §AL records the owner's earlier process for current Jubelle (feature-complete first, then stabilisation, then macOS, condensing revisited last). REQ §10 ("test both platforms throughout development") and BR §7 (independently testable milestones) point the other way for Jubelle Next. This roadmap builds both platforms at every milestone and keeps condensing late (M16). `[confirm]` with the owner.
14. *(added by R2)* **Line-breaking stability vs optimum:** "only affected systems move" (ENG-051) can conflict with total-fit line breaking. ARCH Q18 `[owner]`.
15. *(added by R2)* **Projects in several categories** (FB §AF) vs one physical folder per project in one category folder (REQ "Project Organization"). ARCH Q20 `[owner]`.

(Item 11 is resolved: `FEATURE_INVENTORY.md` Draft 1 exists, and §7a maps it.)

## 9. Change log
| Version | Date | Author | Change |
|---|---|---|---|
| 0 | 1 Dec 2026 | coordinator | placeholder |
| 0.1 | 1 Dec 2026 | session A2 (ENV-A) | full milestone plan, SPEC schedule, dependency graph, critical path |
| 0.2 | 1 Dec 2026 | review session R2 (fresh agent) | from `reviews/ARCHITECTURE-review-R2.md`: critical path and duration corrected (M-1); minimal `present` and the settings resolver moved from M08 to M06 (M-2); unassigned inventory items placed in M06–M19 and the new M23 "Extensions after 1.0" (M-3); printing, workspaces, effects, tuning, audio tracks scheduled (M-4, M-5); provenance and similarity-scan work in M01 and the milestone gates (M-6); §7a inventory-ID mapping; D-009 SPEC numbering; new SPECs 052, 065, 076, 105, 906, 015, 016; M12 depends on M04, M17 on M09; screening task before M02; contradictions 13–15 |
| 0.3 | 4 Dec 2026 | review session R2b (fresh agent, completing R2) | R2's v0.2 edits verified (all present and consistent); status set to "Reviewed (agent)" (no Blocker). R2b M-11: FB §AE–§AL traced (§7 rows, new §7b) because the inventory predates them; status-bar sound-source line (M14) and the updater packaging check (M20) added. Minor: §0 and M23 wording on professional-baseline items (m-27); M06's dependency on M04 clarified as exit-only (m-28); ARR-072's Timeline lane moved to M18 (m-29); non-aligned polymeter conditionally in M23 (m-30); SPEC-001 status in M01 (m-31); §7a note on Appendix A, ENG-103, APP-115 and unused numbers. |
| 0.3 + OD-933 | 30 Dec 2026 | session A-ARTMAP-001 (fresh specification agent, ENV-A) | Owner-requested instrument integration and articulation mapping (OD-933, OD-934): M09, M10, M11 and M14 scope, SPEC lists, exit criteria and owner checks; M03 note on the format items needed first; SPEC-064 added to §3 (order 26a); tempo recording renumbered SPEC-066 (`[coordinator]` confirm); §7a row. No milestone reordered. Every change marked *(OD-933)*. Status unchanged. |
| 0.3 + OD-936 | 30 Dec 2026 | session A-ARTMAP-002 (fresh specification agent, ENV-A) | Owner decisions OD-936: M03 note (SPEC-001 v0.6 and SPEC-010 v0.7 written; small M01 addition task before the format writer); M09 and M11 scope for downloadable profiles (SPEC-064 §5.26); M14 automation scope decided and the downloadable-profile interface; M22 licensing review of downloadable profiles; SPEC-064 v0.2 in the order table; SPEC-066 confirmed; §7a PLY-178. Marked `(OD-936)`. |
| 0.3 + OD-937 | 30 Dec 2026 | session A-FBG-001 (fresh specification agent, ENV-A) | Owner requirement OD-937 (mixer feedback prevention): M03 note (SPEC-001 v0.6 §5.15.13 and SPEC-010 §5.3.8 before the format writer; M02 unaffected); M10, M11, M12 and M14 scope, SPEC lists and exit criteria; M14 owner checks; SPEC-077 in §3 (order 30b). No milestone reordered, no size changed. Marked *(OD-937)*. Status unchanged. |
| 0.3 + OD-942 | 30 Dec 2026 | session A-TITLE-001 (fresh specification agent, ENV-A) | Owner request OD-942 (imported title page): M08 scope, SPEC list, dependencies, exit criteria and an owner check; M03 note (SPEC-010 §5.13.5 storage before the format writer; T-66 to T-68); §3 SPEC-081 row; §7a row. No milestone reordered, no size changed. Marked *(OD-942)*. Status unchanged. |
| 0.3 + A-PLAY-001 | 31 Dec 2026 | session A-PLAY-001 (fresh specification agent, ENV-A) | First-sound slice added inside M09 (steps FS-0 to FS-3) and M10 (steps FS-4 to FS-9), planned in `architecture/FIRST-SOUND-PLAN.md`; SPEC-060 and SPEC-070 written (Draft v0.1); a status column in the §3 order table, taken from each specification's header. No milestone reordered, no size or exit criterion changed. Marked *(A-PLAY-001)*. Status unchanged. |
