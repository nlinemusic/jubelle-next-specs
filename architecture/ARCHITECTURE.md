# ARCH-001: Jubelle Next product architecture

| Field | Value |
|---|---|
| ID | ARCH-001 |
| Title | Product architecture: engine, application, commercial infrastructure |
| Status | **Reviewed (agent)** (not yet approved by the owner) |
| Version | 0.6 |
| Date | 10 Dec 2026 (0.3: 4 Dec 2026; 0.4: 5 Dec 2026; 0.5: 9 Dec 2026) |
| Authoring session | A2 (`sessions/2026-12-01-A2-architecture-roadmap.prompt.md`), environment ENV-A |
| Reviewers | R2 (`sessions/2026-12-01-R2-review-architecture.prompt.md`; findings in `reviews/ARCHITECTURE-review-R2.md`; Blocker and Major fixes applied in v0.2); R2b (`sessions/2026-12-04-R2b-complete-architecture-review.prompt.md`; verified and completed R2's review, same file, section "R2b: completion"; fixes applied in v0.3) |
| Inventory areas covered | all: NOT, ENG, PLY, FIL, APP, WFP, ARR, CND, COM, BUG. §16 maps the feature-brief sections to layers; the ID-level mapping of `FEATURE_INVENTORY.md` (Draft 1) to milestones is in `ROADMAP.md` §7a and, item by item, in `reviews/ARCHITECTURE-review-R2.md` Appendix A |
| Companion documents | `ROADMAP.md`; `architecture/BENCHMARKS-AND-TESTING.md` |

This document follows the section structure of `specs/SPEC-000-process.md`, adapted for an architecture. Its requirements are numbered `ARCH-R-xx`. Later SPECs refine them and may not contradict them unless this document is revised first.

---

## 0. Reading guide for the owner

This is the blueprint for the whole product: what the big parts are, how they talk to each other, and which outside building blocks we use. Most of it is technical, and you do not need to check the technical detail. Please look at:
- **§14, decisions waiting for you.** The most important is **DN-01, the user-interface toolkit** (§12.3). Our recommendation is Qt 6, used under the LGPL. That needs your approval because the LGPL is on the "owner approval" list.
- **§3, the principles.** These are the promises the design makes: never lose work, work offline, be faster than current Jubelle, and so on.

---

## 1. Scope and non-goals

### 1.1 Scope
The complete product:
- **Engine:** the score model, editing, undo, persistence, interchange, presentation, engraving, rendering, playback interpretation, audio, and arranging tools.
- **Application:** windows, canvas, input, commands, profiles, projects, templates, the Learning Center and Report a Bug.
- **Commercial infrastructure:** installers, the updater, licensing, crash reporting, diagnostics and telemetry.
- **Cross-cutting rules:** threads, events, plug-ins, errors, logging, configuration and budgets.
- **Technology choices,** the native format's requirements, and the interchange boundaries.

### 1.2 Non-goals
- **The detailed score model.** SPEC-001 is being written in parallel. This document fixes only its role and its interfaces (§5.1).
- **Algorithms.** Each SPEC defines its own. Here we name the stages and their contracts, and point to public literature.
- **Legal conclusions.** Licence facts are quoted from public licence pages; they are not legal advice (`LEGAL_RISKS.md`).
- **A web version.** It stays research-only (feature brief §U). The engine is kept free of OS calls so a later WebAssembly build stays *possible*. We make no other commitment.
- **MuseScore-format import design.** See §13.3 (DN-04).

---

## 2. Inputs used
- **Owner:**
  - `inputs/user/2026-12-01 Jubelle Next - Begin the Independent Development Process.md` (BR), §1–§12, especially §7–§9;
  - `inputs/user/2026-12-01 Owner messages (verbatim).md` (OM);
  - `inputs/user/2026-11-14 Requirements (authoritative).md` (REQ).
- **Screened:**
  - `inputs/screened/feature-brief.md` (FB, sections A–AD);
  - `inputs/screened/condensing-requirements.md` (CR);
  - `inputs/screened/big-band-harmony-requirements.md` (BBH).
- **Registers:**
  - `DECISIONS.md` (D-001…D-007, DN-01…DN-13);
  - `DEPENDENCIES.md`;
  - `LEGAL_RISKS.md`;
  - `CLEANROOM.md`.
- **Public standards (concepts only):**
  - MusicXML 4.0 and MNX (W3C Music Notation CG);
  - SMuFL;
  - MIDI 1.0 / 2.0 and Standard MIDI Files;
  - PDF (ISO 32000);
  - WAV, FLAC, Ogg and Opus;
  - VST3 (MIT, 3.8+);
  - CLAP (MIT).
- **Public literature:**
  - Gould, *Behind Bars* (engraving practice);
  - Gourlay, "Spacing a Line of Music" (1987, Ohio State tech. report), and Hegazy & Gourlay, "Optimal line breaking in music" (1987), for spacing and line breaking;
  - Knuth & Plass, "Breaking Paragraphs into Lines" (1981), for total-fit line breaking;
  - Okasaki, *Purely Functional Data Structures* (1998), for persistent snapshots;
  - Ross Bencina, "Real-time audio programming 101: time waits for nothing" (2011), for real-time audio rules;
  - the SQLite "application file format" and "atomic commit" articles, for crash-safe file reasoning (§11.2).
- **Licence pages:** cited in §12.9.
- **Black-box knowledge,** labelled where used: for example, "a typical current notation application" in performance targets means current Jubelle, as measured in FB §M.

No source code of any notation program was consulted.

---

## 3. Principles

| # | Principle | What it means in practice | Source |
|---|---|---|---|
| P1 | **Offline-first** | Every function except update checks, licence refresh, crash or bug-report *sending*, YouTube publishing and opt-in telemetry works with no network, indefinitely for owned (lifetime) licences and within a stated grace period for subscriptions (§10.4). The Learning Center and help are bundled. | FB §U; PD |
| P2 | **Never lose work** | Atomic saves; a journal of every committed edit; recovery after a crash, a power loss or a plug-in crash; rotating backups; a licence problem never blocks saving or exporting work. | REQ "saving never corrupts"; BR §4 |
| P3 | **Faster than current Jubelle** on equivalent comparisons | Measurable budgets per operation (§9.2), checked by gates (`BENCHMARKS-AND-TESTING.md`). Interaction always takes priority over background work. | BR §8; FB §M |
| P4 | **Determinism** | The same model, fonts and settings give the same layout, display list, MIDI and offline audio, on every run and every thread count. Layout *decisions* (breaks, positions to a fixed quantum) are identical on Windows and macOS. | testability; FB §J ("repeated exports identical") |
| P5 | **Testability** | The engine runs headless. Every layer has a public, testable contract. A command-line harness drives the engine without a UI. | BR §7 |
| P6 | **Platform abstraction** | One code base. OS calls live only in a `platform` layer. Windows and macOS are built and tested at every milestone, not at the end. | REQ §10; BR §1 |
| P7 | **Strict engine/UI separation** | Engine libraries never depend on the UI toolkit. The UI sees the engine only through its public interfaces and commands. | D-004; DN-01 |
| P8 | **Clean-room provenance** | Every module traces to an approved SPEC; dependencies come only from the register; no legacy or MuseScore material. | CLEANROOM.md; BR §2, §9 |
| P9 | **Notation is never silently changed** by playback, condensing, analysis or generation features. Generators preview first and apply as ordinary undoable edits. | REQ; CR goal 2; BBH §1 |
| P10 | **Plain-language behaviour** | Errors and explanations are written for a musician, not a programmer. | FB §U |

---

## 4. The layered system

### 4.1 Layers and modules
The names below are our own working names for build targets.

| Layer | Module(s) | Responsibility | May depend on |
|---|---|---|---|
| L0 Foundation | `core` | rational numbers and time, IDs, result types, containers, persistent structures, hashing, logging API, task scheduler, settings API | std library only |
| L0 | `platform` (interface in `core`, implementations per OS) | files and atomic replace, paths, clocks, threads and priorities, fonts on the system, secure credential store, URL opening, power management, crash hooks, screenshots of our own windows | OS SDKs |
| L1 Model | `model` | score data model (SPEC-001): music, players, layouts, Jubelle data, snapshots, invariants checker | `core` |
| L2 Editing | `edit` | transactions, primitive operations, undo and redo, change sets, selection model, editing operations library (note input semantics, copy and paste, transpose…), linked-passage propagation | `model`, `core` |
| L2 | `analysis` | derived musical facts: spelling and accidental state, chord identification, proofreading checks, "who is playing", range checks | `model`, `core` |
| L3 Persistence | `persist` | native format reader and writer, journal (autosave), recovery, backups, project folder and library model | `model`, `edit`, `core`, `platform` |
| L3 | `interchange` | MusicXML import and export, MIDI import and export, import reports; (optional, isolated) `interchange-mscz` (DN-04) | `model`, `edit`, `analysis` |
| L4 Presentation | `present` | layouts (full score, parts, custom), house styles, engraving presets and rules, condensing classification (derived), page-turn planning inputs | `model`, `analysis` |
| L4 | `engrave` | the staged layout pipeline (§4.6), caches, incremental relayout, collision and magnetic layout | `present`, `model`, `analysis`, `text` |
| L4 | `text` | font manager, SMuFL metadata, glyph metrics, text shaping (HarfBuzz), line breaking for text | `core`, FreeType, HarfBuzz |
| L5 Rendering | `render` | display list; back-ends: screen raster, PDF, SVG, PNG; hit-testing index | `engrave`, `text`, Skia |
| L4 | `perform` | playback interpretation: repeat unrolling, tempo map, swing, articulations, ornaments and jazz articulations, dynamics, expression maps, tuning and temperaments, seeded humanisation (off by default), chord-symbol playback, audio-track sync points → performance events | `model`, `analysis`, `core` (repeat switches are model data, so `perform` does not depend on `present`; R2 m-2) |
| L5 | `audio` | real-time engine, graph and mixer, built-in sampler, SFZ, built-in effects (reverb, EQ, compressor), audio-file playback (audio tracks), plug-in host client, MIDI I/O, offline render, limiter, dither | `core`, `platform`, audio deps |
| L5 | `pluginhost` (separate executable) | loads VST3 (later CLAP, AU) plug-ins out of process | VST3 SDK, `core` |
| L5 | `export` | jobs for PDF / SVG / PNG / MusicXML / MIDI / audio / stems / video / librarian export | `render`, `audio`, `perform`, `interchange`, `persist` |
| L4 | `arrange` | Big Band Harmony, explode and implode, fill with slashes, realise chords: generators that produce *proposed transactions* | `edit`, `analysis`, `model` |
| L6 Application | `app` (+ `app-ui-<toolkit>`) | windows and documents, canvas, input, command registry, menus, profiles, palettes, properties, mixer UI, timeline, projects, templates, preferences, Learning Center, Report a Bug, accessibility, localisation | everything below |
| L6 | `scripting` | sandboxed script engine and API (§8.3) | `edit`, `model`, `analysis` |
| L7 Commercial | `commercial` | licensing and activation, updater client, crash reporter, diagnostics bundle, telemetry, third-party notices | `core`, `platform`, crypto |

**ARCH-R-01:** Dependencies MUST point only downwards or sideways within the same layer, as in the table. A build check MUST reject:
- any engine module (L0–L5 and `arrange`) or `scripting` (L6, but toolkit-free) that links or includes the UI toolkit;
- any include of `app` from below.

**ARCH-R-02:** The engine (L0–L5 plus `arrange` and `analysis`) MUST build and pass its tests with no UI toolkit installed, on Windows and macOS. It SHOULD also build on Linux for CI and fuzzing convenience (not a shipped platform).

**ARCH-R-64 (added in v0.2, R2 m-9):** The engine's task scheduler MUST also run in a **single-threaded mode** (every job run inline or on one cooperative loop), and engine file access MUST go only through the `platform` file interface, and audio output only through the `platform` audio-device interface. This keeps the future browser companion (FB §AK: "buildable without the GUI toolkit and without threads") possible; FB §AK also expects a web target to offer PDF download instead of printing and to have no native plug-ins, so printing (ARCH-R-61) and plug-in hosting (§12.7) MUST stay optional build components that the engine does not require (R2b). It is tested by running the engine test suite once in single-threaded mode.

**ARCH-R-03:** A command-line harness (`jubelle-cli`, not shipped to customers initially) MUST expose import, save, load, layout, PDF/PNG/SVG export, MIDI and audio render, and benchmarks over the engine, so that every engine milestone can be tested and benchmarked before the UI exists.

```mermaid
flowchart TB
  subgraph L7[Commercial]
    COMM[commercial: licensing, updater, crash, diagnostics, telemetry]
  end
  subgraph L6[Application]
    APP[app: windows, canvas, commands, profiles, palettes, properties, mixer UI, timeline, projects, templates, Learning Center, Report a Bug]
    SCR[scripting sandbox]
  end
  subgraph L5[Output]
    REN[render: display list, screen, PDF, SVG, PNG, hit test]
    AUD[audio: RT engine, mixer, sampler, MIDI I/O, offline render]
    EXP[export jobs]
    PH[(pluginhost process)]
  end
  subgraph L4[Presentation, engraving, interpretation]
    PRE[present: layouts, parts, styles, condensing]
    ENG[engrave: pipeline + caches]
    TXT[text: fonts, SMuFL, shaping]
    PERF[perform: playback interpretation]
    ARR[arrange: Big Band Harmony, generators]
  end
  subgraph L3[Persistence and interchange]
    PER[persist: native format, journal, recovery, projects]
    INT[interchange: MusicXML, MIDI, optional isolated mscz]
  end
  subgraph L2[Editing and analysis]
    EDT[edit: transactions, undo, operations, linked passages]
    ANA[analysis: spelling, chord id, proofread]
  end
  subgraph L1[Model]
    MOD[model: SPEC-001 score model + snapshots]
  end
  subgraph L0[Foundation]
    CORE[core]
    PLAT[platform]
  end
  APP --> EDT & PER & INT & PRE & REN & AUD & EXP & ARR & COMM & SCR
  SCR --> EDT
  EXP --> REN & AUD & PERF & INT & PER
  REN --> ENG & TXT
  AUD <-->|shared-memory audio| PH
  ENG --> PRE & TXT & ANA
  PRE --> MOD & ANA
  PERF --> MOD & ANA
  ARR --> EDT & ANA
  PER --> EDT
  INT --> EDT & ANA
  EDT --> MOD
  ANA --> MOD
  MOD --> CORE
  AUD --> PLAT
  PER --> PLAT
  COMM --> PLAT
  PLAT --> CORE
```

### 4.2 Data flow (overview)

```mermaid
flowchart LR
  U[User input: keys, mouse, MIDI] --> CMD[Command dispatcher]
  SCRIPT[Scripts] --> CMD
  CMD --> TX[Transaction]
  TX -->|primitive ops| M[(Model: mutable head)]
  TX -->|commit| SNAP[Immutable snapshot rev N]
  TX -->|change set| BUS[Notification bus]
  TX -->|record| J[(Journal file)]
  BUS --> LS[Layout scheduler]
  BUS --> PS[Playback preparer]
  BUS --> UIO[UI observers: properties, timeline, a11y]
  SNAP --> LS --> L[Layout result rev N] --> DL[Display list] --> SCREEN[Canvas]
  DL --> PDF[PDF/SVG/PNG]
  SNAP --> PS --> EV[Performance events] --> RT[Audio thread] --> DEV[Audio device]
  RT <--> PH[(Plug-in host)]
  SNAP --> SAVE[Serializer] --> FILE[(Project file)]
  SNAP --> MXL[MusicXML/MIDI export]
```

---

## 5. Layer contracts

### 5.1 Score model (SPEC-001, in parallel)
**Role:** the single source of truth for the music and for everything the user chose:
- players, instruments and staves;
- time, voices and events;
- attachments, spanners, structure and tempo;
- layouts and their per-layout settings;
- condensing *settings and manual changes*;
- the Jubelle-specific data (linked passages, articulation-playback levels, swing feels, repeat switches, timeline markers, recorded tempo, proofread "intentional" marks, engraving rules and presets, page-turn breaks, part layouts, drum-kit maps, project metadata).

The model is **not** the home of derived data: layout geometry, the condensed presentation, playback events, or analysis results (BBH, chord identification output before it is applied).

**Interfaces the rest of the architecture relies on** (SPEC-001 defines the details; if it can't provide one of these, this document must be revised):

| ID | Interface | Contract |
|---|---|---|
| ARCH-R-04 | **Stable IDs** | every addressable object has an ID that is stable across edits, save and load; references are by ID |
| ARCH-R-05 | **Musical-time addressing** | positions are exact rationals in a flow; anchors (markers, condensing changes, passage overrides, recorded tempo) are anchored to musical time or to objects, never to bar numbers (CR "Editing"; REQ timeline) |
| ARCH-R-06 | **Primitive operations** | a small closed set of mutations (create, delete, set property, move, re-parent…), each with an exact inverse; every edit is a sequence of them |
| ARCH-R-07 | **Change set** | each committed transaction yields a change set: the IDs touched, the kind of change, and **affected regions** (flow, staff set, time range) and layout scopes; the region is what incremental layout and playback use |
| ARCH-R-08 | **Immutable snapshots** | after each commit an immutable snapshot is published. Snapshot cost MUST be O(size of change), not O(score), using structural sharing (persistent trees, Okasaki). Readers on any thread may hold a snapshot as long as they like. |
| ARCH-R-09 | **Invariant checker** | a function that validates a snapshot against SPEC-001's invariants; on in debug builds and tests after every transaction; on in release builds after load and before save |
| ARCH-R-10 | **Query API** | read-only queries by flow, staff, voice and time range, by object kind, and by ID; iteration in a defined, deterministic order |
| ARCH-R-11 | **Schema version** | the model exposes a schema version that the native format records (§11) |

### 5.2 Editing and transactions; undo and redo
- **ARCH-R-12:** All mutations MUST happen inside a transaction on the **document's owner thread** (the UI thread; §8.1). A transaction is atomic: it commits wholly or is rolled back wholly. Nested calls join the outer transaction.
- **ARCH-R-13:** Each transaction records its primitive operations with their inverses. **Undo** applies the inverses in reverse order as a new commit. **Redo** re-applies. Undo and redo MUST produce snapshots equal (by value) to those before and after the original. This is a property-based test (BENCH-T §3).
- **ARCH-R-14:** A transaction carries a user-visible name ("Add staccato", "Harmonise melody"), which is used by menus, the history list and Report a Bug diagnostics. One user action is one undo step (FB: Apply Part Layout, tempo recording, title alignment and BBH apply are all "one undo").
- **ARCH-R-15:** Undo history is unlimited by count and bounded by memory (default 256 MB per document, configurable). Older steps are discarded oldest-first. Persisting undo history across save and reopen is an option `[owner]` (inventory NOT-057); the journal format (§5.3) makes it possible.
- **Editing operations library** (SPEC-021): every editing command (note input steps, delete, copy and paste with merge rules, transpose, respell, regroup rhythms, explode and implode…) is a pure function from (snapshot, selection, parameters) to a list of primitive operations, so it is testable without UI.
- **Linked passages** (REQ): links are model data. Propagation is an edit-layer rule. After an operation on a linked source, the edit layer computes the follower operations for the enabled edit categories (rhythm, durations, articulations, dynamics, slurs…). It adds them to **the same transaction** and preserves "your own" differences. This keeps propagation undoable as one step and keeps the model free of behaviour.
- **Condensing edits** (CR "Editing"): clicks on condensed staves resolve to the real notes through the presentation's mapping (§5.5). Edits always change the real music.
- **Large edits** (MusicXML or MIDI import, Big Band Harmony apply, Apply Part Layout to all parts, whole-score transpose, large pastes, Find and Select bulk changes) follow ARCH-R-58 (§6): their operations are computed off the UI thread and only applied there.
- **Numbering (D-009):** editing operations are SPEC-021; transactions, undo, the journal and recovery are one specification, SPEC-020 (which absorbs the roadmap's former SPEC-022).

### 5.3 Autosave, journal and recovery
Design reasoning: periodic "autosave a full copy" loses up to one interval of work and costs a full serialisation each time. A **write-ahead journal** of committed transactions loses at most the last un-flushed transaction, costs time proportional to the edit, and doubles as a crash-forensics aid. This is the classic database recovery technique (write-ahead logging), restated for documents.

- **ARCH-R-16:** For every open document, the `persist` layer MUST keep a **journal**: an append-only file in local application data, not in the project folder. Reasons: speed, and keeping it away from cloud-sync clients. Contents:
  - a header with the document identity and the base file's content hash;
  - one record per committed transaction: the serialized primitive operations, a sequence number and a CRC-32C;
  - the journal **format version** and the model **schema version** (ARCH-R-11) in the header. A journal written by a different application version (for example, a crash followed by an update before the next start) is replayed only if the running version can read that schema; otherwise the user is told plainly, and the journal and checkpoint are kept untouched for the matching version (R2 m-4).
- **ARCH-R-17:** Journal appends happen on a background I/O thread. They are flushed (fsync, or `F_FULLFSYNC` on macOS) at most **1 s** after a commit, and immediately on idle, on focus loss and before risky actions (loading a plug-in, starting an export). Target: ≤ 1 ms of UI-thread cost per transaction (only an enqueue).
- **ARCH-R-18:** **Checkpoints:** every N transactions or T minutes (defaults 500 or 5 min `[confirm]`), a full snapshot is serialized in the background to a recovery checkpoint. The journal then restarts from it, which bounds recovery time.
- **ARCH-R-19:** **Recovery:** at start-up, journals without a clean-close marker are found. For each one, Jubelle loads the base file (or the checkpoint), replays the records up to the last valid CRC, validates the invariants, and offers the user a plain choice, with the windows, choices and wording that SPEC-020 defines *(0.4, A-XREF-1; SPEC-020-R-71, R-124; SPEC-020 C-14, review R4 m24)*:
  - at start-up, one **Recover Unsaved Work** window listing every interrupted session, each with **Restore**, **Save as a Copy…**, **Discard…** and **Decide Later** (SPEC-020-R-71 to R-74);
  - when a file with unsaved changes is opened, one dialog for that score ("There are unsaved changes to *Title* from 14:32 that weren't saved before Jubelle closed.") with **Restore Changes**, **Open Saved Version** and **Discard Changes…**, plus **Save as a Copy…** when the saved file changed or is missing (SPEC-020-R-124, R-77).
  The wording lives in SPEC-020 alone; this list only summarises it.

  A restored document opens as **unsaved** and never silently overwrites the saved file.
- **ARCH-R-20:** On every successful save, the previous file version is rotated into the project's **Backups** folder. Defaults: keep the last 10 saves plus one per day for 14 days `[owner]`. Backups are never deleted by recovery.
- **ARCH-R-21:** Recovery MUST survive:
  - a process kill at any instruction;
  - truncation of the journal at any byte;
  - a crash during a checkpoint;
  - a plug-in host crash (which doesn't touch the document at all).

  These are tested by fault injection (BENCH-T §3.6).
- **Saving with plug-ins (R2 m-13):** plug-in state is requested from the host process at save time with a short deadline. If the host is hung or crashed, the save uses the last state the host reported (or the state loaded from the file) and says so; a plug-in never blocks or fails a save.
- **Temporary files** left by an interrupted save are recognised by name and removed (or offered for recovery if newer than the target) at the next start.
- **Safe mode:** after two consecutive crashes within 60 s of start-up, the app offers to start with plug-ins disabled and the default workspace. Recovery still runs.

### 5.4 File I/O
| Area | Design | SPEC |
|---|---|---|
| Native project format | §11 | SPEC-010 |
| Project folders and library | §11.4 | SPEC-010 (absorbs the former SPEC-011, D-009) |
| Printing to system printers, print preview, booklet and two-sided options (ENG-038) | §5.7 print back-end (ARCH-R-61) | SPEC-052 |
| Audio tracks: a recording aligned to the score (PLY-018) | §5.9 (ARCH-R-63) | SPEC-065 |
| MusicXML import and export | §13.1 | SPEC-012 |
| MIDI import and export | §13.2 | SPEC-013 |
| PDF, SVG, PNG export | through `render` back-ends; vector PDF with embedded font subsets (OFL fonts permit embedding; LR-07) | SPEC-051 |
| Audio export | offline render of the same audio graph; WAV (own writer), FLAC (libFLAC), Ogg Vorbis and Opus (BSD libraries), MP3 and AAC through OS encoders where available (see the MP3-on-macOS gap in §14); 16-bit dithered with a seeded generator; repeated exports bit-identical; stems and drum-component stems (REQ §6) | SPEC-073 |
| Video export | static pages rendered by `render` at the chosen resolution; audio from offline render following the page sequence, with ~20 ms crossfades at joins; muxed with **platform encoders** (Media Foundation on Windows, AVFoundation on macOS), avoiding FFmpeg (LGPL, DN-06) and bundled patented codecs (LR-10). The encoder's start-up delay (priming) MUST be compensated so that the sound is sample-aligned with the WAV export (FB §AE). Windows "N" editions ship without Media Foundation codecs unless the Media Feature Pack is installed: the app detects this and explains it plainly, for video, MP3 and AAC alike `[confirm]` (R2 m-8) | SPEC-053 |
| Librarian export | numbered part files, instrumentation list, folder index (FB §R) | SPEC-054 |

**ARCH-R-22:** Every export is a background **job**:
- it works from an immutable snapshot;
- it reports progress and can be cancelled;
- it writes its output atomically (temp file, then rename);
- it is placed in the right project export subfolder (REQ: PDF Exports/Full Score, Individual Parts, Combined Parts; Audio Exports; Video Exports; Other Exports).

Exports never happen automatically (REQ).

**ARCH-R-23:** Every export verifies its own output where that is cheap: exported audio has the chosen bit depth, sample rate and channel count (FB §AD); a PDF has the expected page count.

### 5.5 Presentation: layouts, parts and condensing
- A **layout** is a view over the music: the full score, each part, combined parts, and custom layouts (SPEC-001 owns the data).
- `present` resolves a layout into a **presentation model** for one snapshot. This is derived data and never saved:
  - which staves appear, with per-system staff sets after condensing;
  - the style values in effect (house style → engraving preset → rules → layout overrides → element overrides);
  - the mapping from each presented item back to model IDs (for hit testing and editing).
- **Condensing** (CR) is a stage in `present`:
  - it classifies phrases into textures (tacet, solo, a2, chords, two voices, divisi);
  - it produces the shared-staff presentation and labels;
  - it re-runs only for the groups and phrases in a change set's region.

  Layout interaction is bounded: at most 3 re-layout passes, then the result is frozen (CR "Layout interaction"). Never in parts. Never saved, played or exported to MusicXML or MIDI.
  - Budgets (CR goal 6): ≤ 2 ms added per edit; ≤ 10% added to full layout of a 39-staff score.
- **Build order (R2 M-2):** the minimal `present` needed by engraving (the full-score layout, the style model and the settings resolver below) is built in roadmap milestone M06, before any engraving stage uses it. Parts, custom layouts, house styles and part preparation extend it in M08; condensing extends it in M16.
- **Settings resolution** follows one pattern everywhere, so that the Properties panel can show "value / default / Use default" (FB §AD): built-in default → house style → score → instrument or family → layout → passage → element. Each resolved value records its **source level**. The same resolver serves articulation playback (passage → instrument → score → default; FB §Z).
- *(0.6, R24; SPEC-030 review R18 m11.)* House styles and engraving presets are **not live levels** at run time: applying one **copies** its values into the score's style (and into layout properties and layout defaults) with a provenance record of what was applied (SPEC-001-R-146 records the applied engraving preset; recording house styles and style files the same way is proposal P-030-02, awaiting the owner), so the chains above are realised as SPEC-030 §5.5 and R-81 state (SPEC-030 DP5); "Where does this value come from?" reports the level a value is stored at and, where recorded, the style it was copied from.

### 5.6 Engraving and layout pipeline
**Design reasoning.** Engraving is split into stages with narrow, cacheable outputs, for three reasons:
1. most edits invalidate only a few measures;
2. the expensive global decisions (line and page breaking) can be re-run on cached widths without re-shaping;
3. each stage can be golden-tested on its own.

Stage order follows how a copyist works: draw the symbols, space each bar, decide the systems, finish each system, stack the staves, place the markings, then compose the pages.

| Stage | Input | Output (cached per…) | Notes and literature |
|---|---|---|---|
| S0 Resolve | snapshot, layout | per measure × staff: spelled pitches in the layout's pitch mode (concert or transposed), accidental decisions (with courtesy rules; the condensed shared-staff state per CR), beam groups, voice stem directions, presented staves (condensing) | courtesy rules are user-configurable (REQ "courtesy accidentals") |
| S1 Shape | S0 | per measure × staff: **shapes** (glyphs from SMuFL metadata, stems, flags, dots, accidental stacks, chord seconds, grace notes) with exact outlines | glyph metrics come from the font's own SMuFL metadata, scaled by staff space: this is the guard against "squished symbols" (BUG, OM 17:31) |
| S2 Horizontal spacing | S1 | per measure: a spring-and-rod model (ideal widths from duration, minimum widths from shapes, cross-staff alignment of simultaneous events) | Gourlay 1987; Gould ch. "Spacing"; owner's "custom spacing" controls feed the spacing parameters |
| S3 Line breaking | S2 widths, breaks and locks, "measures per system" rules | system boundaries | total-fit dynamic programming over measure sequences (Hegazy & Gourlay; Knuth & Plass), cost = deviation from ideal stretch plus penalties; forced and forbidden breaks; Apply Part Layout breaks honoured |
| S4 System finishing | S3, S1 | per system: justified x positions; beams (slopes, cross-staff), ties, slurs (curves avoiding shapes), tuplets, articulations, ornaments, jazz-articulation symbols, spanner segments, lyrics, chord symbols, fretboards, multimeasure rests | Gould for each element |
| S5 Vertical layout | S4 | per system: staff distances from the **upper and lower envelopes** of each staff's shapes (piecewise-constant outline profiles, sometimes called "skylines" in computational geometry), minimum distances by house style, hide empty staves, condensed staff sets | the envelope of a set of boxes is a textbook computational-geometry construction (the "skyline problem"; upper envelopes, de Berg et al., *Computational Geometry: Algorithms and Applications*); the closest distance between two staves is then the minimum gap between one staff's lower envelope and the next staff's upper envelope, computed by merging the two sorted breakpoint lists in O(width). Chosen for exactness (real outlines, not bounding boxes) and speed |
| S6 Collision and magnetic layout | S4–S5 | final positions of markings | the joint layout system (FB §AA): priority table, small vertical moves then limited sideways nudges (default ½ space, max 2), magnetic rows, "keep my position" locks; deterministic from defaults each time (no creep); bounded passes |
| S7 Page layout | S5–S6, frames, page settings | pages: system placement, vertical justification, page breaking (DP), frames and title pages, headers and footers, page numbers; parts: page-turn plans (FB §W) | page-turn optimisation is a solver over S7 inputs, applied as model edits (breaks) only after the user's review |

*(0.6, R24; SPEC-030 review R18.)* This table is an overview. The authoritative stage table, the **lead** specification of each stage and the order of the sub-steps inside S0 (multi-bar rest grouping, then spelling and accidentals, then beams, stems, rests and tie directions) and S4 (justification and courtesy items, then stems, beams, tuplets and tie endpoints, then note-attached marks, then ties and slurs, then system furniture, then default rows of free items) are SPEC-030-R-01 and R-11; units, caching and invalidation are SPEC-032's (R-10, which also adds the S5b unit for system height bounds).

- **ARCH-R-24, caching:** each stage's output is cached with a key = (input revisions of its scope, relevant style hash, font hash). A change set invalidates by region:
  - S0–S2 for the measures and staves touched (plus the measure after, for courtesy accidentals and ties);
  - S3 as described below;
  - S4–S6 for systems whose measures, breaks or widths changed;
  - S7 for affected pages.

  **S3 and incremental line breaking (corrected in v0.2, R2 M-7).** v0.1 said S3 could stop "when the new break sequence re-joins the old one". That shortcut is only valid for a *first-fit* (greedy, left-to-right) breaker. With *total-fit* breaking (Knuth & Plass; Hegazy & Gourlay), the chosen breaks are the cheapest path through the whole segment, so a change late in a segment can move breaks *earlier* than the edit, and the shortcut would make incremental layout differ from from-scratch layout (breaking ARCH-R-24's own test). The correct incremental scheme is:
  - line breaking runs independently per **break segment**: the stretch between two forced breaks (user system or page breaks, section breaks, flow starts, locked systems);
  - within the affected segment, the dynamic-programming table for the measures before the first changed measure is reused (forward costs there do not depend on later measures); the table is recomputed from the first changed measure to the segment end, and the optimal path is re-traced. This is exact, and cheap (linear in the segment length times the maximum measures per system);
  - systems whose break positions are unchanged keep their S4–S6 results;
  - the same reasoning applies to page breaking in S7 if it uses a total-fit method.

  **Owner trade-off `[owner]` (Q18):** a total-fit breaker may move systems *before* an edit, which can conflict with the owner's "only affected systems move" (ENG-051). SPEC-034 MUST offer and compare, deterministically (layout stays a function of the snapshot and style only, never of edit history): (a) total-fit per segment (best spacing; earlier systems in the same segment may move); (b) first-fit (systems before an edit never move; spacing is less even); (c) total-fit with short segments created by the user's own locks. The default is decided by the owner after seeing PDFs of both on their own charts.
- **ARCH-R-25, priority:** the layout scheduler lays out **visible pages first**. It finishes the rest in the background, cancels stale work when a newer snapshot arrives, and never blocks the UI thread beyond its frame budget.
- **ARCH-R-26, determinism:**
  - layout uses `double` arithmetic with value-changing compiler optimisations off (no fast-math, no FMA contraction);
  - **all break and placement decisions compare quantised values** (fixed-point at 1/1024 staff space `[confirm]` in SPEC-032), so tiny floating-point differences between compilers or platforms can't flip a system break;
  - no iteration over unordered containers affects output;
  - no platform math-library transcendental functions (`sin`, `cos`, `pow`, `exp`, `atan2`…) in any value that feeds a break or placement decision, because MSVC's and Apple's libraries may differ in the last bit; such decision paths use our own deterministic implementations or exact arithmetic, and ties at a quantum boundary are broken by a fixed rule (R2 m-5).
- **ARCH-R-27, convergence:** every iterative stage (condensing ↔ layout, collision passes) has a fixed maximum number of passes and freezes the last result. Layout must never loop (CR).
- **Manual adjustments** (offsets, locks, breaks) are model data. They always win, and they become obstacles for automatic placement (FB §AA).

### 5.7 Rendering
- **Display list:** a flat, immutable, per-page list of primitives:
  - glyph runs (font, glyph IDs, positions);
  - paths (lines, Béziers, fills);
  - text runs (pre-shaped);
  - images;
  - clip and group markers.

  Each primitive carries the model ID it came from and a **layer tag** (music, selection, never-printed annotations such as linked-passage brackets, playback-passage lines, timeline-only items, condensing labels).
- **ARCH-R-28:** The **same display list** feeds the screen, PDF, SVG, PNG and video frames. Only the back-end differs, so the screen matches print (WYSIWYG) by construction. Never-printed layers are dropped by the print and export back-ends (FB §Z, §AA: hidden lines, timeline markers).
- **Screen:** tiles of the page are rasterised per zoom level on worker threads (Skia CPU raster, or GPU where available), and the canvas composites them. Selection and hover overlays are drawn separately so that a selection change doesn't re-rasterise music.
- **Hit testing:** a spatial index (R-tree or uniform grid) per page, built from display-list bounds and exact outlines, maps a point or rectangle to model IDs and to condensed-note resolution (CR "Selection").
- **ARCH-R-61, printing (added in v0.2, R2 M-4):** printing to system printers (ENG-038; BR §3 "professional PDF and print output") is a fifth back-end of the same display list. Print preview shows the display list's pages as they will print. Preferred route: the platform print system (Windows print dialog and XPS/GDI print path; macOS `NSPrintOperation`) receives either our vector PDF (where the platform accepts PDF) or vector drawing commands from the display list, never a screen raster. Booklet imposition and two-sided printing (odd and even page handling, as already used for page turns) are page-arrangement steps before the back-end. Printing never changes layout. Specified in SPEC-052; built in M12 (print and preview) and M15 (print dialog options).
- **Fonts:** all ~~music and~~ score text is shaped with HarfBuzz *(0.5, R16; SPEC-031 review R15 F-22: music glyphs are looked up by name and not shaped, SPEC-031-R-25)*, and all music and text glyphs are rasterised from FreeType outlines (or Skia's equivalent) from **bundled** font files. This gives the same metrics on Windows and macOS. A missing font produces a visible notice and is never silently replaced in the saved score (FB §X).

### 5.8 Playback interpretation (`perform`)
Converts a snapshot into a **performance**: per-instrument streams of note and control events in musical time, plus a tempo map that converts musical time to seconds.

| Stage | Behaviour | Requirement source |
|---|---|---|
| P0 Structure | unroll repeats, voltas, D.C./D.S./Coda/Fine, honouring the per-repeat "play this repeat" switches and the jump-specific options; the printed signs are untouched | REQ §5; FB §AB |
| P1 Tempo map | written tempo marks, gradual changes, fermatas, **recorded tempo** (hidden data, tap-recorded, re-recordable per range) | FB §V, §W |
| P2 Swing | feels (Straight, Light, Medium, Heavy, fixed ratios, Basie, custom; tempo-dependent), scope (score, from a point, instrument), role awareness (drums, horns, rhythm section); **explicit, visible precedence**: a text marking never silently overrides the chosen feel | REQ; FB §C, §Y, §AB; BUG (swing) |
| P3 Articulations and ornaments | lengths and loudness per articulation at four levels (passage → instrument → score → default); jazz turn as a real ornament; falls, doits, scoops, plops, lifts, smears, bends and glissandos as **per-note pitch and gain curves** scaled by tempo and register | REQ; FB §C, §Z, §AB |
| P4 Dynamics | ppp–fff to dB per instrument family; hairpins as continuous curves; VST3 instruments follow the same steps | FB §C |
| P5 Device mapping | per instrument: built-in sampler parameters, or for plug-ins: key switches and expression maps, CC, **per-note expression** (VST3 Note Expression; MIDI 2.0 per-note pitch bend, or MPE where needed) so that a bend never affects other notes on the same instrument (FB §X); glide range limits per plug-in, with stepped fallback (FB §R) | FB §D, §R |
| P6 Chord-symbol and rhythm playback | optional | inventory baseline |
| P7 Tuning and temperaments (added in v0.2) | each note's sounding pitch in cents from the chosen tuning system or temperament and from microtonal accidentals (NOT-051); delivered as per-note pitch offsets through the same per-note expression path as P5 | PLY-032, NOT-051 (professional baseline, OD-01) |
| P8 Humanisation (added in v0.2) | seeded timing and velocity variation, off by default; never changes notation | PLY-023 |
| P9 Audio-track sync (added in v0.2) | sync points (score position ↔ recording time) become tempo-map constraints so that the score follows a recording, or the recording is played against the score | PLY-018; ARCH-R-63 |

- **ARCH-R-29:** `perform` MUST be a pure function of (snapshot, playback settings, seed), so that it is deterministic and testable through onset-time assertions. Any humanisation is seeded and off by default (FB §Y: "no random timing").
- **ARCH-R-30, incremental:** after an edit, only the affected time range (after repeat unrolling) is re-interpreted. Target ≤ 50 ms to have updated events ready, with no audible glitch during playback. The audio thread switches to new event blocks at block boundaries.
- Playback settings never change notation (REQ; P9).

### 5.9 Audio
- **Engine:** a pull-model graph run by the device callback:
  - instrument sources: the built-in sampler, SFZ (sfizz), plug-in instruments through the host process, and MIDI-out to external devices;
  - each source feeds a channel strip: trim, gain, pan, insert effects, sends;
  - buses (reverb and so on) feed the master, then a look-ahead **limiter** that never goes above −1 dBFS and leaves quiet music untouched (FB §J), then the device.
- **Levels:** a per-instrument gain table targeting about −20 dBFS RMS on a defined test note (owner decision P1, FB §D). Ensemble trim. Plug-in trims.
- **Instrument hosting:**
  - built-in sampler for SF2/SF3 (an own implementation from the public SoundFont 2 specification, which avoids FluidSynth's LGPL, DN-06). **Clean-room note (R2 m-7):** SF3 (SoundFont with Ogg Vorbis-compressed samples) is a de facto extension that originated in another notation program's project. SPEC-071 MUST describe it only from public, non-source documentation and from example files, cite that documentation, and never consult any program's SF3 reading code `[confirm]` that such public documentation exists; otherwise SF3 is specified from black-box study of files only;
  - SFZ through sfizz (BSD-2);
  - VST3 instruments and effects out of process (§12.7);
  - CLAP later (MIT); Audio Units on macOS later; VST2 never (not licensable).
- **Default sound set:** a licensed, redistributable set covering every template instrument is needed. No candidate is settled. GeneralUser GS's sample provenance is uncertain (FB §AC). `[owner]` (see §14).
- **MIDI I/O:** device enumeration and hot-plug; input for note entry, step-time and real-time recording, and tempo tapping (with delay calibration); output to external devices; through libremidi.
- **Offline render:** the same graph, driven by a render clock faster than real time (or real time for plug-ins that require it). Bit-identical for the built-in sampler; plug-in determinism depends on each plug-in, and this is documented.
- **Stems and drum components:** each stem or component group is a separately routed render of the relevant voices. Drum-kit components are mapped through the drum-kit definition (REQ §6).
- **Built-in effects (added in v0.2, R2 M-5; PLY-028):** reverb, EQ and compressor as our own DSP (from public DSP literature, e.g. feedback-delay-network reverbs and the RBJ "Audio EQ Cookbook" biquads), usable as channel inserts and on buses, real-time safe under ARCH-R-34. Third-party VST3 effects remain available through the plug-in host. Specified in SPEC-076; built in M10.
- **ARCH-R-63, audio tracks (added in v0.2, R2 M-5; PLY-018, BR §3 "audio synchronization … where feasible"):** a score MAY hold audio tracks: a reference to an audio file stored in the project folder (project-relative path, never inside the score file), a gain and mute, and a list of **sync points** anchored to musical time (ARCH-R-05). The model stores only the reference and the sync points (SPEC-001 extension `[confirm]`); `audio` plays the file as a source in the graph, streamed from disk on a non-RT thread with RT-safe hand-over; `perform` P9 uses the sync points. Manual sync points come first; automatic alignment (tempo detection) is a later extension. Specified in SPEC-065; built in M23 (scope per OD-27).
- **Hybrid audio (FB §M; PLY-137):** real-time rendering wherever interaction needs it; a cached offline render of unchanged regions MAY be used for heavy plug-in sets, keyed by the snapshot region, the instrument setup and the plug-in states, and invalidated automatically by any change set touching it. Never used when invalidation can't be proved.
- **Device and latency:** WASAPI shared and exclusive on Windows, CoreAudio on macOS; ASIO only if the owner signs Steinberg's agreement (DN-05). Buffer size and sample rate are configurable; the default buffer is 256 frames `[confirm]`.

### 5.10 The application
| Area | Architecture | SPEC |
|---|---|---|
| Windows and documents | several documents open; each document can have several views (score, a part, split views); a document-level controller owns the transaction manager and the snapshot publisher | SPEC-090 |
| **Command registry** | **every user action is a registered command**: ID, plain-language name, category, icon, enabled and checked predicates, parameters, scripting exposure, Learning Center link. Menus, toolbars, shortcuts, the command search, context menus, profiles, scripting and accessibility all read the registry. Its completeness test is the "no command disappears" test (FB §T, §P) | SPEC-090 |
| Score canvas | page view and continuous view; tiled rendering (§5.7); smooth scroll and zoom; selection overlays; drag editing with live preview against a scratch transaction | SPEC-091 |
| Note input | computer keyboard, mouse, MIDI step-time, MIDI real-time, on-screen piano keyboard and fretboard (NOT-086); input state machine in `edit` (testable headless); profile-specific key maps; out-of-range note colouring from the instrument ranges in `analysis` (APP-049) | SPEC-093 |
| Menus, shortcuts, toolbars | data-driven by the active workflow profile | SPEC-092 |
| Workflow profiles | a **profile is data**: shortcut map, menu arrangement, toolbar order, note-input preferences, default settings; Jubelle, "MuseScore-style", "Finale-style", "Noteflight-style" (names pending DN-10); user changes stored per profile, with "Restore defaults"; anything unplaced goes to a fallback menu (FB §P). Profiles imitate *behaviour only*: no copied artwork, icons, wording or screen designs (LR-08) | SPEC-092 |
| Palettes | searchable item catalogue (e.g. "jazz turn") applying commands | SPEC-094 |
| Properties | contextual; one generic "value / default / Use default" editor fed by the settings resolver (§5.5) | SPEC-094 |
| Mixer UI and transport | channel strips, plug-in slots, presets per instrument saved with the score, level meters (fed from the audio thread through lock-free meters) | SPEC-098 |
| Timeline | a horizontal, resizable, toggleable lane view: bar ruler, playhead, rehearsal-mark markers, custom markers (never printed), recorded-tempo lane, proofread findings; click to navigate; play from a marker | SPEC-097 |
| Project library | browse categories and projects; New Score dialog integrated with categories and templates; "Add to Projects" for outside files (copies, never moves); duplicate detection; project pictures | SPEC-095 |
| Templates | data packages (instruments, order, brackets, house style, page format); re-authored independently (FB §X); Save as Template (the source score is never modified) | SPEC-099 |
| Preferences | §8.6 | SPEC-090 |
| **Workspaces and customisation** (added in v0.2, R2 M-4; APP-011, APP-027, APP-037; BR §7 "accessibility and customization") | **ARCH-R-62:** a *workspace* is data: which panels are shown, docked or floating, their sizes and positions, toolbar contents and order, palette selection and order, and the canvas view settings. Workspaces are named, saved per user (not in the score), switchable at any time, with "Restore defaults". A workspace is independent of the workflow profile (which owns shortcuts, menu arrangement and note-input preferences), so the two combine freely. The shortcut editor edits the active profile's shortcut map and reports conflicts. Panel docking comes from the UI toolkit (DN-01); the workspace format is toolkit-neutral, so it survives a toolkit change (ARCH-R-57) | SPEC-092 (shortcuts), SPEC-105 (workspaces and customisation) |
| Recent files, version history (added in v0.2; FIL-027, FIL-025) | Recent: the last saved scores by real save time (FB §AF), kept in user settings. Version history: a browsable list of the project's Backups (§11.3) with "Open as copy" and "Restore as current" (never overwriting without a backup); no separate version store | SPEC-095 |
| Tooltips, tips and sample scores (added in v0.2; APP-045, APP-046) | tooltips and tips come from the command registry and the settings schema (ARCH-R-43), so every command and setting has one; sample and tutorial scores are bundled content with verified licences (BENCH-T BT-R-05) | SPEC-100 |
| Dialog memory (APP-048) | export and print dialogs remember their last settings per score and per user, through the settings schema | SPEC-094 |
| Learning Center | bundled offline content (guides, tutorials, shortcuts, instrument ranges and transpositions with ensemble presets read from templates); full-text search index built at build time; guides can highlight or run commands | SPEC-100 |
| Report a Bug | §10.6 | SPEC-101 |
| Accessibility | §8.9 | SPEC-902 |
| Localisation | §8.10 | SPEC-903 |
| Arranging tool UIs | BBH wizard (select → instruments → technique → options → preview and listen → apply, with up to four kept versions and a report); chord identifier; linked passages (on-score bracket, "Link to…", Properties section); Apply Part Layout; page turns; proofread; Find and Select; Record tempo | SPEC-140…146 |
| Publishing | YouTube publishing exists in current Jubelle (FB §J); credentials in the OS secure store; scope and OAuth-client ownership for a commercial product `[owner]` | SPEC-104 |

### 5.11 Commercial infrastructure
See §10.

---

## 6. Threading and concurrency

```mermaid
flowchart TB
  subgraph Main[UI thread: one per process]
    UI[event loop, commands, transactions, notifications]
  end
  subgraph Workers[worker pool: N = cores - 1]
    LAY[layout jobs]
    TILE[tile rasterisation]
    PERFJ[playback preparation]
    ANAJ[analysis, proofread, BBH generation]
    EXPJ[export jobs]
  end
  IO[I/O thread: journal, save, checkpoints]
  RT[real-time audio thread: device callback]
  MIDI[MIDI input thread]
  LOG[log writer thread]
  PHP[(plug-in host process: own RT thread)]
  UI -- publish snapshot rev N --> LAY & PERFJ & ANAJ & EXPJ & IO
  LAY -- layout rev N ready --> UI
  PERFJ -- event blocks via SPSC queue --> RT
  RT -- meters, playhead via atomics --> UI
  MIDI -- timestamped events via SPSC --> UI & RT
  RT <-- shared-memory ring buffers --> PHP
  UI & Workers & IO -- log records via MPSC --> LOG
```

- **ARCH-R-31, single writer:** the model is mutated only on the UI thread. Reasons: edits are short (budget ≤ 2 ms of model work); this removes all write-write races; and readers on other threads use immutable snapshots, so they never need locks on the model.
- **ARCH-R-58, large transactions (added in v0.2, R2 M-8).** ARCH-R-31's ≤ 2 ms holds for ordinary edits, but some single user actions produce tens of thousands of primitive operations (MusicXML import of a large score, BBH apply, Apply Part Layout to all parts, whole-score transpose, large pastes, bulk Find and Select edits). Running them wholly on the UI thread would freeze the window for seconds. Therefore:
  1. **Compute off the UI thread.** The operation list is computed on a worker from an immutable snapshot (editing operations are already pure functions of the snapshot, §5.2), with progress and Cancel shown to the user.
  2. **Apply on the owner thread, with a revision check.** If the document's revision is unchanged, the ready list is applied as one transaction. If the user edited meanwhile, the computation is re-run on the new snapshot (or the user is asked), never applied blindly. While a large edit is being computed, further edits to the same document are either queued or the editor is put in a clearly shown "working…" state `[confirm]` in SPEC-020.
  3. **New documents are built off the UI thread.** An import into a new document builds the model on a worker as an unpublished document and is adopted by the UI thread with one pointer swap; it needs no UI-thread transaction at all.
  4. **Apply cost** is bounded by the primitives' apply speed: target ≤ 100 ms on the UI thread for 100,000 primitives `[confirm]` in SPEC-020 after measurement; above that, the UI shows a progress state rather than freezing. Undo of such a transaction has the same budget.
  5. **Memory:** the undo record of a large transaction counts against the undo budget (ARCH-R-15); an import into a new document starts with an empty undo history.
- **ARCH-R-32, snapshot publication:** an atomic pointer swap to a reference-counted snapshot. Reclamation is deferred; snapshots are freed on a non-real-time thread.
- **ARCH-R-33, background work:** layout, rasterisation, playback preparation, analysis and export run on a work-stealing pool with **priorities**: interactive (visible-page layout, tiles) > preparation > background (full-document layout, proofread) > export. Every job carries the snapshot revision and checks a cancellation token, so stale work is cancelled when a newer revision supersedes it. Editing always runs ahead of background work (FB §M).
- **ARCH-R-34, real-time audio thread:** MUST NOT:
  - allocate or free memory;
  - take locks or wait;
  - do file or network I/O;
  - log synchronously;
  - call the UI toolkit;
  - call into code that may do any of these.

  Communication uses wait-free single-producer single-consumer queues and atomics. New event blocks and graph changes are prepared off the RT thread and swapped in at buffer boundaries. Retired objects go back to a non-RT thread for freeing. (Bencina 2011.) Enforcement: an RT-safety test build that traps allocation on the audio thread.
- **ARCH-R-35, plug-ins:** plug-in DSP runs in the plug-in host process on its own RT thread, synchronised per buffer through shared memory and a wake-up primitive. This costs one buffer of latency in out-of-process mode (§12.7). The main audio thread never waits for a host process: it signals the host and reads the block the host completed for the previous buffer (pipelining), so ARCH-R-34 holds. A host that misses its deadline contributes silence for that buffer (counted and reported as a dropout of that plug-in only). A plug-in crash or hang (detected by a watchdog) silences that plug-in, keeps the rest of the mix playing, and shows a plain message.
- **Third-party DSP inside our process** (sfizz, codecs) must also pass the RT-allocation trap; if it can't, it runs in the plug-in host process like a plug-in (R2 note).
- **MIDI input** is timestamped at arrival and routed both to the RT thread (for live monitoring) and to the UI thread (for note input).

---

## 7. Events and notifications
- **ARCH-R-36:** After a commit, the document controller emits **one** `DocumentChanged(change set, new revision)` notification on the UI thread. Observers (layout scheduler, playback preparer, properties, timeline, accessibility tree, proofread "stale" flag, scripting hooks, journal) receive it in a defined order.
- **ARCH-R-37:** Observers MUST NOT mutate the model synchronously inside a notification (no re-entrancy). Follow-up edits are posted as commands and become new transactions. The only exception is linked-passage propagation, which is not an observer but part of the originating transaction (§5.2).
- Other buses:
  - `SelectionChanged` (per view);
  - `LayoutReady(revision, pages)`;
  - `PlaybackPosition` (polled at frame rate from an atomic);
  - `DeviceChanged`;
  - `PluginStateChanged`;
  - `JobProgress`;
  - `LicenceStateChanged`;
  - `SettingsChanged(key)`.
- Notifications coalesce: several commits inside one frame interval produce one layout request covering the union of regions.

---

## 8. Cross-cutting concerns

### 8.1 Process model
- **Main process:** UI, engine and audio.
- **Plug-in host process(es):** one per plug-in, or one per plug-in vendor, configurable `[confirm]` in SPEC-075.
- **Crash-handler process** (§10.5).
- *(0.5, R16; SPEC-031 X-031-10, R-122)* **Font helper process:** a short-lived process that makes the first parse of a system font file not seen before, so that a crash in a font library on a damaged or hostile file cannot end the session; such a file is quarantined by content hash (SPEC-031-R-122; limits `[confirm]` with SPEC-002, SPEC-031 C-031-09).

### 8.2 Error handling
- **ARCH-R-38:** Expected failures (file not found, a bad MusicXML element, a device that went away, a plug-in that failed to load) are **values**: `Result<T, Error>` with a machine code, a plain-language message and a context. `std::expected` is C++23, so we use our own type in C++20, compatible with it for a later switch.
- **ARCH-R-39:** Exceptions are not thrown across module boundaries, never on the RT thread, and never from destructors. Third-party exceptions are caught at the boundary.
- **ARCH-R-40:** A programming-error invariant failure inside a transaction:
  - **rolls the transaction back**;
  - logs a diagnostic, including the failing invariant;
  - offers Report a Bug;
  - leaves the document in its last valid state.

  Never-lose-work outranks fail-fast for user documents. Debug builds assert.
- **Importers** never fail silently. Anything skipped goes into an **import report** (FB §G).

### 8.3 Extensibility: scripting plug-ins
Current Jubelle has scripting plug-ins (FB §E). Jubelle Next offers a **sandboxed script API**.

| Option | Licence | For | Against |
|---|---|---|---|
| Lua 5.4 | MIT (lua.org) | tiny, very embeddable, easy to sandbox | less familiar to most users |
| QuickJS (or the quickjs-ng fork) | MIT (bellard.org; fork `[confirm]`) | JavaScript is widely known | larger; sandboxing must be done carefully |
| none (macros only) | — | simplest | loses an existing feature |

**Recommendation:** JavaScript through QuickJS, because users are more likely to know JavaScript. Lua is a close second. `[owner]` if the owner has a preference.

**Security model (ARCH-R-41):**
- Scripts run in a separate interpreter instance with **no ambient authority**: no file, network or process access by default.
- A script's manifest declares the capabilities it needs (read the score; edit the score; read or write files in a chosen folder; show a dialog). The user approves them at install time, and again whenever they change.
- Scripts read immutable snapshots and edit only through **commands in one named transaction**, so every script action is undoable and invariant-checked.
- CPU-time and memory limits apply. A runaway script is stopped and its transaction rolled back.
- Scripts never run on the RT thread.
- The plug-ins page lists scripts and audio plug-ins together, with enable, disable and remove (FB §H).

Signing of scripts is not required for personal scripts `[owner]` (for distribution later).

### 8.4 Logging
- Structured records: time, thread, module, level, message key and parameters.
- Records go into an in-memory ring (the last ~5,000 records, for crash and bug reports) and to rotating files in app data (10 × 5 MB).
- **ARCH-R-42:** Logs MUST NOT contain score content, titles, file names, user names or full paths. Paths are logged as tokens (`<projects>/…/<file#3>`). The same sanitizer serves crash reports and Report a Bug (FB §O, §Y).
- The RT thread logs only through a lock-free queue with pre-formatted codes.

### 8.5 Diagnostics
- `Help › Diagnostics` shows: versions, OS, CPU and RAM, GPU, audio device and buffer, plug-ins loaded, licence state (no secrets), workflow profile, and the last crash ID.
- It is exported as part of Report a Bug.
- Performance counters per operation (edit, layout, render, playback preparation) are always collected (cheap). They can be shown in a hidden developer overlay.

### 8.6 Configuration
- **Layers:** built-in defaults (compiled-in schema with types, ranges and descriptions) → workflow profile → user preferences (JSON in app data, schema-versioned, atomic writes) → per-score settings (in the score) → per-layout → per-passage → per-element (§5.5).
- **ARCH-R-43:** Every setting is declared once in a schema (key, type, default, range, plain-language label, help link, level at which it may be set). The Preferences UI, Properties, scripting and validation are generated or driven from this schema.
- Adaptive performance profiles (Automatic, High Performance, Balanced, Low Resource; FB §M) are named bundles of real settings (worker count, tile cache size, audio buffer, background-layout aggressiveness).

### 8.7 Memory targets
| Item | Target (reference machine, §9.2) |
|---|---|
| Application idle, no document | ≤ 250 MB resident (excluding sample data) |
| Model, 40-staff × 300-bar orchestral score (~150 k events) | ≤ 120 MB, including undo for 1,000 steps (SPEC-001 sets bytes per object) |
| Layout caches for that score, all pages | ≤ 200 MB; evictable under memory pressure, recomputable |
| Tile cache | ≤ 256 MB, LRU |
| Total, that score open with built-in sounds playing | ≤ 900 MB excluding sample streaming buffers |
| Leaks | zero bytes growth across 50 open/close cycles (± allocator noise, 1 MB) |

All figures are `[confirm]` once SPEC-001 and a first measurement exist. They are budgets, not guesses to be relaxed silently. A change needs a recorded decision.

### 8.8 Performance budgets per operation
See §9.2.

### 8.9 Accessibility
- Standard widgets get platform accessibility (UI Automation on Windows; NSAccessibility on macOS) through the UI toolkit.
- The **score canvas** exposes its own accessible tree:
  - document → flow → system → staff → measure → event;
  - each node has a spoken description ("Trumpet 1, bar 12, beat 3, E-flat 5 eighth, staccato");
  - keyboard navigation commands mirror the tree.
- Everything can be operated from the keyboard. High-contrast theme. Interface scaling of 100–200% checked (FB §J, §R).
- Target: WCAG 2.2 AA principles applied to desktop software `[owner]` confirm the level.

### 8.10 Localisation
- All user-visible strings are keyed. Plurals and parameters use ICU-style message *syntax*. This does not imply adopting the ICU library: ICU is under the Unicode License v3, which is not on the pre-approved list in `DEPENDENCIES.md`, so using ICU (directly, or through Skia's or Qt's optional ICU features) needs a register entry and owner approval first (R2 M-10). Right-to-left is not planned.
- English first; languages `[owner]`.
- Learning Center content is localisable per language bundle.
- Musical terms in the score (e.g. "a2", "Solo", "unis.") are **style settings**, not interface strings.

### 8.11 Security (summary)
- Signed updates (§10.3).
- Signed licence files (§10.4).
- Sandboxed scripts (§8.3).
- Out-of-process plug-ins (§12.7).
- Fuzzed parsers for every file format we read (BENCH-T §3.5).
- Secrets only in the OS secure store (FB §AD).
- The release signing key never in the repository, logs or a conversation (FB §U).

### 8.12 Provenance and clean-room gates (added in v0.2, R2 M-6; BR §9, LR-01, LR-03)
- **ARCH-R-59, provenance record per module:** every module (§4.1) and every build target in the implementation repository MUST carry a machine-readable provenance record with: its originating SPEC IDs and their status at implementation time; the authoring environment and session IDs; its dependencies (by `DEPENDENCIES.md` ID); its licence; its implementation history (commits mapped to sessions, with AI involvement and the owner's or a human's meaningful contributions noted); its test IDs; and any external references used (standards, literature). CI MUST fail when a module lacks a record, cites a SPEC not in `Reviewed (agent)` or `Approved (owner)` status, or links a dependency not in the register. The records feed `PROVENANCE.md`. Nothing in them claims that AI output is owned or legally safe (BR §9; LR-01).
- **ARCH-R-60, similarity scan:** a similarity scan of new code against MuseScore and other GPL notation code (LR-03; COM-048) MUST run in an **isolated verification environment** that is the only place holding the comparison corpus and that reports only match / no-match with locations in *our* code, never the matched foreign text. It runs before each milestone is marked "built and tested" (BENCH-T §4) and before every release. The verification environment is operated only by a session or person that writes neither specifications nor implementation code (~~for example the coordinator, which is already excluded from authorship, LR-04~~ *(0.5, R16; SPEC-906 review R11 B1, SPEC-906-R-123, R-124; owner decision OD-903)* a dedicated verification session or person, never the session that commissions agents or writes prompts, working in an AI context separate from all other sessions; the owner chose a separate Claude project used only for scanning); specification and implementation agents never see the corpus or the matched text, and a match reaches them only as "review this location in our code" (added by R2b). The tool is built and validated in M01, before the first engine code is merged. A match blocks the milestone until a human reviews it. The scan's limits are documented: no result is a legal clearance.

---

## 9. Performance

### 9.1 Why the design should be fast
- **Incremental work everywhere:**
  - snapshots are O(change);
  - layout re-runs per region, and line breaking stops when it re-synchronises;
  - tiles are re-rasterised only for changed bounds;
  - playback is re-prepared only for the changed range;
  - the journal records only the edit.
- **Visible first:** the layout scheduler and the tile scheduler serve what is on screen first.
- **No UI-thread I/O:** saving, checkpoints and exports run on snapshots.
- **Cache-friendly data:** structure-of-arrays where SPEC-001 permits; no per-element heap allocation on hot paths in layout.
- **Parallelism by independence:**
  - S0–S2 per measure and staff in parallel;
  - S4–S6 per system in parallel;
  - tiles per page in parallel.

### 9.2 Performance budgets per operation (normative targets)
Reference machines `[owner]`: **RM-W**, the owner's Windows PC (specification to be recorded), and **RM-M**, a mid-range Apple-silicon Mac (M1 or later, 16 GB). Corpus documents are as in `BENCHMARKS-AND-TESTING.md` §2. Times are wall clock. *(0.4, A-XREF-1; SPEC-900 X-05, X-08.)* Repetitions and statistics follow SPEC-900-R-51 (20 runs where a whole-run median or p95 is budgeted; at least 1 024 pooled samples for per-operation p95 and p99), since a p95 over 10 runs is in effect the slowest run. Interaction budgets (note entry, edits, undo) are **processing latency** as SPEC-900 defines it (input event → frame ready, including GPU work, SPEC-900-R-33, R-33a); the time until light leaves the screen is measured externally and reported, not budgeted. The budget values are unchanged. Reference machines and documents: SPEC-900 §5.1 and §5.3 (ORCH-40×300 is the ≈ 150 000-event document, not SPEC-001's RD-1).

**How to read the last column (corrected in v0.2, R2 M-9):** it is *context only*. Most entries there measure a **different operation** from the budget in the same row (for example "open + PDF" against "open → first page visible", or "open + MIDI" against "MIDI export" alone), on a 39-staff, 285-bar score rather than ORCH-40×300. They MUST NOT be read or reported as speed-ups. Every comparison with current Jubelle is made only under the equivalence rules of `BENCHMARKS-AND-TESTING.md` §1.1 (BT-R-01), with both programs doing the same job on the same file and machine.

| Operation | Document | Budget | Context only, not comparable: current Jubelle observation (FB §M, black-box; a different operation unless stated) |
|---|---|---|---|
| Open → first page visible | ORCH-40×300 | ≤ 0.8 s | open + PDF 7.1 s (39 staves, 285 bars) |
| Open → all pages laid out | ORCH-40×300 | ≤ 2.0 s | — |
| Save (UI-thread blocking time) | any | ≤ 16 ms | open + save 8.1 s |
| Save (complete, background) | ORCH-40×300 | ≤ 400 ms | — |
| Note entry: keypress → note ready to display (processing latency, SPEC-900-R-33) | BB-18×200 | ≤ 16 ms p95 | "editing at least as responsive as the base program"; 39-staff edit ~15–20% slower; one note on a 39-staff score in ~73 ms, target < 100 ms (FB §AE) |
| Note entry | ORCH-40×300 | ≤ 25 ms p95, ≤ 50 ms p99 | — |
| Edit (property change) → repainted | ORCH-40×300 | ≤ 25 ms p95 | — |
| Edit causing reflow of the rest of the score | ORCH-40×300 | visible area ≤ 33 ms; whole document in background ≤ 1 s | — |
| Undo or redo → repainted | ORCH-40×300 | ≤ 25 ms p95 | — |
| Condensing extra per edit | ORCH-40×300 | ≤ 2 ms | CR goal 6 |
| Condensing extra on full layout | 39-staff | ≤ 10% | CR goal 6 |
| Magnetic + collision extra on full layout | 39-staff | ≤ 10% | FB §AA |
| Scroll and zoom frame time | any | ≤ 16.7 ms p95 (60 fps) | FB §R asks for frame times |
| PDF export, full score | ORCH-40×300 | ≤ 3 s | open + PDF 7.1 s |
| MIDI export | ORCH-40×300 | ≤ 0.5 s | open + MIDI 37.3 s |
| Playback start (press → first sound), built-in sounds | ORCH-40×300 | ≤ 150 ms | FB §R "time to first sound" |
| Playback start, plug-ins already loaded | BB-18×200 | ≤ 300 ms | — |
| Playback re-preparation after an edit | any | ≤ 50 ms | — |
| Journal cost per transaction (UI thread) | any | ≤ 1 ms | — |
| Crash recovery (open + replay 5,000 edits) | ORCH-40×300 | ≤ 3 s | — |
| Cold start → start window | — | ≤ 3 s (the owner accepts a longer launch; FB §M) | — |

**ARCH-R-44:** These budgets are gated in testing (BENCH-T §3.7). A budget is changed only by a recorded decision, never by weakening a test (FB §U).

---

## 10. Commercial infrastructure

### 10.1 Installers
- **Windows:** a signed MSI. **Tool choice needs the owner (R2 M-10, new decision Q19):** WiX v6 and later carry FireGiant's "Open Source Maintenance Fee", which organisations with more than $10,000 annual revenue must pay by sponsoring the WiX project, and v7 enforces acceptance of its EULA (docs.firegiant.com/wix/osmf, read 1 Dec 2026). A commercial Jubelle would therefore pay money for WiX v6+, which needs owner approval. Also, the MS-RL is not on the pre-approved list, and WiX custom-action binaries can end up inside the shipped MSI (D-24 `[confirm]`). Options: (a) WiX v6+ with the fee (owner approval); (b) an older WiX version without the fee, with its MS-RL terms reviewed (owner approval, and a maintenance risk); (c) another MSI or installer builder with a pre-approved licence (Inno Setup does not produce MSI, which affects COM-001's "MSI upgrade"). No installer tool is adopted until the owner decides. Per-machine install, Start-menu entries, file associations for the native format, upgrade code for in-place upgrades, coexistence with other notation programs (its own folders and settings; FB §Q), and a clean uninstall that never deletes user projects or settings (inventory COM-024).
- **macOS:** a universal (arm64 + x86_64) app in a signed, notarised DMG (DN-09; macOS 13+ per DN-13).
- **ARCH-R-45:** every release build MUST generate `THIRD_PARTY_NOTICES` from `DEPENDENCIES.md`. **The release fails if any shipped component lacks a recorded, verified licence.** This prevents a repeat of the FDK AAC notice problem (BR §6).

### 10.2 Channels
Stable and Testing. Development builds are never offered by the updater (FB §Y).

### 10.3 Updater
Owner decision D6 (FB §Y):
- HTTPS from the release host only;
- a checksum manifest signed with **Ed25519** and checked against a public key built into the app;
- the SHA-256 of the download must match, and any mismatch deletes it;
- automatic checks are **off by default**;
- Download and install / Later / Skip this version;
- in-place upgrade with rollback;
- the previous installer is kept ("Reinstall previous version");
- the private key is held by the owner only.

Implementation choice:
- **Windows:** our own small update client: the manifest fetch, signature check (libsodium or Monocypher, D-23), MSI launch. WinSparkle documents only DSA signatures, which doesn't meet the Ed25519 decision.
- **macOS:** Sparkle 2 (MIT), which natively supports EdDSA (ed25519) signatures and delta updates. Or our own client for symmetry `[confirm]` in SPEC-121.

### 10.4 Licensing and activation
Subscription **and** lifetime, offline-tolerant, provider-neutral (DN-08).

```mermaid
sequenceDiagram
  participant U as User
  participant A as Jubelle app
  participant S as Licence service (provider via DN-08)
  U->>A: enters licence key or signs in (once)
  A->>S: activate(key, machine token)
  S-->>A: signed licence file (Ed25519): type, holder, expiry, features, machine token
  A->>A: verify signature offline with built-in public key; store in OS secure store
  Note over A: everyday use: offline verification only
  A-->>S: (subscription) silent refresh when online, before the token expires
  S-->>A: refreshed licence file
```

- **Lifetime licence:** a signed, non-expiring licence file for a version range `[owner]` ("all 1.x updates" vs "updates for 12 months"). It is bound to a privacy-preserving machine token (a salted hash of stable machine identifiers, never raw serials), with N activations and self-service deactivation `[owner]` (inventory COM-019).
- **Subscription:** a signed licence file with an expiry (e.g. 30 days), refreshed automatically when online, plus an **offline grace period** (e.g. 14 days after expiry) `[owner]` (COM-018).
- **ARCH-R-46:** When a licence is missing, expired or invalid, the app MUST still:
  - open, view, play, **save**, export to PDF and MusicXML, and recover all of the user's work.

  What is restricted (for example, editing) is `[owner]`. A licence check never runs in the middle of an edit, a save or a recovery.
- A **trial mode** (COM-017) is a licence file of type "trial" `[owner]`.
- Licensing is isolated in `commercial`. The engine has no knowledge of it.
- **Offline activation** (a request file and a response file through another machine) is offered for studios without internet `[owner]`.
- Fraud resistance is proportionate: signed files, no obfuscation arms race, nothing that can damage user data.
- **Key separation (R2 m-11):** the licence-signing key (held by the licence service) and the update-signing key (held by the owner only, §10.3) are different keys; the app embeds both public keys, and a compromise of one never affects the other. Key rotation: the app accepts a short list of public keys so a key can be replaced in an update.
- **Clock changes (R2 m-11):** subscription expiry is checked against the later of the system clock and the latest time seen in any verified licence file or server response, so setting the clock back doesn't extend a subscription; a clock that jumps forward never locks the user out of saving or exporting (ARCH-R-46).

### 10.5 Crash reporting and diagnostics
Owner decision D7 (FB §Y):
- **Capture:** Crashpad (Apache-2.0) as an out-of-process handler writes a minidump locally. A "session open" marker detects crashes it can't capture.
- **Report contents:** the report builder extracts: version, OS, crash type, the stack as **module + offset only**, and cleaned last log lines.
- **Memory dumps:** off by default, opt-in per report with a warning.
- **On the next start:** Review report / Send / Don't send. Nothing is sent without review.
- **Grouping:** crash signatures group duplicates. Debug symbols are kept privately.
- **Offline:** sending waits until the machine is online.
- **Send destination:** D7 is "browser submission to a private repository", which works for the owner but not for customers (they can't reach a private repository). A commercial endpoint, such as the provider's support desk or an own HTTPS endpoint with no stored token, is `[owner]` (§14).

### 10.6 Report a Bug
Behaviour as in FB §O, rebuilt to work end to end (BUG: "bugged"):
- fields, up to 5 screenshots of **Jubelle's own windows**, and optionally the last saved score (off by default);
- "What is included" preview;
- the sanitizer from §8.4;
- the diagnostics from §8.5;
- the result is a local ZIP.

Sending uses the same channel decision as crash reports `[owner]`. It works offline by saving and queueing. It is covered by an end-to-end test on both platforms.

### 10.7 Telemetry
**Opt-in only, off by default** (LR-12):
- anonymous feature counts and performance histograms;
- no score content, names or paths;
- a visible "what we collect" page;
- no third-party analytics SDK.

`[owner]`: whether to have telemetry at all.

---

## 11. The native project format (D-006)

### 11.1 Requirements
| ID | Requirement |
|---|---|
| ARCH-R-47 | **Atomic save:** write a temporary file in the same folder, flush it to disk, verify it by reading it back and checking hashes, then atomically replace the target (`ReplaceFileW`/`MoveFileExW` with write-through on Windows; `rename` + `F_FULLFSYNC` + directory fsync on macOS). The last good version is never damaged (REQ). |
| ARCH-R-48 | **Cloud-sync tolerance:** the project root defaults to the Desktop (REQ), which is often synced (e.g. OneDrive "Desktop backup"). A save MUST cope with transient locks from sync clients and antivirus (bounded retries, then a plain message and "Save a copy elsewhere"). A score is a **single file**, never a live database with side files, so a sync client never sees a half-written multi-file state. |
| ARCH-R-49 | **Integrity:** a manifest with a SHA-256 for every part and a format version. On open, a mismatch triggers recovery: open the parts that verify and report the rest, or offer the latest backup. |
| ARCH-R-50 | **Versioning:** a format version `major.minor`. Minor additions are optional fields that older readers skip. A major change needs a migration. Each file records the writing app's version. |
| ARCH-R-51 | **Forward compatibility:** an older Jubelle opening a newer minor version opens it, preserves unknown data on re-save where it can, and warns. A newer major version is refused with a plain message ("made with a newer Jubelle; please update"). (Inventory FIL-026.) |
| ARCH-R-52 | **Backward compatibility:** every released format version stays readable forever. The test corpus keeps one file per released version. |
| ARCH-R-53 | **Determinism:** saving the same snapshot twice gives byte-identical files (no timestamps inside content parts; deterministic ordering; fixed compression settings). This makes integrity checks and tests simple. |
| ARCH-R-54 | **Cross-platform:** identical files on Windows and macOS; UTF-8; no platform paths stored (project-relative only; REQ "files work between both operating systems"; "moving or renaming a project should not break its internal file references"). |
| ARCH-R-55 | **Performance:** load and save within the budgets in §9.2. Loading is parallelisable by part. |
| ARCH-R-56 | **What is stored:** the model only (SPEC-001), including Jubelle data, settings and overrides. **Never:** layout geometry, the condensed presentation, caches. An optional thumbnail for the library is the only derived item. |

### 11.2 Container choice
| Option | For | Against |
|---|---|---|
| **A. ZIP container** (deflate, zlib) holding a manifest and model parts | one file; atomic replace is simple; tools everywhere; friendly to sync clients; parts can be read in parallel | a whole-file rewrite on each save (acceptable: compressed scores are a few MB, which is tens of ms on the background thread) |
| B. SQLite single-file database (public domain) | transactional and incremental writes; the SQLite project documents these as advantages of an application file format | the journal and WAL side files and file locking are risky inside cloud-synced folders and network drives; it's binary and hard to diff; it couples the format to a library's on-disk format |
| C. Folder bundle | easy to inspect | not a single file on Windows; fragile under sync and copy |

**Recommendation: A, a ZIP container**, with:
- `manifest.json`: format version, writer version, part list with SHA-256, model schema version;
- `score/…`: model parts per flow and per kind;
- `layouts/…`: layout data;
- `jubelle/…`: Jubelle-specific data;
- `thumb.png`.

The crash safety that B would give is provided instead by the journal (§5.3) and the atomic replace (ARCH-R-47), which together give the same "never lose work" guarantee without B's sync-folder risks. SQLite remains a good choice for the **project library index** (§11.4), which is a rebuildable cache, never the source of truth.

**Encoding of the parts:** two candidates, to be decided in SPEC-010 by benchmark:
1. **canonical JSON**: readable, diffable, unknown keys are skippable;
2. a **tagged binary** encoding (field tags plus lengths, so unknown fields can be skipped): faster and smaller.

Preference: tagged binary for the big music parts if canonical JSON misses the load budget; JSON for the manifest and the small parts. A debug converter to readable text is required either way.

The file extension and name are `[owner]` (e.g. `.jubelle`), along with the trademark search (LR-09).

### 11.3 Recovery data placement
- **Journal and checkpoints:** local app data (§5.3).
- **Backups:** the project's `Backups` folder (REQ).

### 11.4 Project folder structure (REQ, owner-authored)
```
Jubelle Projects/                 ← default on the Desktop; location configurable and remembered
├── Big Band - Jazz Band/         ← categories: user-managed in the app (create, rename, delete, reorder)
│   └── Song Name 1/              ← one folder per composition, named after it
│       ├── Song Name 1.<ext>     ← the native score file (REQ's example showed .mscz; superseded by D-006)
│       ├── project.json          ← project metadata: ID, category, card picture choice, created/modified (beside the score, never inside it; FB §X)
│       ├── Backups/
│       ├── PDF Exports/
│       │   ├── Full Score/
│       │   ├── Individual Parts/
│       │   └── Combined Parts/
│       ├── Audio Exports/
│       ├── Video Exports/
│       ├── Other Exports/
│       └── Pictures/             ← optional (owner decision P4, FB §G)
├── Concert Band/
├── Orchestra/
├── Small Ensembles/
└── Other/
```
- Folders are created with the project. Exports appear only when the user exports (REQ).
- Rename and move are transactions on the file system:
  1. write intent to a small library journal;
  2. move;
  3. update `project.json`;
  4. update the index.

  An interrupted operation is completed or reverted at the next start. Duplicate names never overwrite: the user is asked, with a suggestion such as "Song Name (2)". (REQ "Project Management".)
- The **library index** (SQLite in app data) caches project metadata for fast browsing. It is rebuilt from `project.json` files whenever needed.
- "Add to Projects" **copies** outside files. Duplicates are detected by the original path and a content fingerprint (FB §Y).
- **Tags and several categories (R2 m-12):** current Jubelle lets one score belong to **several categories** without copying files, and has project tags (FB §AF; APP-092). In this folder model a project folder lives in exactly one category folder. SPEC-010 MUST resolve this: the folder's category is the *home* category, and further categories and tags are metadata in `project.json`, shown as virtual groupings in the library `[owner]` confirm (Q20).

---

## 12. Technology choices

Licence facts were checked on 1 Dec 2026 (sources in §12.9). Policy per `DEPENDENCIES.md`: permissive licences without approval; LGPL, MPL, custom or commercial licences need owner approval; no GPL or AGPL.

### 12.1 Language: C++20 (D-004), confirmed
| Option | For | Against |
|---|---|---|
| **C++20** | every required SDK is C or C++ (VST3, Skia, HarfBuzz, FreeType, miniaudio, CoreAudio, WASAPI, Media Foundation); mature on MSVC and Apple Clang; predictable real-time behaviour; the strongest library ecosystem for audio and graphics | memory-safety risk |
| Rust | memory safety; AccessKit and Slint are Rust-native | the VST3 hosting and Qt bindings are immature or third-party; C++ interop is needed anyway; most of the team's tooling and audio literature is C++ |
| C# (.NET) / Swift | productive UI | not suited to a real-time engine; two languages per platform |

**Recommendation: keep C++20.** Mitigate the safety risk with:
- warnings as errors;
- AddressSanitizer, UBSan and ThreadSanitizer builds;
- an RT-safety allocation trap;
- clang-tidy;
- fuzzing;
- ownership rules (no raw owning pointers, no manual `new`/`delete` outside the allocators).

I see no strong reason to challenge D-004.

### 12.2 Build
- **CMake** (BSD-3, not shipped) with presets for Windows MSVC (x64; arm64 later `[confirm]`) and macOS Apple Clang (universal).
- **Dependencies:** pinned source archives fetched by URL with a **SHA-256 check**, into a local cache, with no network needed after the first fetch. Each one is recorded in `DEPENDENCIES.md`. Simpler and more auditable for provenance than a package manager. vcpkg (MIT) is an acceptable alternative `[confirm]`.
- **Tests:** Catch2 (BSL-1.0) or GoogleTest (BSD-3) (D-03). RapidCheck (property-based testing; BSD-2-Clause per its FreshPorts listing, checked by R2; verify the LICENSE at the pinned commit) or our own small generator framework.
- **CI:** lean, because of the owner's budget (FB §V). Every push gets a build plus fast tests on both OSes. Heavy suites (golden images, performance, fuzzing) run nightly on a self-hosted or local machine `[confirm]`.

### 12.3 UI framework (DN-01, owner decision)
Criteria, weighted for this product:
1. professional quality of complex desktop UI (docking panels, menus, tables, text fields, dialogs, high DPI) (25%);
2. accessibility on both OSes (20%);
3. effort for a one-person-plus-AI team (25%);
4. licence fit and cost (20%);
5. long-term maintenance risk (10%).

| Option | Licence (checked) | Quality and maturity | Accessibility | Effort | Licence and cost implications | Score /10 |
|---|---|---|---|---|---|---|
| **Qt 6 Widgets (LGPL-3)** | LGPLv3 is Qt's primary open-source licence; some modules are GPL-only | very mature; used by many professional desktop apps | UIA and NSAccessibility for standard widgets; we write accessibility for the canvas ourselves | **lowest**: everything a notation app's chrome needs exists | **owner approval** (LGPL): dynamic linking; relinkability; deliver or offer the Qt source; LGPL text and notice; no EULA terms restricting LGPL rights; avoid GPL-only modules; LGPLv3 patent clauses noted for legal review (LR-11). Free. | **8.4** |
| Qt 6 commercial | commercial; "Qt for Small Business" $618/year per developer licence (annual revenue/funding ≤ €1M; max 3 licences) | as above | as above | as above | costs money (owner approval); removes the LGPL duties; renewal risk | 8.0 |
| wxWidgets | wxWindows Library Licence: the LGPL with an exception allowing binary distribution "under your own terms" | mature; **native controls** | native controls are accessible by default | medium: dated look; the Jubelle theme (FB §Y: #25252B / #E600A9 / #A855F7) is hard to apply to native controls; docking through wxAUI | LGPL-derived but the exception makes it effectively permissive for binaries; **not on our pre-approved list**, so owner confirmation is needed (low risk) | 6.6 |
| Slint | Royalty-free 2.0 licence (desktop, mobile, web; not embedded); **attribution required** (the AboutSlint widget in the About dialog, or a badge on the download page); **may not expose Slint's APIs**; or GPLv3 or commercial | modern, GPU-rendered, declarative; younger; fewer complex desktop widgets (docking, rich tables) | through AccessKit; less proven on complex apps | medium-high | custom licence, so owner approval; the "no exposing APIs" clause constrains a scripting API that builds UI; attribution is acceptable | 6.2 |
| Native UI per platform (Win32/WinUI + AppKit) | OS | the best platform fidelity | the best | **highest**: two complete UIs to build and keep in step; doubles the work on every feature | no licence issue | 5.0 |
| Custom-rendered UI over a thin platform layer (Skia + our own widgets + AccessKit (MIT/Apache-2.0)) | permissive | full control of the look | **high risk**: we would build every accessible widget, text editing and IME ourselves | **very high**: years of toolkit work before product work | no licence issue | 4.6 |
| *Rejected:* JUCE (AGPL or commercial), GTK (LGPL, weak on macOS and Windows), Electron (heavy memory and start-up; against P3), Dear ImGui (immediate-mode, poor accessibility) | | | | | | — |

**Recommendation: Qt 6 Widgets under the LGPL-3, dynamically linked, using only LGPL-licensed modules**:
- QtCore, QtGui, QtWidgets, QtSvg;
- QtNetwork only if needed: HTTP can instead come from the OS (WinHTTP / NSURLSession) through `platform`;
- not Qt NetworkAuth, which is GPL-or-commercial (`DEPENDENCIES.md`).

The plan includes:
- an **LGPL compliance checklist**, written before adoption (LR-11): shipped as separate DLLs/frameworks, relinking instructions, a source offer, notices, an EULA clause that preserves LGPL rights;
- keeping the **commercial licence as a fallback** if the owner ever needs to drop the LGPL duties, for example to sell through an app store whose terms conflict with them.

Why Qt rather than the permissive options: it has the lowest effort and risk for a complex professional desktop app with accessibility, and its LGPL duties are well understood and manageable for a dynamically linked desktop app.

**If the owner declines the LGPL:** choose between Qt commercial (a cost) and wxWidgets (an effectively permissive licence, more styling work). Slint's custom licence would also need approval.

**Architecture safeguard (ARCH-R-57):** the UI toolkit is confined to `app-ui-<toolkit>`. The canvas draws the engine's display list through our own renderer (Skia), not the toolkit's painter. So switching toolkits later affects only the application shell. Toolkit types must not appear in `app` core (view models, command registry, profiles), which are toolkit-neutral C++.

### 12.4 2D rendering and text shaping
| Option | Licence | Verdict |
|---|---|---|
| **Skia** | BSD ("BSD Free Software License"; the graphics engine of Chrome, Android, Flutter and Firefox) | **Recommended:** one engine for screen raster (CPU, or GPU where available), **PDF** (Skia has a PDF back-end) and SVG/PNG. Gives WYSIWYG and determinism. Cost: a large, slow build; pin a release branch. |
| Our own PDF writer + the toolkit's painter for the screen | — | possible, but two renderers risk mismatches between screen and print |
| Cairo | LGPL/MPL | needs approval; no advantage |

- **Text shaping:** **HarfBuzz** ("Old MIT") + **FreeType** (FTL, which needs a documentation credit; D-07).
- **Music fonts:** SMuFL fonts under the OFL (D-09). The default font is DN-07; Bravura is used in development. Glyph tables are generated from the font's own metadata and the SMuFL specification (LR-06).

### 12.5 Audio I/O
| Option | Licence | Verdict |
|---|---|---|
| **miniaudio** | the user's choice of public domain or MIT No Attribution; backends WASAPI, DirectSound, WinMM, Core Audio | **Recommended** behind our own `AudioDevice` interface; WASAPI exclusive mode to be verified `[confirm]` (the project page doesn't state it) |
| RtAudio | MIT-style (D-14) | alternative; supports ASIO if DN-05 is approved |
| PortAudio | MIT-style (D-14) | alternative |
| ASIO SDK | Steinberg proprietary agreement (free) or GPLv3 | DN-05; only the proprietary option is usable; an isolated backend module |

### 12.6 MIDI I/O
**libremidi** (BSD-2-Clause, some files MIT-style; D-15), behind our own interface. Verify every bundled licence file.

### 12.7 Plug-in hosting
- **VST3 SDK ≥ 3.8**: MIT. Using the VST trademark is optional and follows Steinberg's rules (LR-09).
- **CLAP** (MIT; register D-30) next. AU (Apple SDK) on macOS later.
- **Out-of-process hosting by default.**
  - *For:* a plug-in crash can't take down the document (P2). It also isolates a plug-in's memory use and any copy protection.
  - *Against:* one buffer of extra latency; complexity; editor windows on macOS can't be embedded across processes, so they open as separate windows owned by the host process (on Windows they can be parented).
  - An **in-process option** per plug-in for users who need the lowest latency for live MIDI play-in `[confirm]` after measurement in SPEC-075.
- **Plug-in manager:** scan in the host process (a crashing scan blacklists the plug-in with a plain reason), Rescan, enable and disable per plug-in, and clear load-failure messages (file, reason, what to try; FB §E, §R). Per-instrument presets are saved with the score. Per-instrument trims. Key switches and expression maps (FB §D).

### 12.8 Other components
| Purpose | Choice | Licence | Status |
|---|---|---|---|
| Compression (ZIP) | zlib (+ our own minimal ZIP reader and writer, or minizip from zlib's contrib) | zlib | D-04 |
| JSON | our own small canonical writer + nlohmann/json for reading settings (or simdjson if speed demands) | MIT | D-06 |
| XML (MusicXML) | pugixml | MIT | D-05 |
| Library index | SQLite | public domain ("free for use for any purpose, commercial or private") | D-26 (Candidate) |
| Audio codecs | libFLAC, libogg, libvorbis, libopus; MP3 and AAC through OS encoders | BSD-3; OS | D-16, D-17 (see the MP3-on-macOS gap) |
| SFZ | sfizz | BSD-2 | D-19 |
| Crypto (licences, updates) | libsodium or Monocypher (Ed25519) | ISC / BSD-2 or CC0 | D-23 |
| Crash capture | Crashpad | Apache-2.0 | D-27 (Candidate; bundled `third_party` licences to check) |
| macOS updater | Sparkle 2 | MIT (EdDSA ed25519 and delta updates supported) | D-28 (Candidate) |
| Scripting | QuickJS or quickjs-ng | MIT | D-29 (Candidate; the fork's licence `[confirm]`) |
| Accessibility (only if the custom-UI option were chosen) | AccessKit | Apache-2.0 or MIT (portions BSD-style from Chromium) | not needed with Qt |
| Property-based testing (not shipped) | RapidCheck | BSD-2-Clause (FreshPorts listing, checked by R2 1 Dec 2026; verify the repository's LICENSE at the pinned commit) | new, add to the register |
| ZIP reader and writer | minizip (zlib `contrib`) or our own | zlib licence | covered by D-04 only if the register says so; add explicitly |
| Fast JSON (only if needed) | simdjson | Apache-2.0 or MIT `[confirm]` | new, add to the register before use |
| Windows installer builder | see §10.1 | MS-RL; WiX v6+ also a maintenance fee | **needs owner** (Q19) |

**Register status (R2 M-10; corrected by R2b).** SQLite, Crashpad, Sparkle 2, QuickJS and CLAP are registered as Candidates D-26 to D-30, and Skia as D-31 (register entries made by the coordinator from this document's v0.1). The rows marked "new, add to the register" (RapidCheck, minizip, simdjson; Lua if chosen) are not registered yet and may not be used until the coordinator adds them. No Candidate is used until it is "Adopted", that is, until the pinned version's licence file has been checked and recorded. **Transitive dependencies count:** Skia, Qt, Crashpad and Sparkle each bundle third-party code (for example, Skia's optional ICU, image codecs and expat; Crashpad's mini_chromium; Sparkle's delta-update and signature code). Each bundled component that ships MUST get its own register row, and anything outside the pre-approved licence list (for example ICU's Unicode License) needs owner approval or must be disabled in the build. ARCH-R-45's release check covers transitive components too.

### 12.9 Licence sources (checked 1 Dec 2026)
- **Qt:** "Open source LGPL obligations", qt.io/licensing/open-source-lgpl-obligations (LGPLv3 primary; dynamic linking recommended; some parts GPL-only; source and notice duties). "Qt for Small Business", qt.io/pricing/qt-for-small-business ($618/year; ≤ €1M revenue or funding; max 3 licences).
- **wxWidgets:** wxwidgets.org/about/licence ("essentially the L-GPL … with an exception" allowing binary distribution under your own terms).
- **Slint:** slint.dev/pricing (royalty-free for proprietary desktop, mobile and web apps, excluding embedded). Royalty-free licence 2.0 text, read from the copy published in the `slint-ui` npm package (unpkg.com/slint-ui@1.12.0/LICENSES/LicenseRef-Slint-Royalty-free-2.0.md): attribution through AboutSlint or a badge; no exposing Slint's APIs; no standalone distribution. The GitHub copy couldn't be fetched (the request timed out); `[confirm]` against slint.dev/terms-and-conditions before any adoption.
- **Skia:** skia.org/docs ("available under the BSD Free Software License").
- **HarfBuzz:** COPYING ("licensed under the so-called 'Old MIT' license"), from the flutter.googlesource.com mirror.
- **miniaudio:** github.com/mackron/miniaudio ("Your choice of either public domain or MIT No Attribution").
- **VST3:** Steinberg VST 3 developer portal, "VST 3 License" ("Since version 3.8, VST 3 is licensed under MIT license"; trademark use optional and separately governed).
- **CLAP:** cleveraudio.org ("released under the industry standard MIT open-source license").
- **SQLite:** sqlite.org/about.html (public domain); sqlite.org/appfileformat.html (the advantages of an application file format).
- **Crashpad:** chromium.googlesource.com/crashpad/crashpad README (Apache License 2.0).
- **Sparkle:** sparkle-project.org (MIT; EdDSA ed25519; delta updates).
- **WinSparkle:** a GitHub mirror page; licence not shown; documents DSA signatures only `[confirm]`.
- **AccessKit:** github.com/AccessKit/accesskit (Apache-2.0 or MIT).
- **Lua:** lua.org/license.html (MIT). **QuickJS:** bellard.org/quickjs (MIT).
- **WiX Toolset (added by R2):** docs.firegiant.com/wix/osmf ("Open Source Maintenance Fee", introduced in WiX v6; organisations with annual revenue over $10,000 must sponsor the project; EULA acceptance enforced from v7; source remains under the repository's licence).
- **RapidCheck (added by R2):** FreshPorts `devel/rapidcheck` lists BSD-2-Clause; to be checked against the repository's LICENSE at the pinned commit.
- **Not verified here, taken from `DEPENDENCIES.md` or `[confirm]`:** FreeType (FTL), libremidi, sfizz, libFLAC, Ogg and Opus, pugixml, nlohmann/json, zlib, RtAudio, PortAudio, libsodium, Monocypher, RapidCheck, quickjs-ng.

---

## 13. Interchange

### 13.1 MusicXML (public standard, W3C FSA)
- **Import and export of MusicXML 4.0** (uncompressed `.musicxml` and compressed `.mxl`), partwise. Timewise is read by converting.
- **Import:**
  - maps elements to model operations through the edit layer, as **one transaction** (so it can be undone and is invariant-checked);
  - produces an **import report** listing everything not imported, approximated or repaired (FB §G);
  - Noteflight files come in through MusicXML (FB §G); importing the same file twice doesn't duplicate it.
- **Export:**
  - exports the players' music, never the condensed presentation (CR);
  - layout hints (breaks, page size) are optional;
  - Jubelle-only data that has no MusicXML equivalent (recorded tempo, custom markers) is omitted or put in a documented extension `[confirm]`.
- **Round-trip guarantee:** a normalised comparison of model → MusicXML → model on the corpus (BENCH-T §3).
- **MNX:** watched; adopt when the standard is stable (inventory FIL-021).

### 13.2 MIDI
- **Standard MIDI File import**, types 0 and 1:
  - quantisation with user options (grid, tuplets, voices);
  - instrument mapping by GM program and channel 10 for drums;
  - tempo and meter;
  - a key-signature guess (from key events or analysis).
- **Export:**
  - from `perform` events, so it matches playback: swing, articulation lengths, dynamics and unrolled repeats;
  - a "notated rhythm" option without swing or humanisation;
  - passage overrides not applied, per the owner's decision (FB §Z);
  - one track per instrument plus a conductor track.
- **MIDI 2.0 / UMP** for device I/O, later.

### 13.3 MuseScore-format import (DN-04): option description only
- **What the option would be:** an importer for `.mscz`/`.mscx` derived **only** from black-box study: example files we create ourselves in the official program, observed behaviour, and the published user handbook. It would be written up as a format specification by a fresh agent, with no source code consulted (LR-05).
- **Isolation:** a separate module (`interchange-mscz`), optional at build time. It talks to the rest only through the edit layer, as MusicXML import does. It must be removable without affecting anything else. Its provenance is recorded separately.
- **Legal flag:** LR-05. Whether such a reader is free of the original program's copyright is an open question for professional review. Using the format's element names is part of that question. Until the owner decides, the default is DN-04 (a): no MuseScore format; MusicXML only. Current Jubelle users move scores by exporting MusicXML.
- Not designed here.

---

## 14. Open questions and owner decisions
| # | Question | Recommendation | Ref |
|---|---|---|---|
| Q1 | **UI framework** | Qt 6 Widgets under the LGPL-3, dynamically linked, with a compliance checklist; commercial licence as fallback | DN-01, DN-06, LR-11 |
| Q2 | Scripting language | JavaScript (QuickJS), MIT | §8.3 `[owner]` |
| Q3 | Default sound set: which redistributable library covers every template instrument? | evaluate CC0 or permissive sets; GeneralUser GS only if its provenance is acceptable to the owner | FB §AC `[owner]` |
| Q4 | **MP3 export on macOS:** D-17 assumes OS encoders, but I believe Apple's AudioToolbox offers AAC encoding and **no MP3 encoder** `[confirm]`. Options: drop MP3 on macOS; LAME under the LGPL (R-05, owner); our own encoder (MP3 patents have expired, but it's a large effort). Windows Media Foundation does include an MP3 encoder `[confirm]`. | decide after verification | D-17, LR-10 |
| Q5 | Crash and bug report **destination** for customers (a private repository works only for the owner) | the provider's support desk, or our own HTTPS endpoint | D7, LR-12 `[owner]` |
| Q6 | Licence policy details: subscription token length and grace, lifetime update scope, activation count, what is restricted when a licence lapses, trial | see §10.4 | DN-08 `[owner]` |
| Q7 | Persist undo history across save and reopen? | optional, off by default | NOT-057 `[owner]` |
| Q8 | Native file extension and name | e.g. `.jubelle` after a trademark search | LR-09 `[owner]` |
| Q9 | Backups retention | last 10 saves + daily for 14 days | REQ `[owner]` |
| Q10 | Accessibility target level | WCAG 2.2 AA principles | `[owner]` |
| Q11 | Interface languages | English first | `[owner]` |
| Q12 | Telemetry at all? | opt-in only, or none | LR-12 `[owner]` |
| Q13 | Reference machine RM-W specification | the owner supplies it | `[owner]` |
| Q14 | YouTube publishing in the commercial product (OAuth client ownership and verification) | keep; the owner's own client for now | FB §J `[owner]` |
| Q15 | Out-of-process plug-ins by default (+1 buffer latency) | yes, with an in-process option | `[confirm]` SPEC-075 |
| Q16 | Layout quantum and fixed-point choice | 1/1024 staff space | `[confirm]` SPEC-032 |
| Q17 | Is wxWidgets' licence to be treated as pre-approved? | needs a register classification | `DEPENDENCIES.md` |
| Q18 | Line breaking: best overall spacing (systems before an edit may move) or stability (only systems after an edit move)? (added by R2) | decide after comparing PDFs of both on your charts; see §5.6 | ENG-051 `[owner]` |
| Q19 | Windows installer tool: WiX v6+ (maintenance fee once revenue exceeds $10,000 a year), an older WiX version (MS-RL review), or another MSI builder (added by R2) | decide before M12's installer work; no cost is incurred until then | §10.1; D-24 `[owner]` |
| Q20 | A project in several categories at once (as in current Jubelle) alongside one physical folder per project (added by R2) | home category = folder; extra categories and tags as metadata | §11.4 `[owner]` |
| Q21 | Scope and timing of audio tracks (score aligned to a recording), OMR and MNX (OD-27), and which "professional baseline" items you accept (OD-01) (added by R2; wording corrected by R2b) | audio tracks, OMR and MNX: M23 unless you move them earlier. Baseline items: scheduled provisionally where they belong (most in M01–M22); a declined item leaves the plan, a deferred one moves to M23 | ROADMAP M23, §7a `[owner]` |
| Q22 | ICU (Unicode License v3) if Qt, Skia or localisation want it (added by R2) | avoid unless a need is shown; the Unicode License is permissive, but it isn't on the pre-approved list | §8.10 `[owner]` |

Contradictions found in the inputs are listed in `ROADMAP.md` §8.

---

## 15. Test obligations (summary)
Details are in `BENCHMARKS-AND-TESTING.md`.

| Requirement | Verified by |
|---|---|
| ARCH-R-01/02 | a build-graph check in CI |
| ARCH-R-08 | a benchmark of snapshot cost against change size |
| ARCH-R-13 | property tests (undo exactness) |
| ARCH-R-16–21 | fault-injection recovery tests |
| ARCH-R-24–27 | incremental equals from-scratch layout on random edit sequences; cross-platform layout-decision equality; a pass-bound test |
| ARCH-R-28 | screen and PDF display-list identity |
| ARCH-R-29 | onset-time golden tests |
| ARCH-R-34 | the RT allocation trap |
| ARCH-R-45 | a release-pipeline check |
| ARCH-R-46 | a licence-state matrix test |
| ARCH-R-47–56 | the save-format test suite |
| §9.2 | performance gates |
| ARCH-R-58 | a UI-responsiveness test: importing ORCH-40×300 and applying a 100,000-primitive transaction never block the UI thread beyond the stated budget; a concurrent-edit test for the revision check |
| ARCH-R-59 | a CI check of provenance records |
| ARCH-R-60 | the similarity-scan gate (isolated environment), before each milestone sign-off |
| ARCH-R-61 | print-path tests: printed (to a virtual PDF/XPS printer) page count and geometry match the PDF export |
| ARCH-R-62 | workspace save, switch and restore tests, independent of the profile |
| ARCH-R-63 | audio-track sync tests: onset of a sync point within 1 ms of its recording time in offline render |
| ARCH-R-64 | the engine test suite in single-threaded mode |

## 16. Traceability to the feature brief (FB sections → layers)
| FB section | Layers / modules |
|---|---|
| A Templates | app (templates), present (house styles) |
| B Fonts | text, render |
| C Swing and jazz | perform |
| D Sounds and levels | audio |
| E Plug-ins | pluginhost, scripting |
| F Repeats, linked passages, courtesy accidentals | perform, edit, engrave S0 |
| G Projects | persist (library), app |
| H Interface | app |
| I Updates and crashes | commercial |
| J Export | export, audio, render |
| K Music preparation | analysis, present |
| L Learning Center | app |
| M Performance | all; §9 |
| N Bugs | perform (swing), text (glyph sizes), app (templates, Report a Bug) |
| O Report a Bug | commercial, app |
| P Profiles | app (command registry, profiles) |
| Q Find and Select, Proofread, Timeline, Record tempo, Page turns | edit, analysis, app, engrave S7 |
| R | spans perform, export, audio |
| S Engraving standards | engrave, analysis |
| T Menus and Properties | app |
| U Standing rules | principles |
| V/W Phase 6 | app, engrave S6, perform |
| X Templates, fonts, falls, gain | app, text, perform, audio |
| Y Refinement | commercial, perform, app |
| Z Apply Part Layout, alignment, articulation levels | present, edit, perform |
| AA Joint layout | engrave S6 |
| AB Playback | perform |
| AC Libraries | audio |
| AD Observations | app, export |
| AE Later screening (RC1, RB3, RB2): video alignment, installer coexistence, release signatures, updater key, redesign, sound-source status, plug-in presets | export, app, commercial, audio, pluginhost |
| AF Projects, New Score, chord identification, courtesy accidentals, presets, linked passages | persist (projects), app, analysis, engrave, edit |
| AG Linked passages, courtesy rules, condensed copy | edit, engrave, present |
| AH Phase 5 decisions (passage precedence, two articulations, repeats menu) | perform, app |
| AI CP1 acceptance expectations | BENCH-T §5; persist, interchange, app |
| AJ Templates, plug-ins page, falls | app (templates), perform, pluginhost |
| AK Web version (intent) | ARCH-R-02, ARCH-R-64; `platform` |
| AL Testing register | BENCH-T; analysis, perform, present, export |
| CR Condensing | present, engrave, edit |
| BBH | arrange, analysis, app |

(Rows AE–AL added by R2b: these brief sections were screened after v0.1 was written. Their requirement-level placement is in `ROADMAP.md` §7b.)

## 17. Change log
| Version | Date | Author | Change |
|---|---|---|---|
| 0.1 | 1 Dec 2026 | session A2 (ENV-A) | first draft |
| 0.2 | 1 Dec 2026 | review session R2 (fresh agent) | Major fixes from `reviews/ARCHITECTURE-review-R2.md`: corrected incremental line breaking (M-7, §5.6, Q18); large transactions off the UI thread (M-8, ARCH-R-58); printing back-end (M-4, ARCH-R-61); workspaces and customisation (M-4, ARCH-R-62); audio tracks, built-in effects, tuning and humanisation, hybrid audio (M-5, ARCH-R-63, §5.8 P7–P9, §5.9); provenance records and similarity-scan gate (M-6, ARCH-R-59/60); budget table's comparison column relabelled as context only (M-9); WiX fee, ICU, unregistered and transitive dependencies (M-10, §10.1, §8.10, §12.8, Q19, Q22); minimal `present` built in M06 (M-2). Minor fixes: `perform` no longer depends on `present`; journal versioning; plug-in state at save; determinism without platform transcendental functions; envelope ("skyline") reasoning cited to computational geometry; SF3 clean-room note; video encoder priming and Windows N editions; single-threaded engine mode (ARCH-R-64); licence key separation and clock rollback; several categories and tags (Q20); D-009 numbering. Status set to "Reviewed (agent)" (no Blocker found). |
| 0.3 | 4 Dec 2026 | review session R2b (fresh agent, completing R2) | R2's v0.2 edits verified (present, correct and consistent with the registers and SPEC-001 v0.2). Corrections: §12.7/§12.8 register status (SQLite, Crashpad, Sparkle 2, QuickJS and CLAP are already registered as D-26 to D-30; R2's M-10 text said otherwise); Q21 wording on professional-baseline items. Additions: §16 rows for FB §AE–§AL (R2b M-11); ARCH-R-64 extended to audio output and optional printing and plug-in hosting (FB §AK); ARCH-R-60 names who may operate the similarity scan (R2b m-32). Status stays "Reviewed (agent)" (no Blocker). |
| 0.4 | 5 Dec 2026 | Consistency revision, session A-XREF-1 (fresh agent) | Changes requested by other reviews, nothing else: ARCH-R-19's recovery choices now summarise SPEC-020-R-71 and R-124 (0.3 listed "Open restored copy / Compare / Discard"; SPEC-020 C-14, SPEC-010 review R3 §3.3); §9.2 preamble: run counts and statistics per SPEC-900-R-51 (0.3 said "median of 10 runs; p95 is also reported") and interaction budgets as processing latency (SPEC-900-R-33, R-33a); the note-entry row reads "keypress → note ready to display (processing latency)" (0.3: "keypress → note visible") (SPEC-900 X-05, X-08; review R8 §3.3 item 7). No budget value changed; §8.7 unchanged (R8 X-07: not a conflict). Status stays **Reviewed (agent)**: all changes are confined to the cross-reference items assigned to A-XREF-1. |
| 0.5 | 9 Dec 2026 | Combined re-review R16 (fresh agent; OD-904; `reviews/CONSISTENCY-review-R16.md`) | Follow-ups only: ARCH-R-60's example operator "the coordinator" replaced by a dedicated verification session or person in a separate AI context, never the session that commissions agents (SPEC-906 review R11 B1; OD-903); §5.7 "all music and score text is shaped" now "all score text is shaped" (music glyphs are not shaped, SPEC-031-R-25; R15 F-22); §8.1 lists the font helper process (SPEC-031-R-122, X-031-10). No requirement number or budget changed. Status stays **Reviewed (agent)**. |
| 0.6 | 10 Dec 2026 | Review R24, combined engraving consistency pass (fresh agent; `reviews/CONSISTENCY-review-R24.md`) | Follow-ups of SPEC-030 review R18 §4 only: §5.5 house styles and presets realised by copying with provenance (R18 m11); §5.6 stage leads and S0/S4 sub-step order per SPEC-030-R-01, R-11, units and caching per SPEC-032-R-10. Status stays **Reviewed (agent)**. |
