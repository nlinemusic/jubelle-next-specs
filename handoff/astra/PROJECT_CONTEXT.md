# Project context: Jubelle Next

## 1. Purpose and product
**Jubelle Next** is a new, independent, proprietary professional music notation application for **Windows and macOS**, intended for **commercial distribution** (the owner's stated priority is that the product must be commercially distributable). The owner is a composer and arranger (not a programmer) who needs a notation program that is reliable offline, preserves work after crashes, engraves to professional standards, plays back realistically, and supports arranging workflows (big-band, orchestral). Current "Jubelle" is a separate, existing product based on MuseScore-derived code; Jubelle Next is its clean-room replacement and must remain separate from it.

Source of this scope: the owner's brief `inputs/user/2026-12-01 Jubelle Next - Begin the Independent Development Process.md` and `inputs/user/2026-11-14 Requirements (authoritative).md` (both in the specification repository; both written by the owner and public by design).

## 2. Complete feature scope (the owner forbids reducing scope)
"Do not reduce the scope to make the first version easier." Features may be staged, but the final goal is a complete replacement of and substantial improvement over the current application. In summary (the authoritative list is `FEATURE_INVENTORY.md`, 771 items, and `ROADMAP.md`):
- Complete music notation entry and editing; independent score data model (SPEC-001); transactions, undo and redo; autosave journal and crash recovery; native project format.
- MusicXML and MIDI import and export; (MuseScore file format import is an open decision, DN-04, default: not supported).
- Professional engraving and layout: music fonts and SMuFL, spacing and line breaking, vertical page layout, joint layout system, PDF/SVG/PNG output; house styles, parts and layouts.
- Playback interpretation, a built-in audio engine and sounds, MIDI I/O, audio export, **VST3 plug-in hosting**; tempo recording, mixer, timeline.
- Application shell and editing interface (note input, palettes, properties, selection); projects, templates, New Score; workflow profiles; Learning Center; "Report a Bug"; scripting.
- **Live condensing**; arranging and analysis tools; **Big Band Harmony and Orchestration** system.
- Commercial infrastructure: installers, signing, updater, licensing, crash reporting.
- Performance and platform certification; release candidate; later extensions (M23, owner-scheduled).

## 3. Architecture goals (`architecture/ARCHITECTURE.md`, v0.6, Reviewed (agent), **not owner-approved**)
- C++20 engine with **no UI-framework dependency** (D-004); a UI toolkit decision (DN-01; recommendation Qt 6 under LGPL, **unapproved**) is open.
- Principles: never lose work; work fully offline; faster than current Jubelle; immutable snapshots published to readers (SPEC-002); single-threaded mode for determinism.
- Conservative dependency policy (`DEPENDENCIES.md`): permissive licences only without owner approval; **no GPL**; LGPL only with approval.
- Pinned, SHA-256-verified dependencies; sanitizer builds; CI on Linux (Windows and macOS CI is written but **not yet run**, see `CURRENT_STATUS.md`).
- Performance budgets (SPEC-900) and a test strategy (SPEC-901). Milestones M01 to M22 plus M23 (`ROADMAP.md` v0.3, Reviewed (agent), not owner-approved).

## 4. Clean-room requirements (verbatim sources: `CLEANROOM.md`; `specs/SPEC-000-process.md`; SPEC-906)
Why: Jubelle Next must not contain MuseScore code (GPL) or code derived from it. The owner cannot afford a lawyer; the process is therefore documented, conservative and checkable, and **does not claim legal clearance** (`LEGAL_RISKS.md` flags uncertainties; nothing in it is a legal conclusion).
1. Two separate environments: **specification** (this repository; defines *what*; fresh AI agents with no prior context; may use only owner's words, screened black-box observations, public standards and literature) and **implementation** (`jubelle-next`; receives only approved/reviewed specs, chosen dependencies and permitted material).
2. **Forbidden inputs:** MuseScore source in any version; anything derived from it (the legacy `engine/next` branch, `jubelle_engine/`, `legacy/*` branches); documents describing MuseScore internals; legacy AI notes on how features were built; source of any other notation program for design purposes.
3. Roles: **Specification agents** (ENV-A), **implementation agents** (ENV-I; single-branch clones; never shown other notation programs' code), **coordinator** (a Claude session that has seen MuseScore code in the past and is therefore contaminated: writes only process documents and never normative spec content, never reads implementation code for design, and **never operates the scanner**), **verification/scan operator** (ENV-V; a separate Claude project with separate memory), **owner** (gatekeeper; only he approves specifications).
4. Specification status ladder: `Draft` → `Reviewed (agent)` → `Approved (owner)` → `Superseded`.
5. Provenance: every code unit has a provenance record naming its specification, authoring environment and session; commits carry trailers (`Implements:`, `Authored-In: ENV-I`, `Jubelle-Session:`); CI checks them (SPEC-906 §5.8, PV-01 to PV-18). A clean-room guard script (`tools/cleanroom_guard.py` in the implementation repository) rejects known MuseScore and legacy identifiers.
6. **Similarity scan (SPEC-906):** our own scanner compares our code against a comparison corpus (the last release of each major MuseScore version plus the current one, fetched fresh; and legacy Jubelle code) inside a separate isolated environment. The scanner *flags* suspicious similarity; a *human or operator classifies* each flag (F0 to F3). It cannot detect copied ideas or algorithms written in new words, or copying from programs outside the corpus. Gate statuses: "no match", "matches under review", "not run".
7. **No-merge rule (OD-908):** nothing is merged into `main` or any integration branch before the first required scan passes; work lives on stacked, reviewed branches.
8. Real-world incident: an outside contribution (by ChatGPT, a different model) was received on 15 Dec and **quarantined** (OD-914); fresh Claude agents re-implemented those tasks instead (OD-914). Astra's task is accepted only if it follows every rule below.

## 5. People and agents (so you can read the documents)
| Name | Meaning |
|---|---|
| Owner | The human composer; final decision-maker. Not a programmer. |
| Coordinator (ENV-C2) | The Claude session that runs the project and wrote this handoff. Process documents only. |
| R-numbers (R26, R27 …) | Independent reviews by fresh Claude agents. R26 reviewed SPEC-906 v0.4; R27 assessed R26/v0.4's rigor. |
| A-numbers / T-numbers | Specification-writing sessions / implementation tasks (`T-M01-06b` = milestone 1, task 6b). |
| Astra | You: GPT Astra, an outside implementation agent (ENV-I) authorised by OD-916 for one task, T-M01-07a. Not a reviewer or decision-maker. |
