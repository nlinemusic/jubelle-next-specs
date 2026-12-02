# Session A2: architecture proposal and roadmap (fresh agent)
Commissioned by the coordinator on 1 Dec 2026. Full prompt below.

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
Design the **complete product architecture** of Jubelle Next and its development roadmap. It must be a complete product (engine, application and commercial infrastructure), not just an engine. Read all of `inputs/` first. The owner's 1 Dec brief (`inputs/user/2026-12-01 Jubelle Next - Begin the Independent Development Process.md`) §7–§9 sets the required architecture elements.

Write these files.

### 1. `architecture/ARCHITECTURE.md` (status: Draft)
- **Principles:** offline-first; reliability (never lose work); performance targets that beat a typical current notation app on large scores; determinism; testability; platform abstraction (Windows and macOS); a strict separation between the engine and the UI; and clean-room provenance.
- **The layered system:**
  - **Score model:** the specification is being written in parallel as SPEC-001, so define only its role and interfaces.
  - **Editing and transactions;** undo and redo; autosave, journal and recovery.
  - **File I/O:** a native project format; MusicXML; MIDI; PDF, SVG and PNG export; audio export; video export.
  - **Presentation:** layouts and parts; condensing.
  - **Engraving and layout:** a staged pipeline of shaping, spacing, line breaking, vertical layout, collision avoidance and page layout, with caching and incremental relayout.
  - **Rendering:** a display list, the screen, PDF, hit testing.
  - **Playback interpretation:** articulations, swing, ornaments, repeats.
  - **Audio:** an audio engine, mixer, instrument hosting (built-in sampler or SoundFont, SFZ, VST3), MIDI I/O, offline render.
  - **The application:** windows and documents, score canvas, note input, menus and commands, shortcuts, palettes, inspector or properties, mixer UI, timeline, project library, templates, preferences, workflow profiles, Learning Center, Report a Bug, accessibility, localisation.
  - **Commercial infrastructure:** installers, updater, licensing and activation for subscription **and** lifetime licences (offline-tolerant), crash reporting, diagnostics, telemetry (opt-in only).
- **Cross-cutting:**
  - threading and concurrency model: a UI thread, background layout, a real-time audio thread with no allocations or locks;
  - the event and notification model;
  - an extensibility and plug-in model for scripting (with security);
  - error handling;
  - logging;
  - configuration;
  - performance budgets per operation;
  - memory targets.
- **Technology choices,** each with options, the recommendation and the licensing implications against `DEPENDENCIES.md` (no GPL; LGPL only with owner approval):
  - language (C++20 is the provisional decision D-004; challenge it if you have strong reasons);
  - build;
  - the **UI framework** (decision DN-01, owner-pending): compare at least Qt 6 (LGPL dynamic or commercial), wxWidgets, Slint, a native UI per platform, and a custom-rendered UI over a thin platform layer. Weigh professional quality, accessibility, the effort for one developer team, licensing and cost;
  - 2D rendering and text shaping;
  - audio I/O;
  - plug-in hosting.
  - Check each candidate's licence on the web (its official licence page) and cite it.
- **The native project format** (decision D-006: Jubelle's own format): requirements on robustness (atomic saves, crash safety, versioning, forward and backward compatibility, integrity checks), the container choice, and the project folder structure from the owner's requirements.
- **Interchange:**
  - MusicXML import and export (public standard);
  - MIDI import and export;
  - MuseScore-format import as owner decision DN-04: describe only the option of a black-box-derived importer, isolated as a separate module, and its legal flag; don't design it.
- **Diagrams:** Mermaid diagrams of the layers, data flow and threads.

### 2. `ROADMAP.md` (replaces the placeholder)
- Milestones that are each **independently testable, production-quality layers** of the final architecture. No throw-away demo; the first milestone is not a "minimal demo".
- Give each milestone: ID (M01…); goal; scope; the inventory areas it covers; the specification(s) it needs (by planned SPEC number per `specs/SPEC-000-process.md` §1); dependencies; exit criteria (tests, benchmarks, the owner's hands-on checks); and a rough size.
- **The order must start with the score model**, then the model-dependent layers. Cover the full scope: engine, application, playback and audio, condensing, Big Band Harmony, workflow profiles, Learning Center, Report a Bug, the commercial infrastructure, and Windows **and** macOS.
- Include the **specification schedule** (which SPECs to write in which order), a dependency graph (Mermaid), and the critical path.

### 3. `architecture/BENCHMARKS-AND-TESTING.md`
- **A benchmark plan** with **equivalent comparisons only**: the same documents, operations and outputs. Cover opening, saving, note entry, editing, undo and redo, engraving and layout, rendering, playback start-up, memory, large orchestral scores, large Big Band scores, and complex multi-page scores. Define how to build a representative **score corpus** without using any MuseScore-supplied files: use the owner's own scores (kept local and private, never committed), generated scores, and public-domain material.
- **Regression testing:** unit, property-based, golden layout images, performance gates, and the owner's hands-on checklist.

When finished, reply briefly: the key decisions you recommend, the open owner decisions, and anything in the inputs you found contradictory.
