# Jubelle Next: roadmap

| Field | Value |
|---|---|
| Status | **Draft** (replaces the coordinator's placeholder of 1 Dec 2026) |
| Version | 0.1, 1 Dec 2026 |
| Authoring session | A2 (`sessions/2026-12-01-A2-architecture-roadmap.prompt.md`), ENV-A |
| Based on | `architecture/ARCHITECTURE.md` (ARCH-001), `architecture/BENCHMARKS-AND-TESTING.md`, the owner's brief of 1 Dec (BR §7–§12), the screened inputs |

## 0. Plain-language summary for the owner
- We build Jubelle Next in **22 milestones (M01–M22)**. Each one is a finished, tested, permanent part of the final product. None is a throw-away demo.
- **The score model comes first (M01).** Everything else is built on it.
- **Before the application window exists (M12),** you will still be able to check progress. We will send you **PDFs, MIDI files and audio files** made by the new engine from your own scores (imported through MusicXML), with a short checklist.
- **Windows and macOS are built and tested at every milestone,** not added at the end.
- **The longest chain of work runs:** score model → editing → engraving → presentation → the editing interface → live condensing → release. The interface-toolkit decision (**DN-01**) is needed before M12 starts. If it comes late, it delays the whole plan.

## 1. Principles for milestones
1. **Production quality:**
   - each milestone delivers a layer of the final architecture, with its SPEC approved (or "Reviewed (agent)" under DN-03), tests, benchmarks and provenance records;
   - later milestones extend layers (more notation elements, more formats), but never replace them.
2. **Independently testable:**
   - every engine milestone is testable headless through `jubelle-cli` (ARCH-R-03);
   - every milestone ends with an **owner hands-on check** in plain language (BENCHMARKS-AND-TESTING §5);
   - a milestone is **done only when the owner confirms it** (FB §U). Until then its status is "built, tested, awaiting owner".
3. **Both platforms:** each milestone's exit criteria include passing the Windows (MSVC x64) and macOS (universal, macOS 13+) builds and tests.
4. **No scope reduction:** the full scope is the whole of `FEATURE_INVENTORY.md`, being written by A1b. Each inventory area is assigned below by area code and by feature-brief section letter. Once the inventory exists, its `M?` placeholders are filled in from this table (coordinator task).
5. **Sizes are rough and relative:**
   - **S** ≈ 2–4 weeks;
   - **M** ≈ 1–2 months;
   - **L** ≈ 2–3 months;
   - **XL** ≈ 3–5 months.

   These are calendar estimates for AI-assisted implementation with review, and they are `[confirm]`: they will be recalibrated after M01 and M02 from measured velocity. Some milestones run in parallel (§6).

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
  - the provenance scaffolding (per-module SPEC reference, `THIRD_PARTY_NOTICES` generation);
  - the deterministic **score generator** (BENCHMARKS-AND-TESTING §2.3).
- **Inventory areas:** NOT (all data aspects), CND (condensing settings data), ARR (linked-passage and BBH data), PLY (playback settings data), FIL (project metadata data). FB §F, §Z (data), CR (data).
- **SPECs:** SPEC-001 score data model (A3, in progress); SPEC-002 engine runtime (snapshots, threads, reclamation, errors, logging); SPEC-900 performance budgets and benchmark protocol; SPEC-901 test strategy and golden-test formats.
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
  - Find and Select engine (criteria, counts).
- **Inventory areas:** NOT (editing, selection, undo), ARR (linked passages engine), APP (Find and Select engine). FB §F, §Q, §W.
- **SPECs:** SPEC-020 transactions, undo and change sets; SPEC-021 editing operations; SPEC-023 selection, clipboard and Find and Select; SPEC-141 linked passages.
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
- **SPECs:** SPEC-010 native project format; SPEC-011 project folders and library; SPEC-022 autosave, journal and recovery.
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
  - determinism quantisation.
- **Inventory areas:** ENG (automatic engraving, page and system layout, staff spacing, beams and ties, spacing controls, courtesy accidentals), NOT (display of every rhythm element). FB §S (notes and rhythm), §F (courtesy accidentals).
- **SPECs:**
  - SPEC-030 engraving pipeline overview and style model;
  - SPEC-032 pipeline, caching and incremental layout;
  - SPEC-033 notes, chords, accidentals and rhythm shaping;
  - SPEC-034 horizontal spacing and line breaking;
  - SPEC-035 vertical layout and page layout;
  - SPEC-040 spelling and courtesy accidentals.
- **Depends on:** M02 (change sets), M05 (shapes and rendering). M04 for the corpus.
- **Exit criteria:**
  - golden layouts on the corpus (BENCHMARKS-AND-TESTING §3.3);
  - incremental relayout equals from-scratch relayout after random edit sequences;
  - layout decisions identical on both OSes;
  - full layout of ORCH-40×300 ≤ 2 s; single-edit relayout ≤ 8 ms p95;
  - engraving checks from FB §S (notes and rhythm) pass.
  - **Owner check:** PDFs of 5 of the owner's charts and 3 public-domain works, with a checklist of the FB §S rules (spacing, beaming by beat, accidentals, stems).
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
  - contemporary notation per the inventory;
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
  - frames and title pages, with title alignment (FB §Z);
  - Apply Part Layout (owner's decisions, FB §AB);
  - page-turn optimisation (FB §W);
  - "Prepare parts" (tacet indications, part title pages with doublings, multimeasure-rest rules, cues);
  - librarian export data;
  - the settings resolver with source levels.
- **Inventory areas:** ENG (part extraction and linked parts, page templates, custom paper sizes, title pages), FIL (librarian export), APP (part preparation). FB §A (formats), §K, §S (score and parts), §W (page turns), §Z.
- **SPECs:** SPEC-080 layouts and parts; SPEC-081 house styles, page formats and frames; SPEC-084 Apply Part Layout and part preparation; SPEC-085 page-turn optimisation.
- **Depends on:** M07.
- **Exit criteria:**
  - parts never condensed and always complete (a test);
  - Apply Part Layout is one undo step, with reports;
  - page-turn solver golden cases, with "no good turn" warnings;
  - title alignment within 0.1 mm on odd and even pages.
  - **Owner check:** a full Big Band score (11×17 landscape) and all its parts, as PDFs, from one of the owner's charts. The owner judges against their *I Just Might* layout (FB §A).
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
  - incremental re-preparation;
  - MIDI export from performance events.
- **Inventory areas:** PLY (all interpretation items), BUG (swing). FB §C, §F (repeats), §R (glissandos, swing styles, Basie), §Y (swing requirements), §Z, §AB.
- **SPECs:** SPEC-060 performance model and repeats; SPEC-061 tempo, recorded tempo and swing (after the owner-requested research into another professional application's published swing controls, done as black-box documentation reading); SPEC-062 articulations, ornaments and jazz articulations; SPEC-063 dynamics, expression maps and per-note expression.
- **Depends on:** M02 (can start after M01 with a read-only model). Runs in parallel with M05–M08.
- **Exit criteria:**
  - onset-time golden tests for every swing feel at 80/120/160/200/240 bpm, with measured ratios within the specification's tolerance;
  - a test that a text marking never silently overrides the chosen feel;
  - repeat-unrolling cases (D.C., D.S., Coda, switches);
  - deterministic output (hash-identical event streams).
  - **Owner check:** MIDI and audio renders (once M10 is done, otherwise MIDI through the owner's current player) of the owner's swing charts for A/B listening against reference recordings (FB §Y). **The owner's listening decides.**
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
  - automatic export-settings verification.
- **Inventory areas:** PLY (engine, mixer engine, SoundFont, MIDI I/O, audio export, stems), FIL (WAV, FLAC, MP3, Ogg), BUG (export quality, BL-007). FB §D, §J (audio), §R (stems).
- **SPECs:** SPEC-070 audio engine and real-time rules; SPEC-071 built-in sampler and sound set; SPEC-072 MIDI device I/O; SPEC-073 audio export and stems.
- **Depends on:** M01 (core). Integrates with M09 for score playback. Can start early, in parallel.
- **Exit criteria:**
  - RT-safety trap: 0 allocations or locks on the audio thread in a 1-hour soak;
  - 0 dropouts at a 256-frame buffer on RM-W and RM-M with ORCH-40×300 on built-in sounds;
  - export bit-identical on repeat;
  - never above −1 dBFS;
  - chosen settings verified;
  - time to first sound ≤ 150 ms.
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
  - key switches and expression maps;
  - VST3 note expression;
  - an in-process option `[confirm]`.

  CLAP and AU follow as extensions in M21, or earlier if the owner prioritises them.
- **Inventory areas:** PLY (VST3, realistic playback, key switches, trims). FB §D, §E, §R (plug-in compatibility).
- **SPECs:** SPEC-074 VST3 hosting; SPEC-075 plug-in host process and sandbox.
- **Depends on:** M10.
- **Exit criteria:**
  - a deliberately crashing test plug-in never takes the app down, and the document is untouched;
  - bend-range and per-note expression tests;
  - plug-in load-time report.
  - **Owner check:** the owner's own VST3 instruments load, play the big band chart, and save and restore their presets.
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
  - open, save, the recovery dialog, safe mode;
  - **unsigned installers** (MSI, DMG);
  - crash capture and local reports (Crashpad);
  - diagnostics;
  - generated third-party notices.
- **Inventory areas:** APP (UI, menus, toolbars, canvas, shortcuts, preferences, window management, accessibility, localisation, themes, high DPI), COM (installers in draft, crash reporting local, notices). FB §H, §I (crash), §T (principles).
- **SPECs:** SPEC-090 application architecture and command system; SPEC-091 score canvas and views; SPEC-902 accessibility; SPEC-903 localisation; SPEC-120 installers and packaging; SPEC-123 crash reporting and diagnostics; SPEC-125 release process and third-party notices.
- **Depends on:** DN-01, M03, M05, M06.
- **Exit criteria:**
  - "no command disappears" test;
  - frame time ≤ 16.7 ms p95 scrolling ORCH-40×300;
  - recovery after a forced kill, shown in the UI;
  - screen-reader smoke test on Narrator and VoiceOver;
  - 100/150/200% scaling;
  - installs and uninstalls cleanly alongside current Jubelle (coexistence).
  - **Owner check:** install on Windows (and Mac if available); open an imported chart, scroll, zoom, print to PDF, kill the app, and see the work recovered.
- **Size:** XL.

#### M13: Editing interface: note input, palettes, properties, selection
- **Goal:** full notation editing in the application.
- **Scope:**
  - note input: keyboard, mouse, MIDI step-time and real-time;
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
  - **Record tempo** (tapping, count-in, smoothing, re-record a range);
  - the plug-ins page (audio and scripts together);
  - audio device preferences;
  - the swing marking options.
- **Inventory areas:** PLY (mixer, controls, metronome, loop), APP (playback controls, mixer UI, timeline). FB §C, §Q, §T (Properties rows), §V, §W, §Z, §AB.
- **SPECs:** SPEC-097 timeline and markers; SPEC-098 transport, mixer and playback UI; SPEC-064 tempo recording.
- **Depends on:** M13, M09, M10, M11.
- **Exit criteria:**
  - markers stay correct when bars are inserted, deleted or rearranged;
  - custom markers never printed;
  - tempo recording is one undo step.
  - **Owner check:** play the owner's chart with swing and the owner's plug-ins; add markers; record a rubato passage; adjust staccato for the trumpets only.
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
  - export dialogs (into project subfolders; scrolling, resizable; settings labelled per format);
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
  - the on/off control.
- **Inventory areas:** CND (all). CR in full; FB §R (condensing), §Y (direction change).
- **SPECs:** SPEC-082 condensing behaviour; SPEC-083 condensing editing and UI.
- **Depends on:** M08, M13 (M07 for labels and collisions).
- **Exit criteria:** CR test obligations 1–6 (no note lost; reversibility; golden classification; convergence; incremental equals from scratch; round trip), and ≤ 2 ms per edit and ≤ 10% on full layout.
  - **Owner check:** the CR visual review set (big band, wind ensemble, classical orchestra, film score). **Explicit owner approval required** (CR, FB §R).
- **Size:** L.

#### M17: Arranging and analysis tools
- **Goal:** the built-in arranging assistants other than Big Band Harmony.
- **Scope:**
  - **chord identification** (standard, extended, altered and jazz chords; inversions; spelling; conventions);
  - explode and implode;
  - realise chord symbols;
  - fill with slashes;
  - the proofread **voicing checks** between instruments;
  - doubling-change warning time;
  - "who is playing" overview (timeline lane);
  - instrument ranges in proofreading.
- **Inventory areas:** ARR (chord identification, music-preparation checks), APP (proofread extensions). REQ "Built-in chord identification"; FB §K, §AD.
- **SPECs:** SPEC-140 chord identification; SPEC-144 arranging utilities; SPEC-143 (extended).
- **Depends on:** M13.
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
  - "write into another staff" (the missing option).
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
  - onboarding;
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
  - updater tamper tests (bad signature or hash means the download is deleted);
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
  - a release only after the owner's approval (FB §U).
- **Inventory areas:** all.
- **SPECs:** none new.
- **Depends on:** M21.
- **Exit criteria:** every inventory item marked done by the owner, or explicitly deferred by the owner; the owner's release approval.
- **Size:** M.

#### Optional, owner-gated
- **MX-01: MuseScore-format import (DN-04).** An isolated, black-box-derived module (ARCH §13.3). Only if the owner chooses option (b) or (c). Needs LR-05 consideration.
  - **SPECs:** SPEC-014 (a black-box format study).
  - **Depends on:** M04.
  - **Size:** L.

## 3. Specification schedule (in writing order)
SPEC numbers follow `specs/SPEC-000-process.md` §1. Each SPEC is written by a fresh agent, reviewed by another fresh agent, then sent to the owner. A SPEC should be at "Reviewed (agent)" at least one milestone before implementation needs it.

| Order | SPEC | Title | Needed by |
|---|---|---|---|
| 1 | SPEC-001 | Score data model (in progress, A3) | M01 |
| 2 | SPEC-002 | Engine runtime: snapshots, threads, reclamation, errors, logging | M01 |
| 3 | SPEC-900 | Performance budgets and benchmark protocol | M01 |
| 4 | SPEC-901 | Test strategy, corpus and golden formats | M01 |
| 5 | SPEC-020 | Transactions, undo and change sets | M02 |
| 6 | SPEC-021 | Editing operations | M02 |
| 7 | SPEC-023 | Selection, clipboard and Find and Select | M02 |
| 8 | SPEC-141 | Linked passages | M02 |
| 9 | SPEC-010 | Native project format | M03 |
| 10 | SPEC-022 | Autosave, journal and recovery | M03 |
| 11 | SPEC-011 | Project folders and library | M03 |
| 12 | SPEC-012 | MusicXML import and export | M04 |
| 13 | SPEC-013 | MIDI files | M04 |
| 14 | SPEC-031 | Music fonts, SMuFL and text | M05 |
| 15 | SPEC-050 | Display list and rendering | M05 |
| 16 | SPEC-051 | PDF, SVG and PNG output | M05 |
| 17 | SPEC-030 | Engraving overview and style model | M06 |
| 18 | SPEC-032 | Pipeline, caching and incremental layout | M06 |
| 19 | SPEC-040 | Spelling and courtesy accidentals | M06 |
| 20 | SPEC-033 | Notes, chords, accidentals and rhythm shaping | M06 |
| 21 | SPEC-034 | Horizontal spacing and line breaking | M06 |
| 22 | SPEC-035 | Vertical and page layout | M06 |
| 23 | SPEC-060 | Performance model and repeats | M09 (parallel track) |
| 24 | SPEC-061 | Tempo, recorded tempo and swing | M09 |
| 25 | SPEC-062 | Articulations, ornaments and jazz articulations | M09 |
| 26 | SPEC-063 | Dynamics, expression maps and per-note expression | M09 |
| 27 | SPEC-070 | Audio engine and real-time rules | M10 (parallel track) |
| 28 | SPEC-071 | Built-in sampler and sound set | M10 |
| 29 | SPEC-072 | MIDI device I/O | M10 |
| 30 | SPEC-073 | Audio export and stems | M10 |
| 31 | SPEC-036 | Curves and spanners | M07 |
| 32 | SPEC-037 | Markings and text placement | M07 |
| 33 | SPEC-038 | Joint layout system | M07 |
| 34 | SPEC-039 | Lyrics, chord symbols and fretboards | M07 |
| 35 | SPEC-041 | Tablature, percussion and slash notation | M07 |
| 36 | SPEC-074 | VST3 hosting | M11 |
| 37 | SPEC-075 | Plug-in host process | M11 |
| 38 | SPEC-080 | Layouts and parts | M08 |
| 39 | SPEC-081 | House styles, page formats and frames | M08 |
| 40 | SPEC-084 | Apply Part Layout and part preparation | M08 |
| 41 | SPEC-085 | Page-turn optimisation | M08 |
| 42 | SPEC-090 | Application architecture and command system (**after DN-01**) | M12 |
| 43 | SPEC-091 | Score canvas and views | M12 |
| 44 | SPEC-902 | Accessibility | M12 |
| 45 | SPEC-903 | Localisation | M12 |
| 46 | SPEC-120 | Installers and packaging | M12 |
| 47 | SPEC-123 | Crash reporting and diagnostics | M12 |
| 48 | SPEC-125 | Release process and notices | M12 |
| 49 | SPEC-092 | Workflow profiles and shortcuts | M13 |
| 50 | SPEC-093 | Note input | M13 |
| 51 | SPEC-094 | Palettes and properties | M13 |
| 52 | SPEC-096 | Selection and Find and Select UI | M13 |
| 53 | SPEC-143 | Proofreading | M13 |
| 54 | SPEC-097 | Timeline and markers | M14 |
| 55 | SPEC-098 | Transport, mixer and playback UI | M14 |
| 56 | SPEC-064 | Tempo recording | M14 |
| 57 | SPEC-095 | Projects and library UI | M15 |
| 58 | SPEC-099 | Templates and house-style content | M15 |
| 59 | SPEC-053 | Video export | M15 |
| 60 | SPEC-054 | Librarian export | M15 |
| 61 | SPEC-104 | Publishing (YouTube) | M15 |
| 62 | SPEC-082 | Condensing behaviour | M16 |
| 63 | SPEC-083 | Condensing editing and UI | M16 |
| 64 | SPEC-140 | Chord identification | M17 |
| 65 | SPEC-144 | Arranging utilities | M17 |
| 66 | SPEC-142 | Big Band Harmony | M18 |
| 67 | SPEC-100 | Learning Center and help | M19 |
| 68 | SPEC-101 | Report a Bug | M19 |
| 69 | SPEC-102 | Onboarding | M19 |
| 70 | SPEC-110 | Scripting API and sandbox | M19 |
| 71 | SPEC-904 | Security | M19 |
| 72 | SPEC-121 | Updater | M20 |
| 73 | SPEC-122 | Licensing and activation (after DN-08) | M20 |
| 74 | SPEC-124 | Telemetry and privacy | M20 |
| 75 | SPEC-905 | Platform parity checklist | M21 |
| opt | SPEC-014 | MuseScore-format black-box study (only if DN-04 ≠ a) | MX-01 |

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
```

(The M09 → M10 edge means score playback integration; M10's device and engine work can start right after M01.)

## 5. Critical path
**Longest chain:** M01 → M02 → M06 → M07 → M08 → M13 → M16 → M19 → M21 → M22.

That chain is roughly L + L + XL + XL + L + XL + L + L + M + M, which is on the order of **2½–3½ years of calendar time** at the current size estimates `[confirm]` after recalibration at M02. M05 feeds M06 in parallel and is not on the path if it starts with M02.

**Risks to the critical path:**
1. **DN-01 late.** M12 needs it once M06 is done. If DN-01 is undecided at that point, the application track becomes critical.
2. **Engraving quality iterations** (M06, M07): the owner's visual judgement may require extra rounds. Mitigation: owner PDF checks at every engraving milestone, not only at the end.
3. **Condensing approval (M16)** is an explicit owner gate.
4. **BBH (M18)** depends on the owner's listening tests and DN-11.
5. **Release blockers outside engineering:** DN-08 (provider), DN-09 (certificates), the legal items (LR-01, LR-09, LR-12).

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
| REQ: timeline, linked passages, projects, New Score, video, stems, repeats, swing, chord identification, courtesy accidentals, condensing, engraving controls, Windows and macOS | M14, M02/M13, M03/M15, M15, M15, M10, M09/M14, M09, M17, M06/M13, M16, M07, all |
| Condensing requirements | M16 (data in M01) |
| Big Band Harmony requirements | M18 (chord identification M17, data M01) |
| BR §5 Big Band template (5 saxes, 4 trumpets, 4 trombones incl. bass, rhythm, 11×17 landscape) | M15 |
| BR §6 FDK remediation | legacy; not in Jubelle Next. ARCH-R-45 prevents a recurrence |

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

## 9. Change log
| Version | Date | Author | Change |
|---|---|---|---|
| 0 | 1 Dec 2026 | coordinator | placeholder |
| 0.1 | 1 Dec 2026 | session A2 (ENV-A) | full milestone plan, SPEC schedule, dependency graph, critical path |
