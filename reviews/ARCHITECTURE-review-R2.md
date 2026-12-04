# Review R2: architecture, benchmarks and roadmap

| Field | Value |
|---|---|
| Review ID | R2 |
| Reviewed | `architecture/ARCHITECTURE.md` (ARCH-001 v0.1), `architecture/BENCHMARKS-AND-TESTING.md` (BENCH-T v0.1), `ROADMAP.md` (v0.1), all by session A2 |
| Reviewer | fresh review agent, session R2 (`sessions/2026-12-01-R2-review-architecture.prompt.md`), 1 Dec 2026. Not the author. |
| Checked against | `inputs/user/` (BR = 1 Dec brief, OM = owner messages, REQ = 14 Nov requirements), `inputs/screened/` (FB, CR, BBH), `FEATURE_INVENTORY.md` (Draft 1, 771 items), `DEPENDENCIES.md`, `LEGAL_RISKS.md`, `DECISIONS.md` (incl. D-008, D-009, DN-15 to DN-18), `CLEANROOM.md`, `specs/SPEC-000-process.md`; `specs/SPEC-001-score-data-model.md` read for interface consistency only (it is under review R1 in parallel; **not edited**) |
| Public sources consulted | FireGiant, "Open Source Maintenance Fee" (docs.firegiant.com/wix/osmf); FreshPorts `devel/rapidcheck` (licence listing). No source code of any notation program was consulted. |
| Result | **0 Blocker, 10 Major, 26 Minor.** All Major fixes and the cheap Minor fixes were applied to the three files (change-log entries v0.2 in each). ARCH-001's status is now **Reviewed (agent)**. |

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
| SQLite, Crashpad, Sparkle 2, QuickJS/quickjs-ng, Lua, CLAP, RapidCheck, minizip, simdjson, AccessKit | public domain / Apache-2.0 / MIT / BSD / zlib | allowed, **but not yet in the register**: add before use |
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

## Appendix A. Inventory IDs → milestones, item by item
Generated by script from `ROADMAP.md` §7a and `FEATURE_INVENTORY.md` Draft 1 (no ID missing; an ID in several groups lists every milestone). "Feature" is the inventory's wording, shortened. Milestone abbreviations: "M01, M02 → UI M13" = engine in M01/M02, interface in M13.

