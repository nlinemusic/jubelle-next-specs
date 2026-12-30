# Review R2: architecture, benchmarks and roadmap

| Field | Value |
|---|---|
| Review ID | R2 |
| Reviewed | `architecture/ARCHITECTURE.md` (ARCH-001 v0.1), `architecture/BENCHMARKS-AND-TESTING.md` (BENCH-T v0.1), `ROADMAP.md` (v0.1), all by session A2 |
| Reviewer | fresh review agent, session R2 (`sessions/2026-12-01-R2-review-architecture.prompt.md`), 1 Dec 2026. Not the author. |
| Checked against | `inputs/user/` (BR = 1 Dec brief, OM = owner messages, REQ = 14 Nov requirements), `inputs/screened/` (FB, CR, BBH), `FEATURE_INVENTORY.md` (Draft 1, 771 items), `DEPENDENCIES.md`, `LEGAL_RISKS.md`, `DECISIONS.md` (incl. D-008, D-009, DN-15 to DN-18), `CLEANROOM.md`, `specs/SPEC-000-process.md`; `specs/SPEC-001-score-data-model.md` read for interface consistency only (it is under review R1 in parallel; **not edited**) |
| Public sources consulted | FireGiant, "Open Source Maintenance Fee" (docs.firegiant.com/wix/osmf); FreshPorts `devel/rapidcheck` (licence listing). No source code of any notation program was consulted. |
| Result | **R2: 0 Blocker, 10 Major, 26 Minor. R2b (completion): 0 Blocker, 1 Major, 11 Minor. Combined: 0 Blocker, 11 Major, 37 Minor.** All Major fixes and the cheap Minor fixes were applied to the three files (change-log entries v0.2 by R2 and v0.3 by R2b in each). ARCH-001, BENCH-T and the roadmap are now **Reviewed (agent)**. R2 was interrupted at a usage limit; R2b verified and completed its work (§10). |

## 0. Summary for the owner (plain language)
- The architecture is sound and unusually thorough. I found nothing that breaks the clean-room rules and no forbidden licence.
- I fixed ten significant problems. The most important: the plan's "longest chain" was wrong (the playback interface and Big Band Harmony, not live condensing, decide the finish date: about 2 to 3 years, not 2½ to 3½); one engraving building block was scheduled two milestones after the work that needs it; about 40 inventory items had no milestone (they now do, including a new **M23** for everything marked "later", so nothing is dropped); printing to a printer, customisable workspaces and "score synchronised to an audio recording" (all in your 1 Dec brief) had no place in the design; and the speed table could have been misread as "Jubelle Next is 10× faster" when it compared different jobs.
- **New decisions for you** (details in §4): how line breaks should behave after an edit (Q18); which Windows installer tool to use, because the usual one (WiX) now asks commercial users for a fee (Q19); whether a project can sit in several categories (Q20); when the "later" features in M23 happen (Q21); and whether a Unicode library may be used if needed (Q22).

## 1. Method
1. Read every input in `inputs/`, the registers and the three documents in full; read `FEATURE_INVENTORY.md` item by item.
2. Checked BR §7–§9 line by line against the architecture's layers and the roadmap's milestones (§2 below).
3. Mapped every inventory ID to a milestone and checked by script that none is missing (Appendix A; `ROADMAP.md` §7a).
4. Recomputed the critical path from the milestone dependencies and sizes.
5. Checked each technical claim on threading, real-time audio, incremental layout, crash safety and licensing for feasibility, from general computer-science knowledge and the cited literature.
6. Checked every dependency named in the three documents against the policy and register in `DEPENDENCIES.md`.
7. Checked the benchmark rules against BR §8 ("compare the same documents, operations, and output requirements").
8. Clean-room hygiene checks from SPEC-000 §4.

Severity: **Blocker** = must be fixed before the document can be relied on (clean-room breach, forbidden licence, unworkable design). **Major** = a real gap, error or risk that would mislead implementation or drop scope. **Minor** = a local correction or clarification.

## 2. Completeness against BR §7–§9

| BR item | Architectural home | Milestone | Before R2 |
|---|---|---|---|
| §7 Engine: score model; file read/write; editing; undo/redo; autosave and recovery; engraving; rendering; playback and audio; live condensing | §4–§6, §11, §13 | M01–M11, M16 | complete |
| §7 Application: windows and documents; canvas; note entry; menus, shortcuts, toolbars; palettes; inspector; playback controls and mixer; import/export interface; workflow profiles; templates and projects | §5.10 | M12–M15, M19 | complete |
| §7 Application: **accessibility and customization** | §8.9; customisation missing | M12, M21 | **gap** (M-4) |
| §7 Commercial: installers; updating; activation and licensing; subscription and lifetime; crash reporting and diagnostics | §10 | M12, M20 | complete (installer tool licence issue, M-10) |
| §7 Commercial: documentation and onboarding | Learning Center; user documentation not placed | M19, M22 | partial (m-17, fixed in M19) |
| §7 Independently testable milestones; strong score model first | ROADMAP §1–§2 | M01 first | complete (dependency errors M-1, M-2) |
| §8 Benchmarks: open, save, note entry, editing, undo/redo, engraving/layout, rendering, playback start, memory, large orchestral, large big band, many systems and pages | BENCH-T §1.3 | M01 onwards, M21 | complete |
| §8 Equivalent comparisons only | BENCH-T §1.1 | — | rules good; ARCH §9.2 table and sound sources not equivalent (M-9) |
| §8 Regression suite and corpus | BENCH-T §2–§3 | M01, M04 | complete |
| §9 Per-component provenance (spec, environment, dependencies, licence, history, tests, references); AI involvement and human contributions | P8 only, no requirement | M01 "scaffolding" | **gap** (M-6) |
| §9 Dependency and licence register; reviewed licences only | §12; register | — | unregistered and transitive dependencies (M-10) |
| §3 (via §7) PDF **and print** output | PDF only | — | **gap** (M-4) |
| §3 Audio synchronisation and video export where feasible | video only | M15 | **gap** (M-5) |

## 3. Findings

### Blockers
None.

### Major

**M-1. Critical path and duration wrong.** *Location:* ROADMAP §0 bullet 5, §5. *Problem:* §5 gives M01 → M02 → M06 → M07 → M08 → M13 → M16 → M19 → M21 → M22. But M19 depends on M18, M18 on M14 and M17, and M14 on M13. After M13, M14 (L) → M18 (L) is longer than M16 (L) or M17 (M) → M18 (L). The true longest chain is M01 → M02 → M06 → M07 → M08 → M13 → M14 → M18 → M19 → M21 → M22. The duration "2½–3½ years" also didn't match the stated sizes (the v0.1 chain sums to 21–34 months). Consequences: the risk list put condensing on the critical path and didn't flag the playback UI or BBH. *Fix (applied):* corrected chain; 6 L + 3 XL + 2 M = about 23–37 months (2–3 years); new risks 4–5 with mitigations (early headless BBH prototype; start M09–M11 early); summary bullet rewritten.

**M-2. A milestone depends on work scheduled later (presentation basics).** *Location:* ROADMAP M06 and M08; ARCH §4.1 (`engrave` depends on `present`), §5.5, §5.6 S0. *Problem:* the engraving pipeline (M06, M07) reads the presented staves and the resolved style values, and M07's engraving rules work at score/instrument/family scope through the settings resolver. But "the settings resolver with source levels" and layouts were scheduled in M08, after M06 and M07. *Fix (applied):* M06 now builds the minimal `present` (full-score layout, style model, settings resolver); M08 extends it to parts, custom layouts and passages; ARCH §5.5 states the build order.

**M-3. Inventory items without a milestone (scope silently dropped).** *Location:* ROADMAP §2, §7. *Problem:* the roadmap mapped by area and FB section only; checked by ID, these items had no milestone or no mention anywhere: NOT-045, NOT-051, NOT-052 (only implicitly), NOT-053, NOT-080, NOT-084, NOT-085, NOT-086; ENG-031, ENG-036, ENG-038, ENG-107; PLY-007, PLY-018, PLY-023, PLY-025/026 (implicit), PLY-028, PLY-032, PLY-033, PLY-071, PLY-117, PLY-134, PLY-135, PLY-137, PLY-144; FIL-020 (implicit), FIL-021, FIL-023, FIL-025, FIL-027; APP-011, APP-027, APP-037, APP-045, APP-046, APP-048, APP-049, APP-092, APP-134 to APP-136; ARR-074 to ARR-080; CND-066 to CND-069, CND-071; COM-009 (partly), COM-048; BUG-009, BUG-010. BR §1 and §12 forbid reducing scope. *Fix (applied):* each item added to a milestone's scope (M06, M07, M08, M09, M10, M12, M13, M14, M15, M16, M17, M19); a new **M23 "Extensions after 1.0 (owner-scheduled)"** holds the items the inputs mark "later" and the baseline items awaiting OD-01/OD-27; a screening task before M02 handles BUG-009/BUG-010; ROADMAP §7a maps every inventory ID (verified by script: 772 IDs including the retired FIL-002, none missing); Appendix A lists them item by item.

**M-4. Printing and customisation have no architectural home.** *Location:* ARCH §5.7, §5.10. *Problem:* BR §3 asks for "professional PDF and print output" (ENG-038: print preview, system printers, booklet, two-sided); BR §7 asks for "accessibility and customization" and the inventory has customisable workspaces, toolbars, palettes and panels and a shortcut editor (APP-011, APP-027, APP-037). The architecture had only PDF/SVG/PNG back-ends and profiles; workspaces were mentioned once (safe mode). *Fix (applied):* ARCH-R-61 (print back-end of the same display list; print preview; booklet and two-sided as page arrangement; SPEC-052); ARCH-R-62 (workspaces as toolkit-neutral data, independent of profiles; shortcut editor; SPEC-105); scheduled in M12, M13, M15.

**M-5. Audio synchronisation and several playback features have no architectural home.** *Location:* ARCH §4.1, §5.8, §5.9. *Problem:* BR §3 lists "audio synchronization … where feasible" (PLY-018); the inventory also has built-in effects (PLY-028), tuning and temperaments with microtonal pitches (PLY-032, NOT-051), humanisation (PLY-023, mentioned only as "off") and the owner's hybrid audio plan (PLY-137, FB §M). None had a layer, stage or milestone. *Fix (applied):* `perform` stages P7 tuning, P8 humanisation, P9 audio-track sync; ARCH-R-63 audio tracks (reference + sync points in the model, audio-file source in the graph, SPEC-065, M23 per OD-27); built-in effects (own DSP from public literature, SPEC-076, M10); hybrid audio rule (only where invalidation is provable). The model needs an audio-track object and sync points: a SPEC-001 extension `[confirm]` for R1 or the next SPEC-001 revision (not edited by me).

**M-6. Provenance and the similarity scan are not requirements.** *Location:* ARCH §3 P8, §8; ROADMAP M01. *Problem:* BR §9 requires, per component, the originating spec, authoring environment, dependencies, licence, implementation history, tests and external references, plus records of AI involvement and human contributions. The architecture had a principle but no checkable requirement. LR-03's planned similarity scan (COM-048) had no milestone and no gate. *Fix (applied):* ARCH §8.12 with ARCH-R-59 (machine-readable provenance record per module, CI-enforced, no ownership claims) and ARCH-R-60 (similarity scan in an isolated environment that reports only match/no-match locations in our code; built in M01 before any engine code is merged; a gate before each milestone sign-off and each release); BENCH-T §4 gate 3 extended; ROADMAP M01 and principle 7; SPEC-906.

**M-7. Incremental line breaking was specified incorrectly.** *Location:* ARCH §5.6 ARCH-R-24 (S3 bullet). *Problem:* S3 uses *total-fit* line breaking (Knuth & Plass; Hegazy & Gourlay) but promised to stop "when the new break sequence re-joins the old one". That shortcut is valid for first-fit (greedy) breaking only. With total fit the optimum path is global within a segment, so an edit can move breaks *before* the edit; the shortcut would make incremental layout differ from from-scratch layout and fail the architecture's own test (BENCH-T §3.2). It also interacts with the owner's requirement "only affected systems move" (ENG-051). *Fix (applied):* break segments between forced breaks; reuse the DP table before the first changed measure, recompute the rest of the segment, re-trace (exact and cheap); same for total-fit page breaking; layout stays history-independent; owner decision **Q18** on optimum vs stability, decided from PDFs at M06.

**M-8. Large edits on the UI thread are not feasible within the budgets.** *Location:* ARCH §5.2 ARCH-R-12, §6 ARCH-R-31, §13.1. *Problem:* every mutation runs on the UI thread with "≤ 2 ms of model work". MusicXML import "as one transaction", BBH apply, Apply Part Layout to all parts, whole-score transposition and bulk Find and Select edits can produce 10⁴–10⁵ primitives: seconds of UI freeze, contrary to P3 and FB §M ("editing always ahead of background work"). *Fix (applied):* ARCH-R-58: compute the operation list on a worker from a snapshot (with progress and Cancel); apply on the owner thread only if the revision is unchanged (else recompute or ask); build imported documents off-thread and adopt them with a pointer swap; an apply budget `[confirm]` in SPEC-020; undo memory accounted. BENCH-T B-BULK added.

**M-9. Benchmark tables invite non-equivalent comparisons.** *Location:* ARCH §9.2 last column; BENCH-T §1.1, B-PLAY-1, B-AUDIO, B-MEM-1. *Problem:* (a) the budget table set each target beside a current-Jubelle figure for a *different* operation and document (e.g. "open → first page visible ≤ 0.8 s" beside "open + PDF 7.1 s"; "MIDI export ≤ 0.5 s" beside "open + MIDI 37.3 s"), which reads as a 9× or 75× speed-up that was never measured; BR §8 forbids exactly this. (b) Playback start, audio export and memory comparisons used each program's own built-in sounds, which are different sample sets, so the work differs. *Fix (applied):* the column is relabelled "Context only, not comparable", with a paragraph stating that comparisons are made only under BT-R-01; new rule **E8 "same sound sources"** (same SoundFont, same plug-ins and versions, or sound disabled; plug-in comparisons Windows-only); B-PLAY-1, B-AUDIO and B-MEM-1 rewritten accordingly.

**M-10. Dependencies that need the owner or aren't registered.** *Location:* ARCH §10.1, §8.10, §12.2, §12.8; ROADMAP M03, M12. *Problem:*
- **WiX (D-24):** WiX v6+ carries the "Open Source Maintenance Fee": organisations with more than $10,000 annual revenue must sponsor the project, and v7 enforces EULA acceptance (FireGiant OSMF page, read 1 Dec 2026). Under the policy, anything costing money needs the owner. MS-RL is also not on the pre-approved list, and WiX custom-action binaries may ship inside the MSI.
- **ICU:** the architecture's "ICU-style message formats" could pull in ICU (Unicode License v3, not pre-approved), as could Skia's or Qt's optional ICU features.
- **Unregistered:** SQLite, Crashpad, Sparkle 2, QuickJS (or quickjs-ng), Lua (if chosen), the CLAP SDK, RapidCheck, minizip, simdjson, AccessKit (only if the custom-UI option were chosen) are named but not in `DEPENDENCIES.md`. All are permissive as published (RapidCheck BSD-2-Clause per FreshPorts; simdjson `[confirm]`), so none needs approval, but none may be used before it is registered with its pinned licence file.
  *[R2b correction: SQLite, Crashpad, Sparkle 2, QuickJS and the CLAP SDK were already registered as Candidates D-26 to D-30 (and Skia as D-31) when R2 ran (register commit before R2's edits). Still unregistered: Lua (if chosen), RapidCheck, minizip, simdjson, AccessKit (only if needed). ARCH §12.7 and §12.8 corrected in v0.3.]*
- **Transitive components** of Skia, Qt, Crashpad and Sparkle were not addressed.

*Fix (applied in ARCH):* §10.1 installer decision **Q19** with options; §8.10 ICU note and **Q22**; §12.8 rows and a "register status" paragraph (no use before registration; transitive components each get a row; ARCH-R-45 covers them); §12.9 sources. *Coordinator actions (I may not edit the register):* add the rows above to `DEPENDENCIES.md`; change D-24 to "Needs owner"; add DN entries for Q18–Q22 to `DECISIONS.md`.

Already correctly flagged by A2 and unchanged: Qt 6 under the LGPL (DN-01, DN-15), ASIO (DN-05), FluidSynth and FFmpeg avoided (DN-06), Slint's custom licence, wxWidgets' classification (Q17), MP3 on macOS (Q4), code signing (DN-09), the payment provider (DN-08).

### Minor
| # | Location | Finding | Fix | Applied? |
|---|---|---|---|---|
| m-1 | ROADMAP M12 | M12's owner check opens an imported chart, but M12 didn't depend on M04 | M04 added to M12 and the graph | yes |
| m-2 | ARCH §4.1 `perform` | depended on `present` "for repeat switches", which are model data (§5.1) | dependency removed | yes |
| m-3 | ROADMAP M02, M03, §3; ARCH §5.4 | D-009 numbering (SPEC-020 absorbs SPEC-022; SPEC-010 absorbs SPEC-011) not reflected | updated; retired numbers struck through, not reused | yes |
| m-4 | ARCH §5.3 | a journal written by one app version could be replayed by another after an update | format and schema versions in the journal header; replay only if readable, else keep untouched | yes |
| m-5 | ARCH-R-26 | `double` without FMA isn't enough: MSVC's and Apple's `sin`/`pow`/`atan2` may differ in the last bit and flip a quantised decision | no platform transcendental functions on decision paths; fixed tie-break rule | yes |
| m-6 | ARCH §5.6 S5 | "skyline" is also a well-known internal term in at least one notation program; the design's independence should be visible | reasoning restated from computational geometry (upper/lower envelopes, the "skyline problem"; de Berg et al.) | yes |
| m-7 | ARCH §5.9 | SF3 is a de facto format that originated in another notation program's project | SPEC-071 must use public non-source documentation or black-box file study only `[confirm]` | yes |
| m-8 | ARCH §5.4 video | encoder priming offset (FB §AE: 38 ms late audio) not required; Windows "N" editions lack Media Foundation codecs | priming compensation required; plain message for N editions `[confirm]` | yes |
| m-9 | ARCH §1.2 | FB §AK asks for a core buildable "without threads" for a future browser companion | ARCH-R-64 single-threaded scheduler mode, tested | yes |
| m-10 | BENCH-T E1, E3 | E1b checked only note content; E3 allowed comparing layout times with different page counts | E1b also matches parts, page size, embedded data, playback setup; > 5% page-count difference → "not comparable"; first-page and all-pages times reported together | yes |
| m-11 | ARCH §10.4 | licence-signing vs update-signing keys not separated; clock rollback not handled | key separation and rotation list; expiry against the latest trusted time; forward jumps never block saving | yes |
| m-12 | ARCH §11.4 | FB §AF: a score can be in several categories, and projects have tags; the folder model allows one category | home category = folder; others and tags as metadata; **Q20** | yes |
| m-13 | ARCH §5.3 | saving could wait on a hung plug-in host for plug-in state; leftover temp files | deadline, last known state, never block a save; temp-file cleanup | yes |
| m-14 | ROADMAP §5 | duration arithmetic | corrected (with M-1) | yes |
| m-15 | `inputs/screened/feature-brief.md` header (not one of my files) | the brief was screened by the coordinator, who is contaminated (LR-04), not by a fresh agent as D-003 intends; sections AE–AL were added later the same way | a fresh agent should audit the brief against `inputs/SCREENING.md`, especially §AE–§AL; I found nothing in it that names internals, but I did not audit it line by line | no (coordinator) |
| m-16 | `DEPENDENCIES.md` (not mine) | rows missing (see M-10) | coordinator to add | no (coordinator) |
| m-17 | ARCH §5.10; ROADMAP M19 | user documentation (COM-009) had no home besides the Learning Center | written from the Learning Center source in M19; final pass M22 | yes |
| m-18 | `FEATURE_INVENTORY.md` (not mine) | `Target` column still `M?` | coordinator to fill from ROADMAP §7a / Appendix A | no (coordinator) |
| m-19 | ARCH-R-01 | `scripting` is L6 but listed among "engine modules" | reworded | yes |
| m-20 | ARCH §6 ARCH-R-35 | the RT thread's relationship to plug-in hosts was ambiguous (waiting would break ARCH-R-34) | pipelined, never waits; missed deadline = silence for that plug-in only | yes |
| m-21 | ARCH §6 | in-process third-party DSP (sfizz, codecs) wasn't covered by the RT rules | must pass the RT trap or run out of process | yes |
| m-22 | ARCH §8.1, §12.7 | "one host process per plug-in" for an 18-instrument big band means 18 processes; memory and wake-up cost unmeasured | SPEC-075 to measure and probably default to grouping by vendor `[confirm]` | no (SPEC-075) |
| m-23 | ARCH-R-47 | "verify by reading back" reads the OS cache, so it validates the serialisation, not the media | SPEC-010 should say so; durability comes from the flush calls | no (SPEC-010) |
| m-24 | ROADMAP §8 | FB §AL's earlier process order (macOS late; condensing last) vs REQ §10 (both platforms throughout) | added as contradiction 13, `[confirm]`; also 14 (Q18) and 15 (Q20) | yes |
| m-25 | ROADMAP §5 risks | BBH on the critical path depends on listening rounds | early headless prototype of the rules | yes |
| m-26 | SPEC-001 (not mine; under R1) | audio tracks and sync points (ARCH-R-63) and extra project categories/tags are not in the model | raise with R1 or the next SPEC-001 revision `[confirm]` | no (R1) |

## 4. Feasibility and risk assessment (check 3)
- **Threading:** single writer plus immutable snapshots is the right design and matches SPEC-001 §8.7. It was infeasible only for large transactions (M-8, fixed). Coalesced notifications and cancellation tokens are sound.
- **Real-time audio:** the rules follow the standard literature (Bencina 2011) and are enforceable with an allocation trap. Clarified pipelining with plug-in hosts (m-20) and third-party DSP (m-21). A 256-frame default with out-of-process plug-ins adds one buffer (≈ 5 ms at 48 kHz), acceptable for playback; live MIDI play-in may want the in-process option (Q15).
- **Incremental layout:** staged caches and region invalidation are sound; line breaking was corrected (M-7); determinism hardened (m-5). The "incremental = from scratch" property test is the right guard.
- **Crash safety:** journal + checkpoints + atomic replace + backups is a strong design, stronger than periodic autosave. Hardened for cross-version replay (m-4), plug-in hangs at save (m-13) and temp files.
- **Licensing system:** provider-neutral, offline-tolerant, never blocks save or export (ARCH-R-46): good and consistent with "works offline". Hardened with key separation and clock rules (m-11). The remaining choices are owner decisions (DN-08, Q6).
- **Largest schedule risks:** DN-01 by the end of M06; engraving-quality iterations (M06, M07); BBH listening rounds (now on the critical path).

## 5. Licensing check (check 4): summary
| Dependency | Licence (as published) | Policy result |
|---|---|---|
| Qt 6 (LGPL-3), Slint, wxWidgets | LGPL / custom / LGPL + exception | owner (DN-01; already flagged) |
| WiX v6+ | MS-RL + maintenance fee for revenue > $10k | **owner (Q19), new** |
| ICU (if used) | Unicode License v3 | **owner (Q22), new** |
| ASIO SDK | proprietary agreement | owner (DN-05) |
| FluidSynth, FFmpeg | LGPL | avoided (DN-06) |
| Skia, HarfBuzz, FreeType (FTL), miniaudio, RtAudio, PortAudio, libremidi, libFLAC/Ogg/Vorbis/Opus, sfizz, pugixml, nlohmann/json, zlib, libsodium, Monocypher, VST3 ≥ 3.8 | permissive | allowed once pinned and registered (registered as Candidates) |
| SQLite, Crashpad, Sparkle 2, QuickJS/quickjs-ng, CLAP | public domain / Apache-2.0 / MIT | registered as Candidates D-26 to D-30 (R2b correction) |
| Lua, RapidCheck, minizip, simdjson, AccessKit | MIT / BSD-2 / zlib / Apache-2.0 or MIT | allowed, **but not yet in the register**: add before use |
| Transitive components of Skia, Qt, Crashpad, Sparkle | various | each shipped component needs its own row (ARCH §12.8) |
| OMR engines (M23) | e.g. Audiveris, believed AGPL `[confirm]` | not allowed; own or permissive implementation |

No GPL or AGPL component is proposed for shipping. No MuseScore material is proposed.

## 6. Benchmark fairness (check 5): summary
BENCH-T's equivalence rules (E1–E7, statistics, external measurement, "doing less is not a speed-up") are good. The problems were in how they were applied: the ARCH §9.2 comparison column and the sound sources (M-9), and E1b/E3 loopholes (m-10). All fixed. Remaining `[owner]`: reference machines (RM-W specification; whether an RM-M exists).

## 7. Clean-room hygiene (check 6)
- No MuseScore (or other notation program) source, internal class, function, file or data-structure names were found in the three documents. Algorithms are attributed to public literature (Gourlay; Hegazy & Gourlay; Knuth & Plass; Okasaki; Bencina; SQLite's public articles) with reasoning given.
- Black-box statements are labelled (FB §M figures; current Jubelle's command-line use through the published handbook, LR-16).
- Two terms coincide with terms used inside other notation programs: "skyline" (now reasoned from computational geometry, m-6) and SF3 (provenance rule, m-7). User-level concepts such as "flows" and "players" are known from other programs' published manuals; that is permitted black-box knowledge, and SPEC-001's glossary should label it so (`[confirm]` for R1).
- Process observation outside my files: the feature brief was screened by the contaminated coordinator (m-15).
- I did not read or search anything outside `/home/claude/jubelle-next-specs`, apart from the two public web pages listed in the header.

## 8. Decisions needed from the owner
| # | Decision | Recommendation |
|---|---|---|
| Q18 | Line breaks after an edit: best spacing (earlier systems in the same section may move) or stability (only later systems move) | decide from PDFs of both at M06 |
| Q19 | Windows installer tool: WiX v6+ with its maintenance fee once revenue exceeds $10,000 a year; an older WiX (MS-RL review); or another MSI builder | decide before M12's installer work; nothing is spent until then |
| Q20 | A project in several categories at once | home category = folder; extra categories and tags as metadata |
| Q21 | Timing of M23 (audio tracks, OMR, MNX, MIDI 2.0, LV2, follow-me, BBH later voicings, condensing extras) and acceptance of the 74 professional-baseline items (OD-01, OD-27) | keep in M23 unless you want any earlier |
| Q22 | ICU (Unicode License v3), only if Qt, Skia or localisation need it | avoid unless a need is shown |
| — | Still open from A2: DN-01 UI toolkit (needed by the end of M06), Q1–Q17 in ARCH §14 | unchanged |

## 9. Change log
| Version | Date | Author | Change |
|---|---|---|---|
| 1.0 | 1 Dec 2026 | session R2 | review written; Major and most Minor fixes applied to ARCHITECTURE.md (v0.2), BENCHMARKS-AND-TESTING.md (v0.2) and ROADMAP.md (v0.2) |
| 1.1 | 4 Dec 2026 | session R2b (fresh agent) | R2's findings and edits verified; one correction (M-10 register facts); Appendix A generated; findings M-11 and m-27 to m-37 added and the applicable fixes applied (ARCHITECTURE.md v0.3, BENCHMARKS-AND-TESTING.md v0.3, ROADMAP.md v0.3); §10 added; statuses set to "Reviewed (agent)" for all three |

## 10. R2b: completion (4 Dec 2026)
Session R2b (`sessions/2026-12-04-R2b-complete-architecture-review.prompt.md`), a fresh agent and not the author of the three documents or of R2. R2 stopped at a usage limit before confirming it had finished. I verified its work instead of starting over. I read only files inside `jubelle-next-specs` (the inputs, registers, the three documents, `FEATURE_INVENTORY.md`, `specs/SPEC-000`, `SPEC-001` v0.2 and, for one cross-check, `SPEC-010` v0.2's header) and used no web sources. Comparison base: `git diff a703b69 aae4f76 -- architecture ROADMAP.md`; nothing in the three files changed between `aae4f76` and the commit I started from.

### 10.1 Plain-language summary for the owner
- R2's review was sound. Every change it described is really in the three documents, and I found no error in its reasoning except one fact: five software components it called "unregistered" were already in the register. I corrected that.
- R2 had not written the item-by-item list (Appendix A). I generated it by script: all 772 inventory IDs (771 items plus the retired FIL-002) have a milestone, a rule, or a recorded reason.
- I found one more significant gap: the last eight sections of the feature brief (§AE–§AL) were added after the inventory and the roadmap were written, so nothing traced them. Most of what they ask was already covered under other IDs; two items had no home (a status-bar line naming the sound source, and an installer check that the updater holds the release key). All are now placed (ROADMAP §7b).
- Nothing blocks the documents, so all three are now "Reviewed (agent)". You still have to approve them.

### 10.2 Verification of R2's findings and edits
| Finding | Edit present? | Correct and consistent? | R2b note |
|---|---|---|---|
| M-1 critical path | yes (ROADMAP §0, §5) | yes. Recomputed from the sizes and dependencies: M01 → M02 → M06 → M07 → M08 → M13 → M14 → M18 → M19 → M21 → M22, 6 L + 3 XL + 2 M = 23–37 months. It holds only because M04 is needed for M06's exit, not its start; that is now said explicitly (m-28) | — |
| M-2 minimal `present` in M06 | yes (ARCH §5.5; ROADMAP M06, M08) | yes | — |
| M-3 unassigned items, M23, §7a | yes | yes; re-checked by script. ENG-103 and APP-115 appear only in the milestone column of their groups; PLY-046 and PLY-049 are unused numbers inside a range; noted in §7a. Appendix A was missing: now generated (below) | §0 and M23's wording on professional-baseline items corrected (m-27) |
| M-4 printing, workspaces | yes (ARCH-R-61, ARCH-R-62, §5.4, §5.10; ROADMAP M12, M13, M15; SPEC-052, SPEC-105) | yes; SPEC numbers are free and in the right SPEC-000 ranges | — |
| M-5 audio tracks, effects, tuning, humanisation, hybrid audio | yes (ARCH §4.1, §5.8 P7–P9, §5.9, ARCH-R-63; ROADMAP M09, M10, M23) | yes. SPEC-001 v0.2 already has a per-note tuning offset in cents (R-003) for P7; it has no audio-track object (m-26 stays open) | — |
| M-6 provenance and similarity scan | yes (ARCH §8.12; BENCH-T §4; ROADMAP M01, principle 7; SPEC-906) | yes | operator of the scan added (m-32) |
| M-7 incremental line breaking | yes (ARCH-R-24, Q18; ROADMAP M06) | yes: forward-DP entries before the first changed measure depend only on earlier measures, so reuse is exact | — |
| M-8 large transactions | yes (ARCH-R-58, §5.2, §15; BENCH-T B-BULK; ROADMAP M02) | yes; the 100 ms / 100,000-primitive figure is correctly `[confirm]` | — |
| M-9 benchmark equivalence | yes (ARCH §9.2; BENCH-T E8, B-PLAY-1, B-AUDIO, B-MEM-1) | yes; "current Jubelle hosts VST3 on Windows only" agrees with PLY-008 and PLY-145 | §1.4's example numbers marked illustrative (m-34) |
| M-10 dependencies | yes (ARCH §10.1, §8.10, §12.8, §12.9, Q19, Q22) | **partly wrong**: SQLite, Crashpad, Sparkle 2, QuickJS and CLAP were already D-26 to D-30 | corrected in ARCH §12.7, §12.8 and in this file (m-35) |
| m-1 to m-14, m-17, m-19 to m-21, m-24, m-25 | yes | yes | m-3 checked against D-009: SPEC-020 = undo, transactions, journal and recovery; SPEC-021 = editing operations; SPEC-010 absorbs SPEC-011; retired numbers struck through, not reused; agrees with the files in `specs/` |
| m-15, m-16, m-18, m-22, m-23, m-26 | not R2's files | still open | m-23 now goes to SPEC-010's reviewer (SPEC-010 v0.2 is a Draft); m-26: SPEC-001 v0.2 now stores user tags and a category hint (R-008), consistent with Q20; audio tracks are still missing |

Check-by-check: (1) completeness: done, extended by M-11 and Appendix A; (2) dependency correctness: re-verified, two local fixes (m-28, m-29); (3) feasibility: R2's §4 confirmed; (4) licensing: confirmed except the register facts (m-35); (5) benchmark fairness: confirmed, two small fixes (m-33, m-34); (6) clean-room hygiene: confirmed, one observation (m-37).

### 10.3 New findings
**Major**

**M-11. Feature-brief sections §AE–§AL are untraced.** *Location:* ROADMAP §7 (FB table ends at §AD), §7a; ARCH §16. *Problem:* these eight sections were screened into the brief after `FEATURE_INVENTORY.md` Draft 1 (which cites FB A–AD only, and contains no reference to §AE–§AL) and after the architecture draft. R2 used some of them (§AE priming, §AF categories, §AK single-threaded mode, §AL Roman numerals and process order), but no document traced them as a whole, so the "nothing dropped" check could not cover them. Two requirements had no home at all: the status-bar line naming the sound source (§AE, RB3) and the packaging check that the updater holds the release public key and no other vendor's update addresses (§AE, RC1 and RB2). §AH's owner question on two articulations on one note and §AL's checklist format were also unplaced. *Fix (applied):* ROADMAP §7 rows and a new §7b placing each requirement (with the inventory ID where one exists); M14 scope (status-bar line); M20 exit criteria (packaging and tamper checks); ARCH §16 rows; ARCH-R-64 extended with §AK's audio-output abstraction and optional printing and plug-in hosting; BENCH-T §5 format (m-33). *Coordinator action:* commission the inventory's next draft (a fresh agent) to give §AE–§AL items IDs, and record the §AH two-articulation question as an owner decision.

**Minor**
| # | Location | Finding | Fix | Applied? |
|---|---|---|---|---|
| m-27 | ROADMAP §0, M23 goal; ARCH Q21 | said M23 holds the professional-baseline items awaiting OD-01; in fact, of the 74 items marked `(added: professional baseline)`, 70 are scheduled in M01–M22 and only 4 wholly in M23 (PLY-144, FIL-021, FIL-023, ARR-080), plus NOT-084's non-aligned part (m-30) | baseline items scheduled provisionally where they belong; a declined item leaves the plan, a deferred one moves to M23 | yes |
| m-28 | ROADMAP M06, §4 | M06 "M04 for the corpus" read as a start dependency, which would put M03 and M04 on the critical path | stated as exit-only (M04, size L, finishes inside M06, size XL) | yes |
| m-29 | ROADMAP M17 | the "who is playing" Timeline lane (ARR-072) is in M17, but the Timeline comes in M14 and M17 doesn't depend on M14 (adding that edge would lengthen the critical path) | analysis in M17; lane in M18, which depends on M14 | yes |
| m-30 | ROADMAP M23 | non-aligned polymeter (NOT-084; SPEC-001 v0.2 reserves a hook, Q-02 open) had no milestone if the owner wants it | added to M23, conditional on Q-02 | yes |
| m-31 | ROADMAP M01 | SPEC-001 described as "in progress" | v0.2, Reviewed (agent) | yes |
| m-32 | ARCH-R-60 | who operates the scan environment (which holds GPL code) was unstated | only a session or person that writes no specification or implementation code (e.g. the coordinator); agents see only "review this location" | yes |
| m-33 | BENCH-T §5 | checklist columns lacked the owner's own format (FB §AL: where to find it, what would be wrong, dependencies, critical first) and §AI's standard tests; example said "half a second" against a 0.8 s budget | columns and rules extended; example aligned | yes |
| m-34 | BENCH-T §1.4 | the example "1.3 s vs 0.4 s" could be quoted as a measured result | marked as made-up format example | yes |
| m-35 | ARCH §12.7, §12.8; this review M-10 and §5 | register facts (see M-10 row above) | corrected | yes |
| m-36 | `specs/SPEC-001-score-data-model.md` §1 non-goals table and R-008 (not my file) | assigns project folders and categories to "SPEC-090 to 119" / "SPEC-09x", whereas D-009 and ARCH §5.4 put project folders and the library in SPEC-010 (library UI SPEC-095) | align at SPEC-001's next revision | no (coordinator) |
| m-37 | this review, m-6 | R2's remark that "skyline" is an internal term of another notation program relies on recalled knowledge of that program's internals. The fix (reasoning from computational geometry) is right, and nothing else in the three documents depends on such knowledge | no change to the documents; future reviews should not assert other programs' internal names, even to avoid them | n/a (observation) |

### 10.4 Decisions for the owner (new or confirmed by R2b)
No new architectural decisions. Still open, unchanged: Q18–Q22 (R2), Q1–Q17 (A2), DN-01 by the end of M06. Brought forward from the inputs so they are not lost: the §AH question (how two articulations on one note should sound, decided afresh in SPEC-062) and SPEC-001 Q-02 (whether non-aligned polymeter is wanted; it now has a place in M23 if so).

*Coordinator actions:* add DN entries for Q18–Q22 and the §AH question to `DECISIONS.md`; set D-24 (WiX) to "Needs owner"; add RapidCheck, minizip, simdjson (and Lua if chosen) to `DEPENDENCIES.md` before use; update DN-17 with contradictions 13–15; commission the inventory's next draft for §AE–§AL; fill the inventory's `M?` targets from Appendix A; pass m-23 to SPEC-010's reviewer and m-26, m-36 to SPEC-001's next revision.

## Appendix A. Inventory IDs → milestones, item by item
**Regenerated by R2b with a script** (R2's copy was not written before the interruption). The script read every ID row of `FEATURE_INVENTORY.md` Draft 1 (Categories 1–5) and the group rows of `ROADMAP.md` §7a (ranges "X-nnn to X-nnn" expanded; the BUG row split at each arrow), then applied per-ID refinements taken from the milestone scopes in `ROADMAP.md` §2 where a group row names several milestones (for example Recent files FIL-027 → M12; templates → M15; Fill with slashes → M17). Result: 772 IDs (771 items plus the retired FIL-002), **none without a milestone, rule or recorded reason**. "Feature" is the inventory's wording, shortened. "M01, M02; UI M13" = engine in M01 and M02, interface in M13; "(UI …)" names the milestone that gives a headless feature its interface; "Rule" = a constraint checked at every milestone.

| ID | Feature (shortened) | Milestone(s) |
|---|---|---|
| NOT-001 | Big Band Harmony and Orchestration System: Tools › Arranging › Harmonise … | M18 |
| NOT-002 | Note entry by mouse, computer keyboard and MIDI keyboard, with note-input … | M02 engine, M13 UI |
| NOT-003 | Note editing: change pitch and duration, insert, delete, move notes between … | M01, M02; UI M13 |
| NOT-004 | All standard durations (at least whole to 64th), dotted and double-dotted … | M01, M02; UI M13 + M06 (UI M13) |
| NOT-005 | Ties, including across barlines and systems | M01, M02; UI M13 + M06 (UI M13) |
| NOT-006 | Tuplets (triplets and others, nested) | M01, M02; UI M13 + M06 (UI M13) |
| NOT-007 | Beaming by beat and metre, with manual override (break and join beams) | M06 (UI M13) |
| NOT-008 | Articulations: staccato, staccatissimo, tenuto, accent, marcato (rooftop … | M06 (UI M13) + M07 (playback M09; UI M13) |
| NOT-009 | Clefs and clef changes, with courtesy clefs | M06 (UI M13) |
| NOT-010 | Key signatures and key changes; initial key chosen in New Score | M06 (UI M13) |
| NOT-011 | Time signatures and changes; initial time signature chosen in New Score | M06 (UI M13) |
| NOT-012 | Transpose a selection or the score; written-pitch and concert-pitch display | M01, M02; UI M13 |
| NOT-013 | Chord symbols: entry, display, transposition with the instrument | M07 (playback M09; UI M13) |
| NOT-014 | Built-in chord identification (no separate plug-in), reachable through the … | M17 |
| NOT-015 | Lyrics: verses, hyphens, extenders, melismas; Copy lyrics command | M07 (playback M09; UI M13) |
| NOT-016 | Text: staff, system, tempo, rehearsal marks, frame text (title, subtitle, … | M07 (playback M09; UI M13) |
| NOT-017 | Dynamics (ppp–fff and others) and hairpins | M07 (playback M09; UI M13) |
| NOT-018 | Expression and playing-technique text (e.g. "mute") | M07 (playback M09; UI M13) |
| NOT-019 | Instrument changes on a staff (doublings, e.g. Alto Sax ↔ Flute) | M07 (playback M09; UI M13) |
| NOT-020 | Transposing instruments, including E♭, B♭ and octave-transposing (guitar, … | M06 (UI M13) |
| NOT-021 | Multiple voices per staff; Voices command (exchange, move) | M01, M02; UI M13 |
| NOT-022 | Repeats, voltas, D.C., D.S., Segno, Coda, To Coda, Fine | M07 (playback M09; UI M13) |
| NOT-023 | Multimeasure rests | M06 (UI M13) |
| NOT-024 | Drum-kit notation on a five-line staff with a drum-kit map; unpitched … | M07 (playback M09; UI M13) |
| NOT-025 | Guitar notation, tablature (guitar + tab, tab only) and chord diagrams | M07 (playback M09; UI M13) |
| NOT-026 | Orchestral, jazz and contemporary notation in general | M07 (playback M09; UI M13) |
| NOT-027 | Palettes of notation symbols; custom palette items | M02 engine, M13 UI |
| NOT-028 | Selection (single, range, list), copy, paste, undo, redo | M01, M02; UI M13 |
| NOT-029 | Courtesy accidentals built into the notation engine (no plug-in), with an … | M06 (UI M13) |
| NOT-030 | Linked musical passages | M02 engine, M13 UI |
| NOT-031 | Non-AI harmonisation from a melody and chord symbols: deterministic, … | M18 |
| NOT-032 | Technique: four-voice closed voicing downward from the lead: ≥ minor third … | M18 |
| NOT-033 | Trumpet ranges: altissimo always loud; a professional lead reaches about … | M18 |
| NOT-034 | Saxophone section voicings, nine from tight to spread (ARR-042 to ARR-050), … | M18 |
| NOT-035 | The owner's arranging preferences preserved: the decisions in ARR-008 to … | M18 |
| NOT-036 | Grace notes (before and after) | M06 (UI M13) |
| NOT-037 | Ornaments and trills, with trill lines | M07 (playback M09; UI M13) |
| NOT-038 | Tremolos (single- and two-note) | M07 (playback M09; UI M13) |
| NOT-039 | Jazz articulation symbols: falls, doits, scoops, plops, lifts/rips, smears, … | M07 (playback M09; UI M13) |
| NOT-040 | Fermatas, breath marks, caesuras | M07 (playback M09; UI M13) |
| NOT-041 | Ottava lines and pedal markings | M07 (playback M09; UI M13) |
| NOT-042 | Cross-staff notes and beams | M06 (UI M13) |
| NOT-043 | Cue notes | M07 (playback M09; UI M13) |
| NOT-044 | Slash notation: Fill with slashes, rhythmic slashes | M07 (display), M17 (Fill with slashes) |
| NOT-045 | Figured bass and Roman-numeral analysis | M07 (playback M09; UI M13) |
| NOT-046 | Fingering, string numbers, bowing marks | M07 (playback M09; UI M13) |
| NOT-047 | Pickup (anacrusis) measure created from New Score; irregular measures | M01, M02; UI M13 |
| NOT-048 | Explode and Implode (split chords across staves; combine staves) | M02 engine, M17 command |
| NOT-049 | Find and Select… dialog (e.g. every staccato eighth in one instrument) | M02 engine, M13 UI |
| NOT-050 | Add, remove and reorder instruments; staff visibility | M01, M02; UI M13 |
| NOT-051 | Microtonal accidentals | M06 (UI M13) |
| NOT-052 | Contemporary notation: feathered beams, aleatoric boxes, graphic notation | M07 (playback M09; UI M13) |
| NOT-053 | Custom staff types (line count, notehead sets, percussion maps) | M07 (playback M09; UI M13) |
| NOT-054 | Arpeggios | M07 (playback M09; UI M13) |
| NOT-055 | Chord-symbol styles (incl. handwritten-style chord symbols) | M07 (playback M09; UI M13) |
| NOT-056 | Enharmonic respelling | M01, M02; UI M13 |
| NOT-057 | Unlimited undo history; optionally kept after saving | M01, M02; UI M13 |
| NOT-058 | Courtesy-accidental presets Off / Standard / Thorough | M06 (UI M13) |
| NOT-059 | Customisable courtesy-accidental rules, each with a small live example | M06 (UI M13) |
| NOT-060 | Courtesy accidentals update automatically when notes are edited | M06 (UI M13) |
| NOT-061 | Courtesy accidentals score on/off toggle in a menu | M06 (UI M13) |
| NOT-062 | Regroup rhythms (re-notate durations by metre) | M01, M02; UI M13 |
| NOT-065 | Measures: insert, append, delete; Remove empty trailing measures | M01, M02; UI M13 |
| NOT-066 | Rehearsal marks, with Resequence rehearsal marks | M07 (playback M09; UI M13) |
| NOT-067 | Find and Select criteria: element type, instrument, staff, voice, pitch range … | M02 engine, M13 UI |
| NOT-068 | Find and Select: combined criteria, live match count before selecting, saved … | M02 engine, M13 UI |
| NOT-069 | Select similar (whole score, same staff, in range); select by type, staff, … | M02 engine, M13 UI |
| NOT-070 | Selection filter (which voices and element types a range selection includes) | M02 engine, M13 UI |
| NOT-072 | Jazz-turn palette item, findable by "jazz" and "jazz turn" | M02 engine, M13 UI |
| NOT-073 | Ossia staves | M07 (playback M09; UI M13) |
| NOT-076 | Tacet indications, including "tacet al fine" | M08 |
| NOT-079 | Realise chord symbols (write chord symbols out as notes) | M17 |
| NOT-080 | Unroll repeats (write repeated sections out) | M17 (uses M09 repeat unrolling) |
| NOT-081 | When the music font has no jazz-turn glyph, the symbol is drawn from a … | M07 (playback M09; UI M13) |
| NOT-082 | Independent score data model (score, players and instruments, staves, voices, … | M01, M02; UI M13 |
| NOT-083 | Independent editing operations with undo and redo for every operation | M01, M02; UI M13 |
| NOT-084 | Polymetre: different time signatures per staff; local time signatures | M06 (aligned local meters, SPEC-001 v0.2); M23 if the owner wants non-aligned polymeter (SPEC-001 Q-02) |
| NOT-085 | Harp pedal diagrams, percussion sticking, shape-note noteheads | M07 (playback M09; UI M13) |
| NOT-086 | Step-time entry from an on-screen keyboard or fretboard | M02 engine, M13 UI |
| ENG-001 | Music symbols drawn at the size and proportions their font defines, on screen … | M05 |
| ENG-002 | Automatic engraving of all notation | M06 |
| ENG-003 | Page and system layout: system and page breaks, keep-together marks, system … | M06 |
| ENG-004 | Staff and system distances: within an instrument, within a section, between … | M06 |
| ENG-005 | Improved collision avoidance, using exact outlines, between items of … | M07 (style UI M13) |
| ENG-006 | Beam placement (slopes, positions) | M06 |
| ENG-007 | Slur and tie placement | M07 (style UI M13) |
| ENG-008 | Articulation placement | M07 (style UI M13) |
| ENG-009 | Text and symbol positioning | M07 (style UI M13) |
| ENG-010 | Manual layout adjustments: drag, offsets, automatic placement off | M07 (style UI M13) |
| ENG-011 | Page sizes: Letter, 9×12, 11×17 portrait and landscape, A4, B4, A3, custom … | M08 (UIs M13) |
| ENG-012 | 11 × 17 in landscape page format | M08 (UIs M13) |
| ENG-013 | Part extraction and linked parts | M08 (UIs M13) |
| ENG-014 | Apply Part Layout…: copy one part's layout to other parts | M08 (UIs M13) |
| ENG-015 | PDF export and printing | M05 (PDF), M12 (printing) |
| ENG-016 | Music fonts and SMuFL symbols | M05 |
| ENG-017 | Live condensing in the full score (the owner's final gate; replaces the … | M16 |
| ENG-018 | Condensing reversible and controllable at every level: whole score, group, … | M16 |
| ENG-019 | On/off control: turning condensing off shows every player separately at once … | M16 |
| ENG-020 | Title-page alignment | M08 (UIs M13) |
| ENG-021 | Engraving to professional music-preparation standards (AFM copying … | M06 |
| ENG-022 | Joint layout system: collision avoidance, rule-based engraving overrides and … | M07 (style UI M13) |
| ENG-023 | Engraving presets: save and reuse the user's own | M07 (style UI M13) |
| ENG-024 | Optical note spacing with adjustable spacing ratio | M06 |
| ENG-025 | Vertical justification of staves and systems on the page | M06 |
| ENG-026 | Brackets, braces and barline grouping by section | M06 |
| ENG-027 | Instrument names: long on the first system, short afterwards | M06 |
| ENG-028 | Bar numbers (every system, or every bar in parts, by choice) | M06 |
| ENG-029 | Headers, footers, page numbers, copyright line | M08 (UIs M13) |
| ENG-030 | Hide empty staves in systems | M06 |
| ENG-031 | System dividers | M08 (UIs M13) |
| ENG-032 | Lyric spacing: hyphen and extender spacing; consistent lyric line spacing … | M07 (style UI M13) |
| ENG-033 | "Jazz handwritten look" vs "Standard engraved look": music font, matching … | M07 (style UI M13) |
| ENG-034 | Text styles editable per text type | M07 (style UI M13) |
| ENG-035 | Part-specific layout and formatting independent of the score | M08 (UIs M13) |
| ENG-036 | Several movements ("flows") in one project, each with its own title and … | M06 (each flow starts a system), M08 (flow titles, numbering) |
| ENG-037 | Graphics export (PNG, SVG) of pages | M05 |
| ENG-038 | Print preview; printing to system printers, with booklet and two-sided options | M12 (options M15) |
| ENG-041 | Independent engraving, layout and rendering engine | M06 |
| ENG-042 | Engraving-rule scope: whole score, one instrument, or one family (woodwind, … | M07 (style UI M13) |
| ENG-043 | Engraving rules can control: placement above/below; minimum distances; shape … | M07 (style UI M13) |
| ENG-044 | Engraving-rule presets: Standard, Jazz big band, Choral, Orchestral | M07 (style UI M13) |
| ENG-045 | Rules saved with the score only when changed; rule changes undoable | M07 (style UI M13) |
| ENG-046 | Collision pairs handled: dynamics vs lyrics, articulations vs slurs and ties, … | M07 (style UI M13) |
| ENG-047 | Collision priority (the more important item stays): notes > articulations > … | M07 (style UI M13) |
| ENG-048 | Moving item tries a small vertical move, then a limited sideways move, then a … | M07 (style UI M13) |
| ENG-049 | Magnetic rows: items of one kind line up across a system (dynamics with … | M07 (style UI M13) |
| ENG-050 | Sideways nudging of text-like items (dynamics, expressions, staff text, chord … | M07 (style UI M13) |
| ENG-051 | Layout steadiness: positions computed from defaults each time (no creep); … | M07 (style UI M13) |
| ENG-052 | Manual overrides always win: a dragged item, or one with automatic placement … | M07 (style UI M13) |
| ENG-053 | Magnetic layout defaults: on for new scores, off for existing scores; with … | M07 (style UI M13) |
| ENG-054 | One style page: magnetic layout on/off (and each behaviour), sideways limit, … | M07 (style UI M13) |
| ENG-055 | Layout interactions: condensed staves take part like ordinary staves; … | M07 (style UI M13) |
| ENG-056 | Further magnetic behaviours: tempo, rehearsal and system text stack … | M07 (style UI M13) |
| ENG-057 | Detailed control of note spacing, measure spacing and element positioning | M06 + M07 (style UI M13) |
| ENG-058 | Page classes: US or A sizes by user preference (Letter → A4, 9×12 → B4, 11×17 … | M08 (UIs M13) |
| ENG-059 | Page size by ensemble: Letter (general, choral, solo, lead sheet, Jazz Combo, … | M08 (UIs M13) |
| ENG-060 | Apply Part Layout dialog: choose the source (preset when opened from a part); … | M08 (UIs M13) |
| ENG-061 | Apply Part Layout copies: system and page breaks, keep-together marks, system … | M08 (UIs M13) |
| ENG-062 | Apply Part Layout never copies notes, markings, text, chord symbols, repeats, … | M08 (UIs M13) |
| ENG-063 | Apply Part Layout replaces the destination's layout items (no mixing); … | M08 (UIs M13) |
| ENG-064 | Apply Part Layout copies page and spacing settings by default (left untouched … | M08 (UIs M13) |
| ENG-065 | Breaks inside multimeasure rests copied by default, with a warning and a … | M08 (UIs M13) |
| ENG-066 | Before applying, each part shows ✓ Matches or ⚠ Partly, with plain sentences … | M08 (UIs M13) |
| ENG-067 | Apply Part Layout: one undo step, per-part report, one-off copy (no ongoing … | M08 (UIs M13) |
| ENG-068 | Align left / centre / right, top / centre / bottom, centre on both axes; … | M08 (UIs M13) |
| ENG-069 | Align to Page / Margins (default) / Each other (2+ items); several items move … | M08 (UIs M13) |
| ENG-070 | Alignment commands in a Format › Align submenu, the right-click menu and a … | M08 (UIs M13) |
| ENG-071 | Alignable: frame text, images, free text (horizontal only); never moved: … | M08 (UIs M13) |
| ENG-072 | Items on different pages aligned page by page; a move that pushes text … | M08 (UIs M13) |
| ENG-073 | Alignment guarantees: positions only (no size, font or aspect change); one … | M08 (UIs M13) |
| ENG-074 | Page turns… (Format menu): page-turn optimisation for parts with long rests | M08 (UIs M13) |
| ENG-075 | Page turns: Preview, then apply to this part or all parts; user's own page … | M08 (UIs M13) |
| ENG-076 | Page-turn analysis: find turn boundaries (after odd pages in two-sided … | M08 (UIs M13) |
| ENG-077 | Page-turn review dialog with reasons and a preview per part; honest warning … | M08 (UIs M13) |
| ENG-078 | Music font is a style setting, changeable at any time without rebuilding the … | M05 |
| ENG-079 | Bundled extra fonts Sebastian, Eugene, Leipzig (SIL OFL), after a coverage … | M05 |
| ENG-080 | Font chooser showing samples | M15 (fonts from M05) |
| ENG-081 | Finale fonts are not bundled; Jubelle uses them if the user installed them | M05 |
| ENG-082 | House styles, one per ensemble type (orchestral; concert and brass band; big … | M08 (UIs M13) |
| ENG-083 | Notes and rhythm: spacing proportional to duration; no accidental or dot … | M06 |
| ENG-084 | Stem directions by staff position; voices up and down; two-voice rests kept … | M06 |
| ENG-085 | Simplest enharmonic spelling; range warnings (professional and comfortable); … | M06 |
| ENG-086 | Instrumental dynamics below the staff, vocal dynamics above | M07 (style UI M13) |
| ENG-087 | Dynamics, hairpins and text aligned on one line through a phrase; … | M07 (style UI M13) |
| ENG-088 | A dynamic at the first entry and after long rests; hairpins start or end at a … | M07 (style UI M13) |
| ENG-089 | Articulations on the notehead side, inside or outside slurs by rule | M07 (style UI M13) |
| ENG-090 | Tempo marking at the start; tempo and rehearsal marks above the system | M07 (style UI M13) |
| ENG-091 | Title and composer/arranger on the first page; bar numbers (every system, or … | M06 |
| ENG-092 | Numbered parts for players with the same name; short names on later systems | M08 (UIs M13) |
| ENG-093 | Multimeasure rests in parts, broken at rehearsal marks, double bars, and key, … | M08 (UIs M13) |
| ENG-094 | Cues after long rests; page turns only where the player has time | M08 (UIs M13) |
| ENG-095 | The same system breaks across a section's parts (Apply Part Layout) | M08 (UIs M13) |
| ENG-096 | Parts 9×12 or Letter; scores 11×17 for large ensembles | M08 (UIs M13) |
| ENG-097 | Cue and ossia sizes against a house-style table | M08 (UIs M13) |
| ENG-098 | Courtesy clefs and keys at page turns in parts | M08 (UIs M13) |
| ENG-099 | Part title pages with instrument and doubling | M08 (UIs M13) |
| ENG-100 | One "Prepare parts" step for every part | M08 (UIs M13) |
| ENG-101 | The owner's visual review of printed parts | M08 (UIs M13) |
| ENG-102 | Font compatibility test before accepting any font: it loads; a coverage score … | M05 |
| ENG-103 | Font picker in Style and New Score: real musical excerpts; filters for … | M15 (fonts from M05) |
| ENG-104 | A missing font gives a clear notice and is never silently replaced in the … | M05 |
| ENG-105 | Owner's font wish list (F1): Finale Jazz, Finale Ash, Finale Engraver, … | M05 |
| ENG-106 | Music fonts in current Jubelle: Leland (default), Bravura, Petaluma, … | M05 |
| ENG-107 | Apply Part Layout for a range of bars | M08 (UIs M13) |
| ENG-109 | Joint layout costs no more than about 10% extra layout time on a 39-staff … | M07 (style UI M13) |
| ENG-111 | SMuFL conformance: glyphs by SMuFL name, font metadata (anchors, bounding … | M05 |
| ENG-112 | Engraving regression tests against reference images, per font and per template | M06 |
| ENG-113 | Vector PDF with embedded (subset) fonts and document metadata; archival PDF … | M05 |
| ENG-114 | Default music font for Jubelle Next | M05 |
| PLY-001 | Swing playback engine with research-based feels | M09 (UI M13/M14) |
| PLY-002 | Playback and audio-export quality improvements | M10 (UI M14/M15) |
| PLY-003 | Playback engine | M10 (UI M14/M15) |
| PLY-004 | Mixer: volume, pan, mute, solo per instrument; VST3 effects as mixer channels | M10 (UI M14/M15) |
| PLY-005 | Sound selection per instrument | M10 (UI M14/M15) |
| PLY-006 | SoundFont playback (SF2, SF3) | M10 (UI M14/M15) |
| PLY-007 | Other sound-library formats supported where feasible (beyond SoundFont, SFZ … | M23 |
| PLY-008 | VST3 instrument and effect hosting (Windows) | M11 (UI M14) |
| PLY-009 | MIDI input (note entry; tempo tapping by MIDI key or sustain pedal) | M10 (UI M14/M15) |
| PLY-010 | MIDI output to external devices | M10 (UI M14/M15) |
| PLY-011 | Tempo playback: tempo marks, changes, ritardando/accelerando, fermatas | M09 (UI M13/M14) |
| PLY-012 | Dynamics playback ppp–fff by decibels and instrument family; VST3 instruments … | M09 (UI M13/M14) |
| PLY-013 | Articulation playback dialog (score-wide, saved in the score): staccato, … | M09 (UI M13/M14) |
| PLY-014 | Articulation playback for a passage (selection) | M09 (UI M13/M14) |
| PLY-015 | Expression playback: hairpins, sustained-note dynamics, expression and … | M09 (UI M13/M14) |
| PLY-016 | Swing playback musically right and at least as good as the base program's in … | M09 (UI M13/M14) |
| PLY-017 | Repeats and navigation marks played back correctly | M09 (UI M13/M14) |
| PLY-018 | Audio synchronisation: a score aligned to an audio track | M23 |
| PLY-019 | Native video export (MP4) of the score synchronised with playback, built in, … | M15 |
| PLY-020 | Realistic instrument playback overall | M10 (UI M14/M15) |
| PLY-021 | Jubelle Next's own default sound set covering every template instrument (the … | M10 (UI M14/M15) |
| PLY-022 | Expression maps: playing techniques and articulations mapped to library key … | M09 (UI M13/M14) |
| PLY-023 | Humanisation (timing and velocity variation), off by default | M09 (UI M13/M14) |
| PLY-024 | Swing feels: Straight; Light, Medium, Heavy (tempo-dependent: a low tempo, a … | M09 (UI M13/M14) |
| PLY-025 | Metronome click and count-in | M10 (UI M14/M15) |
| PLY-026 | Loop playback of a selection | M14 |
| PLY-027 | Playback cursor follows the score | M14 |
| PLY-028 | Effects per channel and master: reverb, EQ, compression | M10 (UI M14/M15) |
| PLY-029 | Real-time and step-time MIDI recording | M13 |
| PLY-030 | Audio device, buffer size and sample-rate settings; WASAPI and Core Audio; … | M10 (UI M14/M15) |
| PLY-031 | Export individual instrument parts as audio | M10 (UI M14/M15) |
| PLY-032 | Tuning systems and temperaments | M09 (UI M13/M14) |
| PLY-033 | Playback of ornaments, trills, tremolos, arpeggios and grace notes | M09 (UI M13/M14) |
| PLY-034 | Chord-symbol playback | M09 (UI M13/M14) |
| PLY-035 | Faster-than-real-time offline rendering, including plug-ins | M10 (UI M14/M15) |
| PLY-036 | Dedicated Basie swing with band roles (drums, horns, rhythm section) | M09 (UI M13/M14) |
| PLY-037 | Automatic swing marking when swing is on: text only / text plus equation (two … | M09 (UI M13/M14) |
| PLY-038 | Falls and doits in real time, by instrument, tempo and register; fade during … | M09 (UI M13/M14) |
| PLY-039 | Playback of other jazz articulations (bend, lift/rip, smear, flip, valve … | M09 (UI M13/M14) |
| PLY-040 | Jazz turn plays a real turn (upper, main, lower, main) into the note, timed … | M09 (UI M13/M14) |
| PLY-041 | Articulation playback precedence: passage → instrument → whole score → … | M09 (UI M13/M14) |
| PLY-042 | Falls, doits, scoops, plops, lifts, smears, bends: start, range, length, … | M09 (UI M13/M14) |
| PLY-043 | Articulation playback responds to tempo and note duration, with sensible … | M09 (UI M13/M14) |
| PLY-044 | Per-instrument articulation playback overrides (e.g. shorter staccato for … | M09 (UI M13/M14) |
| PLY-045 | Passage override = hidden, never-printed playback line per instrument over … | M09 (UI M13/M14) |
| PLY-047 | Right-click › Articulation Playback for Selection…: popup listing only … | M09 (UI M13/M14) |
| PLY-048 | Articulation Playback dialog Passages tab: list with Go to and Remove; … | M09 (UI M13/M14) |
| PLY-050 | Playback settings never change written notation or its appearance | M09 (UI M13/M14) |
| PLY-051 | Playback repeat controls: "Play this repeat" per repeated section and volta; … | M09 (UI M13/M14) |
| PLY-052 | Even built-in levels: perceived loudness at three pitches, acoustic roles, … | M09 (UI M13/M14) + M10 (UI M14/M15) |
| PLY-053 | Gain method: a defined test note per instrument at about −20 dBFS RMS; … | M09 (UI M13/M14) + M10 (UI M14/M15) |
| PLY-054 | Plug-in instrument and preset chosen per instrument, saved with the score's … | M11 (UI M14) |
| PLY-055 | SFZ libraries through an SFZ player plug-in | M10 (UI M14/M15) |
| PLY-057 | Record tempo… (Playback menu), tapping only: space bar or any key, mouse … | M14 |
| PLY-059 | Recorded tempo hidden in print and PDF; survives save and reopen; re-editable … | M09 (UI M13/M14) |
| PLY-060 | Glissando "Slide starts at" (0–90% of the first note) and a "Speed" curve, at … | M09 (UI M13/M14) |
| PLY-061 | File › Export drum stems…: individual drum-kit components exported … | M10 (UI M14/M15) |
| PLY-062 | Sound sources status and Reload sounds commands | M10 (UI M14/M15) |
| PLY-063 | A built-in General-MIDI-style SoundFont, level-balanced | M10 (UI M14/M15) |
| PLY-064 | Instrument- and symbol-specific falls: trumpet rough and smooth, trombone … | M09 (UI M13/M14) |
| PLY-065 | Fall length in milliseconds, scaled by tempo and register; small repeatable … | M09 (UI M13/M14) |
| PLY-066 | A pitch bend on one note never affects other notes sounding on the same … | M09 (UI M13/M14) |
| PLY-067 | Playback › Repeats… dialog: every repeated section (bars, rehearsal letters) … | M09 (UI M13/M14) |
| PLY-068 | Properties "Repeat playback" section on any repeat barline, volta, jump … | M09 (UI M13/M14) |
| PLY-069 | D.C. and D.S. jumps keep their own "play repeats" option | M09 (UI M13/M14) |
| PLY-070 | Recorded tempo: correct single points in a list; one Undo removes the whole … | M14 |
| PLY-071 | "Follow me" on/off (tap-driven playback) | M23 |
| PLY-072 | Recorded tempo lane in the Timeline: view, change and remove points | M14 |
| PLY-073 | Smoothing between taps keeps real rubato and ignores jitter, adjustable … | M14 |
| PLY-074 | Drum components: kick, snare, closed hi-hat, open hi-hat, hi-hat pedal, high … | M10 (UI M14/M15) |
| PLY-075 | Custom stem groups: create, rename, delete groups; move components between … | M10 (UI M14/M15) |
| PLY-076 | Reusable stem-grouping presets | M10 (UI M14/M15) |
| PLY-077 | Export individual and grouped components together (e.g. Kick.wav, Snare.wav, … | M10 (UI M14/M15) |
| PLY-079 | Swing amount shown as a ratio and a percentage; eighths or sixteenths can be … | M09 (UI M13/M14) |
| PLY-080 | Swing applies to the whole score, from a point (a swing text with a feel … | M09 (UI M13/M14) |
| PLY-081 | Swing is playback-only: written eighths remain unchanged | M09 (UI M13/M14) |
| PLY-082 | Swing handles different tempos and musical contexts | M09 (UI M13/M14) |
| PLY-083 | Swing presets clearly and audibly distinct (Light, Medium, Basie, Heavy) | M09 (UI M13/M14) |
| PLY-084 | A swing text marking never silently overrides the feel the user chose; … | M09 (UI M13/M14) |
| PLY-085 | Swing marking drawn at metronome-mark size | M09 (UI M13/M14) |
| PLY-086 | Compact swing dialog with presets and an "Edit values…" section; saved custom … | M09 (UI M13/M14) |
| PLY-087 | Swing marking in Properties: the feel it plays, with a link to Swing settings | M09 (UI M13/M14) |
| PLY-088 | Jazz turn in Properties shows the score default next to the note's own value | M09 (UI M13/M14) |
| PLY-089 | Per-glissando start (percentage or musical position, e.g. "beat 4") stored on … | M09 (UI M13/M14) |
| PLY-090 | On-screen glissando timing bar (never printed) | M09 (UI M13/M14) |
| PLY-091 | Stepped (chromatic or white-key) glissandos for piano and harp hold the first … | M09 (UI M13/M14) |
| PLY-092 | No pitch jumps: per-instrument plug-in bend range; wide glides split into … | M09 (UI M13/M14) |
| PLY-093 | Glissandos aim at swung onsets and work with accents and falls on the target; … | M09 (UI M13/M14) |
| PLY-094 | Realistic big band (saxes especially) through commercial or … | M11 (UI M14) |
| PLY-095 | Clear message when a plug-in can't load: the file, the reason, what to try | M11 (UI M14) |
| PLY-096 | Rescan plug-ins | M11 (UI M14) |
| PLY-097 | Per-plug-in enable and disable; audio and scripting plug-ins listed on one … | M11 (UI M14) |
| PLY-098 | Key switches for articulations in VST3 libraries (staccato, falls, mutes) | M11 (UI M14) |
| PLY-099 | Per-instrument level trims for VST3 instruments | M11 (UI M14) |
| PLY-100 | Plain explanation when a third-party sound engine can't play in Jubelle … | M11 (UI M14) |
| PLY-101 | Video shows static, printed-looking pages on white paper, each filling the … | M15 |
| PLY-102 | No cursor or interface elements by default; "Show playback cursor" option, … | M15 |
| PLY-103 | No title screen: the lead-in is the first page itself, silent for the lead-in … | M15 |
| PLY-104 | No ending screen ("Made with…" removed); pages change only at page turns | M15 |
| PLY-105 | Page choice: single pages, ranges, exclusions, custom order, repeats | M15 |
| PLY-106 | Page-sequence builder: strip of page thumbnails to tick; ordered list to … | M15 |
| PLY-107 | Preview playing the first seconds of each sequence entry | M15 |
| PLY-108 | Sound follows skipped and repeated pages, with a short (~20 ms) crossfade at … | M15 |
| PLY-109 | Video audio quality has its own setting, not borrowed from MP3 | M15 |
| PLY-110 | Automatic WAV-against-MP4 comparison: timing, pitch, sample rate, channels, … | M15 |
| PLY-111 | Video handles repeats, D.C., D.S., Coda and To Coda | M15 |
| PLY-112 | Video resolution, frame rate and audio quality customisable; rendered in the … | M15 |
| PLY-113 | Video export built in: normal menus, no plug-in, no external video … | M15 |
| PLY-114 | Limiter latency of a few milliseconds, with audio and video kept in step | M10 (UI M14/M15) |
| PLY-115 | Audio Units plug-ins (macOS) | M21 if prioritised, else M23 |
| PLY-116 | CLAP plug-ins (candidate after VST3) | M21 if prioritised, else M23 |
| PLY-117 | LV2 plug-ins (low priority) | M23 |
| PLY-118 | VST2 not supported (no longer licensable) | M11 (UI M14) |
| PLY-119 | No plug-in format is called compatible until it is built and tested | M11 (UI M14) |
| PLY-120 | SFZ player (sfizz, BSD-2-Clause) built in, rather than only as a plug-in | M10 (UI M14/M15) |
| PLY-121 | Free sound libraries recommended to users, not bundled unless redistributable … | M10 (UI M14/M15) |
| PLY-122 | Sample-based falls through plug-in libraries with key switches (to … | M11 (UI M14) |
| PLY-123 | Role-aware Basie model: ride and hi-hat on the drummer curve; horns on a … | M09 (UI M13/M14) |
| PLY-124 | Basie horn phrasing in playback only: unmarked quarters short; eighths long … | M09 (UI M13/M14) |
| PLY-125 | Feel characters: Light (soloist-like), Medium (moderate triplet feel), Heavy … | M09 (UI M13/M14) |
| PLY-126 | Swing specification grounded in cited public literature (Friberg & Sundström … | M09 (UI M13/M14) |
| PLY-127 | Research another professional application's published swing controls before … | M09 (UI M13/M14) |
| PLY-128 | Swing tested at 80, 120, 160, 200 and 240 bpm with measured ratios, then the … | M09 (UI M13/M14) |
| PLY-129 | Recorded tempo drives tempo-dependent swing; tested together | M09 (UI M13/M14) |
| PLY-130 | Tempo recording of a chosen passage or the whole score, with a count-in, … | M14 |
| PLY-131 | Select a stretch of recorded tempo and choose its transition (steady, … | M14 |
| PLY-132 | Re-record bars N–M with smooth joins; printed tempo markings untouched; … | M14 |
| PLY-133 | Recorded tempo: one tempo per written bar first; repeat-aware later | M14 |
| PLY-134 | Tap-driven "follow me" playback with delay calibration on real hardware … | M23 |
| PLY-135 | MIDI tap input with delay calibration | M14 |
| PLY-136 | No camera conducting, hand or motion tracking or gesture recognition | Rule (excluded; never built) |
| PLY-137 | Hybrid audio: real time where interaction needs it; cached rendering only … | M10 (UI M14/M15) |
| PLY-138 | The owner's listening test: the 40-bar big-band chart and a ballad, judged on … | M10 (UI M14/M15) |
| PLY-139 | Articulation passage overrides applied in MIDI export (not for now; audio … | M09 (UI M13/M14) |
| PLY-140 | Dynamic in Properties shows what it plays as (dB relative to mf for this … | M13 / M14 |
| PLY-141 | Properties for falls, doits, scoops, plops, lifts, smears, bends (start, … | M13 / M14 |
| PLY-143 | Independent playback and audio engine | M09 (UI M13/M14) |
| PLY-144 | MIDI 2.0 input and output where feasible | M23 |
| PLY-145 | VST3 hosting on macOS as well as Windows | M11 (UI M14) |
| PLY-146 | Plug-in isolation: a crashing plug-in cannot crash Jubelle or lose the score | M11 (UI M14) |
| FIL-001 | Audio export in WAV, FLAC, MP3, OGG and AAC | M10 (dialogs M15) |
| FIL-002 | (retired) | retired (merged into APP-016) |
| FIL-003 | Native Jubelle Next project format (Jubelle's own design) | M03 |
| FIL-004 | Open scores made in current Jubelle (base-program format) | MX-01 (DN-04; until then MusicXML) |
| FIL-005 | MusicXML import | M04 |
| FIL-006 | MusicXML export | M04 |
| FIL-007 | MIDI import | M04 |
| FIL-008 | MIDI export | M04 (file I/O), M09 (export from performance events) |
| FIL-009 | PDF export of score and parts | M05 (PDF back-end), M08 (parts), M15 (export dialogs) |
| FIL-010 | WAV export | M10 (dialogs M15) |
| FIL-011 | FLAC export | M10 (dialogs M15) |
| FIL-012 | MP3 export | M10 (dialogs M15) |
| FIL-013 | Compressed audio export through properly licensed encoders (AAC as shipped on … | M10 (dialogs M15) |
| FIL-014 | Reliable save | M03 |
| FIL-015 | Autosave | M03 |
| FIL-016 | Crash recovery (scores preserved on crash) | M03 |
| FIL-017 | Automatic backups into the project's Backups folder | M03 |
| FIL-018 | Compatibility testing with real-world scores; representative score corpus and … | M04 |
| FIL-019 | Opus audio export | M10 (dialogs M15) |
| FIL-020 | Batch export of score, all parts and combined parts in one step, into the … | M15 |
| FIL-021 | MNX import and export when the standard is mature | M23 |
| FIL-022 | Compressed and uncompressed MusicXML | M04 |
| FIL-023 | Optical music recognition (scanned PDF or images) | M23 |
| FIL-024 | Saving never corrupts the last valid version of a score | M03 |
| FIL-025 | Version history / snapshots of a score | M15 |
| FIL-026 | File-format versioning; warnings when a newer version's file is opened | M03 |
| FIL-027 | Recent files | M12 |
| FIL-028 | Import report; importing the same file twice does not duplicate it | M04 |
| FIL-029 | Score information: title, subtitle, composer, arranger, lyricist, copyright … | M01 data, M15 UI |
| FIL-030 | Noteflight import (via its exported files) | M04 |
| FIL-032 | Import files of the base program into Projects | MX-01 (DN-04; until then MusicXML) |
| FIL-033 | Compatibility with the base program: Jubelle-only data (recorded tempo, … | MX-01 (DN-04; until then MusicXML) |
| FIL-034 | Librarian export: numbered part file names (e.g. "03 Tenor Sax 1.pdf"), an … | M08 data, M15 UI |
| FIL-036 | Audio export settings: bit depth (16, 24, 32-bit float), sample rate (32, … | M10 (dialogs M15) |
| FIL-037 | Project files work between Windows and macOS | M03 |
| FIL-038 | Publish › Publish to YouTube… | M15 |
| FIL-039 | YouTube publishing: the user's own Google Cloud OAuth client; upload … | M15 |
| FIL-040 | Export settings pane scrolls; explanations wrap and are never cut; dialog … | M15 |
| FIL-041 | "Bit depth" (WAV, FLAC) and "Bit rate" (MP3, OGG, AAC) labelled separately, … | M15 |
| FIL-042 | Exported files actually have the chosen bit depth and sample rate, checked … | M10 (dialogs M15) |
| FIL-043 | Velocity-driven instruments don't sound darker in export than in the base … | M10 (dialogs M15) |
| FIL-044 | Safety limiter never crackles: look-ahead, smooth release, never above −1 … | M10 (dialogs M15) |
| FIL-045 | 16-bit exports dithered, repeatably | M10 (dialogs M15) |
| FIL-046 | Exports never clip | M10 (dialogs M15) |
| FIL-047 | Repeated exports of the same score are identical | M10 (dialogs M15) |
| FIL-048 | MusicXML/Noteflight import tested with the owner's real Noteflight exports | M04 |
| FIL-049 | Integrity check on open; damaged files repaired where possible; never silent … | M03 |
| FIL-052 | MusicXML 4.0 import and export with round-trip tests | M04 |
| FIL-053 | Standard MIDI File import and export (types 0 and 1) with tempo, key and time … | M04 |
| APP-001 | Report a Bug works reliably end to end | M19 (diagnostics M12; online sending M20) |
| APP-002 | Complete, independent user interface (not a copy of the base program's) | M12 |
| APP-003 | Menus (nine top-level menus) | M12 |
| APP-004 | Menu and Properties reorganisation (approved 17 Nov, not implemented) | M12 |
| APP-005 | Toolbars | M12 |
| APP-006 | Palettes | M13 |
| APP-007 | Properties (inspector) panel | M13 |
| APP-008 | Score canvas: page and continuous views, zoom, scroll | M12 |
| APP-009 | Timeline in the main window (inspired by a DAW marker timeline) | M14 |
| APP-010 | Keyboard shortcuts, set per workflow profile | M12 |
| APP-011 | Customisable workspaces (panel arrangements) | M12 |
| APP-012 | Projects library and project management | M03 engine, M15 UI |
| APP-013 | Window and document management (several scores open) | M12 |
| APP-014 | Templates offered at New Score | M15 (house styles M08) |
| APP-015 | Professional template set: refined general set (house styles, page sizes, … | M15 (house styles M08) |
| APP-016 | Big Band template: 5 saxophones, 4 trumpets, 4 trombones including bass … | M15 (house styles M08) |
| APP-017 | A jazz band template built from the owner's chart *I Just Might*, made from a … | M15 (house styles M08) |
| APP-018 | In that template, Alto Sax 3 and Hand Clap removed | M15 (house styles M08) |
| APP-019 | Preferences and settings | M12 |
| APP-020 | Accessibility (keyboard-only operation, scalable text, colour contrast) | M12 |
| APP-021 | Help menu gives access to the Learning Center | M19 (diagnostics M12; online sending M20) |
| APP-022 | Learning Center: 25 guides, 3 tutorials, shortcuts reference, search (e.g. … | M19 (diagnostics M12; online sending M20) |
| APP-023 | Help › Report a bug…: fields; up to 5 screenshots (PNG/JPEG, max 10 MB each); … | M19 (diagnostics M12; online sending M20) |
| APP-024 | Playback controls (transport) | M14 |
| APP-025 | Import and export interface | M15 (engines M04, M10) |
| APP-026 | Note entry and editing interface | M13 |
| APP-027 | Customisation beyond workspaces (toolbars, palettes, panels) | M13 |
| APP-028 | Windows support | M12 |
| APP-029 | macOS support (macOS app and disk image) | M12 |
| APP-030 | Works fully offline; online services (updates, crash sending, video upload, … | M12 |
| APP-031 | Editing at least as responsive as the base program; faster loading, saving, … | budgets from M01; certified M21 |
| APP-032 | Performance on large orchestral and large big-band scores, and scores with … | budgets from M01; certified M21 |
| APP-033 | Repeatable benchmarks on equivalent documents and operations (opening, … | budgets from M01; certified M21 |
| APP-034 | Web version: research only | research only (ARCH §1.2 non-goal; ARCH-R-64 keeps it possible) |
| APP-035 | New Score dialog: choose instruments and combinations, template, title, … | M15 |
| APP-036 | Command search (find any command by name) | M12 |
| APP-037 | Shortcut editor | M13 |
| APP-038 | Light and dark themes | M12 |
| APP-039 | Screen-reader support for menus, dialogs and score navigation | M12 |
| APP-040 | High-DPI interface; every dialog checked at 100–200% scaling | M12 |
| APP-041 | Split view and several views of one score | M12 |
| APP-042 | Status bar (selection, position, pitch) | M12 |
| APP-043 | Localisation-ready interface | M12 |
| APP-044 | Scripting plug-ins | M19 |
| APP-045 | Contextual tooltips and in-app tips | M19 |
| APP-046 | Sample and tutorial scores | M19 |
| APP-047 | Error messages that say what happened and how to recover | Rule (every milestone) |
| APP-048 | Export and print dialogs remember their last settings | M15 |
| APP-049 | Out-of-range note colouring by instrument range | M13 |
| APP-050 | Proofread score: runs on request; findings with severity (Error, Warning, … | M13 |
| APP-051 | Startup time targets (cold and warm) | budgets from M01; certified M21 |
| APP-052 | Project categories (e.g. Big Band - Jazz Band, Concert Band, Orchestra, Small … | M03 engine, M15 UI |
| APP-053 | A project folder per new score, named after the composition, containing the … | M03 engine, M15 UI |
| APP-054 | Export folders created with the project but no export generated … | M03 engine, M15 UI |
| APP-055 | Safe project management: rename updates the folder and project info; move … | M03 engine, M15 UI |
| APP-056 | New Score project integration: composition name (used for folder and file, … | M03 engine, M15 UI |
| APP-057 | Instrumentation always flexible: one instrument, two or more, a full ensemble … | M03 engine, M15 UI |
| APP-058 | Project pictures: one card picture per project (choose, position or … | M03 engine, M15 UI |
| APP-059 | Bring existing files into Projects: a slim "not in Projects" bar (Add to … | M03 engine, M15 UI |
| APP-061 | Plugins page (renamed from "Extensions"): install from file, open the … | M14 |
| APP-062 | Jubelle redesign applied to the whole interface; Jubelle startup screen | M12 |
| APP-063 | The name "Jubelle" everywhere: installer, Start menu, shortcuts, Programs … | M12 |
| APP-064 | Coexistence: installs and runs alongside other notation programs with its own … | M12 |
| APP-065 | No third-party getting-started, onboarding or promotion screens | M12 |
| APP-067 | Learning Center instrument ranges and transposition reference | M19 |
| APP-083 | Timeline: horizontal, toggled on and off, resizable, no separate window | M14 |
| APP-084 | Timeline shows structure: time signatures, tempo, rehearsal marks, keys, … | M14 |
| APP-085 | Timeline playhead (pink) moves in sync with playback | M14 |
| APP-086 | Rehearsal marks automatically become timeline markers at their exact … | M14 |
| APP-087 | Clicking a marker navigates the score to the exact location and scrolls it … | M14 |
| APP-088 | Custom timeline markers (right-click › Add marker here…): name, rename, move, … | M14 |
| APP-089 | Timeline zoom; easy navigation of long compositions; sections distinguished; … | M14 |
| APP-090 | Custom markers and recorded tempo sections share one "position in the score" … | M14 |
| APP-091 | Main project folder "[Name] Projects" created automatically on the Desktop at … | M03 engine, M15 UI |
| APP-092 | Project tags | M03 engine, M15 UI |
| APP-093 | Projects import asks once on first save ("Don't ask again for this file"); … | M03 engine, M15 UI |
| APP-094 | General templates: treble clef, bass clef, grand staff | M15 (house styles M08) |
| APP-095 | Choral templates: SATB; SATB + organ; SATB + piano; closed score (+ organ, + … | M15 (house styles M08) |
| APP-096 | Chamber templates: string quartet, wind quartet, wind quintet, sax quartet, … | M15 (house styles M08) |
| APP-097 | Solo templates: guitar, guitar + tab, guitar tab, piano | M15 (house styles M08) |
| APP-098 | Jazz templates: lead sheet, Big Band, jazz combo, Big Band + Vocal, Little … | M15 (house styles M08) |
| APP-099 | Popular templates: rock band, bluegrass band | M15 (house styles M08) |
| APP-100 | Band and percussion templates: concert band, small concert band, brass band, … | M15 (house styles M08) |
| APP-101 | Orchestral templates: classical orchestra, symphony orchestra, string … | M15 (house styles M08) |
| APP-102 | 11 Solo + Piano templates (violin, viola, cello, flute, oboe, B♭ clarinet, … | M15 (house styles M08) |
| APP-103 | New-template instrumentation: Big Band + Vocal (vocal above the rhythm … | M15 (house styles M08) |
| APP-104 | Blank custom score ("choose instruments") gets the general house style unless … | M15 (house styles M08) |
| APP-105 | Save as Template (name plus existing or new category); user-defined template … | M15 (house styles M08) |
| APP-106 | Proofread checks: range (amateur and professional), large leaps per family, … | M13 |
| APP-107 | Proofread preparation checks: long rest with no cue, no tempo, no title, no … | M13 |
| APP-108 | Proofread findings can appear as timeline markers | M14 |
| APP-109 | Works offline | M12 |
| APP-110 | Baseline timings on the owner's machine (open + PDF, open + MIDI, open + … | budgets from M01; certified M21 |
| APP-111 | Report a Bug: optionally attach the score (off by default; the last saved … | M19 (diagnostics M12; online sending M20) |
| APP-112 | Report a Bug: preview and "What is included" text; creates a ZIP and can show … | M19 (diagnostics M12; online sending M20) |
| APP-113 | Report a Bug privacy: removes home folder, user name, paths, file names and … | M19 (diagnostics M12; online sending M20) |
| APP-114 | Report a Bug diagnostics: application, system, hardware, engine, workflow … | M19 (diagnostics M12; online sending M20) |
| APP-115 | Online submission of bug reports | M20 |
| APP-116 | Big Band order: Alto 1, Alto 2, Tenor 1, Tenor 2, Bari; Trumpets 1–4 (B♭); … | M15 (house styles M08) |
| APP-117 | Big Band grouping: a bracket per horn section; the rhythm section bracketed … | M15 (house styles M08) |
| APP-118 | Big Band transpositions: altos and bari in E♭; tenors and trumpets in B♭; … | M15 (house styles M08) |
| APP-119 | Big Band layout: one system per page (18 staves), readable, room for chord … | M15 (house styles M08) |
| APP-120 | Big Band spacing: tighter within sections, wider between them, extra room … | M15 (house styles M08) |
| APP-121 | Big Band: 4–8 bars per system | M15 (house styles M08) |
| APP-122 | Big Band: long names on the first system, short after; large boxed rehearsal … | M15 (house styles M08) |
| APP-123 | Big Band parts: portrait Letter (or A4), multimeasure rests, slashes and … | M15 (house styles M08) |
| APP-124 | Big Band template judged on real music: sax soli in 16ths and 8ths; brass … | M15 (house styles M08) |
| APP-125 | Big Band template measured (bars per system, systems per page, no overflow, … | M15 (house styles M08) |
| APP-126 | The owner's preferred big-band layout is that of their own chart *I Just … | M15 (house styles M08) |
| APP-127 | Every template checked: conventional order, transpositions and clefs, names, … | M15 (house styles M08) |
| APP-128 | The owner's required template list: Big Band / Jazz Band, Jazz Combo, Concert … | M15 (house styles M08) |
| APP-129 | Templates for further ensembles | M15 (house styles M08) |
| APP-130 | Instrument ranges: families as collapsible sections (woodwinds, brass, … | M19 |
| APP-131 | Instrument ranges: ensemble presets read from the templates, in score order … | M19 |
| APP-132 | Instrument ranges: tick instruments in or out and save one's own selection | M19 |
| APP-133 | Instrument ranges: written and sounding columns; professional and comfortable … | M19 |
| APP-134 | Consistency pass over every dialog; compact dialogs | M19 |
| APP-135 | No visible base-program wording outside legal, file-format and compatibility … | M19 |
| APP-136 | Light theme reviewed | M19 |
| APP-137 | Menu principles: a compact set of top-level menus, none nearly empty; … | M12 |
| APP-138 | Automatic test that no command disappears from the menus | M12 |
| APP-139 | No separate Arrange menu (arranging commands in Tools submenus); icons on … | M12 |
| APP-140 | Commands placed: Import scores; Export (PDF, audio, video, MusicXML, MIDI), … | M12 |
| APP-141 | Layout commands Align and distribute, Stretch, Measures per system, Reset | M12 |
| APP-142 | Contextual Properties: only what belongs to the selection; where a default … | M13 |
| APP-143 | One shared multi-level Properties pattern, built once and used everywhere: … | M13 |
| APP-144 | Properties for a timeline marker (name, play from here, delete), a … | M14 |
| APP-145 | Score-wide settings stay central, not in Properties | M13 |
| APP-146 | Performance priority: fast, responsive work after startup; a longer launch is … | budgets from M01; certified M21 |
| APP-147 | Profile first: opening, editing, note entry and selection, scrolling and … | budgets from M01; certified M21 |
| APP-148 | Performance test scores: small, medium big band, large big band or … | budgets from M01; certified M21 |
| APP-149 | Background startup preparation with visible status (not loading every plug-in … | M12 |
| APP-150 | Adaptive performance profiles (Automatic, High Performance, Balanced, Low … | M12 |
| APP-151 | Editing always ahead of background work; no loss of accuracy, stability or … | budgets from M01; certified M21 |
| APP-152 | Layout and collision rules recomputed only on the systems an edit touches; no … | budgets from M01; certified M21 |
| APP-153 | Measure opening, saving, part switching and undo/redo on the large scores; … | budgets from M01; certified M21 |
| APP-154 | Proofread collision checks, using the same overlap definition as layout | M13 |
| APP-155 | Proofread tests: one score per check with known problems; a clean score with … | M13 |
| APP-157 | Plain-language interface and explanations; the owner is never asked to edit … | Rule (every milestone) |
| WFP-001 | View › Workflow profile, switched live | M13 |
| WFP-002 | Jubelle (default) profile | M13 |
| WFP-003 | MuseScore Studio-style profile: the base program's menu layout (no Playback … | M19 |
| WFP-004 | Finale-style profile: 1–8 add intervals above, Shift+2–9 below; durations on … | M19 |
| WFP-005 | Noteflight-style profile: Space = rest, P = play, Z = respell, ":" = tenuto; … | M19 |
| WFP-006 | Profiles independently implemented: configurable behaviour only, no copied … | M19 |
| WFP-007 | Customisable workflow profiles | M19 |
| WFP-008 | User-created custom profiles | M19 |
| WFP-009 | Each profile changes shortcuts, menu arrangement, toolbar order and … | M13 |
| WFP-010 | Profile chosen at first run and switchable at any time | M19 |
| WFP-011 | "Restore this profile's defaults…" | M13 |
| WFP-012 | No command is ever lost: anything a profile does not place goes to a menu … | M13 |
| WFP-013 | User changes kept per profile | M13 |
| WFP-014 | Profiles documented as approximations of the other programs | M19 |
| WFP-015 | Export, import and share profiles | M19 |
| WFP-016 | Profile names | M19 |
| ARR-001 | Harmonise workflow: select a melody → choose instruments or sections → choose … | M18 |
| ARR-002 | Never changed: the melody, the rhythm section, staves the user chose to leave … | M18 |
| ARR-003 | Regenerate one passage without changing the rest | M18 |
| ARR-004 | Ensembles: trumpets 1–4, trombones 1–4 (lead and bass roles), altos 1–2, … | M18 |
| ARR-005 | A staff that already has notes: Leave alone (default) or Replace; never … | M18 |
| ARR-006 | Compare approaches by ear (closed vs Drop 2, Drop 2 vs Drop 2 and 4, chord … | M18 |
| ARR-007 | Score integration: transposing instruments, clefs, undo and redo, save and … | M18 |
| ARR-008 | Owner decision: the Big Band Harmony proposal approved | M18 |
| ARR-009 | Owner decision: optional extras off in the first version (chord suggestion … | M18 |
| ARR-010 | Speed thresholds: under 0.2 s per note = fast → unison, octave unison or at … | M18 |
| ARR-011 | Chord symbols written on the piano staff, else guitar, else the top staff | M18 |
| ARR-012 | Alterations on a resolving V on by default, ♭9♯5 preferred where the melody … | M18 |
| ARR-013 | Half-step slide (tritone substitution) off by default | M18 |
| ARR-014 | Altos filling high trumpet triads off by default | M18 |
| ARR-015 | Trumpets control: automatic (closed, or trumpet triads above concert A5) … | M18 |
| ARR-016 | Trombones control: octave below the trumpets [default], unison, leave out | M18 |
| ARR-017 | Saxophones control: full band (double the trombones, bari on roots) … | M18 |
| ARR-018 | Passing-notes control: choose per note [default], chromatic planing, … | M18 |
| ARR-019 | Explanations instead of silent behaviour: no bari (bass trombone takes … | M18 |
| ARR-020 | After preview, a report: notes written, treatment of each passing note, chord … | M18 |
| ARR-021 | Markings copied from the melody: ties, tuplets, articulations, slurs, … | M18 |
| ARR-022 | Proofread check from the spelling lesson: "looks like a third but sounds like … | M18 |
| ARR-023 | Technique: three chord families (major: 6, 6/9, maj7, maj9, maj13; minor: m, … | M18 |
| ARR-024 | Closed voicing: when a fourth voice won't fit without doubling the melody, … | M18 |
| ARR-025 | Technique: full-band closed ("ensemble soli"): trumpets 1–4 closed; trombones … | M18 |
| ARR-026 | Bari mostly on roots, other chord tones possible on short notes; with no bari … | M18 |
| ARR-027 | Full-band closed suits a shout chorus while the lead trumpet is at or below … | M18 |
| ARR-028 | Technique: reduced textures with the same closed parts (brass only; trumpets … | M18 |
| ARR-029 | Counter-melody: harmonise at most one line, the others in unison or octave … | M18 |
| ARR-030 | Non-chord tones: harmonise all chord tones first; tool 1, diminished passing … | M18 |
| ARR-031 | Tool 2, diatonic passing chord: on a major chord usually its V7 (sometimes … | M18 |
| ARR-032 | Tool 3, chromatic planing: a non-chord tone moving by half step to a chord … | M18 |
| ARR-033 | Analysis hints (chord tones on strong beats; phrases end on chord tones); … | M18 |
| ARR-034 | Lead trombone range: strong from about B♭ or C at the top of the bass staff … | M18 |
| ARR-035 | Sax comfort: with alto 1 in the treble staff and closed voicing down to the … | M18 |
| ARR-036 | Trumpet triads (lead above about concert A5): trumpets 1 and 4 in octaves; … | M18 |
| ARR-037 | Very high trumpets: altos may fill the middle (off by default, ARR-014); keep … | M18 |
| ARR-038 | Alterations on V (♯5, ♭5, ♯9, ♭9) chosen by the melody, keeping ≥ minor third … | M18 |
| ARR-039 | Alteration voicing: ♯9 above the 3rd (♯9 in trumpets, 3rd in trombones or … | M18 |
| ARR-040 | Default alteration ♭9 with ♯5; V9sus as an alternative; every copy of the … | M18 |
| ARR-041 | Tritone substitution option (ii–V–I with V replaced a tritone away); off by … | M18 |
| ARR-042 | Sax voicing: unison (all five; bari drops out when the line is too high for … | M18 |
| ARR-043 | Sax voicing: octave unison 4/1 (altos and tenors in unison, bari an octave … | M18 |
| ARR-044 | Sax voicing: octave unison 2/3 (altos above; tenors and bari an octave below) | M18 |
| ARR-045 | Sax voicing: two-part (altos on the melody; tenors and bari on a second line … | M18 |
| ARR-046 | Sax voicing: closed (alto 1 melody; bari the melody an octave below; others … | M18 |
| ARR-047 | Sax voicing: Drop 2 (second voice of closed dropped an octave; tenor 2 takes … | M18 |
| ARR-048 | Sax voicing: Drop 2 and 4 (slow music only; tenor 1 doubles the melody an … | M18 |
| ARR-049 | Sax voicing: four-part Drop 2 (one sax busy elsewhere; Drop 2 on the other … | M18 |
| ARR-050 | Sax voicing: Drop 2 with bari roots (Drop 2 in altos and tenors; bari mostly … | M18 |
| ARR-051 | The section's octave chosen phrase by phrase, avoiding octave jumps inside a … | M18 |
| ARR-052 | Spelling generated parts: fewest symbols; respect the key signature; … | M18 |
| ARR-053 | Spelling priority: fewest wrong-looking steps, then fewest B♯/C♭/E♯/F♭, then … | M18 |
| ARR-054 | Chords: read chord symbols where they exist; where none, name the chord the … | M18 |
| ARR-055 | Chord identifier recognises standard, extended, altered and complex jazz … | M17 |
| ARR-056 | Improved chord-naming accuracy | M17 |
| ARR-057 | Customisable chord-symbol conventions | M17 |
| ARR-058 | Inversions and enharmonic spellings recognised | M17 |
| ARR-059 | Manually select a passage in one instrument and link it to passages in one or … | M02 engine, M13 UI |
| ARR-060 | Edits propagate by chosen types: note positions and rhythms; durations; … | M02 engine, M13 UI |
| ARR-061 | Unlink individual passages without affecting the others; edits never … | M02 engine, M13 UI |
| ARR-062 | Linked passages visibly identified: an on-score bracket with a link icon and … | M02 engine, M13 UI |
| ARR-063 | Right-click "Link to…" with target staves picked in the score; right-click … | M02 engine, M13 UI |
| ARR-064 | Properties section for a linked-passage marker: what it follows or leads, … | M02 engine, M13 UI |
| ARR-065 | "Your own" hand-edited notes marked with a small dot in editing view | M02 engine, M13 UI |
| ARR-066 | No technical text on screen for linked passages | M02 engine, M13 UI |
| ARR-067 | Links survive save, close and reopen, and measures inserted, deleted or … | M02 engine, M13 UI |
| ARR-069 | Harmonise into a staff that already has notes: "write into another staff" (in … | M18 |
| ARR-070 | Section voicing checks between instruments in Proofread: section spacing and … | M17 |
| ARR-071 | Warning when an instrument change (doubling) leaves too little time | M17 |
| ARR-072 | "Who is playing" overview per passage in the Timeline | M17 (analysis), M18 (Timeline lane) |
| ARR-073 | Big Band Harmony test material: ballad, medium and fast swing, fast figures, … | M18 |
| ARR-074 | Optional extras later: chord suggestion when there are no symbols; … | M23 |
| ARR-075 | Later candidate: Drop 3 voicings | M23 |
| ARR-076 | Later candidate: spread five-part brass | M23 |
| ARR-077 | Later candidate: upper-structure triads | M23 |
| ARR-078 | Later candidate: quartal voicings | M23 |
| ARR-079 | Later candidate: clusters | M23 |
| ARR-080 | Harmonisation for other ensembles (sax quartet, brass quintet, concert band) | M23 |
| ARR-081 | Arranging rules re-specified from the owner's requirements and public … | M18 |
| CND-001 | Condensed copy of a score (separate file) | superseded by live condensing, M16 |
| CND-002 | The condensed copy shares staves for pairs of woodwind or brass players: a2, … | superseded by live condensing, M16 |
| CND-003 | The condensed copy places dynamics, slurs, ties and hairpins, with player … | superseded by live condensing, M16 |
| CND-004 | Players of the same instrument share staves automatically wherever readable, … | M16 |
| CND-005 | The music is never changed: each player's part stays complete; condensing … | M16 |
| CND-006 | Condensing settings and overrides stored with the score; the condensed … | M01 data, M16 |
| CND-007 | Accepted engraving practice: a2/a3, "1."/"2.", chords on one stem, two … | M16 |
| CND-008 | Parts are never condensed; a combined part (e.g. "Trumpets 1–2") is a layout … | M16 |
| CND-009 | Live speed: an edit re-condenses only what it touches; ≤ 2 ms added per edit; … | M16 |
| CND-010 | Default groups: maximal runs of adjacent players in score order with the same … | M16 |
| CND-011 | Woodwind and brass only by default; strings, keyboards, voices and percussion … | M16 |
| CND-012 | Group size 2–4 players; a group of 3–4 uses up to ⌈players/2⌉ staves | M16 |
| CND-013 | Horn pairing 1+3 / 2+4 by default, option 1+2 / 3+4 | M16 |
| CND-014 | Custom groups: split or regroup (e.g. Trumpet 1 alone, 2–4 together) | M16 |
| CND-015 | Transpositions never mixed, except in a concert-pitch layout with an option … | M16 |
| CND-016 | Phrase boundaries: rests of ≥ 1 beat in every player of the group, or a full … | M16 |
| CND-017 | Texture Tacet: nobody plays → rests (multimeasure rest if the whole system is … | M16 |
| CND-018 | Texture Solo: one player plays → that player's music with "1." / "2." | M16 |
| CND-019 | Texture Unison a2/a3: identical pitches, rhythms, ties and articulations → … | M16 |
| CND-020 | Texture Chords: identical rhythms, no crossing, span ≤ an octave (option), … | M16 |
| CND-021 | Texture Two voices: one voice per player, at most two rhythms, no crossing … | M16 |
| CND-022 | Texture Divisi (separate staves) on crossing, several voices in a player, … | M16 |
| CND-023 | Textures chosen in the order Tacet → Solo → Unison → Chords → Two voices → … | M16 |
| CND-024 | Upper player in the upper voice for the whole phrase; rests shared when they … | M16 |
| CND-025 | Smoothing: a phrase shorter than one bar takes its neighbour's texture if it … | M16 |
| CND-026 | Dynamics and hairpins: identical → one, below; different → each by its voice … | M16 |
| CND-027 | Articulations per note; a2 needs identical articulations | M16 |
| CND-028 | Slurs per voice; identical slurs in chord or unison texture drawn once | M16 |
| CND-029 | Text and techniques stay with their player; "mute" in one player → divisi or … | M16 |
| CND-030 | Lyrics prevent condensing; ottava per player (different → divisi); cues not … | M16 |
| CND-031 | Accidentals computed for the shared staff (one accidental state per bar, … | M16 |
| CND-032 | Each note keeps its own spelling; condensing never respells | M16 |
| CND-033 | Option "enabled": off for the full score by default; on by the user's choice | M16 |
| CND-034 | Option "families": woodwind, brass | M16 |
| CND-035 | Option "max chord span": an octave | M16 |
| CND-036 | Option "allow crossing": no | M16 |
| CND-037 | Option "phrase rest threshold": 1 beat in all players, or 1 bar in one | M16 |
| CND-038 | Option "minimum phrase length": 1 bar | M16 |
| CND-039 | Option "unison label": "a2"/"a3" (or "unis.") | M16 |
| CND-040 | Option "solo labels": "1."/"2." (or "Solo") | M16 |
| CND-041 | Option "rests for the silent player": shown in two-voice texture, hidden in … | M16 |
| CND-042 | Option "staff label style": "Trumpet 1.2" / "Trumpets 1.2" / stacked numbers | M16 |
| CND-043 | Option "condense when the system is tacet": yes | M16 |
| CND-044 | Options set per layout and overridable per change | M01 data, M16 |
| CND-045 | Player labels at texture changes (a2, 1., 2., "1. 2." in two-voice texture … | M16 |
| CND-046 | Staff labels per system list the players on that staff ("Tpt. 1.2"; "Tpt. 1" … | M16 |
| CND-047 | The staff set is fixed per system: a system shows the most staves any part of … | M16 |
| CND-048 | Bounded re-layout passes (default 3), then the last result is frozen; layout … | M16 |
| CND-049 | Ties, slurs and hairpins crossing between condensed and divisi systems drawn … | M16 |
| CND-050 | Page filling uses real system heights; a group tacet across a whole system … | M16 |
| CND-051 | Selection: clicking a note on a condensed staff selects the real note; an a2 … | M16 |
| CND-052 | Edits always change the real music; editing an a2 note asks once per session … | M16 |
| CND-053 | Note input: upper voice → upper player, lower voice → lower player, a solo … | M16 |
| CND-054 | Commands, all undoable and none touching the music: Show players separately … | M16 |
| CND-055 | View › Show condensing toggles the view without changing the setting | M16 |
| CND-056 | Manual condensing changes anchored to musical time, never bar numbers | M01 data, M16 |
| CND-057 | Playback unaffected; MusicXML and MIDI export the players' music; PDF, print … | M16 |
| CND-058 | Condensed staves take part in collision avoidance like ordinary staves; … | M16 |
| CND-059 | Test obligation: no note lost (same time, pitch, duration and spelling … | M16 |
| CND-060 | Test obligation: reversibility (on → off → on identical; music unchanged by … | M16 |
| CND-061 | Test obligation: golden classification cases (pairs, 3–4 players, smoothing, … | M16 |
| CND-062 | Test obligation: layout convergence (bounded passes, deterministic) | M16 |
| CND-063 | Test obligation: random edit sequences give the same result incrementally as … | M16 |
| CND-064 | Test obligation: settings and changes survive save and reload, and bars … | M16 |
| CND-065 | Test obligation: visual review set for the owner (big band, wind ensemble, … | M16 |
| CND-066 | Later: string divisi | M23 |
| CND-067 | Later: condensing different instruments (e.g. Flute 3 / Piccolo) | M23 |
| CND-068 | Later: three or more voices on one staff | M23 |
| CND-069 | "Condensed score" command among the score-and-parts tools | M16 |
| CND-071 | Export both a full (uncondensed) and a condensed PDF of the same score in one … | M16 |
| COM-001 | Windows MSI installer with versioned releases and MSI upgrade (e.g. … | M12 |
| COM-002 | Windows installer for Jubelle Next | M12 |
| COM-003 | macOS installer (disk image), Apple Silicon and Intel | M12 |
| COM-004 | Professional updater (only the product's own releases) | M20 |
| COM-005 | Activation and licensing | M20 |
| COM-006 | Subscription licence | M20 |
| COM-007 | Lifetime licence | M20 |
| COM-008 | Crash reporting: local, cleaned of personal data, sent only by the user | M12 |
| COM-009 | Documentation | M19 (final pass M22) |
| COM-010 | Onboarding (Jubelle's own, plain language) | M19 (final pass M22) |
| COM-011 | Complete third-party licence notices shipped with every release | M12 |
| COM-012 | Jubelle Next and current Jubelle remain separate products during development | Rule (release rules: M22) |
| COM-013 | Only dependencies with reviewed licences compatible with proprietary … | M01 and every milestone gate |
| COM-014 | A corrected build gets a new release version; earlier releases never replaced … | Rule (release rules: M22) |
| COM-015 | Provenance record for every component (specification, authoring environment, … | M01 and every milestone gate |
| COM-016 | Code signing (Windows) and notarisation (macOS) | M20 |
| COM-017 | Trial mode | M20 |
| COM-018 | Offline grace period for licence checks | M20 |
| COM-019 | Licence deactivation and transfer between machines | M20 |
| COM-020 | Update channels Stable and Testing; development builds never offered | M20 |
| COM-021 | Privacy policy; any telemetry opt-in only | M20 |
| COM-022 | End-user licence agreement | M20 |
| COM-023 | About with third-party licences and attributions; About › Fonts lists font … | M12 |
| COM-024 | Uninstaller that keeps user scores and settings | M12 |
| COM-025 | Update verification: HTTPS from the release host only; the checksum file's … | M20 |
| COM-026 | Automatic update checks off by default; Help › Check for updates…; offline is … | M20 |
| COM-027 | Update notice shows version, channel and notes; Download and install / Later … | M20 |
| COM-028 | In-place upgrade with rollback; user data outside the program folder; … | M20 |
| COM-029 | The private signing key is held by the owner only and never exposed in the … | M20 |
| COM-030 | Crash handler plus a "session open" marker; on next start: Review report / … | M12 |
| COM-031 | Crash-report contents: version, OS, crash type, stack as module plus offset … | M12 |
| COM-032 | Crash-report cleaning: user name and paths replaced; titles, file names and … | M12 |
| COM-033 | Memory dumps off by default; opt-in per report with a warning | M12 |
| COM-034 | "Send" opens the browser on a pre-filled issue in a private tracker; no … | M20 |
| COM-035 | Crash signatures group duplicates (+1 instead of a new issue); version labels … | M12 |
| COM-036 | Jubelle's own installer artwork and licence text | M12 |
| COM-037 | macOS signing with Jubelle's own Developer ID (unsigned or ad-hoc until then) | M20 |
| COM-038 | Credentials (e.g. a video-upload connection) stored in the OS secure store: … | M12 |
| COM-039 | No release is published until the Windows build passes verification and the … | Rule (release rules: M22) |
| COM-040 | Budget awareness: lean CI; ask before heavy CI use | Rule (release rules: M22) |
| COM-041 | Owner setup steps: signing key, crash-report repository, Google OAuth client, … | Rule (release rules: M22) |
| COM-042 | No bypassing proprietary licensing (MuseSounds, Noteflight); no copying of … | Rule (release rules: M22) |
| COM-043 | A non-technical hands-on checklist for the owner with each feature-complete … | Rule (release rules: M22) |
| COM-044 | Builds consolidated into comprehensive builds; no unnecessary builds | Rule (release rules: M22) |
| COM-045 | Honesty rules: no invented owner decisions; tests never weakened; … | Rule (release rules: M22) |
| COM-046 | Online bug-report submission channel | M20 |
| COM-047 | Legal-risk register; no legal conclusions presented as guaranteed | M01 and every milestone gate |
| COM-048 | Similarity scan of new code against GPL notation code | M01 and every milestone gate |
| COM-049 | Release process fails if any shipped component lacks a recorded licence; … | M12 |
| COM-050 | No purchases, sign-ups, irreversible or public-release actions without the … | Rule (release rules: M22) |
| COM-051 | The 19 Nov release remediation is a separate legacy task, not part of Jubelle … | Rule (release rules: M22) |
| BUG-001 | Swing playback "not right", "worse than it is in MuseScore" (19 Nov release). … | M09 |
| BUG-002 | Music symbols on the staff "all squished" (19 Nov release). Affects ENG-001, … | M05 |
| BUG-003 | Jazz band template formatting broken. Affects APP-016, APP-119 to APP-121, … | M15 |
| BUG-004 | Report a Bug "is also bugged". Affects APP-001, APP-023 | M19 |
| BUG-005 | 19 Nov release reportedly shipped FDK AAC components without the accompanying … | legacy remediation; prevented by ARCH-R-45 |
| BUG-006 | Playback and audio-export improvements needed (umbrella; specifics now … | M10 |
| BUG-007 | Template corrections (umbrella: BUG-003 plus the checks in APP-127). Affects … | M15 |
| BUG-008 | Symbol-related issues beyond BUG-002. Affects ENG-016 | M05 |
| BUG-009 | Issues in the owner's "Reported Issues Backlog (1 Dec 2026)", which the … | screening task before M02 (§1 item 6), then assigned |
| BUG-010 | Issues from hands-on testing of builds CP1, RB1–RB3, RC1 (documents … | screening task before M02 (§1 item 6), then assigned |
| BUG-011 | Swing presets bunched together at real tempos (10–25 ms apart per offbeat; … | M09 |
| BUG-012 | "Basie" made offbeats softer, the opposite of big-band phrasing. Affects … | M09 |
| BUG-013 | A plain "Swing" text in the score silently overrode the feel chosen in the … | M09 |
| BUG-014 | Swing marking drawn too small. Affects PLY-085, PLY-037 | M07 |
| BUG-015 | Swing dialog too big. Affects PLY-086 | M14 |
| BUG-016 | MP4 video shows a black background with a cursor instead of printed-looking … | M15 |
| BUG-017 | MP4 video starts with a black title screen. Affects PLY-103 | M15 |
| BUG-018 | MP4 video ended with a "Made with…" screen. Affects PLY-104 | M15 |
| BUG-019 | "MP4 audio sounds strange"; the video's sound used the MP3 bit-rate setting. … | M15 |
| BUG-020 | MP4 / export settings text clipped; pane does not scroll or resize. Affects … | M15 |
| BUG-021 | Export dialog mixes up bit depth and bit rate; settings shown for formats … | M15 |
| BUG-022 | Exported files not checked to have the chosen bit depth and sample rate. … | M10 |
| BUG-023 | Velocity-driven instruments sound darker in export than in the base program. … | M10 |
| BUG-024 | Safety limiter crackles. Affects FIL-044 | M10 |
| BUG-025 | 16-bit exports not dithered / not repeatably. Affects FIL-045 | M10 |
| BUG-026 | Exports can clip. Affects FIL-046 | M10 |
| BUG-027 | Repeated exports of the same score differ. Affects FIL-047 | M10 |
| BUG-028 | Limiter latency must not put audio and video out of step. Affects PLY-114 | M10 |
| BUG-029 | Falls sounded artificial in an earlier build (reworked). Affects PLY-038, … | M09 |
| BUG-030 | Glides wider than ±2 semitones can jump in pitch on VST3 instruments. Affects … | M11 |
| BUG-031 | Video page-sequence audio joins lack short crossfades. Affects PLY-108 | M15 |
| BUG-032 | On a 39-staff score one edit costs about 15–20% more than in the base … | M21 |
| BUG-033 | Condensed copy: manual changes anchored by bar number shift when bars are … | M16 |
| BUG-034 | Condensed copy: ties and slurs across a change between shared and divisi … | M16 |
| BUG-035 | Linked passages showed technical text on screen. Affects ARR-066 | M13 |
| BUG-036 | Visible base-program wording; inconsistent dialogs; light theme not reviewed. … | M19 |
| BUG-037 | MuseSounds engine refuses to start outside its own host. Affects PLY-100 | M11 |
| BUG-038 | Built-in sounds can't give realistic big band (saxes especially). Affects … | M10, M11 |


